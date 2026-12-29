# dronefreak/uavdt-yolov9s

## Resumen

uavdt-yolov9s es un detector de objetos YOLOv9s ajustado (fine-tuned) sobre el conjunto de datos UAVDT (UAV Detection and Tracking), orientado a la deteccion de vehiculos en imagenes aereas captadas por drones. Lo desarrolla el usuario dronefreak y se distribuye a traves de Hugging Face con la libreria Ultralytics. Resuelve el problema de la deteccion de objetos pequenos (vehiculos vistos desde gran altitud) en un regimen de muy baja resolucion aparente: la caja mediana ocupa solo el 0,14 % del area de la imagen.

El modelo parte de Ultralytics/YOLOv9 y cuenta con 7.319.353 parametros, con 70,7 GFLOPs a 1024 px. Se evalua con el protocolo de DetectionBench sobre el split de test de UAVDT, obteniendo 31,82 % de mAP@50 y 18,71 % de mAP@50-95 (precisión 39,83 %, recall 38,12 %). Su relevancia radica en que forma parte de un zoo comparativo que evalua de forma homogenea decenas de detectores (YOLOv8, YOLOv9, YOLO10, YOLO11, YOLO26 y RF-DETR) bajo la misma receta, lo que permite comparar arquitecturas en el mismo escenario de deteccion aerea.

La licencia es AGPL-3.0, lo que condiciona su uso comercial, y los datos de entrenamiento (UAVDT) se distribuyen unicamente para fines de investigacion, sin derecho de redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9s (detector de objetos de una etapa, familia YOLOv9 de Ultralytics) |
| Parametros totales | 7.319.353 (7,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje; entrada de imagen a 1024 px) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch/safetensors; el autor reporta latencia con engine TensorRT bf16) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (best.pt) y safetensors |
| Tarea | Object detection (pipeline: object-detection) |
| Libreria | Ultralytics |
| Modelo base | Ultralytics/YOLOv9 |
| Dataset | dronefreak/UAVDT |
| Coste computacional | 70,7 GFLOPs @ 1024 px |
| Clases | car, truck, bus |

## Arquitectura y entrenamiento

Se trata de un detector YOLOv9 de tamano "s" (small) de Ultralytics, una arquitectura de deteccion de objetos de una sola etapa basada en red convolucional con cabeza de deteccion. El modelo parte de los pesos de Ultralytics/YOLOv9 y se ajusta sobre UAVDT siguiendo la receta de DetectionBench, que se aplica de forma identica a todos los modelos del zoo publicado para permitir comparaciones homogeneas.

El entrenamiento se realizo durante 30 epocas (detenido en la epoca 15) con paciencia 8, batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. El conjunto UAVDT contiene aproximadamente 40,7k imagenes etiquetadas procedentes de 50 secuencias de video; el split de validacion se separa por secuencia (no por fotograma) para evitar fugas, y se excluyen las 50 secuencias solo de tracking sin etiquetas de deteccion. No se informa de RLHF/DPO ni de tecnicas de destilacion o decodificacion especulativa, al no ser aplicables a un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas por drones (UAV).
- Deteccion de tres clases de vehiculos: coche (car), camion (truck) y autobus (bus).
- Deteccion de objetos muy pequenos: regimen en el que la caja mediana ocupa el 0,14 % del area de la imagen (media 0,26 %).
- Inferencia rapida: 2,35 ms por imagen (426 FPS) con TensorRT bf16 y batch 1 sobre RTX 4070 SUPER, sin incluir NMS.
- Integracion directa con la API de Ultralytics (carga de pesos y `predict`).
- Salida de cajas, clases y puntuaciones estandar de Ultralytics; dispone de matriz de confusion normalizada publicada.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente, multilingues ni multimodalidad: es un modelo puramente de vision por computador.

## Casos de uso

- **Vigilancia de trafico aereo con drones:** el modelo detecta vehiculos (coches, camiones y autobuses) en fotogramas captados desde UAV; su velocidad de 426 FPS permite procesar video en tiempo real sobre GPU de gama media-alta, aunque la precision en clases minoritarias es baja.
- **Conteo y analisis de densidad de trafico:** sobre secuencias de video derivadas de UAVDT se pueden contar vehiculos por fotograma; es adecuado para experimentos de estimacion de densidad, teniendo en cuenta la alta correlacion entre fotogramas consecutivos.
- **Investigacion comparativa de arquitecturas de deteccion:** al formar parte del zoo de DetectionBench con la misma receta y evaluacion, sirve como linea base reproducible para comparar YOLOv9s con YOLOv8, YOLO11, YOLO26 o RF-DETR en deteccion aerea.
- **Prototipado de pipelines de small-object detection:** util como punto de partida para desarrolladores que necesitan un detector ligero (7,3 M de parametros) sobre imagenes de alta resolucion (1024 px) y despues aplicar fine-tuning adicional con datos propios.
- **Integracion en sistemas embebidos de bajo coste:** el tamano reducido del modelo y su latencia de ~2,35 ms (network only) permiten desplegarlo en GPUs consumer o entornos de borde para pruebas de concepto de monitorizacion de carreteras o zonas de trafico.
- **Deteccion de vehiculos en imagenes aereas para estudio academico:** el autor documenta explicitamente que los numeros deben leerse como comparacion relativa entre modelos y no como calidad de produccion, lo que lo hace adecuado para validacion academica y reproduccion de experimentos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de UAVDT a 1024 px, con `val` de Ultralytics (conf 0.001, IoU 0.7). Precisión/recall en el punto de mejor F1. Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS).

