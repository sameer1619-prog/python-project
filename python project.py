# Dynamic Seat Allocation System

def allocate_seat(seats, roll):
    if roll in seats:
        print("Roll number already allocated!")
        return

    for i in range(len(seats)):
        if seats[i] == 0:
            seats[i] = roll
            print(f"Seat {i + 1} allocated to Roll No {roll}")
            return

    print("No seats available!")


def deallocate_seat(seats, roll):
    for i in range(len(seats)):
        if seats[i] == roll:
            seats[i] = 0
            print(f"Seat {i + 1} deallocated successfully")
            return

    print("Roll number not found!")


def search_seat(seats, roll):
    for i in range(len(seats)):
        if seats[i] == roll:
            print(f"Roll No {roll} is in Seat {i + 1}")
            return

    print("Roll number not found!")


def display_seats(seats):
    print("\nSeat Status:")
    for i in range(len(seats)):
        if seats[i] == 0:
            print(f"Seat {i + 1} : Empty")
        else:
            print(f"Seat {i + 1} : Roll No {seats[i]}")


# Main Program
total_seats = int(input("Enter total number of seats: "))
seats = [0] * total_seats  # Initialize all seats as empty

while True:
    print("\n1. Allocate Seat")
    print("2. Deallocate Seat")
    print("3. Search Seat")
    print("4. Display Seats")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        roll = int(input("Enter Roll No: "))
        allocate_seat(seats, roll)

    elif choice == 2:
        roll = int(input("Enter Roll No: "))
        deallocate_seat(seats, roll)

    elif choice == 3:
        roll = int(input("Enter Roll No: "))
        search_seat(seats, roll)

    elif choice == 4:
        display_seats(seats)

    elif choice == 5:
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")