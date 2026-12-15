# fastforks/alltracker

## Resumen

AllTracker es un modelo de seguimiento de puntos en vídeo (point tracking) desarrollado por Harley et al. y presentado en ICCV 2025. Su tarea es el seguimiento de cada píxel de un fotograma de consulta a lo largo de un vídeo completo, funcionando como un flujo óptico de largo alcance. El modelo recibe un vídeo (secuencia de fotogramas) junto con puntos de consulta `(t, x, y)` y devuelve la posición de cada punto en todos los fotogramas, además de la probabilidad de visibilidad en cada uno.

La arquitectura emplea un codificador ConvNeXt (en la variante tiny, una CNN residual) que codifica cada fotograma a 1/8 de resolución. Ventanas de 16 fotogramas con paso 8 refinan el flujo y la visibilidad de todos los píxeles ancla frente a todos los fotogramas de la ventana simultáneamente, mediante una pirámide de correlación, bloques ConvNeXt 2D sobre el espacio y bloques 1D sobre el tiempo, y un sobremuestreo convexo 8x. Las consultas de puntos leen el resultado denso.

Este repositorio de `fastforks` es únicamente una model card: no aloja pesos. `fastforks` descarga los pesos de los autores y los verifica contra hashes SHA-256. Existen dos variantes: `alltracker@1` y `alltracker-tiny@1`, ambas con licencia MIT y uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (codificador CNN residual) + piramide de correlacion + bloques ConvNeXt 2D espaciales y 1D temporales + sobremuestreo convexo 8x |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de 16 fotogramas con paso 8; entrada de cualquier H x W >= 32, rellenada a multiplo de 32) |
| Tipos de cuantizacion | fp16 y fp32 (según la documentacion de benchmarks); no se documentan cuantizaciones de menor precision |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT (codigo y pesos; uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch), alojados en el repositorio de los autores `aharley/alltracker` |

## Arquitectura y entrenamiento

AllTracker sigue un diseno de seguimiento denso offline. Un ConvNeXt codifica cada fotograma a 1/8 de resolucion. Sobre ventanas de 16 fotogramas con paso 8, el modelo refina el flujo y la visibilidad de todos los pixeles ancla frente a todos los fotogramas de la ventana a la vez, usando una piramide de correlacion, bloques ConvNeXt 2D sobre el espacio y bloques 1D sobre el tiempo, y finalmente un sobremuestreo convexo 8x. Las consultas de puntos leen el resultado denso para producir las trayectorias y la visibilidad.

El entrenamiento se realizo en dos etapas según el README original: la etapa 1 sobre Kubric MOVi-F, y la etapa 2 sobre una mezcla de datos de seguimiento de puntos (Kubric, PointOdyssey, Dynamic Replica y trayectorias derivadas de FlyingThings3D, Monkaa, Driving y SPRING) y datos de flujo optico (FlyingChairs, FlyingThings3D, Monkaa, Driving, AutoFlow, SPRING, VIPER, HD1K, KITTI y TartanAir). No se documenta el numero total de tokens ni si hubo RLHF o DPO (no aplica a un modelo de vision). La innovacion principal es el procesamiento offline de largo alcance que trata el seguimiento como flujo optico denso de largo recorrido.

## Capacidades

- Seguimiento de puntos en video (point tracking) de largo alcance sobre todos los pixeles de un fotograma de consulta.
- Seguimiento de cualquier punto (tracking-any-point) mediante consultas `(t, x, y)`.
- Salida de trayectorias (`tracks`) y probabilidad de visibilidad (`visibility`) por punto y fotograma.
- Procesamiento offline de clips completos (no solo online).
- Entrada de video de cualquier resolucion H x W >= 32 (rellenada a multiplo de 32); probado hasta 3000x4000 en fp16.
- Backends de ejecucion: `portable` y `kernels` (kernel optimizados para CUDA).
- No es un modelo linguistico: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Seguimiento de objetos en video de vigilancia: el modelo puede rastrear puntos concretos (vehiculos, personas) a lo largo de clips largos gracias a su procesamiento offline de largo alcance, devolviendo trayectorias y visibilidad por fotograma.
- Efectos visuales y rotoscopia asistida: dado un punto de consulta en un fotograma, AllTracker propaga su posicion por todo el plano para guiar mascaras o seguimiento de rasgos, con la ventaja de procesar el clip completo de una vez.
- Analisis de movimiento en deporte: seguimiento de puntos anatomicos o del balon a lo largo de una secuencia para extraer trayectorias y metricas de desplazamiento, usando las consultas `(t, x, y)` sobre fotogramas clave.
- Robotica y percepcion: seguimiento de puntos de referencia en secuencias de camara para estimacion de movimiento o correspondencia entre fotogramas, aprovechando la salida de visibilidad para descartar oclusiones.
- Anotacion de datasets de video: generacion automatica de trayectorias pseudo-etiquetadas para entrenar otros modelos de seguimiento o deteccion, reduciendo el etiquetado manual.
- Investigacion en flujo optico: uso como referencia de flujo denso de largo alcance en benchmarks (TAP-Vid, DAVIS), con salida densa legible por consultas de puntos.
- Aceleracion en produccion con el backend `kernels`: en GPUs consumer (probado en RTX 5060 Ti 16 GB) el backend `kernels` reduce el tiempo de 485 ms a 213 ms en clips sinteticos de 480x854, adecuado para pipelines de procesamiento por lotes.

## Benchmarks y rendimiento

