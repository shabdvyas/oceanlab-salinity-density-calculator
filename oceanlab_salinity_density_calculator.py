def density(temp_c,salinity_psu):
    # simplified UNESCO-style polynomial (surface pressure)
    t,s=temp_c,salinity_psu
    return 999.84+0.0679*t-0.0091*t**2+0.0001*t**3+0.824*s-0.004*s*t+0.0008*s**1.5
def buoyancy_n(volume_m3,temp,sal): return density(temp,sal)*volume_m3*9.81
if __name__=="__main__":
    profile=[(0,28,35.0),(10,27,35.1),(25,24,35.3),(50,18,35.6),(100,12,35.8),(200,8,35.9),(500,5,34.9)]
    prev=None
    for depth,t,s in profile:
        d=density(t,s); grad="" if prev is None else f"  dRho/dz={(d-prev[1])/(depth-prev[0]):.3f} kg/m3/m"
        print(f"{depth:4d} m  T={t:4.1f}C S={s:.1f} PSU rho={d:.2f} kg/m3{grad}"); prev=(depth,d)
    print(f"Buoyancy on 0.5 m3 buoy at surface: {buoyancy_n(0.5,28,35):.0f} N")
    print(f"Fresh vs sea water density gap: {density(20,35)-density(20,0):.1f} kg/m3")
