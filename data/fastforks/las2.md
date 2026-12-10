# fastforks/las2

## Resumen

LiteAnyStereo V2 (LAS2) es un modelo de estereoscopia de visión por computador desarrollado por el autor tomtomtommi y redistribuido a través del repositorio `fastforks/las2`. Su tarea es el emparejamiento estéreo (stereo matching): recibe un par de imágenes izquierda/derecha rectificadas y produce un mapa de disparidad (disparity map) en píxeles para la vista izquierda. El pipeline declarado en Hugging Face es `depth-estimation` y el modelo se presenta como una solución de emparejamiento estéreo zero-shot eficiente.

La arquitectura combina características extraídas con FasterNet-T0, un volumen de correlación y una agregación de coste 2-D basada en FasterNet en las variantes S, M y L, mientras que la variante H emplea un volumen agrupado (group-wise) con actualización mediante GRU selectiva. Se distribuye en cuatro variantes (S, M, L, H) con distintos compromisos entre velocidad y precisión, todas bajo licencia MIT en lo que respecta a los pesos.

Es relevante porque ofrece inferencia estéreo zero-shot con requisitos de memoria moderados y soporte para resoluciones muy altas (probado hasta 3000x4000 píxeles), con varios backends de ejecución (`portable`, `kernels`) y optimizaciones mediante `torch.compile` y TensorRT. No obstante, el repositorio `fastforks/las2` es únicamente una model card: no aloja los pesos, que se descargan desde los repositorios del autor original y se verifican por SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FasterNet-T0 para extracción de características, volumen de correlación y agregación de coste 2-D con FasterNet (S/M/L); volumen group-wise con actualización GRU selectiva (H) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (código y pesos); datos de entrenamiento con términos no comerciales (FSD, Dynamic Replica) |
| Formato de pesos | `.pth` (PyTorch); exportación a ONNX y TensorRT documentada en benchmarks |
| Variantes | `las2-s`, `las2-m`, `las2-l`, `las2-h` |
| Tarea | Stereo matching / depth estimation (salida: disparity map) |
| Entrada | Par de imágenes izquierda/derecha rectificadas, cualquier H x W >= 32, con padding a múltiplo de 32 |
| Backends | `portable`, `kernels` |

## Arquitectura y entrenamiento

LiteAnyStereo V2 es un modelo de emparejamiento estéreo zero-shot. La extracción de características se realiza con FasterNet-T0, una red convolucional eficiente, sobre la que se construye un volumen de correlación. En las variantes S, M y L la agregación de coste se lleva a cabo con capas 2-D basadas en FasterNet, mientras que la variante H utiliza un volumen de correlación agrupado (group-wise) con una actualización iterativa mediante GRU selectiva. El modelo está pensado para generalizar a dominios no vistos (zero-shot) sin reentrenamiento específico por escena.

El entrenamiento se realizó sobre una mezcla de conjuntos de datos estéreo sintéticos que incluye FSD (NVIDIA) y Dynamic Replica. La model card advierte que estos conjuntos tienen términos de uso no comercial y que el repositorio no detalla la composición exacta ni los términos de los datos. No se documentan en la información disponible el número de tokens, el régimen de RLHF/DPO ni innovaciones como decodificación especulativa, ya que no es un modelo generativo de lenguaje. La innovación principal es la eficiencia computacional: uso de FasterNet para reducir coste, kernels CUDA propios y compatibilidad con `torch.compile` y TensorRT.

## Capacidades

- Estimación de disparidad estéreo a partir de un par de imágenes rectificadas izquierda/derecha.
- Funcionamiento zero-shot sobre dominios no vistos durante el entrenamiento.
- Soporte de resoluciones de entrada arbitrarias con H y W >= 32, con padding a múltiplo de 32.
- Cuatro variantes con distintos compromisos velocidad/precisión: S (la más rápida), M, L y H (la de mayor capacidad).
- Ejecución en fp32 (original) y fp16 (backends `portable` y `kernels`).
- Backend `kernels` con kernels CUDA optimizados que aceleran la inferencia entre 1,9x y 3,0x según variante y resolución.
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT para despliegue de baja latencia.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reconstrucción 3-D y mapas de profundidad: el modelo genera mapas de disparidad que, junto con los parámetros de calibración de la cámara estéreo, permiten obtener nubes de puntos y mapas de profundidad métricos para robótica o escaneo 3-D.
- Vehículos autónomos y ADAS: estimación de profundidad en tiempo real a partir de pares estéreo rectificados; la variante S o M con backend `kernels` ofrece latencias de 14-18 ms a 994x1482, adecuadas para bucles de percepción.
- Robótica móvil y drones: percepción de obstáculos y navegación con cámaras estéreo de bajo coste; el modelo cabe en GPUs de consumo y soporta resoluciones altas (hasta 3000x4000 probado).
- Inspección industrial y metrología: reconstrucción de superficies y medición de profundidad en entornos controlados donde se dispone de un par estéreo calibrado y rectificado.
- Realidad aumentada y captura volumétrica: generación de mapas de disparidad para superponer objetos virtuales con oclusión correcta o para reconstrucción de escenas.
- Procesamiento por lotes de imágenes de alta resolución: con 7,0-8,5 GiB de pico en fp16 a 3000x4000, es viable procesar pares de imágenes de gran formato en GPUs de 16 GB.
- Investigación en visión estéreo: como baseline zero-shot reproducible con pesos verificables por SHA-256 y comparativas de velocidad y memoria documentadas.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad y memoria, no de precisión (no se publican métricas como EPE o D1 en la información proporcionada).

