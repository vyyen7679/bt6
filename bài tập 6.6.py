# A list is a container which holds comma-separated values (items or elements)
# between square brackets where items or elements need not all have the same
# type.
# 1. Write a  Python program to sum all the items in a list.
# 2. Write a  Python program to multiply all the items in a list.
# 3. Write a Python program to get the largest number from a list.
# 4. Write a Python program to get the smallest number from a list.
# 5. Write a Python program to count the number of strings from a given list of
# strings. The string length is 2 or more and the first and last characters are the
# same.
# Sample List : ['abc', 'xyz', 'aba', '1221']
# Expected Result : 2
import random

my_list = []
for i in range(10):
    my_list.append(random.randint(0, 10))

def print_list(): #usage
    for item in my_list:
        print(item, end=",")
    print()

def ex_02(): #usage
    sum = 0
    for item in my_list:
        sum += item
    print(f"Sum of items in list: {sum}")

def ex_03(): #usage
    product=1
    for item in my_list:
        product*=item
    print(f"Product of items in list: {product}")

def ex_04(): #usage
    biggest=my_list[0]
    for item in my_list:
        if item > biggest:
            biggest=item
    print(f"Biggest number of our list is: {biggest}")

def ex_05(): #usage
    smallest=my_list[0]
    for item in my_list:
        if item < smallest:
            smallest=item
    print(f"Smallest number of our list is: {smallest}")




# 6. Write a Python program to get a list, sorted in increasing order by the last
# element in each tuple from a given list of non-empty tuples.
# Sample List : [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
# Expected Result : [(2, 1), (1, 2), (2, 3), (4, 4), (2, 5)]
def ex_06():
    n = int(input('Nhập số lượng tuple:'))
    sample_list = []
    for i in range(n):
        tup = tuple(map(int, input(f"Nhập tuple {i+1}: ").strip().split()))
        sample_list.append(tup)
    result = sorted(sample_list, key=lambda x: x[-1])
    print('Danh sách thứ tự tăng dần của phần tử cuối cùng:', result)


# 7. Write a  Python program to remove duplicates from a list.
def ex_07():
    numbers = list(map(int, input("Nhap cac so:").strip().split()))
    result = list(set(numbers))
    print("Danh sach da loai bo trung lap:", result)




# 8. Write a  Python program to check if a list is empty or not.
def ex_08():
    numbers = input("Nhap cac so ex_08, cach nhau boi khoang trang:").strip().split()
    if len(numbers) == 0:
        print("Danh sach rong")
    else:
        print("Danh sach ko rong:", numbers)


# 9. Write a Python program to clone or copy a list.
def ex_09():
    numbers = list(map(int, input("Nhap cac so ex_09, cach nhau boi khoang trang:").split()))
    copy_numbers = numbers.copy()
    print("Danh sach goc:", numbers)
    print("Danh sach copy:", copy_numbers)


# 10. Write a Python program to find the list of words that are longer than n from a
# given list of words.
def ex_10():
    words = input("Nhap danh sach tu ex_10, cach nhau boi khoang trang:").split()
    n = int(input("Nhap do dai n:"))

    long_words = [w for w in words if len(w)> n]
    print(f"Cac tu dai hon {n} la:",long_words )


# 11. Write a Python function that takes two lists and returns True if they have at
# least one common member.

def ex_11():
    list1 = input("Nhap list 1 ex_11:").strip().split()
    list2 = input("Nhap list 2 ex_11:").strip().split()
    result = any(item in list2 for item in list1)

    print("Co phan tu chung ko?",result)


# 12. Write a Python program to print a specified list after removing the 0th, 4th
# and 5th elements.
# Sample List : ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
# Expected Output : ['Green', 'White', 'Black']
def ex_12():
    lst = input("Nhap danh sach ex_12:").strip().split()
    indices_to_remove = [0,4,5]
    result = [item for idx, item in enumerate(lst) if idx not in indices_to_remove]
    print("Danh sach sau khi xoa 0,4,5:",result)


# 13. Write a  Python program to generate a 3*4*6 3D array whose each element is
# *.
def ex_13():
    array_3d = [[["*" for _ in range(6)] for _ in range(4)] for _ in range(3)]
    print("3D array 3x4x6:")
    for layer in array_3d:
        for row in layer:
            print(row)
        print()

# 14. Write a  Python program to print the numbers of a specified list after removing
# even numbers from it.
def ex_14():
    numbers = list(map(int, input("Nhap cac so ex_14:").strip().split()))
    odd_numbers = [num for num in numbers if num %2!= 0]
    print("Danh sach khi loai so chan:",odd_numbers)

# 15. Write a Python program to shuffle and print a specified list.
import random

