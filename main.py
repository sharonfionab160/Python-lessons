def add (P,Q):
    return P + Q
def sub (P,Q):
    return P - Q
def mul (P,Q):
    return P * Q
def div (P,Q):
    return P / Q 

print("the menu is as follows")
print("a. addition")
print("b. subraction")
print("c. multiplication")
print("d. division")

choice = input("enter your choice: a/b/c/d: ")

a = int(input("enter the first number: "))
b = int(input("enter the second number:"))

if choice == "a":
    print(a ," + ", b ," = ", add(a,b))
elif choice == "b":
    print(a, " - ", b, " = ", sub(a,b))
elif choice == "c":
    print(a, " x ", b, " = ", mul(a,b))
elif choice == "d":
    print(a, " / ", b, " = ", div(a,b))
else: 
    print("invalid choice")
