# fastforks/alltracker

## Resumen

AllTracker es un modelo de seguimiento de puntos en vídeo (point tracking) desarrollado por Adam Harley y colaboradores, publicado en ICCV 2025. A diferencia de los enfoques de *tracking any point* que operan de forma online, AllTracker procesa el vídeo de manera offline y trata el seguimiento como un problema de flujo óptico de largo alcance: rastrea cada píxel de un fotograma de consulta a lo largo de toda la secuencia de vídeo.

La arquitectura combina un codificador ConvNeXt (que procesa cada fotograma a resolución 1/8), ventanas deslizantes de 16 fotogramas con paso 8 que refinan el flujo y la visibilidad de todos los píxeles ancla simultáneamente, una pirámide de correlación, bloques ConvNeXt 2D sobre el espacio y bloques 1D sobre el tiempo, y un *upsampling* convexo de factor 8. Las consultas puntuales leen directamente el resultado denso.

Este repositorio de Hugging Face (`fastforks/alltracker`) es una *model card* únicamente: no aloja pesos. La librería `fastforks` descarga los pesos originales de `aharley/alltracker` y los verifica mediante SHA-256. Existen dos variantes: `alltracker@1` y `alltracker-tiny@1`. El modelo base pertenece a Adam Harley y la integración está a cargo de fastforks. Su relevancia radica en ofrecer una alternativa de código abierto (MIT) para seguimiento denso de puntos con backends optimizados (`portable` y `kernels`) que aceleran la inferencia hasta 4,2x respecto al código original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (codificador CNN residual) + piramide de correlacion + ConvNeXt 2D espacial y 1D temporal + upsampling convexo 8x |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre fotogramas de video, ventanas de 16 fotogramas con paso 8; tamano de entrada H x W >= 32, multiple de 32) |
| Tipos de cuantizacion | No disponible (el benchmark reporta inferencia en fp16; fp32 en el codigo original) |
| Idiomas soportados | No disponible (tarea de vision, no de lenguaje) |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | `.pth` (PyTorch); no se alojan en este repo, se descargan de `aharley/alltracker` |

## Arquitectura y entrenamiento

AllTracker emplea una arquitectura de red convolucional (ConvNeXt) en lugar de transformers, disenada especificamente para el seguimiento denso de puntos como flujo optico de largo alcance. Un codificador ConvNeXt procesa cada fotograma a 1/8 de resolucion. Posteriormente, ventanas de 16 fotogramas con paso 8 refinan el flujo y la visibilidad de todos los pixeles ancla hacia todos los fotogramas de la ventana a la vez, utilizando una piramide de correlacion, bloques ConvNeXt 2D sobre el espacio y bloques 1D sobre el tiempo, y finalmente un upsampling convexo de factor 8. Las consultas puntuales `(t, x, y)` leen el resultado denso.

El entrenamiento se realizo en dos etapas segun el README original: etapa 1 sobre Kubric MOVi-F, y etapa 2 sobre una mezcla de datos de punto tracking (Kubric, PointOdyssey, Dynamic Replica y pistas derivadas de FlyingThings3D, Monkaa, Driving, SPRING) y datos de flujo optico (FlyingChairs, FlyingThings3D, Monkaa, Driving, AutoFlow, SPRING, VIPER, HD1K, KITTI, TartanAir). No se especifica si hubo RLHF o DPO (no aplica, es un modelo de vision). Se desconocen los hiperparametros y el numero exacto de tokens o fotogramas procesados durante el entrenamiento.

## Capacidades

