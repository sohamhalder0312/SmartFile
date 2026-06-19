import os
import shutil as sh
import streamlit as st

# smartfile-dvrcytg5eufc59xvzhvfvt.streamlit.app -- this is the link to the deployed app on streamlit cloud, you can check it out and give your feedback, also you can check the code on my github repo:

def find_file(file):
    st.warning("Please make sure to use correct file name along with correct file extension.")
    found = False
    if st.button("Find"):
        for root,dirs,files in os.walk("C:/Users"):
            if file in files:
                st.success(os.path.join(root,file))
                found = True
        if not found:    
            st.error("File not found.")

def makefolder(folder):
    '''This creates new folders'''
    st.info("Please give the full path in case you want to create the folder somewhere else, otherwise it will create the file in the current folder")
    if st.button("Create"):
        os.makedirs(folder,exist_ok=True)
        st.success("File Created Successfully!")

def movefile(src,dest):
    '''This moves files form source (src) to destination (dest)'''
    st.info("Please give the full path details")
    if st.button("Move"):
        try:
            sh.move(src,dest)
            st.success("File moved successfully")
        except FileNotFoundError:
            st.error("File not found please make sure that file exists in that folder")

def remove_file(file):
    '''This removes files'''
    st.info("Please give the full path details, we advice you to ")
    value = st.checkbox("Are you sure you want to delete this file")
    if st.button("Remove") and value:
        try:
            os.remove(file)
            st.success("File deleted successfully")
        except FileNotFoundError:
            st.error("File not found please make sure that file exists in that folder")

st.title("Smart Files")
st.write(20*"_")
st.write("Current location",os.getcwd())
st.write(20*"_")
st.write(20*"\n")
st.sidebar.title("Menu")
st.sidebar.write(20*"_")
choise = st.sidebar.selectbox("Select Option",["Find File","Make Folder","Move File","Remove File"])

if choise == "Find File":
    file = st.text_input("Enter the file name")
    find_file(file)
if choise == "Make Folder":
    folder = st.text_input("Enter the folder name")
    makefolder(folder)
if choise == "Move File":
    src = st.text_input("Enter the source file name")
    dest = st.text_input("Enter the destination file name")
    movefile(src,dest)
if choise == "Remove File":
    file = st.text_input("Enter the file name")
    remove_file(file)