# dronefreak/gc10det-rfdetr-nano

## Resumen

gc10det-rfdetr-nano es un detector de objetos especializado en defectos superficiales sobre chapa metalica, resultado del ajuste fino del modelo base Roboflow/rf-detr-nano sobre el conjunto de datos GC10-DET. Lo publica el usuario dronefreak como parte de DetectionBench, un marco de evaluacion reproducible que aplica recetas de entrenamiento y metricas identicas a distintos detectores modernos sobre varios conjuntos de datos reales. El modelo resuelve la tarea de inspeccion industrial automatizada: localizar y clasificar diez tipos de defectos (arrugas, inclusiones, manchas de aceite, poros, lineas de soldadura, etc.) en imagenes de superficie metalica.

Tecnicamente es un transformer de deteccion (familia DETR, en la variante RF-DETR de Roboflow) con 30,18 millones de parametros en formato safetensors, licencia Apache 2.0 y un tamano de repositorio de 0,2 GB. Su relevancia actual radica en que ofrece un punto de referencia abierto y verificable para control de calidad industrial: el autor publica no solo las metricas globales (mAP@50 de 70,17 %), sino tambien el rendimiento por clase y una comparativa contra una docena de detectores YOLO y RF-DETR evaluados con la misma receta.

El modelo esta pensado para desarrolladores e investigadores que necesitan incorporar deteccion de defectos en pipelines de manufactura sin depender de pesos propietarios, y que valoran la trazabilidad de la evaluacion tanto como el rendimiento bruto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer de deteccion de la familia DETR), variante Nano |
| Parametros totales | 30.179.458 (30,5 M segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en el repositorio; checkpoint de PyTorch `checkpoint_best_total.pth` para carga con la libreria rfdetr |
| Tarea | object-detection |
| Libreria | rfdetr |
| Modelo base | Roboflow/rf-detr-nano |
| Dataset de entrenamiento | dronefreak/GC10-DET |
| Tamano del repositorio | 0,2 GB |
| Descargas | 37 |
| Fecha de creacion | 2026-09-27 |
| Ultima actualizacion | 2026-11-21 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RF-DETR, una implementacion de deteccion basada en transformers de la familia DETR que sustituye las heuristicas de anclas y NMS de los detectores tipo YOLO por un mecanismo de consultas aprendidas y asignacion bipartita de predicciones. La variante Nano es la mas pequena de la familia y cuenta con 30,5 millones de parametros, lo que la situa en el rango de los detectores ligeros orientados a inferencia en tiempo real. El modelo parte de los pesos preentrenados de Roboflow/rf-detr-nano y se ajusta fino sobre el conjunto GC10-DET.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento (no aplica en vision), de la composicion exacta del dataset mas alla de las diez clases de defectos, ni de si se aplicaron tecnicas de aumento de datos, destilacion o ajuste con refuerzo. La model card menciona una seccion de configuracion de entrenamiento que aparece truncada, por lo que los hiperparametros concretos (resolucion de entrada, numero de epocas, learning rate, batch size) no estan disponibles. La evaluacion se realizo con el pipeline estandar de DetectionBench (`detectionbench-evaluate`) y con las metricas de deteccion de la libreria Supervision de Roboflow. Los FLOPs no estan publicados.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica diez tipos de defectos superficiales sobre chapa metalica (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot, welding_line).
- Salida de cajas delimitadoras con puntuacion de confianza, consumible mediante `model.predict("imagen.jpg", threshold=0.25)`.
- Ajuste del umbral de confianza en inferencia para equilibrar precision y recall segun la aplicacion.
- Integracion con el ecosistema Supervision de Roboflow para visualizacion y metricas.
- Capacidad de ajuste fino adicional sobre otros conjuntos de defectos, al estar publicado bajo Apache 2.0 y con la receta de DetectionBench.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Inspeccion de calidad en linea de produccion de chapa: el modelo se ejecuta sobre las imagenes capturadas por camaras industriales al final de la linea y marca cada pieza con defectos detectados, permitiendo el rechazo automatico antes del empaquetado. Su tamano de 30,5 M de parametros facilita el despliegue en GPUs de gama media o incluso en dispositivos edge.
- Clasificacion y triaje de defectos en lotes historicos: dado que distingue diez clases concretas, se puede usar para etiquetar retrospectivamente archivos de imagenes de fabricacion y alimentar analisis de causa raiz por tipo de defecto (por ejemplo, correlacionar picos de `welding_line` con turnos o proveedores especificos).
- Control de calidad en fabricacion de tubos y perfiles metalicos: las clases `crescent_gap`, `rolled_pit` y `waist_folding` son tipicas de este dominio; el modelo permite montar un sistema de alerta temprana que notifique al operario cuando la tasa de deteccion supera un umbral configurable.
- Generacion de datasets aumentados y preetiquetado: el detector sirve como modelo docente para preetiquetar nuevas imagenes no anotadas y reducir el coste de anotacion manual en proyectos de vision industrial, revisando despues las predicciones con Supervision.
- Benchmarking interno de detectores: al formar parte de DetectionBench, se puede usar como linea base reproducible al evaluar nuevos detectores o recetas de entrenamiento sobre GC10-DET, comparando mAP@50, mAP@50-95, precision y recall con la misma metodologia.
- Investigacion academica en deteccion de defectos: su licencia Apache 2.0 y la publicacion de metricas por clase lo hacen adecuado para estudios comparativos y para reproducir experimentos sin restricciones de uso comercial.
- Integracion en sistemas MES/ERP de planta: las detecciones se pueden enviar como eventos estructurados al sistema de ejecucion de manufactura para trazabilidad por pieza y lote.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET (no verificados de forma independiente, `verified: false` en el model-index):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 70,17 |
| mAP@50-95 | 38,06 |
| Precision | 77,08 |
| Recall | 71,04 |
| F1 | 73,94 |

Comparativa dentro del model zoo de GC10-DET publicado por el autor (misma receta de evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,70 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,80 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano (este modelo) | 70,17 | 38,06 | 77,08 | 71,04 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 17,32 | 10,90 |
| crescent_gap | 92,39 | 61,81 |
| inclusion | 50,13 | 11,40 |
| oil_spot | 55,59 | 22,62 |
| punching_hole | 90,98 | 47,98 |
| rolled_pit | 50,00 | 30,00 |
| silk_spot | 66,84 | 31,89 |
| waist_folding | 92,57 | 62,19 |
| water_spot | 86,60 | 54,29 |
| welding_line | 99,31 | 47,52 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 30,5 M de parametros, los pesos en FP32 ocupan aproximadamente 120 MB y en FP16 unos 60 MB; el consumo real dependera de la resolucion de entrada y del batch, pero deberia mantenerse por debajo de 1-2 GB en la mayoria de configuraciones.
- GPU recomendadas: al ser un modelo Nano, cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien es apto para GPUs de datacenter (A100, H100) cuando se prioriza throughput masivo por lote.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: la libreria oficial `rfdetr` (con `RFDETRNano` y `predict`); el checkpoint se descarga via `huggingface_hub`. No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|
| RF-DETR Nano (este modelo) | 30,5 M | 70,17 | Apache 2.0 | Hugging Face |
| RF-DETR Small | no disponible | 76,07 | Apache 2.0 (modelo base Roboflow) | Hugging Face |
| YOLO26n | no disponible | 74,25 | no disponible en la informacion | no disponible |
| YOLOv8n | no disponible | 73,25 | AGPL-3.0 (Ultralytics, no confirmado en la informacion) | no disponible |
| YOLO11n | no disponible | 70,44 | AGPL-3.0 (Ultralytics, no confirmado en la informacion) | no disponible |

El modelo se situa en el rango bajo de mAP@50 del model zoo, pero destaca en recall (71,04), superior al de RF-DETR Small (65,03) y RF-DETR Medium (67,76). Frente a los YOLO nano, su mAP@50-95 (38,06) es competitivo pero no lider. La ventaja principal es la licencia Apache 2.0 sin las restricciones de copyleft de Ultralytics y la publicacion transparente de metricas por clase.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El rendimiento es muy desigual por clase: `crease` obtiene un mAP@50 de solo 17,32 % y `inclusion` un mAP@50-95 de 11,40 %, por lo que estos defectos no son fiables en produccion sin un umbral y una revision humana adecuados.
- El modelo esta entrenado exclusivamente sobre GC10-DET (chapa metalica); no se espera que generalice a otros materiales, iluminaciones o dominios industriales sin reentrenamiento.
- Riesgo de falsos positivos y negativos en condiciones de imagen distintas a las del dataset (iluminacion, angulo, resolucion, oclusiones).
- No se dispone de informacion sobre sesgos del dataset ni sobre la diversidad de las condiciones de captura.
- La seccion de configuracion de entrenamiento de la model card esta truncada, lo que dificulta la reproducibilidad exacta del ajuste fino.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base Roboflow/rf-detr-nano y del dataset GC10-DET antes de un uso comercial.
- No dispone de capacidades de texto, tool calling ni agentes; cualquier sistema que lo integre debe gestionar la logica de negocio externamente.
- El numero de descargas (37) y de likes (0) es muy bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-rfdetr-nano
- Dataset GC10-DET en Hugging Face: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Libreria Supervision de Roboflow: https://github.com/roboflow/supervision
- Modelo base RF-DETR Nano: https://huggingface.co/Roboflow/rf-detr-nano
- Paper de referencia (arxiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper de referencia (arxiv:2304.07193): https://arxiv.org/abs/2304.07193
