# lansing/MegaDetector-V6-yolov10-e-ONNX-fp16

## Resumen

MegaDetector V6 en su variante YOLOv10-E, convertido a ONNX con pesos en FP16, es un detector de objetos especializado en fauna silvestre. Lo publica el usuario `lansing` en Hugging Face como cuantización del export FP32 previo (`lansing/MegaDetector-V6-yolov10-e-ONNX`), que a su vez deriva del modelo upstream MegaDetector de Microsoft. Resuelve el problema de localizar y clasificar automaticamente animales, personas y vehiculos en imagenes de camaras trampa, una tarea central en ecologia, conservacion y gestion de fauna.

El modelo se distribuye como 12 ficheros ONNX que cubren tres resoluciones de entrada (320, 448 y 640 pixeles), dos formatos de tensor de entrada (uint8 NHWC y float32 NCHW) y dos layouts de salida (`det` con forma `[1, 300, 6]` y `v9` con forma `[1, 7, 300]`). Su relevancia practica esta en que permite desplegar deteccion de fauna en CPU o GPUs modestas sin dependencias de frameworks de Python, integrando el grafo directamente en pipelines de inferencia ligeros.

Al tratarse de una conversion de cuantizacion, no incorpora entrenamiento nuevo: conserva los tipos de entrada y salida del grafo original y solo reduce la precision de los pesos a FP16, con el objetivo de disminuir el tamano (~0,7 GB de repositorio) y acelerar la inferencia en hardware compatible con FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10-E (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (pesos convertidos desde FP32); entradas uint8 o float32 segun fichero |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (12 grafos; entradas `uint8 [1, H, W, 3]` NHWC y `float32 [1, 3, H, W]` NCHW) |
| Resoluciones de entrada | 320x320, 448x448 y 640x640 |
| Clases | 0=animal, 1=persona, 2=vehiculo |
| Salidas | `det`: float32 `[1, 300, 6]`; `v9`: float32 `[1, 7, 300]` |
| Tamano del repositorio | 0,7 GB |

Detalle de los ficheros ONNX incluidos:

| Fichero | Entrada | Salida |
|---|---|---|
| `mdv6-yolov10-e_fp16_uint8-nhwc_det_320.onnx` | uint8 `[1, 320, 320, 3]` (NHWC) | float32 `[1, 300, 6]` |
| `mdv6-yolov10-e_fp16_uint8-nhwc_det_448.onnx` | uint8 `[1, 448, 448, 3]` (NHWC) | float32 `[1, 300, 6]` |
| `mdv6-yolov10-e_fp16_uint8-nhwc_det_640.onnx` | uint8 `[1, 640, 640, 3]` (NHWC) | float32 `[1, 300, 6]` |
| `mdv6-yolov10-e_fp16_uint8-nhwc_v9_320.onnx` | uint8 `[1, 320, 320, 3]` (NHWC) | float32 `[1, 7, 300]` |
| `mdv6-yolov10-e_fp16_uint8-nhwc_v9_448.onnx` | uint8 `[1, 448, 448, 3]` (NHWC) | float32 `[1, 7, 300]` |
| `mdv6-yolov10-e_fp16_uint8-nhwc_v9_640.onnx` | uint8 `[1, 640, 640, 3]` (NHWC) | float32 `[1, 7, 300]` |
| `mdv6-yolov10-e_fp16_fp32-nchw_det_320.onnx` | float32 `[1, 3, 320, 320]` (NCHW) | float32 `[1, 300, 6]` |
| `mdv6-yolov10-e_fp16_fp32-nchw_det_448.onnx` | float32 `[1, 3, 448, 448]` (NCHW) | float32 `[1, 300, 6]` |
| `mdv6-yolov10-e_fp16_fp32-nchw_det_640.onnx` | float32 `[1, 3, 640, 640]` (NCHW) | float32 `[1, 300, 6]` |
| `mdv6-yolov10-e_fp16_fp32-nchw_v9_320.onnx` | float32 `[1, 3, 320, 320]` (NCHW) | float32 `[1, 7, 300]` |
| `mdv6-yolov10-e_fp16_fp32-nchw_v9_448.onnx` | float32 `[1, 3, 448, 448]` (NCHW) | float32 `[1, 7, 300]` |
| `mdv6-yolov10-e_fp16_fp32-nchw_v9_640.onnx` | float32 `[1, 3, 640, 640]` (NCHW) | float32 `[1, 7, 300]` |

## Arquitectura y entrenamiento

La arquitectura base es YOLOv10 en la variante E, un detector de una etapa con asignacion de etiquetas sin NMS (el diseno caracteristico de YOLOv10 en el que la prediccion se obtiene sin post-procesado no maximo suprimido), adaptado dentro del pipeline de MegaDetector. La model card no documenta la composicion del dataset ni el numero de tokens o imagenes de entrenamiento; esos detalles pertenecen al proyecto upstream `microsoft/megadetector`. Las clases de salida son tres: animal, persona y vehiculo, con coordenadas en pixeles de la entrada para el layout `det` y el layout estilo YOLOv9 (`v9`) para la salida transpu eta `[1, 7, 300]`.

Esta publicacion concreta es una conversion de precision realizada con el exportador `megadetector-v6-engine` en la revision `f81148f`. Se preservan los tipos de entrada y salida del grafo FP32 original y se reducen los pesos a FP16. No hay informacion sobre fine-tuning adicional, RLHF/DPO ni tecnicas de decodificacion especulativa, que no aplican a un detector de objetos. El repositorio incluye un `manifest.json` con tamanos por fichero, sumas SHA-256 y resultados de validacion.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica instancias de animal, persona y vehiculo con cajas delimitadoras y puntuaciones de confianza.
- Tres resoluciones de inferencia (320, 448 y 640 pixeles) para equilibrar precision y coste computacional.
- Dos layouts de salida (`det` y `v9`) que facilitan la integracion con distintos post-procesados.
- Dos formatos de entrada (uint8 NHWC y float32 NCHW) que permiten integrar el modelo sin capas de conversión en motores como ONNX Runtime o TensorRT.
- Ejecucion agnostica de framework: solo requiere un runtime ONNX.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues; es un modelo exclusivamente de vision.
- No dispone de modo "thinking" ni etiquetas think (no es un modelo de lenguaje).

## Casos de uso

- Monitorizacion de camaras trampa en proyectos de conservacion: el modelo procesa lotes de imagenes y genera listas de detecciones de fauna, personas y vehiculos, permitiendo filtrar automaticamente las miles de capturas vacias tipicas de estos dispositivos.
- Despliegue en dispositivos de borde (Raspberry Pi, mini-PC con NPU o CPU): al tener variantes uint8 de entrada y resoluciones de 320 y 448, se puede ejecutar inferencia en hardware con pocos recursos sin GPU dedicada.
- Analisis de trafico de fauna en carreteras: la deteccion conjunta de animales y vehiculos permite construir indicadores de riesgo de atropello a partir de grabaciones de camaras fijas.
- Seguridad perimetral en reservas naturales: la clase persona permite detectar intrusiones o presencia de visitantes en zonas restringidas combinando animal y persona en un unico modelo.
- Curacion de datasets ecologicos: usar el detector como pre-etiquetador para acelerar la anotacion manual de imagenes en estudios de biodiversidad.
- Integracion en pipelines MLOps de vision: al ser ONNX puro, se puede servir con ONNX Runtime Server, Triton u otros motores sin dependencias Python del proyecto original, facilitando el versionado y la reproducibilidad.
- Control de calidad de datos en ingestion: validar subidas de imagenes en plataformas de ciencia ciudadana para decidir si contienen fauna y disparar revisiones manuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que `manifest.json` contiene resultados de validacion por fichero, pero no se detallan metricas (mAP, precision, recall) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,7 GB, pero cada fichero individual es una fraccion de ese total y la inferencia de un detector de esta escala en FP16 cabe holgadamente en GPUs de gama media y consumer.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime o TensorRT que soporte FP16 (por ejemplo, NVIDIA T4, L4, A10, A100, H100 o RTX 20xx en adelante).
- Cabe en consumer GPU: si; tambien es viable en CPU para imagenes individuales, especialmente con los ficheros uint8 a 320 o 448 pixeles.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT EP, DirectML), NVIDIA Triton Inference Server, TensorRT (via conversion desde ONNX) y cualquier runtime con soporte ONNX. No requiere vLLM, llama.cpp ni Ollama, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del hardware, la resolucion elegida y el backend de ejecucion.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Licencia | Distribucion | Notas |
|---|---|---|---|---|---|
| MegaDetector V6 YOLOv10-E ONNX FP16 (este) | Deteccion fauna | animal, persona, vehiculo | AGPL-3.0 | ONNX, 12 grafos, 3 resoluciones | Cuantizacion FP16 del export FP32 |
| MegaDetector V6 YOLOv10-E ONNX (base) | Deteccion fauna | animal, persona, vehiculo | AGPL-3.0 (segun repo base) | ONNX | Version FP32 de la que deriva esta |
| MegaDetector upstream (`microsoft/megadetector`) | Deteccion fauna | animal, persona, vehiculo | AGPL-3.0 (segun proyecto upstream) | Pesos del proyecto original | Modelo de referencia, no es solo ONNX |
| YOLOv10 general (Ultralytics) | Deteccion objetos 80 clases COCO | 80 clases genericas | GPL/AGPL segun variante | PyTorch, exportable a ONNX | No especializado en fauna silvestre |

