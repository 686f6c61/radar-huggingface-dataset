# fastforks/las2

## Resumen

LiteAnyStereo V2 (LAS2) es una familia de modelos de estimación de disparidad estéreo (*stereo matching*) con enfoque *zero-shot*, desarrollada por el autor `TomTomTommi` y empaquetada en este repositorio por `fastforks`. El modelo recibe un par de imágenes izquierda/derecha rectificadas y produce un mapa de disparidad en píxeles para la vista izquierda, a partir del cual puede derivarse profundidad. Es relevante porque combina enfoque *zero-shot* (sin reentrenamiento por escena) con un coste computacional bajo y cuatro variantes de tamaño (`las2-s`, `las2-m`, `las2-l`, `las2-h`).

La arquitectura se apoya en características de FasterNet-T0, un volumen de correlación y agregación de coste 2D con FasterNet en las variantes S, M y L, mientras que la variante H usa un volumen agrupado (*group-wise*) con actualización mediante GRU selectiva. El repositorio `fastforks/las2` es únicamente una *model card*: no aloja pesos, sino que descarga los pesos de los autores y los verifica con SHA-256.

La ficha corresponde a un modelo de visión por computador, no a un modelo de lenguaje: no tiene parámetros de lenguaje, contexto de tokens ni capacidades de generación de texto. Los datos disponibles se centran en rendimiento, memoria, latencias y requisitos de tamaño de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de emparejamiento estéreo: características FasterNet-T0, volumen de correlación y agregación de coste 2D con FasterNet (S/M/L) o volumen group-wise con GRU selectiva (H) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada: par estéreo rectificado de cualquier H x W >= 32, con padding a múltiplo de 32) |
| Tipos de cuantizacion | no disponible (se reportan pruebas en fp16 y fp32; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | MIT (código y pesos según la model card; ver advertencias sobre datos de entrenamiento) |
| Formato de pesos | `.pth` (PyTorch), descargados desde el repositorio del autor `tomtomtommi/LiteAnyStereoV2` |
| Tarea | Stereo / depth-estimation (salida: mapa de disparidad) |
| Variantes | `las2-s@1`, `las2-m@1`, `las2-l@1`, `las2-h@1` |
| Backends | `portable`, `kernels` |
| Libreria / framework | `fastforks`, PyTorch, CUDA |
| Tamano de entrada | Cualquier H x W >= 32, con padding a múltiplo de 32; probado hasta 3000x4000 |

## Arquitectura y entrenamiento

LiteAnyStereo V2 extrae características con FasterNet-T0 y construye un volumen de correlación entre las dos vistas. En las variantes S, M y L la agregación de coste se realiza con módulos 2D basados en FasterNet; la variante H emplea un volumen agrupado con actualización mediante GRU selectiva. El resultado es un mapa de disparidad en píxeles para la vista izquierda. La entrada debe ser un par estéreo rectificado.

El modelo es *zero-shot* y se entrenó con una mezcla de datasets estéreo sintéticos que incluye FSD (NVIDIA) y Dynamic Replica. El repositorio no detalla la composición completa del dataset ni sus términos. No se documentan en la información disponible detalles sobre número de tokens, épocas, funciones de pérdida, RLHF/DPO ni técnicas de decodificación especulativa (no aplican a este tipo de modelo). El repositorio `fastforks/las2` actúa como *model card* y capa de descarga verificada por SHA-256, sin alojar los pesos.

## Capacidades

- Estimación de disparidad estéreo *zero-shot* a partir de un par de imágenes izquierda/derecha rectificadas.
- Salida de mapa de disparidad en píxeles para la vista izquierda, convertible en profundidad.
- Funcionamiento con entradas de tamaño arbitrario H x W >= 32 (padding a múltiplo de 32), probado hasta 3000x4000.
- Cuatro variantes de compromiso precisión/coste: S, M, L y H.
- Dos backends de ejecución: `portable` y `kernels` (este último con kernels optimizados para CUDA).
- Compatible con `torch.compile` y con exportación a ONNX/TensorRT (según las tablas de rendimiento).
- No dispone de generación de texto, razonamiento, código, tool calling, agentes, capacidades multilingües, visión general ni audio.

## Casos de uso

- Robótica móvil y navegación: estimar profundidad a partir de un par estéreo rectificado en tiempo real; con `las2-s` o `las2-m` y backend `kernels` se obtienen latencias de 8,5 a 10,9 ms a 994x1482, adecuadas para bucles de control.
- Vehículos autónomos o ADAS en prototipado: percepción de distancia con imágenes de alta resolución (hasta 3000x4000) usando `las2-l` o `las2-h` con memoria contenida (7,0–8,5 GiB pico en fp16).
- Inspección industrial y metrología 3D: reconstrucción de superficies a partir de pares estéreo calibrados, aprovechando el enfoque *zero-shot* para no reentrenar por pieza o escena.
- Realidad aumentada y captura volumétrica: generación de mapas de profundidad por fotograma en pipelines de vídeo, con variantes pequeñas para dispositivos con GPU modesta.
- Drones y sistemas embebidos con GPU: `las2-s` con backend `kernels` reduce el pico de memoria a unos 213 MiB asignados a 994x1482, lo que permite integrarlo en plataformas con VRAM limitada.
- Procesamiento por lotes en servidor: despliegue con exportación a ONNX/TensorRT para reducir latencia (por ejemplo, `las2-s` a 10,3 ms en TensorRT fp16 a 994x1482) en pipelines de análisis de imágenes.
- Investigación en visión estéreo: banco de pruebas reproducible con verificación SHA-256 de pesos y comparación de backends (`portable`, `kernels`, `torch.compile`, TensorRT).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (por ejemplo, métricas de error de disparidad sobre Middlebury o KITTI) en la información disponible. Sí se publican datos de latencia y memoria:

Estéreo, Middlebury 2014 half, 994x1482:

| Modelo | Tiempo fp32 original (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB, asig./res.) | Memoria pico kernels (MiB, asig./res.) |
|---|---|---|---|---|---|---|---|
| `las2-h` | 205 | 135 | – | – | – | – | – |
| `las2-l` | 154 | 90,8 | 80,3 | 29,9 | 3,0x | 1036 / 1098 | 397 / 600 |
| `las2-m` | 79,1 | 52,4 | 54,1 | 18,3 | 2,9x | 972 / 1026 | 329 / 572 |
| `las2-s` | 62,0 | 43,5 | – | – | – | – | – |

Estéreo sintético, 994x1482:

| Modelo | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|
| `las2-h` | 113 | 32,4 | 3,5x | 1002 / 1046 | 525 / 580 |
| `las2-l` | 75,8 | 20,2 | 3,8x | 637 / 674 | 290 / 362 |
| `las2-m` | 37,4 | 10,9 | 3,4x | 573 / 622 | 221 / 298 |
| `las2-s` | 27,9 | 8,51 | 3,3x | 557 / 606 | 213 / 282 |

`torch.compile` y TensorRT (994x1482):

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Preparación compile (s) | Construcción ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `las2-h` | 113 | 75,0 | no disponible (API pública no disponible) | 32,4 | 37,5 | – |
| `las2-l` | 75,8 | 46,6 | 23,4 | 20,2 | 30,5 | 97,5 |
| `las2-m` | 37,4 | 28,6 | 13,2 | 10,9 | 24,0 | 98,3 |
| `las2-s` | 27,9 | 23,7 | 10,3 | 8,51 | 22,4 | 86,9 |

Carga y primera llamada (375x1242): carga entre 0,11 y 0,61 s según variante y backend; primera llamada entre 0,02 y 1,21 s.

## Requisitos de hardware

- VRAM: probado en RTX 5060 Ti de 16 GB con fp16. A 994x1482, el pico asignado va de 213 a 525 MiB con backend `kernels` y de 557 a 1002 MiB con `portable`. A 3000x4000, el pico asignado es de 7,0 GiB (`las2-s`, `las2-m`, `las2-l`) y 8,5 GiB (`las2-h`), con reservado de hasta 11,7 GiB en `las2-h`.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; para el backend `kernels` se requiere compilación/instalación de kernels desde `fastforks/kernel-libs`. Los datos se midieron en RTX 5060 Ti 16 GB. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: sí, cabe en GPU de consumo con al menos 8 GB de VRAM para resoluciones medias (375x1242 a 994x1482); para 3000x4000 en `las2-h` se recomienda 16 GB.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), `torch.compile`, exportación a ONNX y TensorRT. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión estéreo).
- Latencia y throughput: a 994x1482, de 8,51 ms (`las2-s`, kernels) a 32,4 ms (`las2-h`, kernels); TensorRT fp16 entre 10,3 y 23,4 ms en las variantes documentadas. La construcción del motor TensorRT tarda entre 86,9 y 98,3 s.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables (por ejemplo, otras redes estéreo *zero-shot*) que permitan una comparativa cuantitativa. La única comparación interna disponible es entre las cuatro variantes de LiteAnyStereo V2:

