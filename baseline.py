from datetime import date

quiz = [("Python: what is 7 // 2?", "3"),
        ("Python: type of 3.5? (int/float/str)", "float"),
        ("Logic: True and False = ?", "false"),
        ("Data: mean of 2, 4, 9?", "5"),
        ("Data: median of 3, 1, 8?", "3")]
score = sum(input(q + " ").strip().lower() == a for q, a in quiz)

n = int(input("Enter a positive number: "))
print("Even" if n % 2 == 0 else "Odd")
print("Sum 1 to n:", sum(range(1, n + 1)))
print("Table:", [n * i for i in range(1, 11)])
f = 1
for i in range(2, n + 1):
    f *= i
print("Factorial:", f)
print("Prime:", n > 1 and all(n % i for i in range(2, n)))
print(date.today(), "NVIDIA baseline score:", score, "/ 5")
