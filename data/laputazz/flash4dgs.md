# laputazz/Flash4DGS

## Resumen

Flash4DGS es un metodo de reconstruccion y renderizado de escenas dinamicas basado en 4D Gaussian Splatting, publicado como articulo aceptado en ICLR 2027 por los autores del proyecto BinCVER. Este repositorio de Hugging Face, alojado por el usuario `laputazz`, distribuye los checkpoints preentrenados oficiales de la version camera-ready para 16 escenas dinamicas repartidas en cuatro benchmarks: Neural 3D Video, MeetRoom, Technicolor Light-Field y VRU Basketball, junto con los baselines Uniform 4DSH emparejados.

La propuesta tecnica central es una verificacion conjunta de bandas 4D spherical-harmonic (4DSH) que solo activa una banda nueva si supera una comprobacion de renderizado sobre observaciones disjuntas, combinada con un almacenamiento compacto de prefijos (Compact Prefix Storage, CPS) y un rasterizador 4D fusionado con slicing factorizado. El resultado es una reduccion del 93,6 % de las filas 4DSH no DC activas en Neural 3D Video, con 32,34 dB de PSNR a 3.387 FPS en 71 MB tras 1,4 minutos de entrenamiento en una unica RTX 4090.

Su relevancia ahora radica en que ofrece una alternativa compacta y rapida frente a los baselines Uniform 4DSH completos, manteniendo o mejorando la calidad visual con una fraccion del tamano y tiempos de entrenamiento muy inferiores, lo que facilita el despliegue en visores interactivos WebGL2 y en pipelines de investigacion sobre campos de radiancia dinamicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 4D Gaussian Splatting con 4D spherical harmonics (4DSH) verificadas por prefijos y rasterizador 4D fusionado con slicing factorizado |
| Parametros totales | No disponible (no es una red neuronal con parametros convencionales; el modelo se almacena como primitivas gaussianas 4D en `point_cloud.ply`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | `gaussian-splatting-license` (licencia `other`, enlazada en `LICENSE.md` del repositorio) |
| Formato de pesos | PLY denso (`point_cloud.ply`), archivos NumPy (`prefix_levels.npy`, `csa_levels.npy`), checkpoint CPS en NPZ (`cps_export.npz`), manifiestos de camara (`camera_tone.pt`, `exposure.json`, `cameras.json`, `cfg_args`, `backend_config.json`) |

## Arquitectura y entrenamiento

Flash4DGS extiende 4D Gaussian Splatting añadiendo una verificacion conjunta de bandas de 4D spherical harmonics. Cada adicion de banda candidata en el conjunto `[A1, A2, A3, T1, T2] = (3, 5, 7, 16, 16)` debe superar un test de verificado de renderizado sobre observaciones disjuntas antes de activarse, lo que permite asignar a cada gaussiana una capacidad angular-temporal de prefijo variable (`prefix_levels.npy`) en lugar de un numero fijo de filas. El almacenamiento compacto de prefijos (CPS) guarda unicamente las filas activas del prefijo en `cps_export.npz`, manteniendo identidad bit a bit con el PLY denso.

El rasterizador 4D fusionado con slicing factorizado procesa las bandas activas de forma condicional, de modo que solo se evaluan las filas activas. Combinado con el entrenamiento limitado a 7.000 iteraciones en la mayoria de escenas (20.000 en Technicolor), produce reducciones de filas no DC activas del 6,4 % en Neural 3D Video, 3,8 % en MeetRoom, 24,2 % en Technicolor Light-Field y 7,6 % en VRU Basketball. No se documentan detalles de la composicion del dataset de entrenamiento ni de tecnicas adicionales como RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Renderizado novel view synthesis de escenas dinamicas 4D con calidad fotometrica competitiva (32,34 dB PSNR en Neural 3D Video).
- Reconstruccion y representacion de apariencia angular-temporal por gaussiana mediante bandas 4DSH con prefijos activos adaptativos.
- Renderizado en tiempo real con rasterizador 4D fusionado y slicing factorizado, alcanzando miles de FPS en RTX 4090.
- Almacenamiento compacto de checkpoints via CPS con identidad bit a bit respecto al PLY denso.
- Integracion directa con el studio interactivo WebGL2 del proyecto para visualizacion y streaming de checkpoints CPS.
- Carga directa de cada directorio de escena por `render.py` y `scripts/benchmark_fps.py` del repositorio de codigo.
- Calibracion de camaras y exposicion incluida en cada escena mediante manifiestos (`camera_tone.pt`, `exposure.json`, `cameras.json`).
- No tiene capacidades de generacion de texto, razonamiento, codigo, math, vision en sentido general, tool calling, agentes ni multilingue, por no ser un modelo de lenguaje sino un sistema de campos de radiancia.

## Casos de uso

- Investigacion academica en novel view synthesis dinamico: los checkpoints permiten reproducir los resultados de ICLR 2027 sobre los cuatro benchmarks sin reentrenar, usando `render.py` sobre cada directorio de escena.
- Comparativa controlada de metodos de compresion de bandas 4DSH: los pares Flash4DGS y Uniform 4DSH en las mismas escenas permiten medir directamente el efecto de la verificacion de prefijos y CPS en PSNR, LPIPS, tamano y FPS.
- Prototipos de visores web interactivos: el studio WebGL2 del proyecto puede consumir directamente los checkpoints CPS sin descomprimir archivos, lo que facilita demos para conferencias y presentaciones.
- Despliegue en produccion de visualizacion de video volumetrico: con checkpoints de 46-211 MB y 2.000-4.786 FPS en RTX 4090, el modelo es adecuado para aplicaciones interactivas de captura volumetrica (conferencias, retransmisiones deportivas, light-field).
- Benchmarking de hardware grafico: los scripts `benchmark_fps.py` permiten evaluar el rendimiento del rasterizador en distintas GPUs para estimar viabilidad en maximos de produccion.
- Aplicaciones de telepresencia y reuniones volumetricas: el benchmark MeetRoom (46 MB, 32,32 dB, 4.786 FPS) es representativo de escenas de reunion con multiples participantes.
- Reconstruccion de partidos y contenido deportivo: el benchmark VRU Basketball (88 MB, 2.205 FPS, 29,18 dB) permite renderizado de escenas de alta velocidad con resolucion 1920x1080.
- Contenido de light-field de alta resolucion: Technicolor Light-Field (2048x1088, 211 MB, 33,79 dB) sirve para reconstruccion de escenas complejas con gran numero de vistas.

## Benchmarks y rendimiento

Los resultados publicados en la model card, en una unica NVIDIA RTX 4090, son los siguientes.

Flash4DGS (verificacion de prefijos 4DSH + CPS):

| Benchmark | Escenas | Resolucion | Iters | PSNR | LPIPS | Velocidad | Tamano CPS | Entrenamiento | Filas no DC activas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Neural 3D Video | 6 | 1352x1014 | 7.000 | 32,34 dB | 0,046 | 3.387 FPS | 71 MB | 1,4 min | 6,4 % |
| MeetRoom | 3 | 1280x720 | 7.000 | 32,32 dB | 0,042 | 4.786 FPS | 46 MB | 0,9 min | 3,8 % |
| Technicolor Light-Field | 5 | 2048x1088 | 20.000 | 33,79 dB | 0,072 | 2.034 FPS | 211 MB | 7,6 min | 24,2 % |
| VRU Basketball | 2 | 1920x1080 | 7.000 | 29,18 dB | 0,080 | 2.205 FPS | 88 MB | 2,0 min | 7,6 % |

Uniform 4DSH (baseline completo de 48 filas en cada gaussiana):

| Benchmark | Escenas | Resolucion | Iters | PSNR | LPIPS | Velocidad | Tamano | Entrenamiento | Filas no DC activas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Neural 3D Video | 6 | 1352x1014 | 7.000 | 31,48 dB | 0,049 | 395 FPS | 342 MB | 5,9 min | 100,0 % |
| MeetRoom | 3 | 1280x720 | 7.000 | 31,55 dB | 0,044 | 557 FPS | 252 MB | 4,1 min | 100,0 % |
| Technicolor Light-Field | 5 | 2048x1088 | 15.000 | 32,71 dB | 0,086 | 296 FPS | 399 MB | 18,1 min | 100,0 % |
| VRU Basketball | 2 | 1920x1080 | 10.000 | 28,96 dB | 0,062 | 186 FPS | 552 MB | 11,8 min | 100,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; los checkpoints CPS ocupan 46-211 MB en disco, y los PLY densos completos pueden requerir mas memoria al cargarse en GPU.
- GPU recomendadas: NVIDIA RTX 4090 (usada para todos los benchmarks). No se reportan resultados en A100, H100 ni otras GPUs.
- Cabe en GPU consumer: si, todos los benchmarks se ejecutaron en una unica RTX 4090 con tiempos de entrenamiento de 0,9 a 7,6 minutos.
- Opciones de despliegue: `render.py` y `scripts/benchmark_fps.py` del repositorio GitHub, mas studio interactivo WebGL2 del proyecto que consume los checkpoints CPS directamente.
- Latencia y throughput estimados: 3.387 FPS (Neural 3D Video), 4.786 FPS (MeetRoom), 2.034 FPS (Technicolor) y 2.205 FPS (VRU Basketball) en RTX 4090; el baseline Uniform 4DSH obtiene 186-557 FPS en la misma GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano checkpoints | Velocidad en RTX 4090 | PSNR en Neural 3D Video | Licencia |
|---|---|---|---|---|---:|---|
| Flash4DGS (verificacion de prefijos + CPS) | 4D Gaussian Splatting con 4DSH por prefijos | 46-211 MB | 2.034-4.786 FPS | 32,34 dB | `gaussian-splatting-license` |
| Uniform 4DSH | 4D Gaussian Splatting con 48 filas 4DSH por gaussiana | 252-552 MB | 186-557 FPS | 31,48 dB | No disponible en esta ficha |
| Otros metodos de 4D Gaussian Splatting | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible dentro de la informacion proporcionada se limita al emparejamiento Flash4DGS frente a Uniform 4DSH en los cuatro benchmarks, donde Flash4DGS reduce el tamano en 4 a 6 veces, aumenta el rendimiento en 6 a 11 veces y mejora el PSNR en 0,21-1,08 dB, con la excepcion del LPIPS en VRU Basketball (0,080 frente a 0,062, peor).

## Limitaciones y advertencias

- La licencia `gaussian-splatting-license` es una licencia `other` no estandar; debe revisarse el archivo `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones exactas no se detallan en la informacion disponible.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, tool calling, ni soporte multilingue.
- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma, por no tratarse de un sistema de ese tipo.
- El rendimiento se ha medido unicamente en RTX 4090 y con las resoluciones y numero de iteraciones indicados; los FPS y tiempos pueden variar en otras GPUs.
- El LPIPS en VRU Basketball empeora respecto al baseline (0,080 frente a 0,062), lo que supone un compromiso de calidad perceptual en escenas deportivas de alta velocidad.
- Los PLY densos completos dentro del repositorio pueden pesar mas que los CPS (el tamano del repo completo es 21,0 GB), lo que afecta al almacenamiento y descarga; se recomienda usar `snapshot_download` con `allow_patterns` por escena.
- Los checkpoints corresponden a un articulo aceptado en ICLR 2027 y su uso en produccion depende de la estabilidad y soporte del codigo asociado en GitHub.
- El repositorio no documenta cuantizacion; el despliegue en GPUs con poca VRAM no esta validado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/laputazz/Flash4DGS
- arXiv: https://arxiv.org/abs/2612.30011
- Hugging Face Paper: https://huggingface.co/papers/2612.30011
- Project Page: https://bincver.github.io/Flash4DGS/
- 4D WebGL2 Studio: https://bincver.github.io/Flash4DGS/viewer/
- GitHub Code: https://github.com/BinCVER/Flash4DGS
- Video de portada: https://huggingface.co/laputazz/Flash4DGS/resolve/main/assets/flash4dgs_daily_cover.mp4
