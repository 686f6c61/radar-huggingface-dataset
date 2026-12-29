# dronefreak/uavdt-yolo26l

## Resumen

`dronefreak/uavdt-yolo26l` es un modelo de deteccion de objetos fine-tuneado a partir de `Ultralytics/YOLO26` sobre el conjunto de datos UAVDT, orientado a deteccion de vehiculos (coche, camion, autobus) en imagenes aereas captadas por drones. Lo publica el usuario `dronefreak` dentro del ecosistema DetectionBench, una factoria de modelos que aplica una misma receta de entrenamiento y evaluacion a varias familias (YOLO26, RF-DETR, YOLOv8/9/10/11).

El modelo tiene 26,3 millones de parametros, se distribuye en formato safetensors/PyTorch compatible con la libreria `ultralytics` y resuelve un escenario especialmente dificil: objetos muy pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen) con fuerte desequilibrio de clases (el 94,6 % de las anotaciones son coches). Su relevancia actual radica en que sirve como referencia reproducible para comparar arquitecturas de deteccion en regimen aereo y de objetos pequenos, no como detector listo para produccion.

Los resultados declarados en el split de test a 1024 px son modestos: mAP@50 de 32,64 %, mAP@50-95 de 18,75 %, precision de 40,17 % y recall de 36,45 %, con una latencia de 5,13 ms (195 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de la familia YOLO26 (Ultralytics), single-stage |
| Parametros totales | 26.251.498 (26,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (la model card solo reporta TensorRT bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors / PyTorch (`best.pt`), libreria `ultralytics` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `Ultralytics/YOLO26` en su variante grande (`l`), un detector single-stage de la familia YOLO con 26,3 M de parametros y 240,1 GFLOPs a 1024 px. No se dispone de mas detalle sobre la arquitectura interna (backbone, cuello, cabeza) en la informacion proporcionada.

El entrenamiento se realizo con DetectionBench sobre UAVDT: 30 epocas con parada temprana en la 10, paciencia 8, batch 16, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. El conjunto etiquetado consta de unas 40.700 imagenes derivadas de 50 secuencias de video (con frames altamente correlacionados), divididas por secuencia para evitar fuga de datos entre train y validacion. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo generativo de texto.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas desde dron (UAV), con las clases `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos (caja mediana de 0,14 % del area de imagen).
- Inferencia rapida: 5,13 ms por imagen (195 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, sin incluir NMS.
- Integracion directa con la API de `ultralytics` (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio o vision-lenguaje.

## Casos de uso

- Vigilancia de trafico aereo: el modelo detecta vehiculos en fotogramas de dron a 1024 px, adecuado para conteo aproximado de coches en carreteras o aparcamientos en escenarios de investigacion.
- Monitorizacion de infraestructuras viarias: al detectar coches, camiones y autobuses sobre imagenes aereas, permite estimar densidad de trafico en tramos concretos, aunque con precision limitada en clases minoritarias.
- Lineas base para comparacion de arquitecturas: los resultados publicados en la model card (zoo UAVDT) sirven para benchmarkear nuevos detectores frente a YOLO26, RF-DETR y YOLOv8/9/10/11 bajo la misma receta.
- Investigacion academica en deteccion de objetos pequenos: el regimen de objetos minusculos (0,14 % de area) lo convierte en caso de estudio para tecnicas de superresolucion, tiling o aumento de la resolucion de entrada.
- Prototipado rapido con Ultralytics: la carga en una linea via `hf_hub_download` y `YOLO.predict` permite validar pipelines de deteccion aerea sin reentrenar.
- Analisis forense o post-procesado de video aereo: aplicando el modelo sobre frames extraidos de grabaciones de dron se pueden generar anotaciones preliminares que un humano revise.
- Demostraciones y notebooks educativos sobre deteccion aerea: el modelo cabe en una GPU consumer y su inferencia en milisegundos facilita talleres y pruebas interactivas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT a 1024 px, evaluados con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se reportan en la confianza de mejor F1. La latencia es TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS.

| Metrica | Valor |
|---|---|
| mAP@50 | 32,64 % |
| mAP@50-95 | 18,75 % |
| Precision | 40,17 % |
| Recall | 36,45 % |
| Parametros | 26,3 M |
| FLOPs | 240,1 B @ 1024 px |
| Latencia | 5,13 ms (195 FPS) |

Resultados por clase en el mismo split:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 77,73 | 42,55 |
| truck | 10,66 | 6,85 |
| bus | 9,53 | 6,86 |

Comparativa del zoo UAVDT publicado por el autor (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| **YOLO26l (este modelo)** | **32,64** | **18,75** | **40,17** | **36,45** | **5,13** |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | – |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | – |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | – |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | – |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1024 px y RF-DETR a 640 px, sin NMS en los YOLO. Los guiones indican valores no medidos. Precision y recall siguen la convencion de mejor F1 de cada framework. No hay verificacion independiente de estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch a 1024 px: no disponible de forma explicita, pero con 26,3 M de parametros el peso en bf16 ocupa ~52 MB; el pico lo marca la activacion a 1024 px, estimable en pocos GB en una GPU consumer.
- GPU recomendadas: RTX 4070 SUPER (medida por el autor), cualquier GPU Ampere o superior; A100/H100 sobradas pero innecesarias para este tamano.
- Cabe en GPU consumer: si, modelos como RTX 3060, 4060, 4070 o superiores son suficientes para inferencia a 1024 px con batch 1.
- Opciones de despliegue: `ultralytics` en PyTorch; exportacion a TensorRT (medida por el autor en bf16); no se declaran formatos ONNX, OpenVINO, GGUF ni soporte en vLLM/Ollama/TGI (no aplica).
- Latencia y throughput: 5,13 ms por imagen (195 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, sin NMS; la medicion en PyTorch no se especifica.

## Comparativa con modelos similares

Alternativas dentro del mismo zoo UAVDT y misma receta de evaluacion:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| YOLO26l (este) | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 | AGPL-3.0 | Hugging Face (`dronefreak/uavdt-yolo26l`) |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 | no disponible | zoo UAVDT del autor |
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 | AGPL-3.0 | zoo UAVDT del autor |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 | AGPL-3.0 | zoo UAVDT del autor |

En terminos de mAP, YOLO26l queda por debajo de YOLO26m y de RF-DETR en mAP@50-95, y muy por debajo de RF-DETR en precision y recall (convencion distinta de mejor F1). Su interes es servir de comparacion homogenea: mismo dataset, misma receta y misma medicion de latencia.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` representa el 94,6 % de las cajas anotadas, frente a `truck` (3,1 %) y `bus` (2,3 %). El mAP de las clases minoritarias es muy bajo (10,66 y 9,53 en mAP@50) y se mide sobre muy pocos ejemplos.
- Objetos muy pequenos: la caja mediana ocupa 0,14 % del area de la imagen (media 0,26 %), lo que produce mAP absolutos bajos para todas las arquitecturas; el autor advierte que las cifras deben leerse como comparacion relativa, no como calidad de produccion.
- Frames altamente correlacionados: las ~40.700 imagenes provienen de 50 secuencias de video, por lo que la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes. Las 50 secuencias solo de tracking de UAVDT no tienen etiquetas de deteccion y quedan excluidas.
- Densidades distintas por split: 15,7 instancias/imagen en train, 28,0 en validacion y 22,7 en test, lo que implica que las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte si se distribuye o se ofrece como servicio en red; para uso comercial cerrado puede no ser adecuada.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; debe obtenerse de la fuente oficial.
- Riesgo de alucinacion: al ser un detector de objetos, el riesgo se traduce en detecciones falsas o clases confundidas, especialmente en `truck` y `bus`.
- No se publica verificacion independiente de los benchmarks, ni datos de cuantizacion, ni idiomas soportados (no aplica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26l
- Dataset UAVDT (Hugging Face): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLO26 (referenciado como `base_model` en los metadatos)
- Paper arXiv referenciado en los tags: arxiv:2606.03748 (no se proporciona URL directa en la informacion disponible)
