
print("------MY CONTACT-----")

print("1 . Add new contact ")
print("2 . Show all contacts")
print("3 . Search contacts")
print("4 . Edit contacts")
print("5 . Delete contact")
print("6 . Show number of contacts")
print("7 . Exit")

contacts = []

while True:
    try:
        number = int(input("select a number : "))

    except ValueError:
        print("please enter a number not a string")
        continue

    if number == 1:
        newname = input("enter the name : ")
        newnumber = input("enter the number : ")
        newContacts = {"name": newname, "number": newnumber}
        contacts.append(newContacts)

    elif number == 2:
        print(contacts)

    elif number == 3:
        find = input("enter the name : ")
        found = False

        for num in contacts:
            if num["name"] == find:
                print(f"this contact is exist : {num}")
                found = True

        if found == False:
            print("contact not exist")

    elif number == 4:
        find = input("enter the name you want to edit : ")
        found = False

        for num in contacts:
            if num["name"] == find:
                newnumber = input("enter the new number : ")
                num["number"] = newnumber
                print("contact number changes successfully")
                found = True

        if found == False:
            print("contact not exist")

    elif number == 5:
        find = input("enter the name you want to delete it : ")
        found = False

        for num in contacts:
            if num["name"] == find:
                contacts.remove(num)
                found = True
                print("contact delete it successfully!")
                break

        if found == False:
            print("this contact is not exist")

    elif number == 6:
        print(len(contacts))

    elif number == 7:
        print("have a good time")
        break
