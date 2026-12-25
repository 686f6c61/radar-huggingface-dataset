# laputazz/Flash4DGS

## Resumen

Flash4DGS es un método de representación de escenas dinámicas mediante 4D Gaussian Splatting, publicado por el autor laputazz en el repositorio de Hugging Face `laputazz/Flash4DGS`. El repositorio contiene los checkpoints preentrenados oficiales de las 16 escenas dinámicas de los conjuntos Neural 3D Video, MeetRoom, Technicolor Light-Field y VRU Basketball, tanto del modelo propuesto (Flash4DGS, con almacenamiento de prefijo compacto) como de las líneas base coincidentes Uniform 4DSH.

La propuesta técnica consiste en aprender capacidad de apariencia angular-temporal por gaussiana: cada adición de banda 4D spherical harmonics (4DSH) en `[A1, A2, A3, T1, T2] = (3, 5, 7, 16, 16)` debe superar una verificación conjunta de renderizado sobre observaciones disjuntas antes de activarse. Combinado con Compact Prefix Storage (CPS) y un rasterizador CUDA fusionado (`flash4dgs_rasterizer`), el método omite el 93,6 % de filas 4DSH no-DC en Neural 3D Video y alcanza 32,34 dB PSNR a 1.841 FPS con un fichero de 71 MB tras 6,4 minutos de entrenamiento en una única RTX 4090.

Es relevante ahora porque muestra que la compresión de coeficientes de apariencia angular-temporal permite pasar de cientos de FPS a kilovoltios FPS (kilohercios de renderizado) con reducción de tamaño de aproximadamente 5x frente a la línea base uniforme, sin degradar e incluso mejorando la calidad de síntesis de vistas noveles. El trabajo ha sido aceptado en ICLR 2027 (arXiv:2612.30011).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | 4D Gaussian Splatting explícito con 4D spherical harmonics (4DSH) y prefijo compacto (CPS) |
| Parámetros totales | no disponible (no es un modelo neuronal con parámetros en el sentido habitual; el checkpoint son primitivas gaussianas 4D + coeficientes 4DSH) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (almacenamiento en punto flotante en PLY y NPZ) |
| Idiomas soportados | no aplica (modelo de visión/renderizado, no lingüístico) |
| Licencia | gaussian-splatting-license (license: other) |
| Formato de pesos | PLY (`point_cloud.ply`) + NPZ (`cps_export.npz`) + NPY (`prefix_levels.npy`, `csa_levels.npy`); librería PyTorch |

## Arquitectura y entrenamiento

Flash4DGS parte de 3D Gaussian Splatting y lo extiende a escenas dinámicas mediante coeficientes 4D spherical harmonics (4DSH) que modelan la apariencia dependiente de ángulo y tiempo. La innovación principal es la verificación por bandas: cada banda candidata del vector `[A1, A2, A3, T1, T2] = (3, 5, 7, 16, 16)` se activa únicamente si supera una verificación conjunta de renderizado sobre observaciones disjuntas, de modo que cada gaussiana termina con un nivel de prefijo activo `ℓ_i ∈ {0, …, 5}`. Esto permite que solo una fracción pequeña de las filas 4DSH no-DC quede activa (entre el 3,8 % y el 24,2 % según el conjunto de datos).

Sobre esa base se añaden dos componentes de sistema: Compact Prefix Storage (CPS), un formato de checkpoint lossless que almacena únicamente las filas del prefijo activo (bit-idéntico al PLY denso) y que puede transmitirse directamente al visor WebGL2; y `flash4dgs_rasterizer`, un rasterizador CUDA fusionado para inferencia 4D. El entrenamiento es de 7.000 iteraciones en Neural 3D Video, MeetRoom y VRU Basketball, y de 20.000 en Technicolor Light-Field (15.000 y 10.000 respectivamente para las líneas base uniformes); en N3DV se indica un tiempo de 6,4 minutos en una RTX 4090. No se ha publicado información sobre composición del dataset de entrenamiento ni sobre uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Síntesis de vistas noveles en escenas dinámicas (novel view synthesis 4D).
- Renderizado de radiance fields dinámicos a partir de primitivas gaussianas 4D explícitas.
- Compresión selectiva de coeficientes 4DSH por gaussiana mediante niveles de prefijo (0 a 5).
- Checkpoints preentrenados para 16 escenas dinámicas en cuatro benchmarks: Neural 3D Video (6 escenas), MeetRoom (3), Technicolor Light-Field (5) y VRU Basketball (2).
- Exportación sin pérdidas a formato CPS (streaming directo a visor WebGL2).
- Inferencia rasterizada con kernel CUDA fusionado para alcanzar velocidad de kilovoltios FPS.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión semántica ni tool calling: es un modelo específico de renderizado.

## Casos de uso

- Reproducción de vídeos volumétricos a kilovoltios FPS: usar los checkpoints de `n3dv/` (1.841 FPS a 1352×1014) para servir escenas dinámicas en tiempo real con latencia mínima en aplicaciones de streaming volumétrico.
- Integración en visores WebGL2: cargar `cps_export.npz` directamente en el estudio interactivo de Flash4DGS para inspección de escenas y demostraciones sin necesidad de descomprimir archivos.
- Comparación reproducida de métodos: los checkpoints `uniform/` permiten ejecutar comparativas controladas frente a la línea base Uniform 4DSH en las mismas 16 escenas y condiciones.
- Telepresencia y capturas de reuniones: usar `meetroom/` (3 escenas, 32,32 dB, 2.377 FPS, 46 MB) para reconstruir participantes en escenas de sala con presupuesto de ancho de banda reducido.
- Investigación en compresión de radiance fields: emplear los niveles de prefijo `prefix_levels.npy` y `csa_levels.npy` como datos para estudiar estrategias de poda de coeficientes 4DSH.
- Evaluación de rasterizadores CUDA: usar `scripts/benchmark_fps.py` del repositorio de código para medir throughput de inferencia 4D sobre hardware NVIDIA.
- Generación de vídeos de demostración con luz de campo: `technicolor/` (5 escenas a 2048×1088, 33,79 dB) para contenidos de captura de campo de luz de alta resolución.

