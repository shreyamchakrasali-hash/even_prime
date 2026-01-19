import sys
if len(sys.argv) == 2:
    num = int(sys.argv[1])
else:
    num = 10
if num % 2 == 0:
    print("Number is even")
else:
    print("Number is odd")

if num > 1:
    for i in range(2, int(num**0.5) + 1):
        if (num % i) == 0:
            print(f"{num} is not a prime number")
            break
    else:
        print(f"{num} is a prime number")