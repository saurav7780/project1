#1
##li=[12,24,21,32]
##enumerate_=list(enumerate(li))
##print(enumerate_)
##for index,value in enumerate_:
##    if index >1:
##        print(index,value)


#2
##str='saurav'
##def reverse_string(str):
##    reversed_string=str[::-1]
##    return reversed_string
##print(reverse_string(str))

#or

##str1='abcd'
##def reverse_str(str1):
##    reverse_str=''
##    for st in str1:
##        reverse_str=st+reverse_str
##    return reverse_str
##print(reverse_str(str1))

#or

##s='kumar'
##r=s[::-1]
##print(r)

#3 palindrone

##s='aba'
##r=s[::-1]
##if s==r:
##    print('palindrome')
##else:
##    print('not palindrome')

#or

##r=1213
##s=str(r)
##z=s[::-1]
##if s==z:
##    print('palindrome')
##else:
##    print('not palindrome')


#or

##s='ajy'
##z='aba'
##def p(string):
##    if string==string[::-1]:
##        return True
##    else:
##        return False
##print(p(s))
##print(p(z))


#or

##def p(string):
##    r=''
##    for i in string:
##        r=i+r
##    if string==r:
##        return True
##    else:
##        return False
##print(p(s))
##print(p(z))

#4 factorial


##f=1
##for i in range(1,6):
##    f=f*i
##print(f)

##def factorial(number):
##    fact=1
##    for number in range(2,number+1):
##        fact=fact*number
##    return fact
##print(factorial(6))

#5fibonacci

##def fi(num):
##    li=[0,1]
##    for i in range(num-2):
##        li.append(li[-1]+li[-2])
##    return li
##print(fi(10))

#or

##n1=0
##n2=1
##for i in range(1,11):
##    if i==1:
##        print(n1)
##    elif i==2:
##        print(n2)
##    else:
##        n3=n1+n2
##        print(n3)
##        n1=n2
##        n2=n3


#6 prime

##def isprime(number):
##    for i in range(2,number):
##        if number % i==0:
##            return False
##    return True
##
##print(isprime(13))
##print(isprime(15))


#or

##def prime(number):
##    for i in range(2,(number//2)+1):
##        if number % i==0:
##            return False
##    return True
##print(prime(23))
##print(prime(28))

#7 find the longest common prefix

##s=['flower','flow','flight']
##def longest(str):
##    shortest=min(s,key=len)
##    for i ,char in enumerate(shortest):
##        for string in s:
##            if char != string[i]:
##                return shortest[:i:]
##print(longest(s))


#8 common word

#s=['flower','flow','flighwt']

##def common(str):
##    res=set(s[0])
##    for i in s:
##        res = res & set(i)
##    return "".join(res)
##    
##print(common(s))

##def common(s):
##    s1=''
##    shortest=min(s,key=len)
##    for ele in shortest:
##        if ele in (s[0]and s[1]and s[2]):
##            s1=s1+ele
##    return s1
##print(common(s))




##or any word common 



s=['gulfs','flower','flow','flighwt','flowen','fly','flight']

def common(s):
    res=''
    shortest=min(s,key=len)
    for ch in shortest:  # f l o w
        found=True
        for st in s:        # flighwt
            if ch not in st:
                found=False
                break
        if found:
            res = res + ch
    return res
print(common(s))




#9 common word

##s='apple'
##s1='pineapple'
##def common_word(s,s1):
##    str1=''
##    for ele in s1:
##        for ele in s:
##            str1=str1+ele
##    unique_list=list(set(str1))
##    str2=''
##    for word in unique_list:
##        str2 = str2+word
##    return str2
##print(common_word(s,s1))
##    



#or 


##s='banana'
##s1='pineapple'
##def common_word(s,s1):
##    Ls1 = list(s1) # ['p','i','e','p','p','l','e']
##    res="" # 'an'
##    for ch in s:
##        if ch in Ls1:
##            res = res + ch
##            Ls1.remove(ch)
##    return res
##print(common_word(s,s1))
##

#10 word char count

##s='saurav'
##def frequency(s):
##    s_dict={}
##    for alpha in s:
##        if alpha in s_dict:
##            s_dict[alpha] += 1
##        else:
##            s_dict[alpha]=1
##    return s_dict
##print(frequency(s))
        

#11 double word first print

##s='apple'
##def first_repeat(s):
##    for alp in s:
##        if s.count(alp)>1:
##            return alp
##print(first_repeat(s))


#12

##def fun():
##    word=input('enter the word =')
##    reverse_=''
##    for alp in word :
##        reverse_=alp+reverse_
##    s1= set()
##    for alp in reverse_:
##        if reverse_.count(alp)>1:
##            s1.add(alp)
##    return s1
##print(fun())
