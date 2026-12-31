# fastforks/tapir

## Resumen

TAPIR (Tracking Any Point In a video, Doersch, Yang, Vecerik et al., Google DeepMind 2023) y su variante BootsTAPIR (Doersch et al. 2024) son modelos de seguimiento de puntos en vídeo: dada una secuencia de fotogramas y una serie de puntos de consulta `(t, x, y)`, devuelven la posición de cada punto en todos los fotogramas y la probabilidad de que sea visible en cada uno. Esta ficha corresponde al repositorio `fastforks/tapir`, publicado por el proyecto fastforks el 15 de noviembre de 2026, que actúa únicamente como model card: no aloja pesos, sino que enlaza los checkpoints originales de Google DeepMind y los verifica mediante SHA-256.

El modelo tiene relevancia práctica por dos motivos. Primero, el repositorio documenta una integración con dos backends de ejecución (`portable` y `kernels`) que aceleran la inferencia hasta 3,8x frente al código original y reducen la memoria pico en un 15-20 % aproximadamente, lo que facilita el despliegue en GPU de consumo. Segundo, incluye mediciones reproducibles de latencia, memoria y precisión (protocolo TAP-Vid DAVIS) sobre una RTX 5060 Ti de 16 GB, con datos comparativos frente a torch.compile y TensorRT.

Arquitectura: un codificador ResNet procesa cada fotograma a 256 x 256; para cada fotograma se calcula un cost volume frente a las características del punto de consulta que produce la posición inicial, la visibilidad y la incertidumbre, y después cuatro refinamientos de estilo PIPs (correlaciones locales y un mezclador MLP con convoluciones depthwise sobre los fotogramas de cada trayectoria) corrigen la trayectoria completa a la vez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vídeo tipo TAPIR: codificador ResNet por fotograma, cost volume por fotograma, cuatro refinamientos estilo PIPs con correlaciones locales y MLP mixer con convoluciones depthwise sobre fotogramas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); procesa vídeo completo offline con fotogramas de 256 x 256 y entrada de cualquier H x W >= 32, ajustada a múltiplo de 32 |
| Tipos de cuantizacion | fp16 y fp32 (no se documentan cuantizaciones int8/int4) |
| Idiomas soportados | no disponible (tarea de visión por computador, sin componente lingüístico) |
| Licencia | Apache-2.0 (código y pesos según la model card; se registran también las cadenas de licencia del código original, paquete de uso de investigación) |
| Formato de pesos | checkpoints PyTorch `.pt` del autor: `bootstapir_checkpoint_v2.pt` (SHA-256 prefijo `8493c7a69e02`) y `tapir_checkpoint_panning.pt` (SHA-256 prefijo `628611c656b3`) |
| Libreria | `fastforks` |
| Pipeline | keypoint-detection |
| Salidas | `tracks`, `visibility` |
| Backends | `portable`, `kernels` |

## Arquitectura y entrenamiento

El modelo sigue el diseño TAPIR de Google DeepMind. Un codificador ResNet extrae características de cada fotograma (256 x 256); sobre ellas se construye un cost volume contra las características del punto de consulta que produce la posición inicial, la visibilidad y una estimación de incertidumbre. A continuación, cuatro etapas de refinamiento estilo PIPs, con correlaciones locales y un mezclador MLP implementado con convoluciones depthwise sobre los fotogramas de cada trayectoria, corrigen la trayectoria completa de forma conjunta. El resultado es un seguimiento offline sobre todo el vídeo, con posición y probabilidad de visibilidad por punto y fotograma.

En cuanto a datos, TAPIR se entrenó con secuencias sintéticas Kubric MOVi-E (variante de panning, `tapir_checkpoint_panning.pt`). BootsTAPIR es la misma red entrenada adicionalmente con autoentrenamiento BootsTAP sobre aproximadamente 15 millones de clips de vídeo real no etiquetados, que no se han publicado. La model card no detalla número total de tokens, composición del dataset ni si hubo RLHF o DPO (no aplica en esta tarea). No se documentan innovaciones adicionales como decodificación especulativa o attention linear.

## Capacidades

- Seguimiento de puntos arbitrarios ("tracking any point") en vídeo: recibe fotogramas en orden y consultas `(t, x, y)` y devuelve la trayectoria de cada punto en todos los fotogramas.
- Estimación de visibilidad: probabilidad de que cada punto sea visible en cada fotograma, útil para gestionar oclusiones.
- Seguimiento offline sobre el vídeo completo (no online), lo que permite refinar la trayectoria de forma global.
- Entrada de tamaño variable: cualquier H x W >= 32 ajustado a múltiplo de 32; probado hasta 3000 x 4000.
- Ejecución en dos backends: `portable` y `kernels` (con kernels propios publicados en `fastforks/kernel-libs`).
- Soporte de fp16 y fp32, además de `torch.compile` y exportación a ONNX/TensorRT.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, generación de texto ni capacidades multilingües: es un modelo exclusivamente de visión por computador.

