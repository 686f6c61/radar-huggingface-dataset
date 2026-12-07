# dronefreak/uavdt-yolo26s

## Resumen

uavdt-yolo26s es un detector de objetos YOLO26s afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imagenes aereas captadas por drones para deteccion de vehiculos en entornos de trafico. El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se ha entrenado y evaluado dentro del framework DetectionBench, un proyecto que busca reproducir recetas de entrenamiento y metricas de evaluacion identicas entre distintos detectores modernos para permitir comparaciones justas.

Se trata de un modelo convolutional de una sola etapa orientado a deteccion de objetos con 9.988.170 parametros (aproximadamente 10 millones) y 22,8 GFLOPs a 640 px de resolucion de entrada. Su relevancia radica en que forma parte de un zoo de modelos UAVDT publico y transparente, donde se comparan YOLO26, YOLOv8, YOLOv9, YOLOv10, YOLO11 y RF-DETR bajo el mismo pipeline, lo que permite a desarrolladores e investigadores elegir un checkpoint con datos de rendimiento comparables.

El checkpoint alcanza un mAP@50 de 32,98 % y un mAP@50-95 de 19,61 % en el split de test de UAVDT, con una precision de 43,86 % y un recall de 40,38 %. Es un modelo pequeno, rapido y ligero, pensado para despliegue en entornos con recursos limitados donde la deteccion de vehiculos en imagen aerea es la tarea principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector convolucional de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 9.988.170 (aprox. 10,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch, libreria ultralytics) |
| Resolucion de entrada | 640 px (FLOPs declarados a esta resolucion) |
| FLOPs | 22,8 B a 640 px |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Modelo base | Ultralytics/YOLO26 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es YOLO26s, un detector de objetos de una sola etapa de la familia Ultralytics YOLO, que emplea una red troncal convolucional y cabezas de deteccion para predecir cajas delimitadoras y clases directamente en una sola pasada. El checkpoint parte de los pesos preentrenados de Ultralytics/YOLO26 y se afina sobre el conjunto UAVDT, un dataset de imagenes aereas de drones con anotaciones de vehiculos en escenarios de trafico y vigilancia. El modelo cuenta con 9.988.170 parametros y 22,8 GFLOPs a 640 px, lo que lo situa en el rango de modelos pequenos de la familia.

El entrenamiento y la evaluacion se realizaron dentro de DetectionBench, un framework que estandariza la receta de entrenamiento y las metricas de evaluacion (mediante la herramienta detectionbench-evaluate) para que todos los detectores comparados se entrenen y midan de forma identica. No se detalla en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos especificas mas alla de las habituales en el pipeline de Ultralytics. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, ya que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas por drones, con foco en vehiculos en escenarios de trafico y vigilancia.
- Deteccion de objetos pequenos en imagenes de alta resolucion, una de las dificultades principales de UAVDT.
- Inferencia sobre imagenes individuales y flujos de video mediante la API de Ultralytics (model.predict).
- Integracion con el ecosistema Ultralytics: carga de pesos, entrenamiento adicional, validacion y exportacion a otros formatos.
- Soporte de umbral de confianza configurable (conf) para ajustar precision y recall en produccion.
- Capacidades multilingues: no aplica (modelo de vision).
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Razonamiento multi-paso y agentes: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Vigilancia de trafico con drones: el modelo detecta vehiculos en imagenes aereas de UAVDT y puede integrarse en pipelines de analisis de trafico para contar y localizar vehiculos en tiempo real, aprovechando su bajo coste computacional (22,8 GFLOPs a 640 px).
- Monitorizacion de aparcamientos: con 10 millones de parametros, el modelo cabe en dispositivos de borde y puede desplegarse en camaras o drones para estimar la ocupacion de plazas a partir de imagenes aereas.
- Analisis de congestión urbana: procesando secuencias de video de drones, el detector permite estimar densidad y flujo de vehiculos en vias, aunque su recall del 40,38 % exige validacion previa en el escenario concreto.
- Investigacion en deteccion de objetos pequenos: sirve como linea base reproducible dentro de DetectionBench para comparar YOLO26s con YOLOv8, YOLOv9, YOLOv10, YOLO11 y RF-DETR bajo la misma receta.
- Prototipado rapido en vision por computador: la carga con dos lineas de codigo (hf_hub_download y YOLO) permite validar rapidamente si el modelo es adecuado antes de invertir en un entrenamiento propio.
- Sistemas de alerta temprana en infraestructuras: deteccion de vehiculos no autorizados o acumulaciones anomalas en carreteras y recintos monitorizados por UAV, con la salvedad de que la licencia AGPL-3.0 condiciona el despliegue comercial.
- Docencia y formacion: ejemplo practico de fine-tuning de un detector Ultralytics sobre un dataset aereo, con metricas publicadas y pipeline de evaluacion reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT, no verificados de forma independiente:

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 32,98 |
| mAP@50-95 | 19,61 |
| Precision | 43,86 |
| Recall | 40,38 |
| F1 Score | 42,05 |

