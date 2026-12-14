# fastforks/boq

## Resumen

BoQ (Bag-of-Queries) es un modelo de reconocimiento visual de lugares (visual place recognition, VPR) presentado por Ali-bey, Chaib-draa y Giguère en CVPR 2024. La implementación aquí descrita es la integración de `fastforks`, un paquete de inferencia que no aloja pesos propios: descarga los pesos originales del repositorio de los autores (Bag-of-Queries) y los verifica mediante SHA-256. El modelo parte de un backbone DINOv2 ViT-B/14 preentrenado en LVD-142M, cuyos dos últimos bloques se ajustan finos junto con el agregador sobre GSV-Cities.

El problema que resuelve es la recuperación de imágenes a gran escala para localización: dada una imagen de consulta, produce un descriptor global unitario de 12288 dimensiones que permite encontrar la imagen de base de datos más parecida mediante similitud coseno. Es relevante porque combina un backbone fuerte (DINOv2) con un agregador basado en queries aprendidas que supera a los descriptores globales clásicos en el protocolo estándar de VPR (recall a 25 m).

La integración de `fastforks` añade dos backends de ejecución (`portable` y `kernels`) con kernels CUDA optimizados, soporte de `torch.compile` y TensorRT, y utilidades de recuperación top-k en GPU. El modelo es de tipo experimental dentro del ecosistema fastforks, con licencia MIT tanto en código como en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-B/14 (últimos dos bloques ajustados) + agregador Bag-of-Queries (convolución 3x3, dos capas de transformer encoder, 2 conjuntos de 64 queries con cross-attention) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp32 y fp16 (soportados por los backends); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de imagen, sin procesamiento de texto) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | `.pth` (PyTorch); exportación a ONNX y TensorRT documentada |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Bag-of-Queries: un backbone DINOv2 ViT-B/14 extrae características de parches de la imagen; estas se proyectan mediante una convolución 3x3 y se refinan con dos capas de transformer encoder. La lectura final se realiza con dos conjuntos de 64 queries aprendidas mediante cross-attention, cuya salida se proyecta a un descriptor global de 12288 dimensiones con norma L2 unitaria. Solo los dos últimos bloques del backbone y el agregador se entrenan; el resto de DINOv2 permanece congelado.

El entrenamiento del agregador y del ajuste fino se realiza sobre GSV-Cities (imágenes de Google Street View de 62 000 lugares en 40 ciudades) a resolución 320 x 320. El backbone DINOv2 se preentrenó originalmente sobre LVD-142M, un conjunto curado de imágenes web no publicado. La model card no detalla el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de recuperación visual).

La integración de `fastforks` incorpora innovaciones de despliegue: kernels CUDA propios que aceleran la inferencia 2,6x frente al código original en fp32 y 2,0x frente al backend portable; staging del backbone desde RAM host fijada (`stream=True`) para reducir el uso de VRAM; y exportación a ONNX/TensorRT con paridad numérica verificada (diferencia máxima de 1e-05 en CPU fp32 y error medio <= 2,6 % en GPU fp16).

## Capacidades

- Extracción de descriptores globales de imagen: genera un vector `[D]` de 12288 dimensiones con norma L2 unitaria por cada imagen RGB de entrada.
- Recuperación de imágenes: `fastforks.retrieval.top_k` y `pairs` calculan los vecinos más cercanos por similitud coseno directamente en GPU.
- Reconocimiento visual de lugares: diseñado específicamente para el protocolo VPR (recall a 25 m sobre posiciones UTM).
- Entrada de tamaño variable: acepta cualquier imagen con H x W >= 32, rellenada a múltiplo de 32; probado hasta 3000x4000 con 0,6 GiB de pico en RTX 5060 Ti 16 GB.
- Dos backends de ejecución: `portable` (PyTorch puro) y `kernels` (kernels CUDA optimizados), seleccionables automáticamente según mediciones registradas.
- Exportación y compilación: soporte de `torch.compile` y TensorRT (fp16), con requisito de `stream=False` para exportar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola pasada.

## Casos de uso

- Localización de vehículos autónomos y robots: el modelo genera un descriptor por imagen de cámara y lo compara contra una base de datos de lugares georreferenciados; el recall@1 del 99,86 % en St Lucia lo hace adecuado para re-localización tras pérdida de GPS.
- Sistemas de navegación en interiores y exteriores: con descriptores de 12288 dimensiones y búsqueda top-k en GPU, se puede construir un índice de lugares y resolver consultas en milisegundos (2,84 ms por imagen en el backend `kernels`).
- Detección de cambios y monitorización de infraestructuras: comparar imágenes de la misma ubicación tomadas en fechas distintas para identificar alteraciones, usando la similitud coseno entre descriptores.
- Realidad aumentada y anclaje visual: identificar el lugar exacto donde se encuentra el usuario para superponer contenido, gracias a la invariancia del descriptor global ante cambios de punto de vista moderados.
- Búsqueda visual inversa a escala: indexar catálogos de imágenes (inmuebles, patrimonio, turismo) y recuperar la más similar a una consulta con un pipeline de extracción + top-k en GPU.
- Moderación y deduplicación de imágenes: detectar imágenes duplicadas o casi duplicadas en grandes repositorios mediante umbrales de similitud sobre el descriptor unitario.
- Investigación en VPR: servir como baseline reproducible (paridad verificada con el código original) para comparar agregadores y backbones en el protocolo estándar de 25 m.

## Benchmarks y rendimiento

Precisión en el conjunto público St Lucia (protocolo VPR, recall@1 / @5 % a 25 m):