## Casos de uso

- Seguimiento de objetos en vídeo de vigilancia: se marcan puntos de interés en un fotograma inicial y el modelo mantiene su trayectoria a lo largo de la secuencia, con visibilidad por fotograma para detectar oclusiones.
- Análisis deportivo: seguimiento de puntos anatómicos (articulaciones, pies, cabeza) de jugadores a lo largo de un partido para calcular trayectorias, velocidades o poses.
- Rotoscopia y efectos visuales: seguir puntos de control sobre un actor o un objeto para alimentar un pipeline de composición o de estabilización de plano.
- Robótica y manipulación: seguimiento de puntos clave en vídeo de cámara para estimar el movimiento de pinzas u objetos durante una tarea, aprovechando la salida de visibilidad para descartar oclusiones.
- Análisis de vídeo biológico o microscopía: seguimiento de partículas, células o puntos marcados a lo largo de secuencias, con la precisión documentada en el protocolo TAP-Vid.
- Prototipado en GPU de consumo: con ~500 MiB de memoria pico en resolución 480 x 854 y 48,7-69,6 ms por clip en el backend `kernels` sobre una RTX 5060 Ti, permite integrar el seguimiento en herramientas locales de edición o anotación.
- Anotación automática de datasets: generar trayectorias pseudo-etiquetadas sobre vídeo no etiquetado para entrenar o validar otros modelos de seguimiento.

## Benchmarks y rendimiento

Precisión en TAP-Vid DAVIS (protocolo query-first, fotogramas redimensionados a 256 x 256, métricas AJ / delta_avg / OA en %):

| Variante | Dataset | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|---|
| `bootstapir` | TAP-Vid DAVIS (cada 3er vídeo), AJ / delta_avg / OA | 65,49 / 76,75 / 92,56 | 65,53 / 76,72 / 92,55 | 65,56 / 76,78 / 92,44 | 65,49 / 76,76 / 92,58 | 65,54 / 76,74 / 92,58 |
| `bootstapir` | TAP-Vid DAVIS (completo), AJ / delta_avg / OA | 62,27 / 74,62 / 89,67 | no disponible | 62,29 / (resto no disponible en la información suministrada) | no disponible | no disponible |