- Seguimiento denso de puntos en video: rastrea cualquier pixel de un fotograma de consulta a lo largo de toda la secuencia.
- Salida de dos tensores: `tracks` (posicion de cada consulta en cada fotograma) y `visibility` (probabilidad de visibilidad).
- Funcionamiento offline: procesa la secuencia completa en lugar de online, lo que mejora el seguimiento de largo alcance.
- Manejo de multiples consultas puntuales simultaneas sobre un mismo video.
- Compatibilidad con dos backends: `portable` (PyTorch estandar) y `kernels` (kernels optimizados de `fastforks/kernel-libs`).
- Soporte de `torch.compile` y TensorRT (con limitaciones: TensorRT falla en ciertas entradas por un bucle dependiente de datos).
- Entrada flexible: cualquier tamano H x W >= 32, con relleno a multiplo de 32; probado hasta 3000x4000 en fp16 con 5,5 GiB de pico.
- Capacidad multilingue: no aplica (modelo de vision).
- Tool calling / agentes: no disponible.

## Casos de uso

- Seguimiento de objetos en video de vigilancia: el modelo puede rastrear puntos clave de vehiculos o personas a lo largo de secuencias largas gracias a su procesamiento offline con ventanas de 16 fotogramas y paso 8, ideal para analisis forense de grabaciones.
- Efectos visuales y rotoscopia: se pueden marcar puntos de interes en un fotograma y obtener su trayectoria en todos los fotogramas para guiar la composicion o el tracking de camara.
- Deporte y analisis biomecanico: seguimiento de articulaciones o puntos anatomicos a lo largo de un video para reconstruccion de movimiento, aprovechando la resolucion de trabajo hasta 3000x4000.
- Navegacion y robotica (estimacion de flujo): estimar el flujo denso entre fotogramas de una camara montada en un robot para percepcion del entorno, gracias a la salida densa y al backend `kernels` que reduce la latencia a 115 ms en 480x854.
- Reconstruccion 3D y estructura a partir del movimiento: usar las pistas de puntos de multiples fotogramas como correspondencias para alimentar un pipeline de SfM (structure from motion).
- Analisis de trafico y conteo de flujo: rastrear puntos sobre la superficie de vehiculos o en el asfalto para estimar velocidad y direccion mediante el flujo optico denso que produce el modelo.
- Investigacion en point tracking: servir como baseline reproducible (licencia MIT) para comparar metodos offline frente a online en TAP-Vid u otros benchmarks.

## Benchmarks y rendimiento

El README de fastforks incluye mediciones de velocidad y memoria en una RTX 5060 Ti 16 GB (sm_120) para entrada sintetica 480x854 y fp16:

| Modelo | Backend | Tiempo (ms) | Memoria pico asignada (MiB) | Memoria reservada (MiB) |
|---|---|---|---|---|
| `alltracker` | original | 485 | 2100 | 2318 |
| `alltracker` | portable | 399 | 853 | 956 |
| `alltracker` | kernels | 115 | 770 | 796 |
| `alltracker-tiny` | original | 424 | 1995 | 2200 |
| `alltracker-tiny` | portable | 338 | 816 | 976 |
| `alltracker-tiny` | kernels | 96.9 | 733 | 756 |

Aceleracion de `kernels`: 4,2x respecto al original y 3,5x respecto a `portable` para `alltracker`; 4,4x y 3,5x para `alltracker-tiny`.

Arranque y primera llamada:

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `alltracker` | 1,68 / 0,17 / 0,28 | 1,31 / 0,93 / 0,34 |
| `alltracker-tiny` | 1,22 / 0,15 / 0,25 | 1,40 / 0,78 / 0,32 |

`torch.compile` y TensorRT (480x854):

| Modelo | portable | compile | TensorRT (fp16) | kernels | Preparacion compile (s) | Preparacion ONNX+engine (s) |
|---|---|---|---|---|---|---|
| `alltracker` | 399 ms | 284 ms | 228 ms | 115 ms | 105 | 52,5 |
| `alltracker-tiny` | 338 ms | 229 ms | 168 ms | 96,9 ms | 103 | 51,2 |

TensorRT falla con entradas de tipo `16x256x256` porque `torch.export` se detiene en un bucle dependiente de datos (`queries[:, 0].long().unique().tolist()`, `GuardOnDataDependentSymNode`).

