TOL = 0.00001
MAX_ITER = 100

def print_matrix(A, name="Matrix"):
    print(f"\n{name}:")
    for row in A:
        print("[ " + "  ".join(f"{val:8.4f}" for val in row) + " ]")\

def print_vector(b, name="Vector"):
    print(f"\n{name}:")
    for val in b:
        print(f"[ {val:8.4f} ]")

def choose_algorithm():
    print("\nChoose an algorithm:")
    print("1. Jacobi")
    print("2. Gauss-Seidel")
    print("3. Both")

    while True:
        choice = input("Enter your choice (1/2/3): ").strip()
        if choice in ("1", "2", "3"):
            return choice
        print("Invalid choice. Please enter 1, 2, or 3.")

def is_square(A):
    return all(len(row) == len(A) for row in A)

def flatten_b(b):
    return [row[0] for row in b]

def is_diagonally_dominant(A):
    for i in range(len(A)):
        if abs(A[i][i]) < sum(abs(A[i][j]) for j in range(len(A)) if j != i):
            return False
    return True

def jacobi(A, b):
    n = len(A)
    x = [0]*n
    for k in range(MAX_ITER):
        x_new = [0]*n
        for i in range(n):
            s = sum(A[i][j]*x[j] for j in range(n) if j!=i)
            x_new[i] = (b[i]-s)/A[i][i]
        print(f"Jacobi Iter {k+1}: {x_new}")
        if max(abs(x_new[i]-x[i]) for i in range(n)) < TOL:
            return x_new
        x = x_new
    return None

def gauss_seidel(A, b):
    n = len(A)
    x = [0]*n
    for k in range(MAX_ITER):
        x_old = x.copy()
        for i in range(n):
            s1 = sum(A[i][j]*x[j] for j in range(i))
            s2 = sum(A[i][j]*x_old[j] for j in range(i+1,n))
            x[i] = (b[i]-s1-s2)/A[i][i]
        print(f"Gauss-Seidel Iter {k+1}: {x}")
        if max(abs(x[i]-x_old[i]) for i in range(n)) < TOL:
            return x
    return None

def main():
    A = [
        [4, -2, 0],
        [2, 10, 4],
        [0, 4, 5]
    ]

    b = [2, 6, 5]

    print_matrix(A, "Matrix A")
    print_vector(b, "Vector b")

    if not is_square(A):
        print("Matrix is not square")
        return

    if not is_diagonally_dominant(A):
        print("Matrix is not diagonally dominant")
        return

    choice = choose_algorithm()

    if choice == "1":
        print("\nRunning Jacobi...")
        jacobi_solution = jacobi(A, b)
        print("\nFinal Jacobi solution:", jacobi_solution)

    elif choice == "2":
        print("\nRunning Gauss-Seidel...")
        gs_solution = gauss_seidel(A, b)
        print("\nFinal Gauss-Seidel solution:", gs_solution)

    else:
        print("\nRunning Jacobi...")
        jacobi_solution = jacobi(A, b)

        print("\nRunning Gauss-Seidel...")
        gs_solution = gauss_seidel(A, b)

        print("\nFinal results:")
        print("Jacobi:", jacobi_solution)
        print("Gauss-Seidel:", gs_solution)
        

if __name__ == "__main__":
    main()
