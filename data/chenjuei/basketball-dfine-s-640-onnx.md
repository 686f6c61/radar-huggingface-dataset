# ChenJuei/basketball-dfine-s-640-onnx

## Resumen

`basketball-dfine-s-640-onnx` es un modelo de deteccion de objetos basado en D-FINE-Small, ajustado por el usuario ChenJuei sobre escenas de baloncesto en pista cubierta y exportado a ONNX con pesos en FP16. Detecta tres clases: balon (`ball`), aro (`rim`) y persona (`person`), con entrada RGB de 640x640 y salida de hasta 300 detecciones con cajas normalizadas y logits por clase.

El modelo parte de la arquitectura D-FINE-Small (una variante de detector transformer con distribucion de refinamiento de cajas) preentrenada en COCO (`ustc-community/dfine-small-coco`) y se ajusta con 697 fotogramas de pista cubierta deduplicados mediante `dHash` de 256 bits, con sobremuestreo de balones en posesion y negativos duros sin balon. El resultado es un ONNX de 20,06 MiB, pensado para despliegue en GPU de consumo con 6 GB de VRAM, CPU y entornos web mediante `onnxruntime` y `onnxruntime-web`, sin dependencias AGPL.

Su relevancia practica radica en que ofrece un detector especifico de dominio para analitica deportiva de baloncesto con un punto de operacion documentado (AP@50 de 0,662 para el balon en un conjunto de prueba interno de 115 fotogramas de seis pabellones no vistos) y una latencia de aproximadamente 29,1 ms por fotograma en una RTX 2060, lo que permite procesamiento en tiempo real a 30 FPS en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-Small (detector transformer con refinamiento de cajas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640 RGB) |
| Tipos de cuantizacion | FP16 en almacenamiento de pesos, FP32 en entrada/salida |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`dfine-s-ball-fp16.onnx`, 20,06 MiB) |

Especificaciones adicionales de inferencia:

| Parametro | Valor |
|---|---|
| Resolucion de entrada | 640 x 640 RGB, escala `[0, 1]`, formato NCHW, `float32` |
| Salidas | `logits` `(1, 300, 3)` con clases `0: ball`, `1: rim`, `2: person`; `pred_boxes` `(1, 300, 4)` en `cx, cy, w, h` normalizados |
| Latencia de inferencia | ~29,1 ms/fotograma en NVIDIA RTX 2060 (6 GB, `CUDAExecutionProvider`) |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo emplea D-FINE-Small, un detector de objetos de la familia D-FINE que refina las cajas mediante distribuciones de probabilidad y un mecanismo de atencion sobre caracteristicas de imagen. La entrada es una imagen RGB de 640x640 normalizada a `[0, 1]` en formato NCHW y `float32`; la salida son 300 propuestas con logits por clase y cajas normalizadas en formato centro-ancho-alto. Los pesos se exportan a ONNX con almacenamiento en FP16 y entrada/salida en FP32, con una perdida de cuantizacion descrita por el autor como despreciable.

El ajuste fino se realizo sobre 697 fotogramas de baloncesto en pista cubierta, deduplicados con `dHash` perceptual de 256 bits, con sobremuestreo de balones en posesion y negativos duros sin balon. Incorpora datos abiertos CC-BY 4.0 de deteccion de pista de baloncesto multi-cancha, incluido `kenantabak/evren-basketball-court-5class-detection-tr`. El entrenamiento se llevo a cabo en una unica RTX 2060 de 6 GB de VRAM. No se especifican en la informacion disponible el numero de tokens, el esquema de aumentos, la funcion de perdida exacta ni si hubo fases de RLHF o DPO (no aplicables en un detector de vision).

## Capacidades

