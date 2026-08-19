# Name: Tanner Miskin
# Date: April 18, 2026

import psycopg2
import pandas as pd
#Part 2 classes

class Person:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def get_info(self):
        return f"Name: {self.first_name} {self.last_name}"

class Client(Person):
    def __init__(self, first_name, last_name, balance, status):
        super().__init__(first_name, last_name)
        self.balance = balance
        self.status = status

    def get_info(self):
        return f"Name: {self.first_name} {self.last_name} | Balance: ${self.balance:.2f} | Status: {'Active' if self.status == 'A' else 'Inactive'}"

#Part 3 Program Requirements

def get_connection():
    return psycopg2.connect(host="localhost", database="vet_office", user="postgres", password="0229Kendrick33!")

def load_excel():
    df = pd.read_excel("client_data.xlsx")
    conn = get_connection()
    cur = conn.cursor()
    count = 0
    for _, row in df.iterrows():
        cur.execute("INSERT INTO clients (client_first, client_last, balance, status) VALUES (%s, %s, %s, %s)",
                    (row["client_first"].strip(), row["client_last"].strip(), row["balance"], row["status"]))
        count += 1
    conn.commit()
    cur.close()
    conn.close()
    print(f"{count} records inserted.")
 
#3.2 Menu Functions

def add_client():
    first = input("First name:")
    last = input("Last name:")
    while True:
        try:
            balance = float(input("Balance: "))
            break
        except ValueError:
            print("Invalid balance.")
    while True:
        status = input("Status (A or I): ").upper()
        if status in ("A", "I"):
            break
        print("Must be A or I.")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO clients (client_first, client_last, balance, status) VALUES (%s, %s, %s, %s)",
                (first, last, balance, status))
    conn.commit()
    cur.close()
    conn.close()
    print(Client(first, last, balance, status).get_info())

def update_client():
    first = input("First name to find: ")
    last = input("Last name to find: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT client_first, client_last, balance, status FROM clients WHERE client_first=%s AND client_last=%s", (first, last))
    row = cur.fetchone()
    if not row:
        print("Not found.")
        cur.close()
        conn.close()
        return
    c = Client(*row)
    print(c.get_info())
    new_first = input(f"First name [{c.first_name}]: ") or c.first_name
    new_last = input(f"Last name [{c.last_name}]: ") or c.last_name
    while True:
        raw = input(f"Balance [{c.balance}]: ")
        if raw == "":
            new_balance = c.balance
            break
        try:
            new_balance = float(raw)
            break
        except ValueError:
            print("Invalid balance.")
    while True:
        raw = input(f"Status [{c.status}]: ").upper()
        if raw == "":
            new_status = c.status
            break
        if raw in ("A", "I"):
            new_status = raw
            break
        print("Must be A or I.")
    cur.execute("UPDATE clients SET client_first=%s, client_last=%s, balance=%s, status=%s WHERE client_first=%s AND client_last=%s",
                (new_first, new_last, new_balance, new_status, first, last))
    conn.commit()
    cur.close()
    conn.close()
    print(Client(new_first, new_last, new_balance, new_status).get_info())

def delete_client():
    first = input("First name to find: ")
    last = input("Last name to find: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT client_first, client_last, balance, status FROM clients WHERE client_first=%s AND client_last=%s", (first, last))
    row = cur.fetchone()
    if not row:
        print("Not found.")
        cur.close()
        conn.close()
        return
    print(Client(*row).get_info())
    if input("Confirm delete? (Y): ").upper() != "Y":
        print("Cancelled.")
        cur.close()
        conn.close()
        return
    cur.execute("DELETE FROM clients WHERE client_first=%s AND client_last=%s", (first, last))
    conn.commit()
    cur.close()
    conn.close()
    print("Record removed.")

def search_client():
    first = input("First name to find: ")
    last = input("Last name to find: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT client_first, client_last, balance, status FROM clients WHERE client_first=%s AND client_last=%s", (first, last))
    row = cur.fetchone()
    print(Client(*row).get_info() if row else "Not found.")
    cur.close()
    conn.close()

def display_all_clients():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT client_first, client_last, balance, status FROM clients ORDER BY client_last, client_first")
    for row in cur.fetchall():
        print(Client(*row).get_info())
    cur.close()
    conn.close()
# Menu 
def print_menu():
    print("\n" + "="*40)
    print("   VET OFFICE CLIENT MANAGEMENT")
    print("="*40)
    print("1: Add a new client")
    print("2: Update a client record")
    print("3: Delete a client record")
    print("4: Search for a client")
    print("5: Display all clients")
    print("6: Exit")
    print("="*40)
#menu choice
load_excel()
while True:
    print_menu()
    choice = input("Choice: ")
    if choice == "1": add_client()
    elif choice == "2": update_client()
    elif choice == "3": delete_client()
    elif choice == "4": search_client()
    elif choice == "5": display_all_clients()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid option.")