### Tiempo y memoria en Middlebury 2014 half, 994x1482

| Modelo | Original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Memoria pico portable (MiB alloc/reserved) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|---|---|
| las2-h | 205 | 135 | – | – | – | – | – |
| las2-l | 154 | 90,8 | 80,3 | 29,9 | 2,7x | 1036 / 1098 | 397 / 600 |
| las2-m | 79,1 | 52,4 | 54,1 | 18,3 | 3,0x | 972 / 1026 | 329 / 572 |
| las2-s | 62,0 | 43,5 | – | – | – | – | – |

### Tiempo y memoria en datos sintéticos, 994x1482

| Modelo | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Memoria pico portable (MiB alloc/reserved) | Memoria pico kernels (MiB alloc/reserved) |
|---|---|---|---|---|---|
| las2-h | 113 | 53,6 | 2,1x | 1002 / 1046 | 872 / 960 |
| las2-l | 75,7 | 30,1 | 2,5x | 648 / 716 | 268 / 362 |
| las2-m | 37,1 | 18,1 | 2,1x | 584 / 664 | 235 / 336 |
| las2-s | 27,9 | 14,3 | 1,9x | 557 / 608 | 226 / 320 |

### torch.compile y TensorRT (994x1482, sintético)

| Modelo | Portable (ms) | torch.compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compilación en frío (s) | Construcción ONNX + engine (s) |
|---|---|---|---|---|---|---|
| las2-h | 113 | 75,0 | API pública no disponible | 53,6 | 37,5 | – |
| las2-l | 75,7 | 46,6 | 23,4 | 30,1 | 30,5 | 97,5 |
| las2-m | 37,1 | 28,6 | 13,2 | 18,1 | 24,0 | 98,3 |
| las2-s | 27,9 | 23,7 | 10,3 | 14,3 | 22,4 | 86,9 |

## Requisitos de hardware

- VRAM estimada: en fp16, entre 0,23 y 1,0 GiB de memoria pico asignada a 994x1482 según variante y backend; a 3000x4000, entre 7,0 y 8,5 GiB de pico asignado (11,7 GiB reservados en las2-h).
- GPU probadas por el autor: RTX 5060 Ti 16 GB (backend portable, fp16) a resoluciones de hasta 3000x4000.
- Cabe en GPUs de consumo con al menos 12-16 GB de VRAM para resoluciones altas; para resoluciones medias (994x1482) basta con GPUs de 4-8 GB.
- Opciones de despliegue: PyTorch nativo (backend `portable`), kernels CUDA propios (backend `kernels`), `torch.compile`, exportación a ONNX y TensorRT.
- Latencia: desde 10,3 ms (las2-s con TensorRT a 994x1482) hasta 205 ms (las2-h fp32 original a la misma resolución).
- Throughput: no documentado explícitamente; puede estimarse a partir de las latencias por par de imágenes.
- Tiempo de carga: 0,11-0,77 s según variante y backend; primera llamada entre 0,02 y 1,21 s.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de precisión ni de comparativas con otros modelos estéreo (como RAFT-Stereo, CREStereo o FoundationStereo), por lo que no es posible establecer una comparativa rigurosa de rendimiento. A continuación se comparan las propias variantes del modelo:

| Modelo | Parámetros | Contexto | Velocidad (994x1482, kernels) | Memoria pico (MiB) | Licencia |
|---|---|---|---|---|---|
| las2-s | no disponible | no aplica | 14,3 ms | 226 / 320 | MIT |
| las2-m | no disponible | no aplica | 18,1 ms | 235 / 336 | MIT |
| las2-l | no disponible | no aplica | 30,1 ms | 268 / 362 | MIT |
| las2-h | no disponible | no aplica | 53,6 ms | 872 / 960 | MIT |

## Limitaciones y advertencias

- Requiere pares de imágenes estéreo rectificadas; no funciona con imágenes no rectificadas ni con una sola vista.
- El repositorio `fastforks/las2` no aloja pesos: solo contiene la model card y los enlaces de descarga, que deben verificarse por SHA-256.
- Aunque los pesos son MIT, el entrenamiento incluye FSD (NVIDIA) y Dynamic Replica, cuyos términos de uso comercial para modelos entrenados son poco claros; la model card advierte que el estado comercial no depende de los datos de entrenamiento, pero conviene revisarlo antes de un uso comercial.
- No se publican métricas de precisión (EPE, D1, bad pixels) en la información disponible, lo que impide evaluar la calidad del mapa de disparidad frente a alternativas.
- Riesgo de degradación en dominios muy distintos a los sintéticos de entrenamiento, a pesar de la naturaleza zero-shot.
- La variante H no tiene backend `kernels` documentado en las tablas de Middlebury y su latencia es notablemente mayor.
- El modelo no ofrece capacidades de lenguaje, tool calling ni agentes; no debe confundirse con un LLM.
- La fecha de creación del repositorio (2026-10-28) es futura respecto a la fecha habitual de consulta; verificar la vigencia de los enlaces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/las2
- Repositorio del autor de los pesos: https://huggingface.co/tomtomtommi/LiteAnyStereoV2
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de LiteAnyStereo: https://github.com/TomTomTommi/LiteAnyStereo
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/las2/card.toml
- Evidencia de licencia: https://huggingface.co/tomtomtommi/LiteAnyStereoV2/blob/17788d91618646fa781a14462e2926a034b9f49d/README.md#L2
