# dronefreak/gc10det-rfdetr-small

## Resumen

gc10det-rfdetr-small es un detector de objetos fine-tuneado por el usuario dronefreak a partir de Roboflow/rf-detr-small, un transformer de deteccion de la familia RF-DETR (Real-Time DETR). El modelo se ha entrenado especificamente sobre el dataset GC10-DET, un conjunto de imagenes de superficies metalicas con diez tipos de defectos industriales (grietas, inclusiones, manchas de aceite, poros de punzonado, lineas de soldadura, etc.). Su proposito es servir como referencia reproducible dentro del framework DetectionBench, que estandariza recetas de entrenamiento y evaluacion para comparar detectores modernos sobre datos reales.

La relevancia de esta ficha es doble. Por un lado, demuestra que un detector basado en DETR con solo 31,8 millones de parametros puede superar a alternativas YOLO mas ligeras en la tarea concreta de inspeccion de superficies metalicas, alcanzando un mAP@50 de 76,07 en el split de test de GC10-DET. Por otro, su licencia Apache-2.0 y su tamano contenido lo hacen directamente desplegable en entornos de control de calidad en fabricacion, sin las restricciones de licencia de otros frameworks. No es un modelo de lenguaje: es vision por computador pura, orientada a deteccion en tiempo real.

El modelo se distribuye como checkpoint PyTorch (.pth) con la libreria rfdetr, pesa 0,3 GB en el repositorio y esta pensado para inferencia sobre imagenes individuales o lotes en pipelines industriales. Su contexto no aplica en el sentido de los LLM; su "ventana" es la resolucion de imagen de entrada, no publicada de forma explicita en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (transformer DETR con backbone convolucional, familia Real-Time DETR) |
| Parametros totales | 31.823.330 (32,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada no publicada) |
| Tipos de cuantizacion | no disponible (checkpoint .pth en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes, sin capacidad linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pth, checkpoint_best_total.pth); safetensors declarado en los tags del repositorio |
| Tarea | Object detection (pipeline: object-detection) |
| Dataset de entrenamiento | dronefreak/GC10-DET (10 clases de defectos en superficie metalica) |
| Modelo base | Roboflow/rf-detr-small |
| Libreria | rfdetr |
| Tamano del repositorio | 0,3 GB |
| FLOPs | no disponible (no publicado upstream) |
| Descargas en Hugging Face | 51 |
| Fecha de creacion | 2026-09-27 |

## Arquitectura y entrenamiento

RF-DETR es una familia de detectores que combina un backbone convolucional con un decoder transformer de tipo DETR, siguiendo la estela de los detectores end-to-end que eliminan las anchors y el post-procesado NMS clasico. La variante Small emplea 31,8 millones de parametros, un orden de magnitud inferior al de los detectores DETR de gran tamano, lo que la situa en la franja de tiempo real. El modelo base Roboflow/rf-detr-small se ha fine-tuneado sobre GC10-DET dentro de DetectionBench, un marco que impone recetas de entrenamiento identicas y un pipeline de evaluacion comun (detectionbench-evaluate) para que las comparaciones entre detectores sean justas.

Los detalles finos del entrenamiento (numero de epochs, aumentos de datos, learning rate, composicion exacta del split) no se detallan en la informacion proporcionada; la model card corta la seccion de configuracion de entrenamiento en la tabla de settings. No se documenta RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de objetos. La innovacion tecnica destacable es la propia arquitectura RF-DETR aplicada a un dominio industrial concreto, junto con la publicacion de un model zoo completo en GC10-DET que permite comparar RF-DETR Small, Medium y Nano contra YOLO26, YOLO11 y YOLOv8 bajo la misma receta.

## Capacidades

- Deteccion de objetos en imagenes de superficies metalicas con diez clases: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Salida de cajas delimitadoras con puntuaciones de confianza por clase, consumible mediante model.predict("imagen.jpg", threshold=0.25).
- Inferencia end-to-end sin NMS manual, propia de la familia DETR.
- Integracion con la libreria rfdetr y con huggingface_hub para descarga y carga del checkpoint.
- Evaluacion estandarizada con Supervision (metricas mAP, precision y recall), lo que facilita la comparacion con otros detectores.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo thinking, vision multimodal ni audio; su unica modalidad de entrada es la imagen.

## Casos de uso

- Control de calidad en linea de produccion de chapa metalica: el modelo se integra en una camara industrial y detecta en tiempo real defectos como rolled_pit o welding_line antes de que la pieza avance a la siguiente estacion. Su mAP@50 de 76,07 y su precision del 87,86 son adecuados para un primer filtro automatico con revision humana de los casos dudosos.
- Inspeccion de superficies en laminacion en frio: las clases crescent_gap (mAP@50 de 97,66) y rolled_pit (100,0) se detectan con altisima fiabilidad, por lo que el modelo sirve para monitorizar lineas de laminado donde estos defectos son criticos y costosos de detectar a ojo.
- Triaje automatizado en laboratorio de materiales: dado un lote de imagenes microscopicas o macro de probetas, el detector preetiqueta las regiones con defectos y reduce el trabajo manual del inspector, que solo valida las detecciones por encima de un umbral de confianza.
- Generacion de datasets etiquetados: el modelo puede usarse como preetiquetador en un bucle de active learning; las detecciones de alta confianza se aceptan y las de baja se corrigen, acelerando la anotacion de nuevas imagenes de defectos.
- Despliegue en edge para plantas sin conectividad cloud: con 31,8 M de parametros y un checkpoint de 0,3 GB, el modelo cabe en GPUs de consumo y en dispositivos embebidos con aceleracion, lo que permite inferencia local en la propia linea de fabricacion.
- Benchmarking interno de detectores: al estar entrenado con la receta estandar de DetectionBench, sirve como linea base reproducible para comparar futuros modelos propios sobre GC10-DET sin reentrenar desde cero.
- Auditoria de proveedores: un fabricante puede procesar lotes de imagenes recibidas de proveedores y cuantificar la tasa de defectos por clase, usando las metricas por clase publicadas para priorizar que defectos revisar manualmente.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET (no verificados de forma independiente, verified: false en el model-index):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 76,07 |
| mAP@50-95 | 42,51 |
| Precision | 87,86 |
| Recall | 65,03 |
| F1 | 74,74 |
| Parametros | 32,1 M |