Comparativa dentro del zoo UAVDT de DetectionBench (mismos datos y pipeline de evaluacion, segun el autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| **YOLO26s (este modelo)** | **32,98** | **19,61** | **43,86** | **40,38** |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 9,99 M de parametros y 22,8 GFLOPs a 640 px, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer moderna (el peso en FP32 ronda los 40 MB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento adicional se recomienda una RTX 3060 o superior, y para lotes grandes o entrenamiento desde cero, A100 o H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos anos (GTX 1650, RTX 3060, RTX 4090, etc.), asi como en dispositivos de borde.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO y otros formatos soportados por la libreria; no se documenta soporte nativo de vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el bajo numero de FLOPs sugiere latencias de milisegundos en GPU moderna, pero no se aportan mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s (este modelo) | 10,0 M | 640 px | 32,98 | AGPL-3.0 | Hugging Face |
| YOLO26m | no disponible | 640 px | 33,43 | AGPL-3.0 (presumible, familia Ultralytics) | Hugging Face / Ultralytics |
| RF-DETR Medium | no disponible | no disponible | 33,28 | no disponible | Hugging Face |
| YOLOv9s | no disponible | 640 px | 31,82 | no disponible | Hugging Face / Ultralytics |
| YOLO11s | no disponible | 640 px | 29,10 | AGPL-3.0 (presumible, familia Ultralytics) | Hugging Face / Ultralytics |

La comparativa se limita al zoo UAVDT de DetectionBench, ya que no se dispone de datos de parametros ni contexto para el resto de modelos. Destaca que YOLO26s obtiene un mAP@50 cercano al de YOLO26m (33,43) con presumiblemente menos coste computacional, y que los modelos RF-DETR logran precisiones y recalls muy superiores (73-74 % y 67-72 %) con mAP@50 similar, lo que sugiere un comportamiento distinto en el equilibrio precision-recall.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false en el model-index).
- El recall del 40,38 % es bajo para muchas aplicaciones de produccion; se esperan falsos negativos frecuentes en escenarios distintos al de entrenamiento.
- El modelo esta especializado en imagenes aereas de UAVDT y su generalizacion a otras camaras, altitudes, condiciones meteorologicas o tipos de vehiculo no esta documentada.
- No se documentan sesgos conocidos, pero al entrenarse sobre un dataset de trafico aereo concreto puede heredar sesgos de composicion del dataset (tipos de vehiculo, horarios, geografia).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de detecciones falsas positivas con confianza alta en imagenes fuera de dominio.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; es una restriccion importante para produccion.
- No se documentan tipos de cuantizacion ni variantes optimizadas; el despliegue en hardware especifico requerira exportacion y validacion propias.
- El modelo no soporta texto, tool calling ni razonamiento multi-paso; no debe confundirse con un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper referenciado (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Demo banner (video): https://huggingface.co/dronefreak/uavdt-yolo26s/resolve/main/assets/demo_banner.mp4
- Demo banner (poster): https://huggingface.co/dronefreak/uavdt-yolo26s/resolve/main/assets/demo_banner_poster.jpg
