# n = int(input().strip())
# if 1 <= n <= 100:
#     if n % 2 != 0:
#         print("Weird")
#     elif n % 2 == 0 and 2 <= n <= 5:
#         print("Not Weird")
#     elif n % 2 == 0 and 6 <= n <= 20:
#         print("Weird")
#     elif n % 2 == 0 and n > 20:
#         print("Not Weird")
# else:
#     print("Constraints: \'1 <= n <= 100\'")


# a = int(input().strip())
# b = int(input().strip())
# if 1 <= a <= 10**10 and 1 <= b <= 10**10:
#     print(f"{a+b}\n{a-b}\n{a*b}")
#     # print(a+b)
#     # print(a-b)
#     # print(a*b)
# else:
#     print("Constraints: '1 <= a <= 10**10' and '1 <= b <= 10**10'")


# a = int(input())
# b = int(input())


# n = int(input())
# for i in range(0, n):
#     if i < n:
#         print(f"{i**2}")
#         i += i

# ********
# def is_leap(year):
#     leap = False
#     if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
#         leap = True
#         return leap
#     else:
#         return leap


# year = int(input())
# print(is_leap(year))


# def print_full_name(first, last):
#     if len(first) <= 10 and len(last) <= 10:
#         print (f"Hello {first} {last}! You just delved into python.")


# if __name__ == '__main__':
#     first_name = input()
#     last_name = input()
#     print_full_name(first_name, last_name)


# *******
# n = int(input())
# if 1 <= n <= 150:
#     for i in range(0, n):
#         count = (n+1)-(n-i)
#         print(count, end="")


# *********

# def solve(s):
#     if 1 <= len(s) <= 1000:
#         return ' '.join(word.capitalize() for word in s.split(' '))
#     # return ' '.join(word[0].upper() + word[1:] for word in s.split(' ')

# if __name__ == '__main__':
#     s = input()
#     result = solve(s)
#     print(result)


# *******
# def convert(wight, unite):
#     wight = float(wight)
#     if unite.upper().strip() == "K":
#         converted = wight * 2.20462
#         return f"You are {converted} pounds"
#     else:
#         converted = wight / 2.20462
#         return f"You are {converted} kilograms"


# my_wight = (input("Enter your weight: "))
# given_unite = input("your weight is in (L)bs or (K)g: ")
# print(convert(my_wight, given_unite))


# *********
# number = [5, 2, 5, 2, 2]
# for x_count in number:
#     output = ""
#     for count in range(x_count):
#         output += "x"
#     print(output)


# *******
# numbers = [78, 8, 21, 88, 0, 50]
# large_number = 0
# for number in numbers:
#     while number > large_number:
#         large_number = number
# print(large_number)


# ******** 
# number_list = [7, 2, 8, 7, 0, 8, 2, 0, 7, 8, 8, 7]
# unique_list = []
# for number in number_list:
#     if number not in unique_list:
#         unique_list.append(number)
# unique_list.sort()
# print(unique_list)


# *********** problem url: https://www.hackerrank.com/challenges/python-lists/problem

# N = int(input()) #how many time want to command
# cmd_count = 0
# list = []
# while not N == cmd_count:
#     cmd = input().lower()
#     cmd_list = cmd.split() # split turns the str to a list of str
#     parts_of_cmd = len(cmd_list) # to count the items in the list 
#     if parts_of_cmd == 2:
#         cmd_str = cmd_list[0]
#         cmd_int1 = int(cmd_list[1]) # set it to int because we want int value in our list.  
#         if cmd_str == "append":
#             list.append(cmd_int1)
#         elif cmd_str == "remove":
#             list.remove(cmd_int1)
#     elif parts_of_cmd == 3:
#         cmd_str = cmd_list[0]
#         cmd_int1 = int(cmd_list[1]) 
#         cmd_int2 = int(cmd_list[2])
#         if cmd_str == "insert":
#             list.insert(cmd_int1, cmd_int2)
#     else:
#         cmd_str = cmd_list[0]
#         if cmd_str == "pop":
#             list.pop()
#         elif cmd_str == "sort":
#             list.sort()
#         elif cmd_str == "reverse":
#             list.reverse()
#     if cmd_str == "print":
#         print(list)
#     cmd_count += 1
