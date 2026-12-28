# fastforks/tapnext

## Resumen

TAPNext es un modelo de seguimiento de puntos arbitrarios en video (tracking any point) desarrollado por Google DeepMind y publicado en 2025. Su propuesta central es tratar el seguimiento como predicción del siguiente token: en lugar de plantear una tarea de regresión sobre coordenadas, el modelo clasifica sobre una rejilla de 512 bins con un soft-argmax ventaneado, lo que simplifica el objetivo de entrenamiento y estabiliza el tracking.

La arquitectura es TRecViT-B (12 bloques), donde cada bloque combina una recurrencia lineal con compuertas sobre el tiempo para cada token y una capa ViT entre los tokens de un fotograma. Opera de forma online (cada fotograma solo ve el pasado), procesa parches de 8 x 8 sobre fotogramas de 256 x 256 y añade un token por cada punto consultado, devolviendo posición y visibilidad por fotograma.

Este repositorio de Hugging Face (`fastforks/tapnext`) es únicamente una model card sin pesos: `fastforks` descarga los pesos originales desde los enlaces del autor y los valida con SHA-256. Su interés para desarrolladores está en la integración práctica: se documentan variantes (`tapnext` y `tapnext-pp`), tiempos de carga, memoria pico, kernels optimizados y comparativas de precisión frente al código original en los mismos checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TRecViT-B (12 bloques): recurrencia lineal con compuertas sobre el tiempo por token + capa ViT entre tokens de un fotograma |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana temporal online: cada fotograma solo ve el pasado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión por computador, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | autor: `.npz` (`tapnext`) y `.pt` (`tapnext-pp`); el repo no aloja pesos, los descarga y valida por SHA-256 |

## Arquitectura y entrenamiento

TAPNext usa un backbone TRecViT-B de 12 bloques. Cada bloque aplica una recurrencia lineal con compuertas sobre la dimensión temporal a cada token y, a continuación, una capa de tipo ViT entre los tokens pertenecientes a un mismo fotograma. La entrada son parches de 8 x 8 provenientes de fotogramas de 256 x 256, más un token adicional por cada punto consultado en forma `(t, x, y)`. La salida por fotograma es la posición del punto (clasificación en 512 bins con soft-argmax ventaneado) y una probabilidad de visibilidad. La inferencia es online, de modo que cada fotograma se predice usando únicamente información pasada.

El entrenamiento parte de secuencias sintéticas Kubric MOVi-F y se afina con autoentrenamiento BootsTAP sobre videos reales sin etiquetar (no publicados). La variante `tapnext-pp` se afina adicionalmente con PointOdyssey y Kubric-1024 (secuencias sintéticas de 1024 fotogramas). El repositorio `fastforks` no redistribuye datos de entrenamiento ni pone a disposición pesos propios; solo documenta y orquesta la descarga de los pesos originales.

## Capacidades

- Seguimiento de puntos arbitrarios en video (`tracking any point`) a partir de consultas `(t, x, y)`.
- Salida de trayectorias (`tracks`) y probabilidad de visibilidad/oclusión por fotograma.
- Inferencia online: no requiere el clip completo para predecir un fotograma.
- Entrada de tamaño flexible: cualquier `H x W >= 32` con padding a múltiplo de 32.
- Dos variantes: `tapnext@1` (checkpoint base) y `tapnext-pp@1` (afinada con PointOdyssey y Kubric-1024).
- Soporte de backends `portable` y `kernels`, además de `torch.compile` y TensorRT (fp16).
- Sin capacidades de generación de texto, razonamiento, código, matemáticas ni tool calling.

## Casos de uso