Velocidad y memoria en seguimiento sintético 480 x 854 (rtx 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original (ms) | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleración kernels vs original | Memoria pico original (MiB alloc/reserv) | Memoria pico portable | Memoria pico kernels |
|---|---|---|---|---|---|---|---|
| `bootstapir` | 243 | 226 | 69,6 | 3,5x | 639 / 774 | 499 / 578 | 435 / 498 |
| `tapir` | 187 | 175 | 48,7 | 3,8x | 498 / 574 | 454 / 518 | 390 / 458 |

Arranque y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `bootstapir` | 0,60 | 0,30 | 0,28 | 0,90 | 0,72 | 0,30 |
| `tapir` | 0,35 | 0,17 | 0,28 | 0,83 | 0,75 | 0,29 |

Comparativa `torch.compile` y TensorRT (480 x 854):

| Modelo | Tiempo portable | Tiempo compile | Tiempo TensorRT (fp16) | Tiempo kernels | Preparación compile (primera llamada en frío) | Preparación ONNX + engine | Pico MiB portable | Pico compile | Pico kernels | Pico TensorRT (engine + torch) |
|---|---|---|---|---|---|---|---|---|---|---|
| `bootstapir` | 226 ms | 183 ms | 99,4 ms (24 fotogramas con 256 consultas) | 69,6 ms | 207 s | 248 s | 499 / 578 | 758 / 832 | 435 / 498 | 905 / 908 |
| `tapir` | 175 ms | 131 ms | 75,1 ms (24 fotogramas con 256 consultas) | 48,7 ms | 169 s | 209 s | 454 / 518 | 630 / 752 | 390 / 458 | 655 / 658 |

Entrada de tamaño máximo probado (portable, fp16, RTX 5060 Ti 16 GB):

| Modelo | Resolución | Memoria pico allocated | Memoria pico reserved |
|---|---|---|---|
| `bootstapir` | 3000 x 4000 | 5,6 GiB | 6,1 GiB |
| `tapir` | 3000 x 4000 | 5,5 GiB | 6,0 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 500 MiB de memoria pico (asignada) en 480 x 854 con `bootstapir` en el backend `kernels` (578 MiB en `portable`); unos 458 MiB con `tapir`. En 3000 x 4000, entre 5,5 y 6,1 GiB.
- GPU recomendadas: los datos se han medido en una RTX 5060 Ti de 16 GB (sm_120); no se documentan pruebas en A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo: sí, con aproximadamente 0,5 GiB en resolución 480 x 854 y 5,5-6,1 GiB en 3000 x 4000 (probado en RTX 5060 Ti 16 GB).
- Opciones de despliegue: backend `portable` de fastforks, backend `kernels` de fastforks, `torch.compile` (183 ms y 131 ms frente a 226 y 175 ms en portable) y exportación a ONNX + TensorRT (99,4 ms y 75,1 ms). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión).
- Latencia y throughput estimados: con `kernels`, 69,6 ms por clip en `bootstapir` y 48,7 ms en `tapir` (480 x 854); con TensorRT, 99,4 ms y 75,1 ms; la preparación de compile y ONNX/engine tarda entre 169 y 248 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Seguimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bootstapir@1` (fastforks) | no disponible | cualquier H x W >= 32, múltiplo de 32; probado hasta 3000 x 4000 | tracking any point sobre vídeo completo | Apache-2.0 (pesos del autor) | pesos en storage.googleapis.com/dm-tapnet; model card en fastforks/tapir |
| `tapir@1` (fastforks) | no disponible | igual que el anterior | tracking any point sobre vídeo completo | Apache-2.0 (pesos del autor) | pesos en storage.googleapis.com/dm-tapnet; model card en fastforks/tapir |
| TAPIR original (google-deepmind/tapnet) | no disponible | fotogramas 256 x 256 | tracking any point | paquete de investigación del código original | github.com/google-deepmind/tapnet |
| BootsTAPIR original (google-deepmind/tapnet) | no disponible | fotogramas 256 x 256 | tracking any point | paquete de investigación del código original | github.com/google-deepmind/tapnet |

El resto de modelos citados en el protocolo de evaluación (TAPNext, Track-On, AllTracker, LocoTrack) aparecen en la model card como referencias de protocolo, no como alternativas con datos de comparativa directa en la información suministrada; no se dispone de sus métricas.

## Limitaciones y advertencias

- El repositorio `fastforks/tapir` no aloja pesos: solo contiene la model card y la descarga de los checkpoints originales con verificación SHA-256. Sin acceso a los enlaces externos de Google Cloud, no hay modelo ejecutable.
- La model card indica que el código original es un paquete de uso de investigación y recomienda revisar las cadenas de licencia antes de cualquier otro uso, aunque el código y los pesos se etiquetan como Apache-2.0.
- El modelo es de visión: no procesa texto ni idiomas, no tiene ventana de contexto lingüística y no dispone de tool calling ni razonamiento multi-paso.
- Seguimiento offline sobre el vídeo completo: no es un tracker en tiempo real por fotograma y no puede aplicarse a streaming sin rehacer el clip.
- Los benchmarks de velocidad se han medido en una única GPU (RTX 5060 Ti 16 GB, sm_120); no hay datos de rendimiento en A100, H100 u otras GPU de centro de datos.
- Los datos de precisión completos de TAP-Vid DAVIS solo están documentados parcialmente en la información disponible (por ejemplo, la fila de `bootstapir` en el dataset completo aparece truncada).
- Los datos de entrenamiento de BootsTAPIR (unos 15 millones de clips de vídeo real no etiquetados) no se han publicado, lo que dificulta auditar sesgos o composición del dataset.
- No se documentan tareas de visión general (detección, segmentación, VQA); el modelo está restringido a seguimiento de puntos y salida de visibilidad.
- La precisión del modelo se ha evaluado a resolución 256 x 256, por lo que el rendimiento real en resoluciones muy altas (p. ej. 3000 x 4000) no está documentado.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/tapir
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de Google DeepMind (tapnet, commit `ceedd60bb9f6`): https://github.com/google-deepmind/tapnet
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de descripción del modelo (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/tracking/models/tapir/card.toml
- Pesos `bootstapir_checkpoint_v2.pt`: https://storage.googleapis.com/dm-tapnet/bootstap/bootstapir_checkpoint_v2.pt
- Pesos `tapir_checkpoint_panning.pt`: https://storage.googleapis.com/dm-tapnet/tapir_checkpoint_panning.pt
- Licencia y aviso del proyecto original: https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md#license-and-disclaimer
