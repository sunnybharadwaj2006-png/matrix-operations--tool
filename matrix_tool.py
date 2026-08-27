import numpy as np

print("=" * 40)
print("       MATRIX OPERATIONS TOOL")
print("=" * 40)

# First Matrix
rows = int(input("\nEnter number of rows: "))
cols = int(input("Enter number of columns: "))

print("\nEnter First Matrix:")
matrix = []

for i in range(rows):
    row = list(map(float, input(f"Enter row {i + 1}: ").split()))
    matrix.append(row)

matrix = np.array(matrix)

# Second Matrix
print("\nEnter Second Matrix:")
matrix2 = []

for i in range(rows):
    row = list(map(float, input(f"Enter row {i + 1}: ").split()))
    matrix2.append(row)

matrix2 = np.array(matrix2)

# Menu
while True:
    print("\n" + "=" * 40)
    print("              MENU")
    print("=" * 40)
    print("1. Display Matrices")
  
    print("2. Addition")
  
    print("3. Subtraction")
    
    print("4. Multiplication")
   
    print("5. Transpose")
  
    print("6. Determinant")
   
    print("7. Exit")
    

    print("\nenter your choice (1-7):")
    choice = input()

    if choice == "1":
        print("\nFirst Matrix:")
        print(matrix)

        print("\nSecond Matrix:")
        print(matrix2)

    elif choice == "2":
        print("\nAddition:")
        print(matrix + matrix2)

    elif choice == "3":
        print("\nSubtraction:")
        print(matrix - matrix2)

    elif choice == "4":
        if matrix.shape[1] == matrix2.shape[0]:
            print("\nMultiplication:")
            print(np.dot(matrix, matrix2))
        else:
            print("\nMultiplication is not possible.")

    elif choice == "5":
        print("\nTranspose of First Matrix:")
        print(matrix.T)

        print("\nTranspose of Second Matrix:")
        print(matrix2.T)

    elif choice == "6":
        if rows == cols:
            determinant = np.linalg.det(matrix)
            print("\nDeterminant of First Matrix:")
            print(round(determinant, 2))

            determinant2 = np.linalg.det(matrix2)
            print("\nDeterminant of Second Matrix:")
            print(round(determinant2, 2))
        else:
            print("\nDeterminant is only possible for square matrices.")

    elif choice == "7":
        print("\nThank you for using Matrix Operations Tool!")
        break

    else:
        print("\nInvalid choice! Please enter 1-7.")