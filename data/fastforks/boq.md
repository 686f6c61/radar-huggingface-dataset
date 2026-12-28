# fastforks/boq

## Resumen

BoQ (Bag-of-Queries) es un modelo de reconocimiento visual de lugares (visual place recognition) y recuperación de imágenes por contenido, presentado por Ali-bey, Chaib-draa y Giguère en CVPR 2024. El repositorio `fastforks/boq` es una ficha de modelo gestionada por la librería `fastforks` que no aloja pesos propios: descarga los checkpoints originales de los autores y los valida mediante SHA-256. La tarea principal es la extracción de características globales: dada una imagen RGB, produce un descriptor global de 12288 dimensiones con norma L2 unitaria, pensado para búsqueda por similitud coseno a gran escala.

El modelo parte de un backbone DINOv2 ViT-B/14 (preentrenado sobre LVD-142M) al que se le afinan los dos últimos bloques junto con un agregador entrenado sobre GSV-Cities (imágenes de Google Street View de 62.000 lugares en 40 ciudades) a resolución 320x320. Se distribuye bajo licencia MIT, con pesos del autor también bajo MIT, y está etiquetado como tier experimental.

Su relevancia práctica radica en la combinación de precisión alta en el protocolo estándar de VPR (recall@1 del 99,86 % en St Lucia) con un tiempo de inferencia de 2,47 ms por imagen a 480x640 con el backend `kernels` en una RTX 5060 Ti, lo que lo hace viable para pipelines de búsqueda de imágenes en tiempo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-B/14 (dos últimos bloques afinados) + agregador Bag-of-Queries (convolución 3x3, dos capas de transformer encoder, dos conjuntos de 64 queries aprendidas con cross-attention) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de cualquier H x W >= 32, redondeada a múltiplo de 32 |
| Tipos de cuantización | fp16 por defecto en GPU; fp32 en CPU; exportación a ONNX/TensorRT en fp16 |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT (código y pesos, según la ficha) |
| Formato de pesos | `.pth` (PyTorch), descargados desde el release v1.0 del repositorio original |

## Arquitectura y entrenamiento

BoQ emplea un backbone DINOv2 ViT-B/14 cuyos dos últimos bloques se afinan de forma conjunta con el módulo agregador. Las características de parche del ViT se proyectan mediante una convolución 3x3, se refinan con dos capas de transformer encoder y se leen mediante dos conjuntos de 64 queries aprendidas que aplican cross-attention; la salida se proyecta a un descriptor global de 12288 dimensiones normalizado en L2. Esta combinación de queries aprendidas con cross-attention es la innovación central del trabajo (Bag-of-Queries, CVPR 2024) frente a agregadores clásicos como GeM o VLAD.

El entrenamiento parte de DINOv2 ViT-B/14 preentrenado sobre LVD-142M (conjunto de imágenes web curado por el equipo de DINOv2, no publicado) y afina los dos últimos bloques más el agregador sobre GSV-Cities a 320x320. El repositorio de `fastforks` no documenta uso de RLHF ni DPO, al no ser un modelo generativo. Se ofrecen dos backends (`portable` y `kernels`) con paridad verificada frente al código original: en CPU float32 la diferencia máxima es <= 1e-05, y en GPU float16 el error medio es <= 2,6 % y el p99 <= 8,6 % respecto a la mediana del valor de referencia.

## Capacidades

- Extracción de descriptores globales de imagen (12288-d, norma L2 unitaria) para recuperación por similitud coseno.
- Reconocimiento visual de lugares (VPR) con protocolo estándar de evaluación a 25 m.
- Búsqueda de imágenes top-k en GPU mediante `fastforks.retrieval.top_k` y `fastforks.retrieval.pairs`.
- Procesamiento de imágenes de resolución arbitraria (H x W >= 32, redondeada a múltiplo de 32); probado hasta 3000x4000 con 0,6 GiB de pico asignado en fp16.
- Ejecución con dos backends: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados); exportación a ONNX y TensorRT.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un extractor de características puramente visual.

