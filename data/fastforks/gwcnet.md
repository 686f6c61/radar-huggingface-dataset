# fastforks/gwcnet

## Resumen

GwcNet es una red neuronal para estimación de disparidad estéreo (stereo matching) publicada originalmente por Guo et al. en 2019. Dado un par de imágenes rectificadas izquierda/derecha, produce un mapa de disparidad en píxeles de la vista izquierda, lo que permite reconstruir profundidad. La innovación central es el uso de un volumen de coste 3D construido mediante correlación por grupos (group-wise correlation), procesado por apilamientos de hourglasses 3D y una regresión final mediante soft-argmin con disparidad máxima de 192 píxeles.

El repositorio `fastforks/gwcnet` no contiene pesos: es una model card que documenta cómo el framework fastforks descarga los checkpoints originales de los autores, verifica su integridad mediante SHA-256 y los ejecuta a través de dos backends (`portable` y `kernels`). Se ofrecen dos variantes entrenadas en Freiburg SceneFlow: `gwcnet-g-sceneflow` y `gwcnet-gc-sceneflow`, esta última con mayor precisión pero también mayor coste computacional.

La relevancia actual reside en que fastforks proporciona una implementación optimizada (kernels CUDA propios) que reduce el tiempo de inferencia hasta 1,5 veces respecto al código original y recorta el pico de memoria de aproximadamente 5 GiB a unos 1,8 GiB en resoluciones de 994x1482, lo que facilita su uso en GPUs de consumo. El modelo está pensado para investigación y aplicaciones de visión por computador que requieran profundidad densa a partir de estéreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con volumen de coste 3D por correlación por grupos (group-wise correlation), hourglasses 3D apilados y soft-argmin |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp16 (portable y kernels); fp32 en el código original; TensorRT fp16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Código MIT; pesos sin licencia separada declarada por los autores ("see-model-card"); uso comercial permitido según la model card (MIT asumido del código) |
| Formato de pesos | Checkpoints `.ckpt` originales de los autores (no alojados en el repo); descarga vía fastforks |
| Disparidad máxima | 192 píxeles |
| Backends | `portable`, `kernels` |
| Salida | Mapa de disparidad (píxeles, vista izquierda) |

## Arquitectura y entrenamiento

GwcNet emplea una arquitectura de matching estéreo en dos etapas. Primero, una red de extracción de características compartida procesa ambas imágenes y genera mapas de features. A continuación, se construye un volumen de coste 3D mediante correlación por grupos: las features se dividen en grupos y se calcula la correlación entre left y right por grupo, apilando los resultados en un tensor 3D. Este volumen se refina con una pila de hourglasses 3D (convoluciones 3D) que regulariza el coste, y finalmente una capa soft-argmin regresiona la disparidad de forma diferenciable, limitada a un máximo de 192 píxeles.

El entrenamiento se realizó sobre el dataset Freiburg SceneFlow, compuesto por las escenas sintéticas FlyingThings3D, Driving y Monkaa. No se dispone de información sobre el número exacto de tokens (no aplica) ni sobre el uso de RLHF/DPO (no aplica a un modelo de visión). La innovación técnica destacable es la correlación por grupos, que reduce el coste computacional frente a la concatenación completa de features y mejora la precisión en regiones con textura repetitiva. La implementación de fastforks añade kernels CUDA optimizados y soporte para `torch.compile` y TensorRT.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad (a partir de la disparidad) para reconstrucción 3D.
- Procesamiento de imágenes de cualquier resolución H x W >= 32, con padding a múltiplo de 32.
- Inferencia en fp16 con los backends `portable` y `kernels`, y en fp32 con el código original.
- Soporte de `torch.compile` y exportación a ONNX/TensorRT para aceleración.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general (solo estéreo), audio ni otras modalidades.

## Casos de uso

- **Reconstrucción 3D y mapas de profundidad**: a partir de un par estéreo calibrado y rectificado, el modelo genera un mapa de disparidad que, combinado con los parámetros de la cámara, permite obtener nubes de puntos 3D para modelado de escenas, realidad aumentada o robótica.
- **Navegación de robots móviles**: un robot con cámara estéreo puede usar GwcNet para estimar obstáculos y distancias en tiempo real; con el backend `kernels` a 480x640 se obtienen unos 51 ms por frame, adecuado para control reactivo.
- **Vehículos autónomos y ADAS**: percepción de profundidad en sistemas de asistencia a la conducción que ya dispongan de cámaras estéreo; la ventana de disparidad de 192 píxeles cubre rangos de profundidad típicos en escenas de tráfico.
- **Drones y fotogrametría**: generación de mapas de profundidad densos a partir de pares estéreo aéreos para reconstrucción de terreno; el modelo admite resoluciones de hasta 12 MP (3000x4000) en modo `portable`.
- **Inspección industrial y metrología**: medición de distancias y volúmenes mediante estéreo en líneas de producción, donde la precisión subpíxel (EPE ~1,8 en ETH3D) es suficiente para tareas de control de calidad.
- **Investigación en visión por computador**: reproducción de resultados de GwcNet con una implementación optimizada que reduce el pico de memoria a ~1,8 GiB, facilitando experimentos en GPUs de consumo como la RTX 5060 Ti.
- **Generación de datasets sintéticos de profundidad**: uso del modelo para etiquetar pares estéreo en pipelines de aumento de datos o preentrenamiento de otros modelos de profundidad.

## Benchmarks y rendimiento

Resultados de precisión en datasets públicos (proporcionados en la model card):

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `gwcnet-gc-sceneflow` | ETH3D two-view train, bad > 1 px % / EPE | 10,97 / 1,794 | 10,97 / 1,794 | 10,95 / 1,787 | 10,97 / 1,794 | 10,96 / 1,793 |
| `gwcnet-gc-sceneflow` | Middlebury 2014 trainingH, bad > 2 px % / EPE | 25,63 / 6,967 | 25,63 / 6,970 | 25,61 / 6,968 | no disponible | no disponible |