| Variante | Consultas | Original fp32 | Original fp16 | Portable | Kernels |
|---|---|---|---|---|---|
| `boq-dinov2` | Todas (1464) vs 1549 imágenes | 99,86 / 100,00 | no disponible | 99,86 / 100,00 | 99,86 / 100,00 |
| `boq-dinov2` | Cada 5.ª (293) vs 1549 imágenes | 99,66 / 100,00 | 99,66 / 100,00 | 99,66 / 100,00 | 99,66 / 100,00 |

Rendimiento de recuperación (entrada sintética 480x640, RTX 5060 Ti 16 GB):

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | vs portable |
|---|---|---|---|---|---|---|
| `boq-dinov2` | – | 7,44 | 5,73 | 2,84 | 2,6x | 2,0x |

Memoria pico (MiB, asignada / reservada): original 231 / 256; portable 231 / 254; kernels 227 / 256.

Arranque y primera llamada (s): carga original 1,22; portable 0,24; kernels 1,09. Primera llamada: original 0,04; portable 0,23; kernels 0,13.

`torch.compile` y TensorRT (480x640): portable 5,73 ms; compile 3,89 ms; TensorRT fp16 2,73 ms; kernels 2,84 ms. Preparación: compile 11,8 s en frío; build ONNX + engine 46,4 s. Memoria pico: portable 231 / 254; compile 269 / 274; kernels 227 / 256; TensorRT 426 / 434 MiB.

Paridad numérica con el código original: CPU fp32, diferencia máxima <= 1e-05; GPU fp16 (portable y kernels), error medio <= 2,6 % y p99 <= 8,6 % del valor mediano de referencia.

## Requisitos de hardware

- VRAM estimada: 0,6 GiB de pico asignado para una imagen de 3000x4000 en fp16 con el backend portable (RTX 5060 Ti 16 GB); 231 MiB para 480x640.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; las mediciones se realizaron en RTX 5060 Ti 16 GB (sm_120). Para el backend `kernels` se requieren kernels CUDA compilados para la arquitectura objetivo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre para las resoluciones probadas.
- Opciones de despliegue: paquete `fastforks` (backends `portable` y `kernels`), `torch.compile`, exportación a ONNX y TensorRT fp16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: 2,84 ms por imagen a 480x640 con `kernels`; 2,73 ms con TensorRT fp16; 5,73 ms con portable. La carga del modelo tarda entre 0,24 s (portable) y 1,22 s (original).
- El modo `stream=True` en CUDA hace staging del backbone desde RAM host fijada, lo que reduce la VRAM a costa de latencia; el agregador permanece en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Descriptor | Contexto/entrada | Recall@1 St Lucia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BoQ (`boq-dinov2`) | DINOv2 ViT-B/14 + Bag-of-Queries | 12288-d, L2 unitario | H x W >= 32, múltiplo de 32 | 99,86 % | MIT | Pesos en GitHub de los autores; integración en fastforks |
| DINOv2 ViT-B/14 (base) | ViT-B/14 | 768-d (CLS) | 518x518 típico | no disponible en esta ficha | Apache 2.0 (según DINOv2) | Hugging Face / repositorio Meta |
| NetVLAD (clásico) | CNN + NetVLAD | 4096-d típico | fija | no disponible en esta ficha | varía según implementación | múltiples repositorios |
| CosPlace | CNN + FC | 512-d típico | fija | no disponible en esta ficha | MIT (según repositorio) | GitHub de los autores |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de recall de BoQ corresponden al protocolo de 25 m sobre St Lucia y no son directamente trasladables a otros conjuntos.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento sobre GSV-Cities (imágenes de Google Street View de 40 ciudades) puede introducir sesgo hacia escenas urbanas y condiciones de iluminación y clima típicas de esas capturas; el rendimiento en entornos rurales, interiores o nocturnos no está documentado.
- Riesgo de degradación, no de alucinación: al ser un modelo de recuperación, no genera texto; el riesgo es recuperar una imagen incorrecta cuando la similitud coseno es alta entre lugares visualmente parecidos.
- Limitaciones de entrada: la resolución se rellena a múltiplo de 32 y el modelo se entrenó a 320x320; resoluciones muy superiores no están validadas más allá de la prueba de memoria a 3000x4000.
- Restricciones de licencia: código y pesos son MIT según la model card, lo que permite uso comercial; no obstante, el backbone DINOv2 subyacente y los datos de entrenamiento (LVD-142M no publicado, GSV-Cities) pueden tener condiciones propias que conviene revisar antes de un despliegue comercial.
- `stream=True` no es compatible con la exportación (requiere `stream=False`).
- El repositorio de Hugging Face es solo una model card: no contiene pesos; la descarga depende de enlaces externos de GitHub y de la verificación SHA-256.
- Precisión fp16: aunque la paridad es buena (error medio <= 2,6 %), para aplicaciones que requieran exactitud numérica estricta conviene usar fp32 en CPU (diferencia máxima 1e-05).
- Estado experimental: la model card clasifica el modelo como tier experimental dentro de fastforks, con 16 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/boq
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original Bag-of-Queries (commit `1a4965ea7dfd`): https://github.com/amaralibey/Bag-of-Queries
- Pesos originales (`dinov2_12288.pth`, release v1.0): https://github.com/amaralibey/Bag-of-Queries/releases/download/v1.0/dinov2_12288.pth
- Release v1.0: https://github.com/amaralibey/Bag-of-Queries/releases/tag/v1.0
- Licencia del código original: https://github.com/amaralibey/Bag-of-Queries/blob/1a4965ea7dfd9bd0dd846adf7a0e430f68101d12/LICENSE
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de modelo en fastforks (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/retrieval/models/boq/card.toml
