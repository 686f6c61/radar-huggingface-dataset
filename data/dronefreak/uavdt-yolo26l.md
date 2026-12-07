# dronefreak/uavdt-yolo26l

## Resumen

uavdt-yolo26l es un detector de objetos YOLO26l afinado sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de deteccion de vehiculos en imagenes aereas captadas por drones. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un marco de trabajo cuyo objetivo es comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas, de modo que las diferencias de rendimiento reflejen el modelo y no la metodologia. El checkpoint parte del modelo base Ultralytics/YOLO26 y conserva la libreria de inferencia Ultralytics.

El modelo resuelve la tarea de deteccion de objetos pequenos en escenas aereas, un escenario con desafios propios: objetos de pocos pixeles, movimiento de camara, cambios de altitud y oclusiones. Con 26,25 millones de parametros y 93,8 GFLOPs a 640 px, se situa en la gama grande (sufijo "l") de la familia YOLO26, lo que permite un equilibrio entre precision y coste computacional para despliegues en estaciones base o GPUs de gama media.

Su relevancia actual radica en la reproducibilidad: forma parte de un zoo de modelos UAVDT evaluados con el mismo pipeline (`detectionbench-evaluate`), lo que facilita la seleccion de detector con datos comparables. La licencia AGPL-3.0 condiciona su uso en productos propietarios, un aspecto a tener en cuenta antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de una etapa, familia Ultralytics), variante grande "l" |
| Parametros totales | 26.251.498 (26,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors y best.pt; cuantizacion INT8/FP16 posible via Ultralytics/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch, libreria Ultralytics) |
| Entrada | imagenes (resolucion de evaluacion 640 px) |
| FLOPs | 93,8 B a 640 px |
| Tarea | object-detection (deteccion de vehiculos en imagenes aereas) |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una sola etapa perteneciente a la familia YOLO26 de Ultralytics, en su variante grande. La arquitectura sigue el esquema backbone-neck-cabeza caracteristico de YOLO, con extraccion de caracteristicas multiescala y prediccion directa de cajas y clases en una unica pasada. El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se afina sobre UAVDT, por lo que hereda las innovaciones del modelo base (que la informacion disponible no detalla) y las adapta al dominio aereo.

El entrenamiento se realizo dentro del marco DetectionBench, que impone una receta comun de entrenamiento y evaluacion para todos los detectores comparados, garantizando que las diferencias de metricas sean atribuibles al modelo. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales mas alla del fine-tuning supervisado sobre UAVDT. Tampoco se documentan tecnicas como decodificacion especulativa o atencion lineal, propias de modelos de lenguaje y no aplicables a este detector.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas por drones (UAV), con enfasis en vehiculos y trafico.
- Deteccion de objetos pequenos, escenario para el que el dataset UAVDT esta disenado.
- Salida de cajas delimitadoras con clase y puntuacion de confianza por objeto.
- Inferencia sobre imagenes individuales y flujos de video mediante la API de Ultralytics (`model.predict`).
- Integracion con el ecosistema Ultralytics: exportacion a formatos como ONNX, TensorRT o TFLite (no documentada por el autor pero soportada por la libreria).
- Evaluacion reproducible mediante el pipeline `detectionbench-evaluate`.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en imagenes cenitales u oblicuas, adecuado para monitorizar flujo de trafico en carreteras desde plataformas UAV con la ventana de 640 px de resolucion de entrenamiento.
- Analisis de video de drones en tiempo casi real: al ser un detector de una etapa con 93,8 GFLOPs, puede procesar fotogramas secuenciales en una GPU de gama media, permitiendo conteo y seguimiento de vehiculos tras aplicar un tracker externo.
- Auditoria de modelos de deteccion aerea: sirve como referencia del zoo UAVDT de DetectionBench para comparar con YOLO26m, RF-DETR o YOLOv9 bajo la misma receta.
- Prototipado de sistemas de aparcamiento inteligente: la deteccion de vehiculos en imagenes aereas permite estimar ocupacion de plazas en parkings exteriores captados por dron.
- Investigacion academica en deteccion de objetos pequenos: el checkpoint y las metricas publicadas facilitan reproducir experimentos y servir de baseline en publicaciones sobre UAVDT.
- Monitorizacion de infraestructuras viarias: combinado con imagenes periodicas de dron, permite detectar congestiones o vehiculos detenidos en tramos concretos.
- Docencia y formacion en vision por computador: la carga sencilla con `ultralytics` y `huggingface_hub` lo convierte en un ejemplo practico de fine-tuning de detectores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT, con el pipeline `detectionbench-evaluate`. No verificados de forma independiente (`verified: false`).

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 32,64 |
| mAP@50-95 | 18,75 |
| Precision | 40,17 |
| Recall | 36,45 |
| F1 Score | 38,22 |
| Parametros | 26,3 M |
| FLOPs | 93,8 B (a 640 px) |

