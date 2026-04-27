def int_sqrt(n):
    i = 0
    while i * i <= n:
        i += 1
    return i - 1

num = int(input("Enter a number: "))
print("Integer square root:", int_sqrt(num))