## Casos de uso

- Localización de vehículos autónomos y robots: el modelo genera un descriptor por fotograma de cámara y lo compara por similitud coseno contra una base de datos de imágenes georreferenciadas; el protocolo de evaluación a 25 m y un recall@1 del 99,86 % en St Lucia lo hacen adecuado para relocalización en mapas previos.
- Búsqueda de imágenes en catálogos y archivos fotográficos: indexar millones de imágenes con descriptores de 12288-d y recuperar las k más similares con `fastforks.retrieval.top_k`; el coste de 2,47 ms por imagen permite indexación en lote a gran escala.
- Detección de duplicados y near-duplicates a escala web: la similitud coseno sobre descriptores normalizados permite agrupar imágenes casi idénticas aunque varíen recortes, iluminación o punto de vista, algo que los descriptores globales de DINOv2 capturan mejor que hashes perceptuales clásicos.
- Moderación y agrupación de contenido visual: agrupar automáticamente imágenes similares en pipelines de revisión para reducir la carga manual, usando el descriptor como clave de clustering.
- Sistemas de recomendación visual: calcular el descriptor de la imagen consultada por el usuario y recuperar las k imágenes más cercanas del catálogo como candidatas para el ranking posterior.
- Monitorización de infraestructura con cámaras: comparar capturas periódicas de un mismo punto de vista contra una base histórica para detectar cambios; el modelo admite entradas grandes (hasta 3000x4000 probado) sin reescalado obligatorio.
- Navegación aumentada y realidad aumentada: relocalización rápida (2,47 ms en una RTX 5060 Ti) para anclar contenido virtual contra una base de imágenes de referencia del entorno.

## Benchmarks y rendimiento

Precisión en el protocolo de VPR (recall@1 / recall@5 en %, coincidencia a <= 25 m):

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Kernels |
|---|---|---|---|---|---|
| `boq-dinov2` | St Lucia, 1464 queries vs 1549 db | 99,86 / 100,00 | no disponible | 99,86 / 100,00 | 99,86 / 100,00 |
| `boq-dinov2` | St Lucia, cada 5ª query (293) vs 1549 db | 99,66 / 100,00 | 99,66 / 100,00 | 99,66 / 100,00 | 99,66 / 100,00 |

Latencia y memoria (RTX 5060 Ti 16 GB, entrada sintética 480x640, fp16):

| Backend | Tiempo (ms) | Aceleración vs original | Memoria pico asignada / reservada (MiB) |
|---|---|---|---|
| Original fp16 | 7,44 | 1,0x | 231 / 256 |
| Portable | 4,70 | 1,6x | 231 / 254 |
| Kernels | 2,47 | 3,0x | 259 / 294 |
| torch.compile | 3,89 | 1,9x | 269 / 274 |
| TensorRT fp16 | 2,73 | 2,7x | 426 / 434 |

Arranque y primera llamada: carga de 1,22 s (original), 0,31 s (portable) y 0,37 s (kernels); primera llamada de 0,04 s (original), 0,16 s (portable) y 0,06 s (kernels). Preparación: compilación de `torch.compile` en 11,8 s en frío; build de ONNX + engine TensorRT en 46,4 s.

## Requisitos de hardware

- VRAM estimada: aproximadamente 231-259 MiB de pico asignado en fp16 a 480x640 según backend; 0,6 GiB de pico asignado a 3000x4000 en fp16 con el backend portable.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA suficiente para ViT-B/14; el autor ha medido en una RTX 5060 Ti 16 GB (sm_120) con torch 2.14.1+cu130 y fastforks 84333525.
- Cabe holgadamente en cualquier GPU de consumo posterior a la serie RTX 20 y en GPUs de 8 GB; en CPU funciona en fp32 con paridad maximal (<= 1e-05) pero sin datos de latencia publicados.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA propios, con librerías en `fastforks/kernel-libs`), `torch.compile`, exportación ONNX + TensorRT fp16. Con CUDA y `stream=True` el backbone se va cargando desde RAM fijada (pinned host RAM) durante la extracción; la exportación requiere `stream=False`.
- Latencia y throughput: 2,47 ms por imagen a 480x640 con kernels en RTX 5060 Ti; 4,70 ms con portable; 3,89 ms con `torch.compile`; 2,73 ms con TensorRT fp16.

