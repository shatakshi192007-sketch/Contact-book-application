import os

FILE_NAME = "contacts.txt"


def add_contact():
    """Prompts the user for contact details and appends them to the text file."""
    print("\n--- Add New Contact ---")
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()

    if not name or not phone:
        print("Error: Name and Phone Number are required.")
        return

    # Save details separated by a pipe (|) character
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(f"{name}|{phone}|{email}\n")

    print(f"Contact '{name}' saved successfully!")


def view_contacts():
    """Reads and displays all contacts from the text file."""
    print("\n--- All Contacts ---")
    if not os.path.exists(FILE_NAME):
        print("No contacts found. The contact book is empty.")
        return

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        lines = file.readlines()

    if not lines:
        print("No contacts found. The contact book is empty.")
        return

    print(f"{'Name':<20} | {'Phone':<15} | {'Email'}")
    print("-" * 55)
    for line in lines:
        parts = line.strip().split("|")
        if len(parts) == 3:
            name, phone, email = parts
            print(f"{name:<20} | {phone:<15} | {email}")


def search_contact():
    """Searches for a contact by name or phone number (case-insensitive)."""
    print("\n--- Search Contact ---")
    if not os.path.exists(FILE_NAME):
        print("No contacts file found to search.")
        return

    query = input("Enter name or phone number to search: ").strip().lower()
    if not query:
        print("Search query cannot be empty.")
        return

    found = False
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("|")
            if len(parts) == 3:
                name, phone, email = parts
                if query in name.lower() or query in phone.lower():
                    if not found:
                        print(f"\n{'Name':<20} | {'Phone':<15} | {'Email'}")
                        print("-" * 55)
                    print(f"{name:<20} | {phone:<15} | {email}")
                    found = True

    if not found:
        print(f"No contacts matching '{query}' were found.")


def main():
    """Main application loop."""
    while True:
        print("\n============================")
        print("   CONTACT BOOK MENU")
        print("============================")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("\nChoose an option (1-4): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