| Variante | Arquitectura de agregación | Tiempo kernels 994x1482 (ms, Middlebury) | Memoria pico kernels (MiB, asig.) | Licencia |
|---|---|---|---|---|
| `las2-s` | FasterNet 2D | – (8,51 ms en sintético) | – (213 en sintético) | MIT |
| `las2-m` | FasterNet 2D | 18,3 | 329 | MIT |
| `las2-l` | FasterNet 2D | 29,9 | 397 | MIT |
| `las2-h` | Volumen group-wise + GRU selectiva | – (32,4 ms en sintético) | – (525 en sintético) | MIT |

## Limitaciones y advertencias

- Requiere pares estéreo rectificados; la entrada debe tener H y W >= 32 y se aplica padding a múltiplo de 32.
- Es un modelo *zero-shot* entrenado con datos sintéticos (incluye FSD y Dynamic Replica): puede degradarse en dominios reales no representados.
- Licencia de datos de entrenamiento: la model card advierte de que los términos de uso comercial de los modelos entrenados con FSD (NVIDIA) y Dynamic Replica son poco claros, ya que el repositorio no lista términos de datos. Aunque la licencia declarada del código y los pesos es MIT, conviene revisar esta cuestión antes de un uso comercial.
- Este repositorio no aloja pesos: depende de enlaces externos al repositorio del autor y de la verificación SHA-256 incluida en `card.toml`.
- `las2-h` carece de datos de rendimiento para los backends `portable` y `kernels` en Middlebury y de exportación pública a TensorRT.
- No hay datos de parámetros totales, cuantizaciones soportadas ni benchmarks de precisión (error de disparidad) en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de disparidades erróneas en oclusiones, superficies sin textura o pares mal calibrados; no se documentan métricas de error que permitan acotarlo.
- No se documentan sesgos ni cobertura de idiomas (no aplica).