- Deteccion de objetos en imagenes de baloncesto en pista cubierta para tres clases: balon, aro y persona.
- Salida de hasta 300 detecciones por imagen con puntuacion por clase y cajas normalizadas `cx, cy, w, h`.
- Inferencia en tiempo real: ~29,1 ms por fotograma en RTX 2060, compatible con flujos de video a 30 FPS.
- Despliegue en GPU de consumo (6 GB de VRAM), CPU y entornos web mediante `onnxruntime` y `onnxruntime-web`.
- Integracion en pipelines de vision por computador con OpenCV y NumPy, segun el ejemplo de la model card.
- Uso mediante linea de comandos con `infer_onnx.py` sobre videos (`--source match.mp4`, `--conf 0.45`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, vision generativa ni audio.

## Casos de uso

- Analitica de partidos en pista cubierta: el modelo detecta balon, aro y personas en fotogramas de 1080p o 720p, lo que permite construir estadisticas de posesion, tiros y presencia de jugadores a partir de las cajas y puntuaciones por clase.
- Seguimiento de balon en video en directo con hardware de consumo: con ~29,1 ms por fotograma en una RTX 2060, el detector puede alimentar un tracker temporal (por ejemplo, filtros de Kalman o ByteTrack) para mantener la trayectoria del balon entre fotogramas y compensar oclusiones.
- Deteccion de tiros y eventos de canasta: combinando la deteccion del balon y del aro, un sistema posterior puede calcular la trayectoria del balon respecto al aro y marcar intentos y anotaciones.
- Despliegue web en el navegador: al estar exportado a ONNX con pesos FP16 y ser compatible con `onnxruntime-web`, puede ejecutarse en aplicaciones web de analisis de video sin backend GPU dedicado.
- Procesado por lotes de grabaciones de entrenamiento: el modelo puede ejecutarse en CPU o GPU de gama media para anotar automaticamente miles de fotogramas de sesiones de entrenamiento y generar conjuntos de datos etiquetados para revision humana.
- Control de calidad de retransmisiones: la deteccion de persona, balon y aro permite verificar encuadres, detectar planos sin balon visible o segmentar automaticamente secuencias de juego para edicion.
- Prototipado de aplicaciones de realidad aumentada deportiva: la salida de cajas normalizadas y la baja latencia permiten superponer graficos sobre el balon y el aro en aplicaciones interactivas.

## Benchmarks y rendimiento

Evaluacion del autor en un conjunto de prueba interno de pista cubierta 5v5 entre sedes: 115 fotogramas 1080p verificados por humanos, procedentes de 6 pabellones no vistos en entrenamiento, con 121 balones anotados como verdad de referencia.

| Punto de operacion | `ball AP@50` | Precision | Recall | F1 | Error de centro |
|---|---|---|---|---|---|
| `conf >= 0.40` (mejor F1) | 0,662 | 90,1% | 67,8% | 0,774 | 1,86 px |
| `conf >= 0.45` (equilibrado) | 0,662 | 92,9% | 65,3% | 0,767 | 1,74 px |
| `conf >= 0.55` (alta precision) | 0,662 | 98,6% | 57,9% | 0,729 | 1,38 px |

No se han publicado resultados de benchmarks para las clases `rim` y `person`, ni comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo ONNX de 20,06 MiB con pesos FP16 y entrada FP32 de 640x640; el autor indica que cabe en GPU de consumo con 6 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 2060 (6 GB) como referencia medida; cualquier GPU NVIDIA con soporte CUDA y al menos 6 GB es adecuada; tambien puede ejecutarse en CPU mediante `CPUExecutionProvider`.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas, incluidas RTX 2060, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `onnxruntime` con `CUDAExecutionProvider` o `CPUExecutionProvider`, `onnxruntime-web` para navegador, y el script `infer_onnx.py` incluido en el repositorio.
- Latencia y throughput estimados: ~29,1 ms por fotograma en RTX 2060 con CUDA, equivalente a unos 34 FPS en inferencia pura; el throughput en CPU no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `basketball-dfine-s-640-onnx` | no disponible | 640x640 RGB | `ball AP@50` 0,662 en prueba interna | Apache-2.0 | Hugging Face, ONNX |
| `ustc-community/dfine-small-coco` (modelo base) | no disponible | 640x640 RGB | Entrenado en COCO (80 clases); metricas no disponibles en la informacion proporcionada | Apache-2.0 | Hugging Face |
| `kenantabak/evren-basketball-court-5class-detection-tr` (dataset de entrenamiento) | no aplica (dataset) | no disponible | no disponible | CC-BY 4.0 | Hugging Face |

No se dispone de comparativas con otros detectores especificos de baloncesto en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente para angulos de camara de pista cubierta de media a corta distancia (1080p y 720p); el rendimiento puede degradarse en pistas exteriores, retransmisiones desde gradas altas o balones muy ocluidos sin seguimiento temporal.
- El conjunto de evaluacion es pequeno (115 fotogramas, 121 balones) y de origen interno, por lo que las metricas no garantizan generalizacion a dominios distintos.
- No se publican metricas para las clases `rim` y `person`, solo para `ball`.
- El modelo es un detector de fotograma individual; no incorpora seguimiento temporal, por lo que las oclusiones del balon pueden provocar perdidas de deteccion.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen imagenes CC-BY 4.0 que requieren atribucion; el autor incluye la atribucion en la model card.
- No se han publicado datos sobre sesgos, comportamiento en condiciones de poca luz o dominios no cubiertos.
- El modelo no es un modelo de lenguaje ni de proposito general: solo realiza deteccion de objetos en tres clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChenJuei/basketball-dfine-s-640-onnx
- Repositorio D-FINE: https://github.com/Peterande/D-FINE
- Modelo base D-FINE-Small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Dataset de atribucion CC-BY 4.0: https://huggingface.co/datasets/kenantabak/evren-basketball-court-5class-detection-tr
