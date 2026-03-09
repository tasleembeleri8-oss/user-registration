import re
from datetime import datetime

users = {}

while True:

    print("\n1. Register User")
    print("2. Show Users")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        name = input("Enter Name: ")
        email = input("Enter Email: ")
        password = input("Enter Password: ")
        dob = input("Enter Date of Birth (YYYY-MM-DD): ")

        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        password_pattern = r'^(?=.*[A-Z])(?=.*\d).{8,}$'

        error = False

        # Name validation
        if not name.isalpha():
            print("Name must contain only letters")
            error = True

        # Email validation
        if not re.match(email_pattern, email):
            print("Invalid Email Format")
            error = True

        # Password validation
        if not re.match(password_pattern, password):
            print("Password must contain 8 characters, 1 uppercase and 1 digit")
            error = True

        # Duplicate email check
        if email in users:
            print("Email already registered")
            error = True

        if error:
            continue

        users[email] = {
            "name": name,
            "password": password,
            "dob": dob
        }

        birth_date = datetime.strptime(dob, "%Y-%m-%d")
        today = datetime.today()

        age = today.year - birth_date.year

        print("User Registered Successfully")
        print("Age:", age)

    elif choice == "2":

        print("\nRegistered Users")

        if not users:
            print("No users registered")

        for email, details in users.items():
            print("Email:", email)
            print("Name:", details["name"])
            print("DOB:", details["dob"])
            print()

    elif choice == "3":
        print("Program Ended")
        break

    else:
        print("Invalid Choice")