## Enlaces

- Hugging Face (model card): https://huggingface.co/fastforks/las2
- Repositorio del autor con pesos: https://huggingface.co/tomtomtommi/LiteAnyStereoV2
- Licencia del autor (evidencia): https://huggingface.co/tomtomtommi/LiteAnyStereoV2/blob/17788d91618646fa781a14462e2926a034b9f49d/README.md#L2
- Código `fastforks`: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- `card.toml` con hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/las2/card.toml
- Código original de LiteAnyStereo: https://github.com/TomTomTommi/LiteAnyStereo (commit `8c97bd4c4da3`)
- Pesos `LAS2_H.pth`: https://huggingface.co/tomtomtommi/LiteAnyStereoV2/resolve/17788d91618646fa781a14462e2926a034b9f49d/LAS2_H.pth
- Pesos `LAS2_L.pth`: https://huggingface.co/tomtomtommi/LiteAnyStereoV2/resolve/17788d91618646fa781a14462e2926a034b9f49d/LAS2_L.pth
- Pesos `LAS2_M.pth`: https://huggingface.co/tomtomtommi/LiteAnyStereoV2/resolve/17788d91618646fa781a14462e2926a034b9f49d/LAS2_M.pth
- Pesos `LAS2_S.pth`: https://huggingface.co/tomtomtommi/LiteAnyStereoV2/resolve/17788d91618646fa781a14462e2926a034b9f49d/LAS2_S.pth