Rendimiento y memoria en Middlebury 2014 half (994x1482), RTX 5060 Ti 16 GB:

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB, alloc/reserved) | Memoria pico kernels (MiB, alloc/reserved) |
|---|---|---|---|---|---|---|---|
| `gwcnet-g-sceneflow` | 604 | 352 | 344 | 238 | 1,5x | 2081 / 2402 | 1799 / 2102 |
| `gwcnet-gc-sceneflow` | 632 | 365 | 353 | 257 | 1,4x | 2082 / 2402 | 1768 / 1962 |

Rendimiento a resoluciones fijas (tiempo ms / memoria pico alloc / reserved en MiB):

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP 3000x4000 |
|---|---|---|---|---|---|
| `gwcnet-g-sceneflow` | portable | 69,2 / 418 / 586 | 219,1 / 1254 / 1776 | 502,0 / 2764 / 3874 | 2911,8 / 13647 / 15104 |
| `gwcnet-g-sceneflow` | kernels | 50,9 / 393 / 526 | 156,0 / 1112 / 1590 | 358,5 / 2412 / 3464 | OOM |
| `gwcnet-gc-sceneflow` | portable | 71,2 / 418 / 442 | 224,5 / 1255 / 1688 | 514,1 / 2766 / 3680 | 2981,7 / 13924 / 14002 |
| `gwcnet-gc-sceneflow` | kernels | 54,9 / 394 / 468 | 167,5 / 1114 / 1534 | 385,9 / 2415 / 3300 | OOM |

## Requisitos de hardware

- **VRAM estimada**: en 994x1482, el pico de memoria es de aproximadamente 1,8 GiB con el backend `kernels` y unos 2,1 GiB con `portable`. A 1080x1920, el pico ronda los 2,4-2,8 GiB. A 12 MP (3000x4000), el modo `portable` requiere unos 13,6 GiB y el modo `kernels` produce OOM en una GPU de 16 GB.
- **GPU recomendadas**: RTX 5060 Ti 16 GB (probada), RTX 4090, A100, H100. Para resoluciones altas (12 MP) se necesita al menos 16 GB de VRAM en modo `portable`.
- **¿Cabe en GPU de consumo?**: sí, en GPUs con 8 GB o más para resoluciones de hasta 1080x1920; para 12 MP se requieren 16 GB.
- **Opciones de despliegue**: fastforks (backends `portable` y `kernels`), `torch.compile`, TensorRT (fp16), exportación ONNX. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de visión).
- **Latencia y throughput**: a 480x640, 50,9 ms (kernels) y 69,2 ms (portable) para `gwcnet-g-sceneflow`; a 994x1482, 238 ms (kernels) y 344 ms (portable). El tiempo de carga es de 0,14-0,80 s y la primera llamada de 0,24-0,47 s según backend y variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión (ETH3D EPE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GwcNet (este repo) | no disponible | cualquier HxW >= 32 | 1,793 (kernels) | MIT (código); pesos sin licencia separada | Hugging Face (model card), pesos vía enlaces de autores |
| PSMNet | no disponible | imágenes estéreo | no disponible en la información | MIT | Repositorio original |
| RAFT-Stereo | no disponible | imágenes estéreo | no disponible en la información | BSD-3-Clause | Repositorio original |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada; la comparativa se limita a características generales y debe verificarse con las fuentes originales.

## Limitaciones y advertencias

- **Sesgos y dominio**: entrenado exclusivamente en SceneFlow (sintético); el rendimiento en escenas reales puede degradarse, como muestran los resultados en Middlebury (bad > 2 px del 25,6 %).
- **Riesgo de alucinación**: no aplica en el sentido de texto, pero puede generar disparidades erróneas en regiones oclusivas, sin textura o con reflejos, produciendo mapas de profundidad incorrectos.
- **Limitaciones de contexto/idioma**: no es un modelo de lenguaje; no procesa texto ni idiomas. La entrada debe ser un par estéreo rectificado; no maneja imágenes no rectificadas sin preprocesado.
- **Restricciones de licencia**: el código es MIT, pero los autores no declaran una licencia separada para los pesos; la model card asume MIT para los pesos y permite uso comercial, pero conviene verificar la evidencia enlazada antes de producción.
- **Caveats para producción**: el backend `kernels` produce OOM a 12 MP en 16 GB; el modo `portable` es más lento. La precisión depende de la calibración y rectificación de la cámara. El repositorio no aloja los pesos, por lo que la disponibilidad depende de los enlaces externos de los autores.

## Enlaces

- [Hugging Face: fastforks/gwcnet](https://huggingface.co/fastforks/gwcnet)
- [Código de fastforks](https://github.com/kleinicke/fastforks)
- [Kernels de fastforks](https://huggingface.co/fastforks/kernels)
- [Código original de GwcNet](https://github.com/xy-guo/GwcNet) (commit `0987074f48b0`)
- [Evidencia de licencia (README original)](https://github.com/xy-guo/GwcNet/blob/0987074f48b098c6e975a58ca5aacf233b0fb0eb/README.md#L27)
- [Benchmarks de fastforks](https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md)
- [Pesos `gwcnet-g-sceneflow`](https://drive.usercontent.google.com/download?export=download&confirm=t&id=1qiOTocPfLaK9effrLmBadqNtBKT4QX4S)
- [Pesos `gwcnet-gc-sceneflow`](https://drive.usercontent.google.com/download?export=download&confirm=t&id=1qiOTocPfLaK9effrLmBadqNtBKT4QX4S)