def ex_15():
    lst = input("Nhap danh sach ex_15:").strip().split()
    random.shuffle(lst)
    print("Danh sach sau khi xao tron:",lst)
# 16. Write a Python program to generate and print a list of the first and last 5
# elements where the values are square numbers between 1 and 30 (both
# included).
def ex_16():
    squares = [i**2 for i in range(1, 31)]
    result = squares[:5] + squares[-5:]
    print("Danh sach cac so binh phuong, lay 5 dau 5 cuoi:",result)


# 17. Write a Python program to check if each number is prime in a given list of
# numbers. Return True if all numbers are prime otherwise False.
# Sample Data:
# ([0, 3, 4, 7, 9]) -> False
# ([3, 5, 7, 13]) -> True
# ([1, 5, 3]) -> False
def is_prime(num):
    if num<2:
        return False
    for i in range(2, int(num**0,5)+1):
        if num % i == 0:
            return False
        else:
            return True
def ex_17():
    numbers = list(map(int, input("Nhap danh sach sp ex_17").strip().split()))
    all_prime = all(is_prime(x)for x in numbers)
    print("Tat ca la so nguyen to?",all_prime)

# 18. Write a  Python program to generate all permutations of a list in  Python.
import itertools

def ex_18():
    lst = input("Nhap danh sach:").strip().split()
    perms = list(itertools.permutations(lst))
    print("Tat ca hoan vi cua list:",perms)
# 19. Write a Python program to calculate the difference between the two lists.
def ex_19():
    list1 = list(map(int, input("Nhap cac so list1 ex_19:").strip().split()))
    list2 = list(map(int, input("Nhap cac so list2 ex_19:").strip().split()))
    diff = [x for x in list1 if x not in list2]
    print("Phan biet list1-list2:",diff)

# 20. Write a Python program to access the index of a list.
def ex_20():
    lst = input("Nhap danh sach ex_20:").strip().split()
    for i, item in enumerate(lst):
        print(f"Index cua {item} la {i}")

# 21. Write a Python program to convert a list of characters into a string.
def ex_21():
    chars = input("Nhap cac ky tu").strip().split()
    string=''.join(chars)
    print("Chuoi duoc tao tu list:",string)

# 22. Write a Python program to find the index of an item in a specified list.
def ex_22():
    lst = input("Nhap danh sach ex_22:").strip().split()
    item = input("Nhap phan tu can tim:").strip()

    try:
        index = lst.index(item)
        print(f"Phan tu '{item}'xuat hien lan dau tai chi so: {index}")
    except ValueError:
        print(f"Phan tu '{item}' ko co trong danh sach.")
# 23. Write a Python program to flatten a shallow list.
def ex_23():
    lst = input("Nhap danh sach ex_22, cach nhau bang dau ',' va phan tu cach nhau boi khoang trang:").strip().split(',')
    flat_list = []
    for sublist in lst:
        flat_list.extend(sublist.strip().split())
    print("Danh sach da duoc lam phang: ",flat_list)


# 24. Write a Python program to append a list to the second list.
def ex_24():
    list1= input("Nhap list 1 ex24:").strip().split()
    list2 = input ("Nhap list 2 ex24:").strip().split()

    list2. append(list1)
    print("List sau khi append:",list2)
# 25. Write a Python program to select an item randomly from a list.
import random

def ex_25():
    lst = input("Nhap danh sach ex_25:").strip().split()
    item = random.choice(lst)
    print("Phan tu duoc chon ngau nhien:",item)

# 26. Write a  Python program to check whether two lists are circularly identical.
def ex_26():
    list1 = input("Nhap list 1 ex26:").strip().split()
    list2 = input("Nhap list 2 ex26:").strip().split()
    if len(list1) !=len(lst2):
        print("Hai list ko circular identical")
        return
    double_list1 = list1*2
    if ' '.join(list2) in ' '.join(double_list1):
        print("Hai list circular identical")
    else:
        print("ko identical")
# 27. Write a  Python program to find the second smallest number in a list.
def ex_27():
    lst = list(map(int, input ("Nhap danh sach so:").strip().split()))
    unique_lst = list(set(lst))
    unique_lst.sort()
    if len(unique_lst) >=2:
        print("So nho thu 2 la:", unique_lst[1])
    else:
        print("Ko du phan tu de tim so thu 2")
# 28. Write a Python program to find the second largest number in a list.
def ex_28():
    lst = list(map(int, input("Nhap list ex28:").strip().split()))
    unique_lst = list(set(lst))
    unique_lst.sort(reverse-True)
    if len(unique_lst) >=2:
        print("So lon nhat thu 2 la:", unique_lst[1])
    else:
        print("Ko du phan tu de tim so thu 2")