- Seguimiento de objetos en video de vigilancia: se lanzan puntos de consulta sobre un vehículo o persona y TAPNext devuelve trayectorias y visibilidad fotograma a fotograma en modo online, lo que permite procesar streams sin cargar clips completos.
- Rotoscopia y edición postproducción: la predicción por punto con probabilidad de oclusión ayuda a guiar máscaras y a mantener el seguimiento cuando un objeto sale y vuelve a entrar en plano.
- Análisis biomecánico y deportivo: seguimiento de articulaciones o marcas corporales sobre video de 480 x 854 para medir desplazamientos; la inferencia en 242 ms por escena (backend `kernels`, RTX 5060 Ti) permite análisis offline razonablemente ágil.
- Automatización de robótica basada en visión: el modelo puede seguir puntos de referencia sobre objetos manipulados, con visibilidad como señal de pérdida de contacto o de oclusión, integrándose en un bucle de percepción online.
- Etiquetado asistido de datasets de video: propagar anotaciones de keypoints desde unos pocos fotogramas anotados al resto del clip, reduciendo el coste de anotación manual.
- Efectos visuales y seguimiento de elementos gráficos: fijar puntos de referencia sobre superficies para componer capas 2D/3D en video, usando el apoyo nativo a resoluciones hasta 3000 x 4000 documentado en la model card.
- Evaluación experimental de investigación: reproducción de la tarea TAP-Vid con protocolo documentado y comparación cuantitativa frente al código original en `fp32`/`fp16`, `torch.compile` o TensorRT.

## Benchmarks y rendimiento

Precisión en TAP-Vid DAVIS (protocolo query-first, AJ / delta_avg / OA %) y latencia medida en RTX 5060 Ti 16 GB (sm_120), con el protocolo documentado en el repo `fastforks`.

| Variante | Dataset / protocolo | original fp32 | original fp16 | portable | kernels | TensorRT |
|---|---|---|---|---|---|---|
| `tapnext` | TAP-Vid DAVIS (query first, cada 3er video) | 71.01 / 82.01 / 95.18 | 71.02 / 82.02 / 95.19 | 71.02 / 82.02 / 95.19 | 71.05 / 82.03 / 95.19 | no disponible |
| `tapnext` | TAP-Vid DAVIS (query first, recortes 480 x 854) | 66.55 / 79.48 / 92.16 | 66.55 / 79.49 / 92.17 | no disponible | no disponible | no disponible |

Rendimiento en seguimiento sintético a 480 x 854:

| Modelo | Tiempo original (ms) | portable (ms) | kernels (ms) | Aceleración `kernels` vs original | Memoria pico portable (MiB, alloc/reserved) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| `tapnext` | 909 | 519 | 242 | 3.8x | 1028 / 1072 | 772 / 794 |
| `tapnext-pp` | 1493 | 519 | 242 | 6.2x | 1028 / 1072 | 772 / 794 |

Tiempos de carga y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `tapnext` | 16.92 | 0.87 | 0.96 | 2.17 | 0.71 | 0.34 |
| `tapnext-pp` | 4.83 | 0.44 | 0.69 | 1.80 | 0.70 | 0.31 |

Comparativa `torch.compile` y TensorRT a 480 x 854:

| Modelo | portable | compile | TensorRT (fp16) | kernels | preparación compile (cold) | preparación ONNX + engine |
|---|---|---|---|---|---|---|
| `tapnext` | 519 ms | 398 ms | 251 ms (24 fotogramas, 256 consultas) | 242 ms | 40.5 s | 3056 s |
| `tapnext-pp` | 519 ms | 395 ms | 251 ms (24 fotogramas, 256 consultas) | 242 ms | 34.1 s | 2960 s |

## Requisitos de hardware

