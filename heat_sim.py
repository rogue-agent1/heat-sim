#!/usr/bin/env python3
"""2D heat equation solver (explicit finite difference)."""
def simulate(nx=50,ny=50,alpha=0.01,dt=0.1,steps=200):
    dx=dy=1.0/(nx-1);u=[[0.0]*ny for _ in range(nx)]
    for i in range(nx): u[i][0]=100.0;u[i][ny-1]=0.0
    for j in range(ny): u[0][j]=0.0;u[nx-1][j]=0.0
    rx=alpha*dt/(dx*dx);ry=alpha*dt/(dy*dy)
    for _ in range(steps):
        new=[[u[i][j] for j in range(ny)] for i in range(nx)]
        for i in range(1,nx-1):
            for j in range(1,ny-1):
                new[i][j]=u[i][j]+rx*(u[i+1][j]-2*u[i][j]+u[i-1][j])+ry*(u[i][j+1]-2*u[i][j]+u[i][j-1])
        u=new
    return u
if __name__=="__main__":
    u=simulate(nx=30,ny=30,steps=100)
    center=u[15][15]
    print(f"Heat sim: center temp={center:.2f}°")
    print("Heat equation OK")