Respecto a precision en TAP-Vid: la model card solo indica el protocolo (query-first, fotogramas redimensionados a 256x256, una consulta por pista en su primer punto visible, seguimiento online) pero no se han incluido los valores numericos finales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp16 con entrada 480x854, pico asignado de 770-853 MiB (backend kernels o portable) y reservado de 796-976 MiB; en entrada maxima 3000x4000, pico asignado de 5,5 GiB y reservado de 5,9 GiB.
- GPU recomendadas: RTX 5060 Ti 16 GB es la GPU de referencia de los benchmarks; funciona en GPUs con al menos 6 GiB de VRAM para resoluciones altas y menos de 1 GiB para resoluciones bajas.
- Cabe en GPU consumer: si. RTX 3060/4060/5060 con 8 GB o superior admiten la resolucion maxima 3000x4000 en fp16; GPUs con 4 GB pueden trabajar con entradas moderadas.
- Opciones de despliegue: backend `portable` (PyTorch puro), backend `kernels` (kernels optimizados de `fastforks/kernel-libs`), `torch.compile` y TensorRT (con la limitacion de fallo en entradas con `torch.export` dependiente de datos). No se mencionan vLLM, llama.cpp ni Ollama (no aplica a un modelo de vision).
- Latencia estimada: 115 ms por ventana de inferencia en 480x854 con `kernels` (4,2x respecto al original de 485 ms) en RTX 5060 Ti; primera llamada de 0,32-0,34 s con `kernels`.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | Pesos disponibles | Rendimiento (480x854, RTX 5060 Ti) |
|---|---|---|---|---|---|
| AllTracker | Offline, ConvNeXt, point tracking denso | Ventanas de 16 fotogramas, paso 8 | MIT | Si (en `aharley/alltracker`) | 115 ms (`kernels`) |
| TAPNext | Online, point tracking | No disponible | No disponible | No disponible | No disponible |
| TAPIR (deepmind) | Online, point tracking | No disponible | No disponible | No disponible | No disponible |
| CoTracker (Meta) | Online, transformer | No disponible | No disponible | No disponible | No disponible |

Nota: la model card solo menciona TAPNext como referencia (protocolo query-first), sin datos numericos de comparativa; los modelos CoTracker y TAPIR se citan como alternativas conocidas de la misma tarea, pero sus especificaciones no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica "Tier: experimental". No se declara como listo para produccion.
- El repositorio no aloja pesos: la inferencia depende de descargar los ficheros `.pth` de `aharley/alltracker` y verificar el SHA-256; cualquier cambio en el repo original puede romper la integracion.
- TensorRT falla para entradas `16x256x256` por un bucle dependiente de datos (`queries[:, 0].long().unique().tolist()`), lo que limita el despliegue con ese backend a cierto tipo de entradas.
- La model card avisa de "research-use package; check them before any other use" en cadenas de codigo original, aunque la licencia declarada es MIT. Verificar antes de uso comercial.
- Datasets de entrenamiento: Kubric MOVi-F, PointOdyssey, Dynamic Replica, AutoFlow y VIPER aparecen sin entrada de dataset registrada ("unstated"); no hay confirmacion de sus licencias en esta ficha.
- No se dispone de valores numericos en TAP-Vid en la informacion proporcionada, por lo que no es posible verificar la precision en comparacion con alternativas.
- Modelo orientado a vision; no soporta texto, tool calling ni razonamiento simbolaico.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica (tarea de estimacion densa; el riesgo es de deriva en seguimiento de largo alcance, no documentado en la card).

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/alltracker
- Repo de pesos originales (Adam Harley): https://huggingface.co/aharley/alltracker
- Codigo original: https://github.com/aharley/alltracker (commit e7553135e7b3)
- Libreria de integracion fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernel-libs
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Configuracion de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/tracking/models/alltracker/card.toml
