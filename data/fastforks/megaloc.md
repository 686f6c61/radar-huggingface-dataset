# fastforks/megaloc

## Resumen

MegaLoc es un modelo de extraccion de caracteristicas de imagen (image retrieval) disenado especificamente para reconocimiento visual de lugares (visual place recognition), recuperacion de puntos de referencia (landmark retrieval) y seleccion de pares para structure-from-motion. Lo desarrollan Gabriele Berton y Carlo Masone, y se presento en los workshops de CVPR 2025. El modelo parte de un DINOv2 ViT-B/14 afinado sobre una mezcla de datasets de reconocimiento de lugares, landmarks y SfM.

Tecnicamente, MegaLoc toma una imagen RGB y produce un descriptor global de 8448 dimensiones con norma L2 unitaria. Para ello asigna las caracteristicas de parches (patch features) del ViT a 64 clusters mediante transporte optimo, siguiendo una agregacion estilo SALAD, y proyecta el resultado al descriptor final. El resultado es un vector compacto que permite comparar imagenes por similitud coseno para tareas de recuperacion.

La relevancia de esta ficha concreta radica en que el repositorio `fastforks/megaloc` no aloja pesos: es una model card que documenta como descargar los pesos originales del autor, verificarlos por SHA-256 e integrarlos en el framework fastforks, que ofrece backends `portable` y `kernels` con aceleracion en GPU. Es un modelo de tier experimental orientado a investigacion, con licencia MIT en los pesos pero con matices importantes en los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-B/14 con agregacion de parches en 64 clusters (estilo SALAD) y proyeccion a descriptor global |
| Parametros totales | no disponible (ViT-B/14, del orden de 86M en el backbone DINOv2; el dato exacto no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (soportados en los backends `portable` y `kernels`; no se documentan otras cuantizaciones) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT (pesos); el codigo original es MIT; los datos de entrenamiento incluyen MSLS y ScanNet con terminos no comerciales |
| Formato de pesos | safetensors (`model.safetensors`) |
| Dimension del descriptor | 8448 (norma L2 unitaria) |
| Tamano de entrada | cualquier H x W >= 32, con padding a multiplo de 32 |
| Pipeline | image-feature-extraction |
| Backends | `portable`, `kernels` |

## Arquitectura y entrenamiento

MegaLoc se construye sobre un backbone DINOv2 ViT-B/14 preentrenado en LVD-142M, el conjunto curado de imagenes web de DINOv2 que no se ha liberado publicamente. Sobre ese backbone se realiza un fine-tuning supervisado con una mezcla de datasets orientados a reconocimiento de lugares y geometria: GSV-Cities (imagenes de Google Street View de 62.000 lugares en 40 ciudades), Mapillary Street-Level Sequences (MSLS), MegaScenes (colecciones de fotos de escenas de Wikimedia Commons), ScanNet (escaneos RGB-D de interiores) y San Francisco eXtra Large (SF-XL).

La innovacion principal es el mecanismo de agregacion: las caracteristicas de parches del ViT se asignan a 64 clusters mediante transporte optimo, un esquema inspirado en SALAD, y el resultado se proyecta a un descriptor global de 8448 dimensiones con norma L2 unitaria. Este descriptor es el que se usa para recuperacion por similitud coseno. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Extraccion de descriptores globales de imagen para recuperacion (image retrieval) por similitud coseno.
- Reconocimiento visual de lugares (visual place recognition) con recuperacion top-k en GPU.
- Recuperacion de puntos de referencia (landmark retrieval).
- Seleccion de pares de imagenes para structure-from-motion.
- Procesamiento de imagenes de resolucion variable (cualquier H x W >= 32, con padding a multiplo de 32); probado hasta 3000x4000 en fp16.
- Busqueda de vecinos mas cercanos (`top_k`) y emparejamiento (`pairs`) integrados en el framework fastforks sobre GPU.
- Soporte de dos backends: `portable` (PyTorch) y `kernels` (kernels optimizados).
- Compatibilidad con `torch.compile` y TensorRT para aceleracion adicional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, por ser un modelo puramente visual de retrieval.

## Casos de uso

- Reconocimiento visual de lugares en robotica movil: el modelo genera un descriptor de 8448 dimensiones por imagen que permite localizar un robot comparando la imagen de camara contra una base de datos de lugares conocidos mediante similitud coseno, con recall@1 del 100% en el dataset St Lucia.
- Recuperacion de imagenes en bases de datos a gran escala: los descriptores unitarios permiten indexar y buscar imagenes por contenido visual, usando `top_k` para obtener las k imagenes mas similares en GPU.
- Reconstruccion 3D y structure-from-motion: el modelo selecciona pares de imagenes candidatas con solapamiento visual antes de ejecutar el matching geometrico, reduciendo el coste computacional del pipeline SfM.
- Navegacion y localizacion en vehiculos autonomos: comparando la vista actual contra un mapa de imagenes de referencia (por ejemplo SF-XL o GSV-Cities) para estimar la posicion del vehiculo.
- Organizacion y deduplicacion de fototecas: agrupar imagenes del mismo lugar o escena mediante similitud de descriptores, util en gestion de archivos multimedia.
- Realidad aumentada y reconstruccion de interiores: con soporte para escenas de interior (ScanNet) y resoluciones altas (hasta 3000x4000), permite anclar contenido virtual a ubicaciones reconocidas.
- Sistemas de inspeccion visual y monitorizacion: detectar si una imagen corresponde a una ubicacion registrada previamente, comparando descriptores con una base de referencia.

## Benchmarks y rendimiento

Resultados de precision en el dataset publico St Lucia (protocolo estandar de visual place recognition, acierto a 25 m):

| Variante | Dataset | original fp32 | original fp16 | portable | portable fp32 | kernels | portable + torch.compile | TensorRT |
|---|---|---|---|---|---|---|---|---|
| megaloc | St Lucia, 1464 queries vs 1549 imagenes, recall@1 / @5 % | 100.00 / 100.00 | - | 100.00 / 100.00 | - | 100.00 / 100.00 | - | - |
| megaloc | St Lucia, cada 5a query (293), recall@1 / @5 % | 100.00 / 100.00 | 100.00 / 100.00 | 100.00 / 100.00 | 100.00 / 100.00 | 100.00 / 100.00 | 100.00 / 100.00 | 100.00 / 100.00 |

Rendimiento y memoria en retrieval sintetico a 480x640 (RTX 5060 Ti 16 GB):

| Modelo | Tiempo original (ms) | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleracion kernels vs original | Memoria pico original (MiB) | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| megaloc | 9.68 | 5.29 | 4.26 | 2.3x | 1347 / 1368 | 483 / 508 |

Tiempos de arranque y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| megaloc | 2.49 | 0.50 | 1.36 | 0.56 | 0.37 | 0.22 |

Resultados con `torch.compile` y TensorRT (entrada 480x640):

| Modelo | portable (ms) | compile (ms) | TensorRT fp16 (ms) | kernels (ms) | Compilacion cold (s) | Build ONNX + engine (s) |
|---|---|---|---|---|---|---|
| megaloc | 5.29 | 4.27 | 3.21 | 4.26 | 13.2 | 51.1 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 483 MiB de memoria pico asignada en fp16 a 480x640 con el backend `portable`; 1347 MiB con el codigo original en fp32. Probado hasta 3000x4000 en fp16 con 0.9 GiB de pico en una RTX 5060 Ti 16 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120). Para lotes grandes o resoluciones altas conviene una GPU con al menos 8-16 GB de VRAM (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, con holgura; una RTX 5060 Ti de 16 GB procesa imagenes de hasta 3000x4000 en fp16 con menos de 1 GiB de memoria pico.
- Opciones de despliegue: framework fastforks con backends `portable` y `kernels`; soporte de `torch.compile` y TensorRT (via ONNX). No se documenta soporte de vLLM, llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: 4.26 ms por imagen a 480x640 con el backend `kernels` y 3.21 ms con TensorRT fp16; carga del modelo en 0.50 s (portable) y primera llamada en 0.22 s (kernels).

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del descriptor | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MegaLoc (este) | ViT-B/14 (DINOv2) | 8448 | cualquier H x W >= 32 | MIT (pesos) | HF `gberton/MegaLoc`, via fastforks |
| DINOv2 ViT-B/14 | ViT-B/14 | 768 (CLS) | cualquier resolucion | Apache 2.0 | HF `facebook/dinov2-base` |
| SALAD (agregacion) | depende del backbone | variable | depende del backbone | MIT (codigo) | GitHub `serizba/salad` |

La comparativa con otros modelos de retrieval especificos (por ejemplo NetVLAD, MixVPR o EigenPlaces) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de tier experimental: pensado para investigacion; conviene validar su comportamiento antes de llevarlo a produccion.
- Licencia de pesos MIT, pero los datos de entrenamiento incluyen MSLS y ScanNet con terminos no comerciales; el autor advierte que solo la licencia de los pesos cuenta para el flag comercial, aunque es un matiz a revisar antes de un uso comercial.
- El repositorio `fastforks/megaloc` no aloja pesos: depende de la descarga desde el repositorio del autor y de la verificacion por SHA-256; si el autor retira o mueve los pesos, la integracion puede romperse.
- Limitado a tareas de retrieval visual: no genera texto, no razona, no soporta tool calling ni agentes.
- Rendimiento medido principalmente en St Lucia con recall del 100%; no se aportan resultados en otros datasets (GSV-Cities, MSLS, MegaScenes, ScanNet) en la informacion disponible, por lo que la generalizacion a otros dominios no esta cuantificada aqui.
- Riesgo de falsos positivos en escenas visualmente repetitivas o con cambios estacionales/iluminacion, inherente a los descriptores globales.
- No se documentan sesgos especificos, pero al entrenarse con imagenes de street view y fotos web puede heredar sesgos geograficos y de composicion del dataset.
- Requiere GPU NVIDIA con CUDA para los backends optimizados; el backend `portable` funciona en PyTorch, pero las aceleraciones documentadas son para CUDA.

## Enlaces

- Repositorio Hugging Face de esta model card: https://huggingface.co/fastforks/megaloc
- Pesos originales del autor: https://huggingface.co/gberton/MegaLoc
- Codigo original: https://github.com/gmberton/MegaLoc (commit `5fe0dd697c4a`)
- Framework fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Paper (arXiv 2502.17237): https://arxiv.org/abs/2502.17237
- Documentacion de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/retrieval/models/megaloc/card.toml