Comparativa dentro del zoo UAVDT de DetectionBench (mismo pipeline):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l (este modelo) | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 26,3 M de parametros, en FP32 los pesos ocupan aproximadamente 105 MB y en FP16 unos 53 MB, por lo que la VRAM efectiva vendra dominada por el tamano de lote y la resolucion de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM deberia poder ejecutar inferencia a 640 px; para entrenamiento o lotes grandes se recomiendan GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090, RTX 3090).
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM para inferencia a 640 px; no se han publicado mediciones concretas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, TFLite u otros formatos soportados por la libreria; no se documenta soporte nativo en vLLM, llama.cpp u Ollama (no aplicables a un detector).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26l (este modelo) | 26,3 M | 32,64 | 18,75 | AGPL-3.0 | Hugging Face |
| YOLO26m | no disponible | 33,43 | 19,56 | AGPL-3.0 (familia Ultralytics) | Hugging Face / Ultralytics |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | no disponible | Roboflow / open source |
| YOLO26s | no disponible | 32,98 | 19,61 | AGPL-3.0 (familia Ultralytics) | Hugging Face / Ultralytics |

En mAP@50, YOLO26m supera ligeramente a este checkpoint (33,43 frente a 32,64) con presumiblemente menor coste computacional, mientras que RF-DETR Medium obtiene mejor mAP@50-95 (20,54 frente a 18,75) y una precision y recall notablemente superiores (73,03 y 70,03 frente a 40,17 y 36,45). Los datos de parametros de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Metricas no verificadas de forma independiente: el autor las marca como `verified: false`; conviene reproducirlas antes de usarlas como referencia.
- Precision y recall moderados (40,17 % y 36,45 %), lo que implica un numero relevante de falsos positivos y falsos negativos en produccion.
- mAP@50-95 de 18,75 %: la localizacion precisa de cajas es limitada, especialmente con umbrales IoU altos.
- Dominio restringido a imagenes aereas de UAV tipo UAVDT; el rendimiento puede degradarse en otros dominios (camaras fijas, imagenes satelitales, escenas nocturnas) sin reentrenamiento.
- Licencia AGPL-3.0: el uso en productos o servicios en red puede obligar a liberar el codigo fuente derivado; revisar implicaciones legales antes de un despliegue comercial propietario.
- No se documentan sesgos especificos, pero al entrenarse sobre UAVDT puede heredar sesgos del dataset en cuanto a tipos de vehiculo, condiciones de iluminacion y geografia.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento textual; cualquier integracion conversacional requiere un sistema externo.
- No se dispone de informacion sobre cuantizacion, latencia ni throughput medidos, lo que dificulta planificar el despliegue sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26l
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper UAVDT (arxiv:1804.00518): https://arxiv.org/abs/1804.00518
- Referencia arxiv:2606.03748: https://arxiv.org/abs/2606.03748
