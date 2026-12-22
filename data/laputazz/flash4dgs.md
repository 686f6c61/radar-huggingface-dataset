# laputazz/Flash4DGS

## Resumen

Flash4DGS es un método de representación y renderizado de escenas dinámicas basado en 4D Gaussian Splatting (4DGS), desarrollado por Guoxi Huang, Ge Gao, Zipeng Qi, Haoran Wang, Zeke Xie y Nantheera Anantrasirichai, aceptado en ICLR 2027. El repositorio de Hugging Face `laputazz/Flash4DGS` publica los checkpoints preentrenados oficiales para 16 escenas dinámicas repartidas en cuatro benchmarks: Neural 3D Video, MeetRoom, Technicolor Light-Field y VRU Basketball.

El método propone aprender capacidad de apariencia angular-temporal por cada gaussiana mediante bandas de armónicos esféricos 4D (4DSH) que solo se activan si superan una verificación conjunta de renderizado sobre observaciones disjuntas. Combinado con Compact Prefix Storage (CPS) y un rasterizador CUDA fusionado (`flash4dgs_rasterizer`), el modelo omite el 93,6 % de las filas 4DSH no-DC en Neural 3D Video y alcanza 32,34 dB de PSNR a 1.841 FPS con solo 71 MB de almacenamiento, tras 6,4 minutos de entrenamiento en una única RTX 4090.

No es un modelo de lenguaje ni un modelo generativo de propósito general: es un conjunto de checkpoints de un método de novel view synthesis para vídeo dinámico, con relevancia para investigación en radiance fields, renderizado en tiempo real y compresión de representaciones 4D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 4D Gaussian Splatting con bandas de armónicos esféricos 4D (4DSH) por gaussiana y Compact Prefix Storage (CPS) |
| Parametros totales | no disponible (representación explícita de primitivas gaussianas, no una red neuronal con parámetros fijos) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de renderizado de escenas, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | gaussian-splatting-license (campo `license: other`, con `LICENSE.md` en el repo) |
| Formato de pesos | PLY (`point_cloud.ply`), NPY (`prefix_levels.npy`, `csa_levels.npy`), NPZ (`cps_export.npz`), PT (`camera_tone.pt`) y JSON de configuración de cámaras y renderer |

## Arquitectura y entrenamiento

Flash4DGS extiende el paradigma de 3D Gaussian Splatting al dominio dinámico mediante primitivas gaussianas 4D con capacidad de apariencia angular-temporal modelada por bandas de armónicos esféricos 4D. Las bandas propuestas se estructuran en el vector `[A1, A2, A3, T1, T2] = (3, 5, 7, 16, 16)` y cada adición de banda debe superar una verificación conjunta de renderizado sobre observaciones disjuntas antes de activarse, lo que evita almacenar coeficientes innecesarios. El nivel de prefijo activo por gaussiana se codifica como $\ell_i \in \{0,\dots,5\}$.

Sobre esa representación se aplica Compact Prefix Storage (CPS), un esquema de almacenamiento sin pérdidas que guarda únicamente las filas de prefijo activas y es bit-idéntico al PLY denso. El pipeline se completa con un rasterizador CUDA fusionado (`flash4dgs_rasterizer`) para inferencia 4D en un solo paso forward. El entrenamiento se realiza por escena: 7.000 iteraciones para Neural 3D Video, MeetRoom y VRU Basketball, y 20.000 iteraciones para Technicolor Light-Field, todo sobre una única NVIDIA RTX 4090. No se detalla en la información disponible la composición del dataset de entrenamiento más allá de las escenas de los cuatro benchmarks citados.

## Capacidades

- Renderizado de novel view synthesis en escenas dinámicas (4D) a partir de checkpoints preentrenados por escena.
- Representación explícita de apariencia angular-temporal mediante bandas 4DSH activadas selectivamente por gaussiana.
- Almacenamiento compacto sin pérdidas con CPS, con exportación a NPZ bit-idéntica al PLY denso.
- Inferencia 4D en un único paso forward mediante el rasterizador CUDA fusionado `flash4dgs_rasterizer`.
- Evaluación integrada de PSNR, SSIM y LPIPS AlexNet sobre vistas held-out mediante `render.py` y `scripts/score_renders.py`.
- Benchmark de FPS en vivo con CPS y modo congelado mediante `scripts/benchmark_fps.py`.
- Carga directa de cada escena sin extracción de archivos, con manifiestos de calibración de cámaras (`cameras.json`, `exposure.json`, `camera_tone.pt`, `cfg_args`, `backend_config.json`).
- No soporta generación de texto, tool calling, agentes, visión por lenguaje ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en novel view synthesis dinámico: usar los checkpoints de `n3dv/`, `meetroom/`, `technicolor/` y `vru/` como línea base reproducible para comparar métodos de 4DGS con métricas PSNR, SSIM y LPIPS sobre vistas held-out.
- Renderizado en tiempo real de vídeo volumétrico: el modelo alcanza entre 875 y 2.377 FPS según benchmark en una RTX 4090, lo que permite integrar la inferencia 4D en visores interactivos o pipelines de captura volumétrica.
- Compresión de representaciones 4D: CPS reduce el almacenamiento a 46-211 MB por escena omitiendo hasta el 93,6 % de filas 4DSH no-DC, útil para distribuir escenas dinámicas en repositorios o CDN con ancho de banda limitado.
- Evaluación de métodos de compresión de radiance fields: el par PLY denso / CPS bit-idéntico permite medir el impacto de esquemas de poda de bandas 4DSH sin ambigüedad numérica.
- Prototipado de pipelines de captura multi-cámara: los manifiestos de calibración (`cameras.json`, `exposure.json`, `camera_tone.pt`) sirven como plantilla para integrar nuevas capturas en el mismo formato de entrada.
- Benchmarking de rasterizadores CUDA: `scripts/benchmark_fps.py` con CPS y modo congelado permite medir throughput forward-only y comparar implementaciones de rasterizado 4D.
- Docencia y reproducción de resultados: el entrenamiento completo por escena requiere solo 6,4 minutos en una RTX 4090 para Neural 3D Video, lo que facilita la reproducción académica en laboratorios con hardware consumer.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una única NVIDIA RTX 4090:

