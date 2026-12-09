# dronefreak/gc10det-yolo26n

## Resumen

gc10det-yolo26n es un detector de objetos YOLO26n afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET, un benchmark de deteccion de defectos superficiales en superficies metalicas. El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se ha entrenado y evaluado dentro de DetectionBench, un marco de trabajo que busca reproducir recetas de entrenamiento y metricas de evaluacion identicas entre distintos detectores modernos y multiples conjuntos de datos del mundo real.

Se trata de un modelo de vision por computador puramente convolucional (familia YOLO), con 2.526.692 parametros y 6,1 GFLOPs a 640 px, disenado para inferencia en tiempo real en entornos industriales. Su relevancia radica en que ofrece un punto de referencia reproducible y ligero para la inspeccion automatica de calidad en fabricacion, donde la deteccion temprana de defectos como grietas, inclusiones o manchas de aceite es critica.

El modelo se distribuye con licencia AGPL-3.0, esta etiquetado para la libreria ultralytics y su pipeline es object-detection. No se dispone de informacion sobre idiomas ni sobre contexto textual, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos convolucional de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 2.526.692 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch/Ultralytics) |
| FLOPs | 6,1 B a 640 px |
| Tarea | object-detection |
| Conjunto de datos | GC10-DET (10 clases de defectos) |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26n, la variante nano de la familia YOLO26 de Ultralytics, un detector de objetos de una sola etapa basado en redes convolucionales con cabeza de deteccion y asignacion de etiquetas propia de la familia. El modelo tiene 2,6 M de parametros y 6,1 GFLOPs a 640 px, lo que lo situa en el rango de modelos ultraligeros aptos para tiempo real.

El entrenamiento se realizo mediante fine-tuning supervisado sobre el split de entrenamiento de GC10-DET, usando el framework Ultralytics YOLO y la receta estandar de DetectionBench, que unifica hiperparametros y protocolo de evaluacion entre detectores. No se documentan en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset, ni el uso de RLHF/DPO (no procede en vision). Tampoco se detallan innovaciones tecnicas adicionales mas alla de las propias de la familia YOLO26.

## Capacidades

- Deteccion de objetos en imagenes de superficies metalicas, con 10 clases de defectos: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia en tiempo real gracias a su tamano reducido (2,6 M de parametros, 6,1 GFLOPs a 640 px).
- Integracion con la libreria ultralytics para entrenamiento, validacion y prediccion.
- Evaluacion reproducible mediante el pipeline detectionbench-evaluate.
- Capacidades multilingues: no aplica (modelo de vision).
- Soporte de tool calling, agentes y razonamiento multi-paso: no aplica.
- Capacidades especiales (thinking mode, vision generativa, audio): no disponibles.

## Casos de uso

- Inspeccion de calidad en linea de produccion: el modelo se ejecutaria sobre la salida de una camara industrial para detectar defectos superficiales en tiempo real, aprovechando su bajo coste computacional (6,1 GFLOPs) para mantener el ritmo de la cadena.
- Clasificacion y localizacion de defectos en bobinas y chapas metalicas: las clases rolled_pit (mAP@50 de 99,5) y crescent_gap (98,26) permiten un cribado fiable de defectos graves en superficies laminadas.
- Control de calidad en soldadura: la clase welding_line alcanza un mAP@50 de 93,39, lo que lo hace util para verificar cordones de soldadura en piezas fabricadas.
- Deteccion de manchas y residuos: las clases water_spot (93,72) y oil_spot (49,98) permiten identificar contaminacion superficial antes de pintura o recubrimiento.
- Automatizacion de la revision visual en plantas de fabricacion: el modelo puede desplegarse en GPUs de gama baja o en el borde (edge) para sustituir la inspeccion manual en turnos continuos.
- Generacion de datasets etiquetados y benchmarking interno: al formar parte de DetectionBench, sirve como referencia para comparar nuevos detectores con recetas identicas en tareas de defectos superficiales.
- Prototipado rapido en investigacion industrial: su formato best.pt y su integracion con ultralytics permiten reentrenar o adaptar el modelo a nuevas lineas de produccion con pocos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET, con el pipeline detectionbench-evaluate (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 74,25 |
| mAP@50-95 | 38,31 |
| Precision | 80,5 |
| Recall | 67,99 |
| F1 Score | 73,71 |

Comparativa dentro del GC10-DET Model Zoo de DetectionBench:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n (este modelo) | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 28,1 | 9,79 |
| crescent_gap | 98,26 | 62,42 |
| inclusion | 34,08 | 9,78 |
| oil_spot | 49,98 | 21,25 |
| punching_hole | 90,71 | 47,01 |
| rolled_pit | 99,5 | 59,7 |
| silk_spot | 61,07 | 24,27 |
| waist_folding | 93,67 | 46,43 |
| water_spot | 93,72 | 55,46 |
| welding_line | 93,39 | 46,96 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (2,6 M de parametros); el consumo real dependera del tamano de lote y de la resolucion de entrada (640 px por defecto).
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; para entrenamiento se recomienda una GPU con 8-16 GB (RTX 3060, RTX 4070, A100).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer actual e incluso en hardware de borde (Jetson, Raspberry Pi con aceleracion).
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante las utilidades de ultralytics; no se documentan despliegues con vLLM, llama.cpp ni Ollama (no aplican a vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; los 6,1 GFLOPs a 640 px sugieren inferencia en tiempo real en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|
| YOLO26n (este modelo) | 2,6 M | 74,25 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO26s | no disponible | 75,77 | AGPL-3.0 | Ultralytics / DetectionBench |
| YOLOv8n | no disponible | 73,25 | AGPL-3.0 | Ultralytics |
| RF-DETR Small | no disponible | 76,07 | no disponible | DetectionBench |

En terminos de mAP@50, RF-DETR Small y YOLO26s superan ligeramente a este modelo, mientras que YOLOv8n queda por debajo. La ventaja de YOLO26n es su menor coste computacional (2,6 M de parametros, 6,1 GFLOPs) frente a variantes mayores, a costa de un recall inferior (67,99 frente a 74,07 de YOLO26s). No se dispone de datos de parametros ni licencia de los modelos comparados mas alla de lo indicado.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en defectos superficiales de GC10-DET; no es un detector generico y su rendimiento fuera de ese dominio no esta documentado.
- Clases con rendimiento muy bajo: crease (mAP@50 de 28,1) e inclusion (34,08) presentan una deteccion deficiente, lo que limita su uso para esos defectos concretos.
- Recall moderado (67,99): puede dejar pasar defectos reales, un riesgo relevante en control de calidad industrial.
- Riesgo de falsos positivos y de confusion entre clases visualmente similares (por ejemplo, manchas de agua frente a manchas de aceite), segun la matriz de confusion normalizada incluida en la model card.
- Sesgos conocidos: no documentados; el dataset GC10-DET puede no representar todas las condiciones de iluminacion, materiales o camaras industriales.
- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede exigir la publicacion del codigo fuente derivado; revisar implicaciones legales antes de produccion.
- Resultados de benchmarks no verificados de forma independiente (verified: false en el model-index).
- No se documentan limitaciones de idioma ni de contexto por tratarse de un modelo de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26n
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper de referencia (arxiv:2606.03748): https://arxiv.org/abs/2606.03748
