
import sqlite3
from datetime import datetime

db = sqlite3.connect("tickets.db")

db.execute("""CREATE TABLE IF NOT EXISTS tickets(
    id INTEGER PRIMARY KEY,
    title TEXT,
    priority TEXT,
    status TEXT,
    created_at TEXT
)""")

columns = [row[1] for row in db.execute("PRAGMA table_info(tickets)")]

if "created_at" not in columns:
    db.execute("ALTER TABLE tickets ADD COLUMN created_at TEXT")

while True:
    choice = input("\n1 Add  2 List  3 Close  4 Search  5 Filter  6 Exit: ").strip()

    if choice == "1":
        title = input("Problem: ").strip()
        priority = input("Priority (low/medium/high): ").strip().lower()

        if title and priority in ("low", "medium", "high"):
            created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            db.execute(
                """INSERT INTO tickets(title, priority, status, created_at)
                   VALUES (?, ?, 'open', ?)""",
                (title, priority, created_at)
            )
            db.commit()
            print("Ticket saved.")
        else:
            print("Enter a problem and a valid priority.")

    
    elif choice == "2":
        print("\n========== HELP DESK TICKETS ==========")

        tickets = db.execute(
            "SELECT * FROM tickets ORDER BY id"
        )

        for row in tickets:
            ticket_id, title, priority, status, created_at = row

            print(f"\nTicket ID: {ticket_id}")
            print(f"Problem: {title}")
            print(f"Priority: {priority.upper()}")
            print(f"Status: {status.upper()}")
            print(f"Created: {created_at or 'Not recorded'}")
            print("---------------------------------------")

    elif choice == "3":
        number = input("Ticket number: ").strip()

        if not number.isdigit():
            print("Please enter a valid ticket number.")
            continue

        ticket = db.execute(
            "SELECT status FROM tickets WHERE id = ?",
            (int(number),)
        ).fetchone()

        if ticket is None:
            print("Ticket not found.")

        elif ticket[0] == "closed":
            print("Ticket is already closed.")

        else:
            db.execute(
                "UPDATE tickets SET status = 'closed' WHERE id = ?",
                (int(number),)
            )
            db.commit()
            print("Ticket closed successfully.")

    elif choice == "4":
        term = input("Enter ticket ID or problem keyword: ").strip()

        if not term:
            print("Please enter something to search.")
            continue

        if term.isdigit():
            results = db.execute(
                "SELECT * FROM tickets WHERE id = ?",
                (int(term),)
            ).fetchall()
        else:
            results = db.execute(
                "SELECT * FROM tickets WHERE title LIKE ?",
                (f"%{term}%",)
            ).fetchall()

        if results:
            print("\n========== SEARCH RESULTS ==========")

            for row in results:
                ticket_id, title, priority, status, created_at = row

                print(f"\nTicket ID: {ticket_id}")
                print(f"Problem: {title}")
                print(f"Priority: {priority.upper()}")
                print(f"Status: {status.upper()}")
                print(f"Created: {created_at or 'Not recorded'}")
                print("---------------------------------------")
        else:
            print("No matching tickets found.")

    elif choice == "5":
        priority = input("Enter priority (low/medium/high): ").strip().lower()

        if priority not in ("low", "medium", "high"):
            print("Invalid priority. Choose low, medium, or high.")
            continue

        results = db.execute(
            "SELECT * FROM tickets WHERE priority = ? ORDER BY id",
            (priority,)
        ).fetchall()

        if results:
            print(f"\n========== {priority.upper()} PRIORITY TICKETS ==========")

            for row in results:
                ticket_id, title, priority, status, created_at = row

                print(f"\nTicket ID: {ticket_id}")
                print(f"Problem: {title}")
                print(f"Priority: {priority.upper()}")
                print(f"Status: {status.upper()}")
                print(f"Created: {created_at or 'Not recorded'}")
                print("---------------------------------------")
        else:
            print("No tickets found for this priority.")

    elif choice == "6":
        break

db.close()