| Benchmark | Escenas | Resolución | Iteraciones | PSNR medio ↑ | LPIPS medio ↓ | Velocidad media ↑ | Tamano CPS medio ↓ | Filas no-DC activas ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neural 3D Video (`n3dv/`) | 6 | 1352×1014 | 7.000 | 32,34 dB | 0,046 | 1.841 FPS | 71 MB | 6,4 % |
| MeetRoom (`meetroom/`) | 3 | 1280×720 | 7.000 | 32,32 dB | 0,042 | 2.377 FPS | 46 MB | 3,8 % |
| Technicolor Light-Field (`technicolor/`) | 5 | 2048×1088 | 20.000 | 33,79 dB | 0,072 | 1.135 FPS | 211 MB | 24,2 % |
| VRU Basketball (`vru/`) | 2 | 1920×1080 | 7.000 | 29,18 dB | 0,080 | 875 FPS | 88 MB | 7,6 % |

No se han publicado en la información disponible resultados comparativos frente a otros métodos de 4DGS (por ejemplo, variantes de Dynamic 3D Gaussians o Deformable 3D Gaussians) más allá de las cifras absolutas anteriores.

## Requisitos de hardware

- Entrenamiento: una única NVIDIA RTX 4090 es suficiente para entrenar una escena completa; 6,4 minutos para Neural 3D Video con 7.000 iteraciones.
- Inferencia: los benchmarks de FPS (875-2.377 FPS según escena) se han medido en una RTX 4090 con el rasterizador CUDA fusionado `flash4dgs_rasterizer` y CPS activado.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: RTX 4090 como referencia publicada; no se especifican requisitos para A100, H100 u otras GPU de datacenter.
- Cabe en GPU consumer: sí, según los datos publicados la RTX 4090 es la GPU de referencia tanto para entrenamiento como para inferencia.
- Opciones de despliegue: el repositorio `BinCVER/Flash4DGS` con `render.py`, `scripts/score_renders.py` y `scripts/benchmark_fps.py`; requiere compilar el submódulo `flash4dgs-rasterizer` con `pip install --no-build-isolation ./submodules/flash4dgs-rasterizer`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: throughput publicado de 875 a 2.377 FPS según benchmark; la latencia por frame no se detalla explícitamente en la información disponible.

## Comparativa con modelos similares

No se han incluido en la información proporcionada datos de modelos comparables (otras variantes de 4D Gaussian Splatting como Dynamic 3D Gaussians, Deformable 3D Gaussians o SC-GS). La model card solo reporta métricas absolutas de Flash4DGS frente a los benchmarks Neural 3D Video, MeetRoom, Technicolor Light-Field y VRU Basketball, sin tabla comparativa con métodos alternativos. Por tanto, la comparativa con modelos similares se considera no disponible.

## Limitaciones y advertencias

- Licencia `gaussian-splatting-license` (campo `license: other` con `LICENSE.md` en el repositorio): es necesario revisar los términos del archivo antes de cualquier uso comercial, ya que la licencia de Gaussian Splatting original suele restringir el uso comercial.
- Los checkpoints están entrenados por escena: no existe un modelo único generalizable, sino 16 checkpoints específicos para las escenas de los cuatro benchmarks.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- El rendimiento publicado (PSNR, LPIPS, FPS) está medido exclusivamente en una RTX 4090; el comportamiento en otras GPU o en escenas fuera de los benchmarks no está documentado.
- El repositorio ocupa 9,1 GB, lo que implica un coste de descarga y almacenamiento considerable si se clonan todas las escenas.
- El número de descargas y likes del repositorio es 0 en el momento de la consulta, lo que indica una validación comunitaria todavía inexistente.
- La información disponible no detalla sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a un modelo de renderizado; tampoco se documentan limitaciones en escenas con oclusiones severas, movimiento no rígido extremo o cambios de iluminación.
- Los resultados de PSNR/LPIPS provienen de la propia model card del autor; no se ha verificado de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/laputazz/Flash4DGS
- arXiv: https://arxiv.org/abs/2612.30011
- Hugging Face Paper: https://huggingface.co/papers/2612.30011
- Project Page: https://bincver.github.io/Flash4DGS/
- GitHub Code: https://github.com/BinCVER/Flash4DGS
- Vídeo de portada: https://huggingface.co/laputazz/Flash4DGS/resolve/main/assets/flash4dgs_daily_cover.mp4