## Benchmarks y rendimiento

Resultados de Flash4DGS (RTX 4090 única):

| Conjunto | Escenas | Resolución | Iters | PSNR ↑ | LPIPS ↓ | Velocidad ↑ | Tamaño CPS | Filas no-DC activas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neural 3D Video | 6 | 1352×1014 | 7.000 | 32,34 dB | 0,046 | 1.841 FPS | 71 MB | 6,4 % |
| MeetRoom | 3 | 1280×720 | 7.000 | 32,32 dB | 0,042 | 2.377 FPS | 46 MB | 3,8 % |
| Technicolor Light-Field | 5 | 2048×1088 | 20.000 | 33,79 dB | 0,072 | 1.135 FPS | 211 MB | 24,2 % |
| VRU Basketball | 2 | 1920×1080 | 7.000 | 29,18 dB | 0,080 | 875 FPS | 88 MB | 7,6 % |

Línea base Uniform 4DSH (48 filas por gaussiana):

| Conjunto | Escenas | Resolución | Iters | PSNR ↑ | LPIPS ↓ | Velocidad ↑ | Tamaño | Filas no-DC activas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neural 3D Video | 6 | 1352×1014 | 7.000 | 31,48 dB | 0,049 | 395 FPS | 342 MB | 100 % |
| MeetRoom | 3 | 1280×720 | 7.000 | 31,55 dB | 0,044 | 557 FPS | 252 MB | 100 % |
| Technicolor Light-Field | 5 | 2048×1088 | 15.000 | 32,71 dB | 0,086 | 296 FPS | 399 MB | 100 % |
| VRU Basketball | 2 | 1920×1080 | 10.000 | 28,96 dB | 0,062 | 186 FPS | 552 MB | 100 % |

## Requisitos de hardware

- GPU: se requieren GPUs NVIDIA con CUDA por el rasterizador fusionado; los benchmarks están medidos en una única RTX 4090.
- Memoria: no se publica la VRAM necesaria para inferencia; el tamaño en disco de los checkpoints CPS oscila entre 46 MB (MeetRoom) y 211 MB (Technicolor).
- Tamaño del repositorio completo: 21,0 GB, por lo que conviene descargar por escena con `allow_patterns` de `huggingface_hub`.
- Opciones de despliegue: renderizado mediante `render.py` del repositorio BinCVER/Flash4DGS con el rasterizador CUDA; streaming interactivo mediante el visor WebGL2; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia y throughput: 875 a 2.377 FPS según escena (Flash4DGS) frente a 186 a 557 FPS (Uniform 4DSH), en RTX 4090.
- No se indica si cabe en GPUs de consumo distintas de la RTX 4090; la RTX 4090 se usó tanto para entrenamiento como para benchmarks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PSNR (N3DV) | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Flash4DGS | no aplica (primitivas 4D + 4DSH) | no disponible | 32,34 dB | 1.841 FPS | gaussian-splatting-license | HF `laputazz/Flash4DGS` |
| Uniform 4DSH | no aplica | no disponible | 31,48 dB | 395 FPS | gaussian-splatting-license (misma) | HF `laputazz/Flash4DGS` (carpeta `uniform/`) |
| Otros métodos de 4D Gaussian Splatting | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia específica `gaussian-splatting-license`: no es open source permisiva; es necesario revisar el fichero `LICENSE.md` antes de cualquier uso comercial.
- El modelo es específico de renderizado de escenas dinámicas y no sirve para tareas de NLP, visión semántica ni generación de texto.
- Los checkpoints están entrenados por escena: no hay generalización a nuevas escenas sin reentrenar.
- Los datos de rendimiento están medidos exclusivamente en RTX 4090; el rendimiento en otros GPUs no está documentado.
- En VRU Basketball, la línea base uniforme obtiene mejor LPIPS (0,062 frente a 0,080), por lo que Flash4DGS no domina en todas las métricas.
- No se documenta el número de escenas de entrenamiento, composición del dataset ni balanceo de cámaras.
- El repositorio ocupa 21,0 GB: descargar por escena individual para evitar transferencias innecesarias.
- Repositorio con 0 descargas y 0 likes: no existe validación comunitaria hasta la fecha de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/laputazz/Flash4DGS
- arXiv: https://arxiv.org/abs/2612.30011
- Hugging Face Paper: https://huggingface.co/papers/2612.30011
- Project Page: https://bincver.github.io/Flash4DGS/
- 4D WebGL2 Studio: https://bincver.github.io/Flash4DGS/viewer/
- GitHub Code: https://github.com/BinCVER/Flash4DGS
- Vídeo teaser: https://huggingface.co/laputazz/Flash4DGS/resolve/main/assets/flash4dgs_daily_cover.mp4
- Imagen teaser: https://huggingface.co/laputazz/Flash4DGS/resolve/main/assets/teaser.png