# 29. Write a Python program to get unique values from a list.
def ex_29():
    lst = input("Nhap list ex29:").strip().split()
    unique_values = list(set(lst))
    print("Gia tri duy nhat trong list:",unique_values)

# 30. Write a Python program to get the frequency of elements in a list.
from collections import Counter
def ex_30():
    lst = input("Nhap list ex30:").strip().split()
    freq = Counter(lst)
    print("Tan suat cac phan tu:")
    for k, v in freq.items():
        print(k,":", v)

# 31. Write a Python program to count the number of elements in a list within a
# specified range.
def ex_31():
    lst = list(map(int, input("Nhap list ex31:").strip().split()))
    low = int(input("Nhap gia tri nho nhat:"))
    high = int(input("Nhap gia tri lon nhat:"))

    count = sum(low <= x <= high for x in lst)
    print(f"so phan tu  nam trong khoang [{low},{high}]:",count)


# 32. Write a Python program to check whether a list contains a sublist.
def ex_32():
    lst = input("Nhập list (cách nhau bởi khoảng trắng): ").strip().split()
    sublst = input("Nhập sublist (cách nhau bởi khoảng trắng): ").strip().split()

    found = False
    for i in range(len(lst)-len(sublst)+1):
        if lst[i:i+len(sublst)]--sublst:
            found = True
            break
        print(found)
# 33. Write a  Python program to generate all sublists of a list.
def ex_33():
    lst = input("Nhập list (cách nhau bởi khoảng trắng): ").strip().split()
    sublists = []
    for i in range(len(lst)):
        for j in range(i+1,len(lst)+1):
            sublists.append(lst[i:j])

    print("tat ca sublists la:")
    for s in sublists:
        print(s)

# 34. Write a  Python program that uses the Sieve of Eratosthenes method to
# compute prime numbers up to a specified number.
# Note: In  mathematics, the sieve of Eratosthenes, (Ancient Greek: κόσκινον
# Ἐρατοσθένους, kóskinon Eratosthénous) one of a number of prime number
# sieves, is a simple, ancient algorithm for finding all prime numbers up to any
# given limit.
def ex_34():
    n = int(input("Nhap so n:"))
    sieve = [True]*(n+1)
    sieve[0]= sieve[1] = False
    p =2
    while p*p <= n:
        if sieve[p]:
            for i in range(p*p,n+1,p):
                sieve[i] = False
        p +=1
    primes = [i for i, is_prime in enumerate(sieve) if is_prime]
    print(f"Cac so nguyen to <= {n}:{primes}")

# 35. Write a Python program to create a list by concatenating a given list with a
# range from 1 to n.
# Sample list : ['p', 'q']
# n =5
# Sample Output : ['p1', 'q1', 'p2', 'q2', 'p3', 'q3', 'p4', 'q4', 'p5', 'q5']
def ex_35():
    lst = input("Nhập list (cách nhau bởi dấu cách): ").split()
    n = int(input("Nhập số n: "))
    result = [x + str(i) for i in range(1, n+1) for x in lst]
    print("Ket qua:", result)

# 36. Write a  Python program to get a variable with an identification number or
# string.
def ex_36():
    var = input("Nhập giá trị của biến: ")
    print("Gia tri bien:",var)
    print("ID cua bien:", id(var))
# 37. Write a  Python program to find common items in two lists.
def ex_37():
    lst1 = input("Nhập list 1 (cách nhau bởi dấu cách): ").split()
    lst2 = input("Nhập list 2 (cách nhau bởi dấu cách): ").split()
    common = list(set(lst1)& set(lst2))
    print("Phan tu chung:", common)
# 38. Write a Python program to change the position of every n-th value to the
# (n+1)th in a list.
# Sample list: [0,1,2,3,4,5]
# Expected Output: [1, 0, 3, 2, 5, 4]
def ex_38():
    lst = list(map(int, input("Nhập list số (cách nhau bởi dấu cách): ").split()))
    for i in range(0, len(lst)-1, 2):
        lst[i], lst[i+1] = lst[i+1], lst[i]
    print("ket qua:", lst)

# 39. Write a Python program to convert a list of multiple integers into a single
# integer.
# Sample list: [11, 33, 50]
# Expected Output: 113350
def ex_39():
    lst = input("Nhập các số nguyên, cách nhau bởi khoảng trắng: ").split()
    lst = [int(x) for x in lst]
    result = int("".join(map(str,lst)))
    print("So nguyen sau khi ghep:",result)

# 40. Write a Python program to split a list based on the first character of a word.
def ex_40():
    lst = input("Nhập các số nguyên, cách nhau bởi khoảng trắng: ").split()
    groups ={}
    for word in lst:
        firsst_char = word[0]
        groups.setdefault(firsst_char, []).append(word)
    print("Ket qua nhom:",groups)
