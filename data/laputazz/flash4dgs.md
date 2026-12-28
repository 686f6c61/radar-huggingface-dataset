# laputazz/Flash4DGS

## Resumen

Flash4DGS es un método de representación de escenas dinámicas basado en 4D Gaussian Splatting, desarrollado por el autor laputazz (repositorio de código en BinCVER/Flash4DGS) y aceptado en ICLR 2027 (arXiv 2612.30011). Resuelve el problema de renderizar escenas 4D (dinámicas en el tiempo) de forma rápida y con almacenamiento compacto, mediante una representación explícita de gaussianas 4D con coeficientes de armónicos esféricos espacio-temporales (4DSH) que se activan solo cuando aportan capacidad de apariencia verificada.

El repositorio de Hugging Face publica checkpoints preentrenados para 16 escenas dinámicas de cuatro benchmarks (Neural 3D Video, MeetRoom, Technicolor Light-Field y VRU Basketball), tanto de Flash4DGS como del baseline Uniform 4DSH. Según la model card, en Neural 3D Video alcanza 32,34 dB de PSNR a 1.841 FPS con 71 MB de almacenamiento tras 6,4 minutos de entrenamiento en una única RTX 4090, omitiendo el 93,6 % de las filas 4DSH no-DC.

Es relevante ahora porque demuestra que la decodificación de escenas 4D a velocidad de kilohercios puede lograrse en hardware de consumo, con una reducción de tamaño de un orden de magnitud frente al baseline uniforme, lo que facilita el despliegue en visores web y aplicaciones de captura volumétrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 4D Gaussian Splatting explícito con coeficientes de armónicos esféricos espacio-temporales (4DSH) y Compact Prefix Storage (CPS) |
| Parametros totales | no disponible (representación basada en primitivas gaussianas, no en parámetros de red neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | gaussian-splatting-license (licencia "other", ver LICENSE.md) |
| Formato de pesos | PLY (`point_cloud.ply`), CPS en NPZ (`cps_export.npz`), niveles de prefijo en NPY (`prefix_levels.npy`, `csa_levels.npy`) |

## Arquitectura y entrenamiento

Flash4DGS extiende Gaussian Splatting a escenas dinámicas mediante un esquema de amplitud angular-temporal por gaussiana. Cada gaussiana propone bandas 4DSH adicionales con presupuestos `[A1, A2, A3, T1, T2] = (3, 5, 7, 16, 16)`, y cada banda se activa únicamente si supera una verificación conjunta de renderizado sobre observaciones disjuntas. Esta "verificación-gating" de prefijos evita almacenar filas 4DSH inactivas: según la model card, en Neural 3D Video se omiten el 93,6 % de las filas no-DC.

El almacenamiento compacto se realiza mediante Compact Prefix Storage (CPS), un checkpoint sin pérdida que guarda solo las filas de prefijo activas (nivel por gaussiana `ℓ_i ∈ {0,…,5}`), con la salida bit-idéntica al PLY denso. El renderizado se acelera con un rasterizador CUDA fusionado de inferencia 4D (`flash4dgs_rasterizer`). El entrenamiento se realiza durante 7.000 iteraciones (Neural 3D Video, MeetRoom, VRU) o 20.000 iteraciones (Technicolor Light-Field); no se detallan en la información disponible el número de tokens (no aplica), la composición del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Renderizado y síntesis de vistas novedosas de escenas dinámicas 4D (novel-view synthesis).
- Representación explícita de apariencia angular y temporal mediante 4DSH.
- Almacenamiento compacto con CPS, bit-idéntico al PLY denso.
- Inferencia de alta velocidad con rasterizador CUDA fusionado; según la model card, hasta 2.377 FPS en MeetRoom y 1.841 FPS en Neural 3D Video.
- Exportación directa a un visor WebGL2 interactivo (Flash4DGS Studio) sin extracción de archivos.
- Decodificación de cronologías de escenas introducidas en el conjunto de datos; no es un modelo generativo de texto, código, matemáticas ni visión general.
- No soporta tool calling, agentes ni capacidades multilingües (no aplica al tipo de modelo).

## Casos de uso

- Captura volumétrica de eventos deportivos: representar secuencias de baloncesto (VRU Basketball) con 875 FPS y 88 MB, permitiendo retransmisiones con cámara libre y vistas novedosas desde ángulos no capturados.
- Telepresencia y reuniones inmersivas: usar los checkpoints de MeetRoom (2.377 FPS, 46 MB) para reconstruir participantes 3D en tiempo real y renderizar puntos de vista arbitrarios en aplicaciones de videoconferencia volumétrica.
- Producción de contenido de video de campo de luz: emplear los checkpoints de Technicolor Light-Field (33,79 dB PSNR, 1.135 FPS) para generar vistas novedosas de alta fidelidad en pipelines de postproducción.
- Entrenamiento y evaluación en investigación: cargar los pares Flash4DGS y Uniform 4DSH para comparar ablaciones de compresión, velocidad y calidad (PSNR/LPIPS) con scripts de benchmark FPS.
- Visores web interactivos: transmitir checkpoints CPS (71 MB en N3DV) al Flash4DGS Studio WebGL2 para visualización interactiva en navegador sin recompresión.
- Prototipado de renderizado 4D en tiempo real en hardware de consumo: entrenar en una única RTX 4090 en 6,4 minutos (Neural 3D Video) para iterar rápidamente sobre escenas o datos nuevos.
- Benchmarking y reproducción de resultados: evaluar PSNR, LPIPS, velocidad FPS y tamaño de almacenamiento en las 16 escenas publicadas con `scripts/benchmark_fps.py` y `render.py`.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 4090, inferencia CPS):