Comparativa dentro del model zoo de GC10-DET publicado por el autor (mismos datos, misma receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small (este modelo) | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,70 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,80 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Rendimiento por clase (mAP@50 / mAP@50-95, en %):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 25,05 | 12,40 |
| crescent_gap | 97,66 | 60,76 |
| inclusion | 37,42 | 9,83 |
| oil_spot | 69,72 | 26,69 |
| punching_hole | 85,23 | 47,21 |
| rolled_pit | 100,0 | 70,0 |
| silk_spot | 67,20 | 29,15 |
| waist_folding | 88,36 | 55,35 |
| water_spot | 90,57 | 59,33 |
| welding_line | 99,45 | 54,41 |

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada de forma explicita; con 31,8 M de parametros en FP32 el checkpoint ocupa del orden de 0,13 GB, por lo que la inferencia cabe holgadamente en GPUs con 4-8 GB de VRAM, dependiendo de la resolucion de entrada y del tamano de lote.
- GPU recomendadas: cualquier GPU moderna con al menos 8 GB sirve; para produccion en linea se recomiendan NVIDIA T4, L4, RTX 4090 o A100/H100 si se procesan lotes grandes en paralelo. En entornos de fabrica, una Jetson Orin o una RTX A2000 pueden ser suficientes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se ajuste el tamano de lote a la VRAM disponible.
- Opciones de despliegue: la libreria oficial rfdetr (pip install rfdetr) es la via documentada; el checkpoint .pth se carga con rfdetr.RFDETRSmall(pretrain_weights=...). No se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles en la informacion proporcionada. La ausencia de FLOPs publicados impide estimar con rigor el coste computacional por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 en GC10-DET | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gc10det-rfdetr-small | 32,1 M | imagen (resolucion no publicada) | 76,07 | Apache-2.0 | Hugging Face (51 descargas) |
| RF-DETR Medium (mismo autor) | no disponible | imagen | 75,93 | Apache-2.0 (presumible, no confirmado) | Hugging Face, model zoo de DetectionBench |
| YOLO26s (mismo autor) | no disponible | imagen | 75,77 | no disponible en la informacion | model zoo de DetectionBench |
| YOLO11s | no disponible | imagen | 72,54 | AGPL-3.0 en Ultralytics (no confirmado en esta fuente) | Ultralytics / model zoo de DetectionBench |

La comparativa se limita al model zoo del propio autor porque no se dispone de datos de otros detectores fine-tuneados sobre GC10-DET en la informacion proporcionada. Destaca que RF-DETR Small supera a RF-DETR Medium en mAP@50 con menos parametros, y que su precision (87,86) es la mas alta del zoo, aunque su recall (65,03) queda por debajo de YOLO26s (74,07) y YOLOv8n (70,87), lo que sugiere un modelo mas conservador a la hora de emitir detecciones.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y aparecen como no verificados (verified: false) en el model-index; no hay validacion independiente.
- El recall del 65,03 es moderado: el modelo tiende a omitir defectos que YOLO26s o YOLOv8n si detectan. En un contexto de control de calidad, un falso negativo puede ser mas costoso que un falso positivo, por lo que conviene bajar el umbral de confianza y asumir revision humana.
- Rendimiento muy desigual por clase: crease (mAP@50 de 25,05) e inclusion (37,42) son practicamente no detectables con fiabilidad, mientras que rolled_pit y welding_line superan el 99. El modelo no es homogeneo entre tipos de defecto.
- Entrenado exclusivamente sobre GC10-DET (superficies metalicas); no se espera generalizacion a otros dominios visuales sin reentrenamiento.
- No hay informacion sobre sesgos de dominio (iluminacion, tipo de metal, camara) ni sobre la composicion del split de entrenamiento y test, lo que limita la evaluacion de su robustez.
- Licencia Apache-2.0 permite uso comercial, pero el dataset GC10-DET tiene su propia licencia y procedencia, que deben revisarse en su dataset card antes de un despliegue en produccion.
- No se documentan variantes cuantizadas ni exportaciones a formatos de inferencia optimizados (ONNX, TensorRT), lo que puede complicar el despliegue en hardware embebido.
- El repositorio tiene muy poca traccion (51 descargas, 0 likes) y la seccion de configuracion de entrenamiento de la model card esta incompleta, lo que reduce la reproducibilidad declarada.
- Riesgo de alucinacion en sentido estricto no aplica, pero si existe riesgo de falsos positivos con objetos que se parezcan visualmente a defectos; el umbral de 0,25 sugerido por el autor debe calibrarse por caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-rfdetr-small
- Dataset GC10-DET en Hugging Face: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Supervision (metricas de deteccion): https://github.com/roboflow/supervision
- Paper RF-DETR (referencia arxiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DETR original (referencia arxiv:2304.07193): https://arxiv.org/abs/2304.07193