## Comparativa con modelos similares

| Modelo | Tipo | Descriptor | Precisión VPR (St Lucia) | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BoQ (fastforks/boq) | ViT-B/14 + Bag-of-Queries | 12288-d, L2 normalizado | 99,86 % R@1 (25 m) | 2,47 ms (kernels) | MIT | pesos en release del repo original, descarga vía fastforks |
| Código original de BoQ (amaralibey/Bag-of-Queries) | Mismo modelo | 12288-d | 99,86 % R@1 (25 m) | 7,44 ms (fp16) | MIT | repo GitHub con pesos |
| Agregadores clásicos de VPR (GeM, NetVLAD, CosPlace) | Backbones con agregadores | variable (p. ej. 512-4096-d) | no disponible en la información | no disponible | variable | repositorios públicos |
| DINOv2 ViT-B/14 sin agregador | Backbone puro | 768-d por parche; pooling requerido | no disponible en la información | no disponible | múltiples (Apache/MIT/CC-BY-NC según versión) | Hugging Face |

Los datos comparativos de los modelos alternativos no se detallan en la model card; la tabla recoge únicamente lo aportado y marca como no disponible lo que no se documenta.

## Limitaciones y advertencias

- Tier experimental según la propia ficha; no hay garantías de estabilidad de API ni de mantenimiento.
- El repositorio `fastforks/boq` no contiene pesos: depende de la disponibilidad del release v1.0 de `amaralibey/Bag-of-Queries` y de la verificación SHA-256 en `card.toml`; si el release cambia o desaparece, la carga falla.
- Con CUDA y `stream=True` el backbone se transfiere desde RAM fijada, lo que introduce dependencia de memoria del host; la exportación ONNX/TensorRT exige `stream=False`.
- Riesgo de alucinación no aplica (modelo no generativo), pero sí existe riesgo de falsos positivos en recuperación por similitud visual en escenas repetitivas o cambios estacionales severos fuera de la distribución de GSV-Cities.
- El entrenamiento se hizo a 320x320 sobre GSV-Cities (imágenes de Google Street View en 40 ciudades); el rendimiento fuera de dominios similares a Google Street View no está medido en la ficha salvo St Lucia.
- La licencia MIT declarada en la ficha convive con una nota del autor en la cadena de evidencias que califica la licencia del código original como "research-use package"; conviene verificar el archivo LICENSE del repositorio original antes de uso comercial en producción.
- Los conjuntos de entrenamiento (LVD-142M y GSV-Cities) no se publican, lo que limita la reproducibilidad exacta del afino.
- Dependencia de CUDA y kernels propios para las cifras de latencia de la ficha; en CPU no hay datos de rendimiento publicados.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/boq
- Repositorio de la librería fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Repositorio original Bag-of-Queries: https://github.com/amaralibey/Bag-of-Queries (commit pinneado `1a4965ea7dfd`)
- Release de pesos v1.0: https://github.com/amaralibey/Bag-of-Queries/releases/tag/v1.0
- Checkpoint `dinov2_12288.pth`: https://github.com/amaralibey/Bag-of-Queries/releases/download/v1.0/dinov2_12288.pth
- `card.toml` con hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/retrieval/models/boq/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Archivo LICENSE original: https://github.com/amaralibey/Bag-of-Queries/blob/1a4965ea7dfd9bd0dd846adf7a0e430f68101d12/LICENSE