| Benchmark | Escenas | Resolucion | Iteraciones | PSNR | LPIPS | FPS | Tamaño CPS | Filas no-DC activas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neural 3D Video | 6 | 1352×1014 | 7.000 | 32,34 dB | 0,046 | 1.841 | 71 MB | 6,4 % |
| MeetRoom | 3 | 1280×720 | 7.000 | 32,32 dB | 0,042 | 2.377 | 46 MB | 3,8 % |
| Technicolor Light-Field | 5 | 2048×1088 | 20.000 | 33,79 dB | 0,072 | 1.135 | 211 MB | 24,2 % |
| VRU Basketball | 2 | 1920×1080 | 7.000 | 29,18 dB | 0,080 | 875 | 88 MB | 7,6 % |

Baseline Uniform 4DSH (48 filas por gaussiana):

| Benchmark | Escenas | Resolucion | Iteraciones | PSNR | LPIPS | FPS | Tamaño | Filas no-DC activas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neural 3D Video | 6 | 1352×1014 | 7.000 | 31,48 dB | 0,049 | 395 | 342 MB | 100 % |
| MeetRoom | 3 | 1280×720 | 7.000 | 31,55 dB | 0,044 | 557 | 252 MB | 100 % |
| Technicolor Light-Field | 5 | 2048×1088 | 15.000 | 32,71 dB | 0,086 | 296 | 399 MB | 100 % |
| VRU Basketball | 2 | 1920×1080 | 10.000 | 28,96 dB | 0,062 | 186 | 552 MB | 100 % |

## Requisitos de hardware

- Uso típico en una única NVIDIA RTX 4090 para entrenamiento e inferencia; los resultados publicados se obtuvieron en ese hardware.
- Inferencia en tiempo real con las cifras de la model card (875-2.377 FPS) sobre RTX 4090; el tamaño de los checkpoints (46-552 MB) permite cargarlos en GPUs de consumo con VRAM suficiente.
- Se requiere un rasterizador CUDA personalizado (`flash4dgs_rasterizer`), por lo que la inferencia depende de GPU NVIDIA.
- El visor WebGL2 permite renderizado en navegador, sin datos concretos de rendimiento del visor en la information disponible.
- Opciones de despliegue: scripts de Python `render.py` y `scripts/benchmark_fps.py`, `snapshot_download` de `huggingface_hub` y el Flash4DGS Studio WebGL2. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: los FPS publicados por la model card (ver tabla de benchmarks) son la única referencia disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flash4DGS (CPS + verificación de prefijos) | no disponible (representación gaussiana) | no aplica | N3DV: 32,34 dB, 1.841 FPS, 71 MB | gaussian-splatting-license | HF + GitHub + visor web |
| Uniform 4DSH (baseline del propio repo) | no disponible | no aplica | N3DV: 31,48 dB, 395 FPS, 342 MB | gaussian-splatting-license | HF (carpeta `uniform/`) |
| Otros 4D Gaussian Splatting (p. ej. variantes con MLP temporal) | no disponible | no aplica | no disponible en la informacion | no disponible | no disponible |

La comparativa principal disponible es frente a Uniform 4DSH: Flash4DGS mejora PSNR entre 0,16 y 1,08 dB, reduce el almacenamiento entre 4,8× y 6,3× y multiplica por 4,7 los FPS en N3DV.

## Limitaciones y advertencias

- Licencia "gaussian-splatting-license" (categoría "other"): revisar `LICENSE.md` antes de cualquier uso comercial; no es una licencia estándar de código abierto.
- No es un modelo de lenguaje ni multimodal: no tiene contexto, idiomas ni generación de texto; no debe evaluarse con expectativas de ese tipo.
- La inferencia rápida depende de un rasterizador CUDA propio y de GPU NVIDIA; no se documenta soporte en CPU ni en aceleradores alternativos.
- En VRU Basketball el LPIPS de Flash4DGS (0,080) es peor que el del baseline uniforme (0,062), y la velocidad cae a 875 FPS; advertencia de que el compromiso calidad/velocidad puede depender de la escena.
- Los checkpoints están limitados a las 16 escenas publicadas; no hay evidencia de generalización a escenas nuevas sin reentrenar.
- Riesgo de artefactos de renderizado en vistas no observadas lejos de las cámaras de entrenamiento (comportamiento esperado en Gaussian Splatting); el autor no proporciona análisis de sesgos.
- No se detallan requisitos de VRAM, ni tiempos de descarga, ni procedencia/licencia de los datasets de entrenamiento en la información disponible.
- Dependencias de entorno (CUDA, versión de PyTorch, etc.) no documentadas completamente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/laputazz/Flash4DGS
- arXiv: https://arxiv.org/abs/2612.30011
- Hugging Face Paper: https://huggingface.co/papers/2612.30011
- Project Page: https://bincver.github.io/Flash4DGS/
- 4D WebGL2 Studio: https://bincver.github.io/Flash4DGS/viewer/
- GitHub: https://github.com/BinCVER/Flash4DGS
- Licencia: LICENSE.md en el repositorio de Hugging Face