Datos de velocidad y memoria publicados en la model card (RTX 5060 Ti 16 GB, sm_120, fp16):

| Modelo | Entrada | Tiempo original | Tiempo portable | Tiempo kernels | Aceleracion kernels vs original | Memoria pico portable (MiB, alloc/reserved) |
|---|---|---|---|---|---|---|
| `alltracker` | 480x854 sintetico | 485 ms | 385 ms | 213 ms | 2.3x | 885 / 998 |
| `alltracker-tiny` | 480x854 sintetico | 424 ms | 330 ms | 217 ms | 2.0x | 919 / 1178 |

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `alltracker` | 1.68 / 0.89 / 0.26 | 1.31 / 2.08 / 0.49 |
| `alltracker-tiny` | 1.22 / 0.06 / 0.96 | 1.40 / 0.73 / 0.54 |

Datos de `torch.compile` y TensorRT:

| Modelo | Entrada | portable | compile | kernels | Preparacion compile (primera llamada en frio) |
|---|---|---|---|---|---|
| `alltracker` | 480x854 | 385 ms | 284 ms | 213 ms | 105 s |
| `alltracker-tiny` | 480x854 | 330 ms | 229 ms | 217 ms | 103 s |

TensorRT: la API publica no esta disponible para 480x854; para 16x256x256 falla porque `torch.export` se detiene en un bucle dependiente de datos. No se han publicado resultados de benchmarks de precision (AJ, delta_avg, occlusion accuracy) completos en la informacion disponible; la model card menciona el protocolo TAP-Vid y DAVIS pero el texto esta truncado.

## Requisitos de hardware

- Memoria pico en inferencia (fp16, RTX 5060 Ti 16 GB): 885 MiB asignados / 998 MiB reservados para `alltracker` en 480x854; 919 / 1178 MiB para `alltracker-tiny`. Con `torch.compile`: 1273 / 1358 MiB (`alltracker`) y 1198 / 1338 MiB (`alltracker-tiny`).
- Entrada grande: probado hasta 3000x4000 en fp16 con 5.5 GiB pico asignados y 5.9 GiB reservados, tanto para `alltracker` como para `alltracker-tiny`.
- Cabe en GPU consumer: si, probado en RTX 5060 Ti 16 GB. No se documentan requisitos minimos de VRAM para resoluciones menores.
- Opciones de despliegue: backends `portable` y `kernels` de `fastforks`; `torch.compile`; TensorRT no operativo en los casos probados (API publica no disponible o fallo de `torch.export`).
- Latencia y throughput: 213 ms (kernels) o 385 ms (portable) por clip sintetico de 480x854; no se documenta throughput en clips por segundo.
- Entorno: CUDA y PyTorch; el modelo base es `aharley/alltracker`.

## Comparativa con modelos similares

La model card menciona en el protocolo de evaluacion los modelos TAPNext, Track-On, TAPIR y LocoTrack como comparables de la tarea de point tracking. No se dispone de sus especificaciones (parametros, contexto, licencia) en la informacion proporcionada.

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| AllTracker (`alltracker@1`) | no disponible | ventanas de 16 fotogramas, paso 8 | MIT | pesos en `aharley/alltracker` |
| AllTracker tiny (`alltracker-tiny@1`) | no disponible | ventanas de 16 fotogramas, paso 8 | MIT | pesos en `aharley/alltracker` |
| TAPNext | no disponible | no disponible | no disponible | no disponible |
| Track-On | no disponible | no disponible | no disponible | no disponible |
| TAPIR | no disponible | no disponible | no disponible | no disponible |
| LocoTrack | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio `fastforks/alltracker` no aloja pesos: solo contiene la model card. Es necesario descargar los pesos del repositorio de los autores (`aharley/alltracker`) y verificar los SHA-256.
- La model card original se describe como paquete de uso en investigacion; aunque la licencia declarada es MIT y permite uso comercial, conviene revisar las cadenas de licencia del codigo original antes de otros usos.
- Los datos de entrenamiento incluyen varios datasets (Kubric, PointOdyssey, Dynamic Replica, AutoFlow, VIPER, entre otros) sin entrada de licencia documentada en la ficha ("unstated"); revisar sus terminos para uso comercial.
- TensorRT no funciona en los casos probados: API publica no disponible en 480x854 y fallo de `torch.export` en 16x256x256 por un bucle dependiente de datos.
- No se documentan resultados completos de precision (AJ, delta_avg, occlusion accuracy) en la informacion disponible; la evaluacion mencionada esta truncada.
- Modelo de vision: no tiene capacidades linguisticas, de generacion de texto ni de tool calling.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica en el sentido linguistico), pero la precision del seguimiento en oclusiones depende de la salida de visibilidad.
- Requiere CUDA y PyTorch; no se documentan backends CPU ni ONNX operativos.

## Enlaces

- Repositorio Hugging Face (model card): https://huggingface.co/fastforks/alltracker
- Pesos de los autores: https://huggingface.co/aharley/alltracker
- Codigo de `fastforks`: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de AllTracker: https://github.com/aharley/alltracker
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/tracking/models/alltracker/card.toml
- Peso `alltracker.pth`: https://huggingface.co/aharley/alltracker/resolve/c8ba31225828cab9ec512d0627f0f826e641a877/alltracker.pth
- Peso `alltracker_tiny.pth`: https://huggingface.co/aharley/alltracker/resolve/c8ba31225828cab9ec512d0627f0f826e641a877/alltracker_tiny.pth