# 41. Write a  Python program to create multiple lists.
def ex_41():
    n = int(input("Ban muon tao bao nhieu list?"))
    lists = []
    for i in range(n):
        lst = input(f"Nhap phan tu list 1 {i+1}, cach nhau bang khoang trang: ").slip()
        lists.append(lst)
    print("Cac list da tao:",lists)


# 42. Write a Python program to find missing and additional values in two lists.
# Sample data : Missing values in second list: b,a,c
# Additional values in second list: g,h
def ex_42():
    list1 = input("Nhập list 1: ").split()
    list2 = input("Nhập list 2: ").split()

    missing = set(list1) - set(list2)
    additional = set(list2) - set(list1)
    print(" Phan tu thieu trong list 2:",missing)
    print(" Phan tu thieu trong list 1:",additional)
# 43. Write a  Python program to split a list into different variables.
def ex_43():
    list = input("Nhập phan tu cua list : ").split()
    try:
        a,b,c =list
        print("Bien a:",a)
        print("Bien b:",b)
        print("Bien c:",c)
    except ValueError:
        print("Vui long nhap dung")

# 44. Write a Python program to generate groups of five consecutive numbers in a
# list.
def ex_44():
    n = int(input("Ban muon bao nhieu so lien tiep?"))
    lst = list(range(1,n+1))
    groups = [lst[i:i+5] for i in range (0,len(lst),5)]
    print("Cac nhom 5 so:",groups)

# 45. Write a Python program to convert a pair of values into a sorted unique array.
def ex_45():
    pair = input("Nhập 2 giá trị cách nhau bởi dấu cách: ").split()
    arr = sorted(set(pair))
    print("Mảng sau khi sắp xếp và loại trùng:", arr)

# 46. Write a Python program to select the odd items from a list.
def ex_46():
    lst = input("Nhập danh sách các phần tử: ").split()
    odd_items = lst[::2]
    print("Cac phan tu vi tri le:",odd_items)
# 47. Write a Python program to insert an element before each element of a list.
def ex_47():
    lst = input("Nhập danh sách các phần tử: ").split()
    insert_val = input("Nhập phần tử muốn chèn: ")
    new_list = []
    for item in lst:
        new_list.append(insert_val)
        new_list.append(item)
    print("Danh sách sau khi chèn:", new_list)
# 48. Write a  Python program to print nested lists (each list on a new line) using
# the print() function.
def ex_48():
    nested = [[1,2,3],[4,5,6],[7,8,9]]
    print("Danh sach long nhau")
    for sublist in nested:
        print(sublist)

# 49. Write a Python program to convert a list to a list of dictionaries.
# Sample lists: ["Black", "Red", "Maroon", "Yellow"], ["#000000", "#FF0000",
# "#800000", "#FFFF00"]
# Expected Output: [{'color_name': 'Black', 'color_code': '#000000'}, {'color_name':
# 'Red', 'color_code': '#FF0000'}, {'color_name': 'Maroon', 'color_code': '#800000'},
# {'color_name': 'Yellow', 'color_code': '#FFFF00'}]
def ex_49():
    colors = input("Nhập tên màu (cách nhau dấu cách): ").split()
    codes = input("Nhập mã màu (cách nhau dấu cách): ").split()
    result = [{"color_name": name, "color_code": code} for name, code in zip(colors, codes)]
    print("Kết quả:", result)

# 50. Write a  Python program to sort a list of nested dictionaries.
def ex_50():
    data = [
        {"name": "Yvi", "age": 18},
        {"name": "Anna", "age": 20},
        {"name": "Ben", "age": 17}
    ]
    print("Truoc khi sap xep:",data)
    data_sorted = sorted(data, key=lambda x: x["age"])
    print("Sau khi sap xep:",data_sorted)

if __name__ == "__main__":
    print_list()
    ex_02()
    ex_03()
    ex_04()
    ex_05()
    ex_06()
    ex_07()
    ex_08()
    ex_09()
    ex_10()
    ex_11()
    ex_12()
    ex_13()
    ex_14()
    ex_15()
    ex_16()
    ex_17()
    ex_18()
    ex_19()
    ex_20()
    ex_21()
    ex_22()
    ex_23()
    ex_24()
    ex_25()
    ex_26()
    ex_27()
    ex_28()
    ex_29()
    ex_30()
    ex_31()
    ex_32()
    ex_33()
    ex_34()
    ex_35()
    ex_36()
    ex_37()
    ex_38()
    ex_39()
    ex_40()
    ex_41()
    ex_42()
    ex_43()
    ex_44()
    ex_45()
    ex_46()
    ex_47()
    ex_48()