- Memoria pico documentada en RTX 5060 Ti 16 GB: 1028 MiB asignados / 1072 MiB reservados en el backend `portable`; 772 / 794 MiB en `kernels`; 1164 / 1272 MiB con `torch.compile`; 1025 / 1028 MiB con TensorRT (engine + torch).
- Entrada de referencia: 480 x 854 con 24 fotogramas y 256 consultas. Probado en `portable`, fp16, con entradas de hasta 3000 x 4000 (4.3 GiB pico asignado, 4.5 GiB reservados) en RTX 5060 Ti 16 GB.
- Cabe en GPU de consumo: la model card reporta ejecuciones en RTX 5060 Ti 16 GB; no se documentan requisitos para otras GPU concretas.
- Opciones de despliegue: backends `portable` y `kernels`, además de `torch.compile` y exportación ONNX + TensorRT (fp16).
- Latencia: 242 ms por llamada con `kernels`, 251 ms con TensorRT, 398 ms con `torch.compile` y 519 ms con `portable` a 480 x 854 (24 fotogramas, 256 consultas).
- Tiempos de preparación elevados: 34-40 s para `torch.compile` y ~3000 s para construir el engine de TensorRT, ambos a ejecutar una sola vez.
- Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto / ventana | AJ en TAP-Vid DAVIS (query first) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TAPNext (`tapnext`) | Tracking any point online | no disponible | Online, solo pasado | 71.02 (portable, cada 3er video) | Apache-2.0 | Pesos en `storage.googleapis.com` (no en este repo) |
| TAPNext++ (`tapnext-pp`) | Tracking any point online, afinado | no disponible | Online, solo pasado | no disponible en la model card | Apache-2.0 | Pesos en `storage.googleapis.com` (no en este repo) |
| TAPIR | Tracking any point | no disponible | Clip completo | no disponible en la model card (citado en el protocolo) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| AllTracker | Tracking any point | no disponible | Clip completo | no disponible en la model card (citado en el protocolo) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| LocoTrack | Tracking any point | no disponible | Clip completo | no disponible en la model card (citado en el protocolo) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Track-On | Tracking any point | no disponible | Online | no disponible en la model card (citado en el protocolo) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se han publicado en la informacion disponible resultados numéricos comparativos frente a TAPIR, AllTracker, LocoTrack ni Track-On; solo se citan como líneas base del protocolo de evaluación.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos: cualquier uso real exige descargar los archivos del autor y verificar los SHA-256 completos definidos en `card.toml`.
- La model card original es un paquete de uso de investigación; el autor recomienda revisar sus términos antes de otros usos, pese a la licencia Apache-2.0 en los checkpoints y en el código.
- Los datos de entrenamiento combinan secuencias sintéticas (Kubric MOVi-F, PointOdyssey, Kubric-1024) y videos reales sin etiquetar no publicados, por lo que no es posible auditar completamente el dominio de entrenamiento ni sesgos asociados.
- Riesgo de deriva y error acumulado en secuencias muy largas: el modo online usa solo el pasado, sin corrección futura como en los métodos offline del protocolo (TAPIR, AllTracker, LocoTrack).
- La precisión cae en recortes de mayor resolución: en TAP-Vid DAVIS con clips 480 x 854 pero entrada redimensionada a 256 x 256, el AJ baja de 71.02 a 66.55 respecto a la evaluación en resolución original.
- No dispone de evaluaciones publicadas en cinematografía real con oclusiones largas ni en dominios específicos (radiología, satélite, microscopía) dentro de la información facilitada.
- La preparación de TensorRT ronda los 3000 s; si el despliegue exige arranques frecuentes, esta opción puede no ser práctica pese a su latencia menor.
- El rendimiento reportado está medido en una única GPU (RTX 5060 Ti 16 GB, sm_120); no hay datos publicados para A100, H100 u otros aceleradores.
- Idiomas e impacto multilingüe no aplican: es un modelo de visión, no de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/tapnext
- Repositorio `fastforks` (código): https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- `card.toml` con los SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/tracking/models/tapnext/card.toml
- Metodología y hardware de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Código original de TAPNet (Google DeepMind, commit `ceedd60bb9f6`): https://github.com/google-deepmind/tapnet
- Licencia y disclaimer del código original: https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md#license-and-disclaimer
- Pesos `tapnext@1`: https://storage.googleapis.com/dm-tapnet/tapnext/bootstapnext_ckpt.npz
- Pesos `tapnext-pp@1`: https://storage.googleapis.com/dm-tapnet/tapnextpp/tapnextpp_ckpt.pt
