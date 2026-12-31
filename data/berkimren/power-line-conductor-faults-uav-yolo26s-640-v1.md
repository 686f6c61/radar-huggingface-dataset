# berkimren/power-line-conductor-faults-uav-yolo26s-640-v1

## Resumen

power-line-conductor-faults-uav-yolo26s-640-v1 es un detector de objetos basado en Ultralytics YOLO26S, entrenado para identificar conductores normales y defectuosos en lineas electricas de 132 kV a partir de imagenes capturadas por drones (UAV). Lo desarrolla el usuario berkimren y se distribuye en Hugging Face bajo libreria Ultralytics, con pesos en formato PyTorch (`best.pt`) y licencia AGPL-3.0.

El modelo parte de pesos preentrenados en COCO y se ajusta durante hasta 100 epocas a 640 px sobre un conjunto de 1.796 imagenes UAV con 3.172 cajas etiquetadas en dos clases: `normal_conductor` y `defective_conductor`. Resuelve una tarea concreta de inspeccion de infraestructura critica: la deteccion automatica de tramos danados en conductores aereos, un caso de uso donde el etiquetado escaso y el desequilibrio entre clases son habituales.

Es relevante como linea base reproducible y ligera para pipelines de inspeccion aerea, pero sus metricas son modestas (mAP@50 de 0,560 y mAP@50-95 de 0,353), con un rendimiento especialmente bajo en la clase defectuosa (AP@50 de 29,4 % y recall de 16,2 %). Debe tratarse como punto de partida, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; no se documentan variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Resolucion de entrada | 640 px (`imgsz=640`) |
| Clases | 2 (`normal_conductor`, `defective_conductor`) |
| Pipeline | object-detection |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 en variante S (small), de una sola etapa, con backbone y cabeza de deteccion de cajas del ecosistema Ultralytics. El autor no detalla la composicion interna de capas ni el numero de parametros; la informacion disponible solo indica la variante (YOLO26S) y la resolucion de entrenamiento (640 px).

El entrenamiento parte de pesos preentrenados en COCO y se ejecuta hasta 100 epocas en una sola GPU sobre la plataforma EVREN. El conjunto de datos es `berkimren/power-line-conductor-faults-uav-yolo` (CC BY 4.0, DOI 10.5281/zenodo.24650439): 1.796 imagenes UAV de conductores de 132 kV con 3.172 cajas, repartidas en 1.817 de `normal_conductor` y 1.355 de `defective_conductor`. El split es por escena (1.159 / 273 / 364) para evitar fuga de escenas entre particiones, y las imagenes se reducen a un maximo de 1.600 px. No se documenta uso de RLHF, DPO ni tecnicas de aumento o decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes aereas (UAV) con dos clases: conductor normal y conductor defectuoso.
- Localizacion de cajas delimitadoras con puntuaciones de confianza por deteccion.
- Inferencia a 640 px mediante la API de Ultralytics (`model.predict(..., imgsz=640)`).
- Carga directa desde Hugging Face con `hf_hub_download` y `ultralytics.YOLO`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No se documentan modos especiales (thinking, vision multimodal, audio) ni tareas adicionales como segmentacion o clasificacion.

## Casos de uso

- Inspeccion aerea de lineas de transmision: el modelo detecta tramos de conductor normal y defectuoso en fotogramas de dron a 640 px, lo que permite priorizar revisiones humanas sobre los fotogramas con mayor confianza en la clase defectuosa.
- Pretriaje de imagenes en campanas de mantenimiento: al procesar lotes de imagenes UAV, se filtran las escenas con posibles danos para que un inspector revise solo los candidatos, reduciendo el volumen de revision manual.
- Linea base para fine-tuning en nuevos tendidos: al partir de pesos COCO y de un pipeline Ultralytics estandar, sirve como punto de partida para reentrenar con imagenes de otra region o de otro nivel de tension.
- Prototipado de sistemas de alerta temprana: integrado en un script que recorre carpetas de vuelo y emite avisos cuando la confianza de `defective_conductor` supera un umbral configurable.
- Investigacion academica en deteccion de fallos en infraestructura critica: el modelo y el dataset asociado (con DOI Zenodo) permiten reproducir y comparar experimentos sobre el mismo split por escena.
- Validacion de pipelines de adquisicion UAV: sirve para comprobar si la resolucion, el angulo y la altura de vuelo producen imagenes suficientemente informativas para detectar defectos, dado el bajo recall actual en la clase defectuosa.
- Demostraciones y pruebas de concepto en entornos con recursos limitados: al ser una variante small y ejecutarse a 640 px, cabe en GPU de consumo y permite iterar rapidamente sobre nuevas anotaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`). Evaluados sobre el conjunto de validacion del dataset `berkimren/power-line-conductor-faults-uav-yolo`.

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,56027 (56,0 %) |
| box mAP@50-95 | 0,3534 (35,3 %) |
| Precision (global) | 50,9 % |
| Recall (global) | 54,3 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| normal_conductor | 81,6 % | 76,3 % | 73,8 % |
| defective_conductor | 29,4 % | 42,9 % | 16,2 % |

No se han publicado en la informacion disponible resultados comparativos con otros modelos sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Por tratarse de una variante YOLO26S a 640 px, es esperable que quepa en GPU de consumo, pero el autor no publica cifras de memoria.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1 GPU sin especificar modelo.
- Cabe en GPU de consumo: previsiblemente si, al ser una variante small y resolucion 640 px; no se confirma con datos del autor.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict(...)`) con pesos `best.pt`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como referencia de categoria, este modelo compite con otros detectores de una etapa de tamano small (por ejemplo, variantes YOLOv8s o YOLO11s de Ultralytics) y con detectores genericos preentrenados en COCO, pero no hay datos que permitan comparar metricas, contexto ni licencia sobre el mismo conjunto de validacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| power-line-conductor-faults-uav-yolo26s-640-v1 | no disponible | no aplica | mAP@50 0,560; mAP@50-95 0,353 | AGPL-3.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo en la clase critica: `defective_conductor` obtiene AP@50 de 29,4 % y recall de 16,2 %, lo que implica que la mayoria de defectos reales no se detectan. No es apto para uso autonomo en inspeccion.
- Desequilibrio de clases: hay 1.817 cajas de conductor normal frente a 1.355 de defectuoso, y el modelo favorece claramente la clase mayoritaria.
- Sesgo geografico y de escena: todas las imagenes provienen de una unica region (Prayagraj, India) y de pocos conductores, por lo que la generalizacion a otras redes, tensiones o condiciones de vuelo no esta validada.
- Riesgo de falsos positivos y negativos en produccion: la precision global del 50,9 % y el recall del 54,3 % indican un margen amplio de error en ambos sentidos.
- Restriccion de licencia: los pesos se distribuyen bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Obligacion de atribucion de datos: el dataset de entrenamiento es CC BY 4.0 y su uso exige citar a los autores (Pandey, Mohanta y Agrawal, 2026, DOI 10.5281/zenodo.24650439).
- Sin datos de cuantizacion ni exportaciones: no se documentan variantes ONNX, TensorRT ni GGUF, lo que limita el despliegue en entornos sin PyTorch.
- Modelo sin soporte multilingue ni de texto: cualquier flujo que requiera razonamiento o generacion de texto debe combinarse con otro modelo.
- Fecha de creacion y actualizacion registradas como 2026-12-31, sin historial de versiones ni descargas; no hay evidencia de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/power-line-conductor-faults-uav-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/power-line-conductor-faults-uav-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24650439
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/enerji-iletim-hattinda-hasarli-iletken-tespit-yolo26s
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