| Metrica | Valor |
|---|---|
| mAP@50 (test) | 31,82 % |
| mAP@50-95 (test) | 18,71 % |
| Precisión (test) | 39,83 % |
| Recall (test) | 38,12 % |
| Parametros | 7,3 M |
| FLOPs | 70,7 G @ 1024 px |
| Latencia | 2,35 ms (426 FPS) |

Resultados por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,93 | 40,38 |
| truck | 9,73 | 6,34 |
| bus | 12,80 | 9,42 |

Comparativa del zoo UAVDT de DetectionBench (extracto; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1024 px, RF-DETR a 640 px; sin NMS para YOLOv8/9/11/26):

| Modelo | mAP@50 | mAP@50-95 | Precisión | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| **YOLOv9s** | **31,82** | **18,71** | **39,83** | **38,12** | **2,35** |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explicita para este modelo; con 7,3 M de parametros en inferencia (float32/bf16) el peso de red es de decenas de MB y el consumo dominante es el de activaciones a 1024 px, que en la practica cabe sobradamente en cualquier GPU consumer actual.
- **GPU recomendadas:** el autor mide latencia en una RTX 4070 SUPER (TensorRT bf16, 426 FPS solo red). No se reportan datos para A100, H100 ni otras GPUs.
- **GPU consumer:** si cabe; la medicion de referencia es sobre una RTX 4070 SUPER con un rendimiento de 2,35 ms sin NMS.
- **Opciones de despliegue:** Ultralytics (PyTorch), exportacion y ejecucion con TensorRT (bf16); el autor no documenta despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables o no reportados para un detector de vision).
- **Latencia y throughput:** 2,35 ms por imagen / 426 FPS en red pura con TensorRT bf16 y batch 1 (RTX 4070 SUPER). No incluye NMS. No se reportan valores para PyTorch en inferencia.

## Comparativa con modelos similares

Extracto del zoo UAVDT de DetectionBench, con la misma receta y evaluacion sobre el test split:

| Modelo | mAP@50 | mAP@50-95 | Precisión | Recall | Latencia (ms) | Params |
|---|---:|---:|---:|---:|---:|---|
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 | no disponible |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 | no disponible |
| **YOLOv9s** | **31,82** | **18,71** | **39,83** | **38,12** | **2,35** | **7,3 M** |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 | no disponible |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 | no disponible |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 | no disponible |

Observaciones: en mAP@50-95 YOLOv9s queda por debajo de YOLO26s y de RF-DETR Small, y por encima de YOLOv8s y YOLOv9m. La precisión y el recall de RF-DETR Small son notablemente superiores (73,83 % / 71,63 %) con latencia similar (2,37 ms). La disponibilidad de los modelos comparables se limita al zoo del autor; no se dispone de datos de licencia de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- **Desbalance severo de clases:** `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son muy raras. El mAP@50 por clase lo confirma: car 72,93 frente a truck 9,73 y bus 12,80.
- **Objetos muy pequenos:** la caja mediana ocupa el 0,14 % del area de la imagen (media 0,26 %). Las cifras absolutas de mAP son bajas para todas las arquitecturas; el autor indica que deben leerse como comparacion relativa y no como detector de calidad de produccion.
- **Fotogramas altamente correlacionados:** las ~40,7k imagenes etiquetadas provienen de 50 secuencias de video; la diversidad efectiva es mucho menor de lo que sugiere el conteo. El split de validacion se separa por secuencia, pero no por fotograma respecto a otras particiones.
- **Densidad desigual entre splits:** 15,7 instancias/imagen en train, 28,0 en valid y 22,7 en test; las metricas de validacion no son directamente predictivas de las de test.
- **Sesgo de dominio:** el modelo esta entrenado especificamente en UAVDT (imagenes aereas de vehiculos); su comportamiento fuera de ese dominio (angulos, altitudes, sensores o clases distintas) no esta documentado.
- **Licencia AGPL-3.0:** impone obligaciones de copyleft que condicionan el uso comercial y la distribucion derivada.
- **Datos solo para investigacion:** UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el autor no replica el dataset y remite a la fuente oficial. Esto limita el uso comercial del modelo entrenado sobre esos datos.
- **Metricas no verificadas:** todos los resultados del model-index estan marcados como `verified: false`; no han sido evaluados de forma independiente.
- **Sin datos de cuantizacion ni versiones ONNX/CoreML** disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9s
- Dataset UAVDT (Hugging Face): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
- Articulo de referencia YOLOv9 (arXiv 2402.13616): https://arxiv.org/abs/2402.13616
- Repositorio Ultralytics (libreria): https://github.com/ultralytics/ultralytics