Los parametros concretos y resultados comparativos de estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso que implique distribucion o servicio en red de software derivado obliga a liberar el codigo bajo la misma licencia; revisar implicaciones antes de uso comercial cerrado.
- Modelo de vision sin capacidades linguisticas: no genera texto, no razona y no soporta tool calling.
- Solo tres clases (animal, persona, vehiculo): no distingue especies concretas de animal, lo que limita su uso cuando se necesita identificacion a nivel de especie.
- Riesgo de falsos positivos y negativos propio de un detector de una etapa con NMS-free, especialmente en imagenes nocturnas, con oclusion o con animales poco contrastados; la model card no reporta metricas de precision.
- La conversion a FP16 puede introducir pequenas diferencias numericas frente al modelo FP32 original; se recomienda validar con `manifest.json` y con el propio conjunto de datos.
- El modelo depende de la resolucion de entrada: usar 320 puede perder detecciones de objetos pequenos, mientras que 640 incrementa el coste.
- No hay idiomas ni contexto aplicables, al no ser un modelo de lenguaje.
- El proyecto tiene 0 descargas y 0 likes en la fecha de la ficha, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-yolov10-e-ONNX-fp16
- Modelo base (ONNX FP32): https://huggingface.co/lansing/MegaDetector-V6-yolov10-e-ONNX
- Repositorio upstream MegaDetector: https://github.com/microsoft/megadetector
- Exportador megadetector-v6-engine: https://github.com/lansing/megadetector-v6-engine
- Revision del exportador: `f81148f`
