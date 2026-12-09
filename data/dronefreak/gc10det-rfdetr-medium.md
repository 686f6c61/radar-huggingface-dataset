# dronefreak/gc10det-rfdetr-medium

## Resumen

RF-DETR Medium Finetuned on GC10-DET es un detector de objetos especializado en defectos superficiales sobre laminas metalicas, publicado por el usuario dronefreak como parte del proyecto DetectionBench. Se trata de un ajuste fino (finetune) del modelo base Roboflow/rf-detr-medium sobre el conjunto de datos GC10-DET, un benchmark publico de inspeccion industrial con diez clases de defectos (arrugas, inclusiones, poros, manchas de aceite, lineas de soldadura, etc.).

El modelo resuelve un problema concreto de control de calidad en fabricacion: la deteccion automatica y localizacion de defectos en superficies metalicas durante el proceso productivo. Frente a alternativas de la familia YOLO, RF-DETR emplea una arquitectura transformer de deteccion (DETR) con un backbone moderno, lo que le permite competir en precision con detectores convolucionales mas ligeros.

Con 33,4 millones de parametros y un peso de repositorio de 0,3 GB, es un modelo compacto y facil de desplegar. Alcanza 75,93 de mAP@50 y 41,93 de mAP@50-95 en el split de test de GC10-DET, situandose en la parte alta de la tabla comparativa del propio proyecto DetectionBench. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion (RF-DETR, familia DETR) |
| Parametros totales | 33.399.618 (33,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo parte de Roboflow/rf-detr-medium, un detector de la familia DETR (Detection Transformer) que combina un backbone de extraccion de caracteristicas con un decodificador transformer que predice conjuntos de cajas y clases de forma directa, sin necesidad de anchors ni de supresion no maxima (NMS) post-procesado. RF-DETR se presenta como una variante optimizada de DETR orientada a precision y velocidad en tareas de deteccion general.

El ajuste fino se realizo sobre el conjunto GC10-DET, que contiene imagenes de superficies metalicas con diez tipos de defectos anotados. La model card no detalla el numero de tokens, la composicion exacta del dataset, la resolucion de entrenamiento ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Tampoco se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion, algo esperable en un modelo de vision puro. La evaluacion se realizo con el pipeline estandar de DetectionBench y las metricas de la libreria Supervision.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica defectos superficiales en laminas metalicas.
- Diez clases de defectos: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Prediccion con umbral configurable (por defecto 0,25 en el ejemplo de uso).
- Salida de cajas delimitadoras con clase y puntuacion de confianza.
- Integracion con la libreria `rfdetr` y descarga de pesos via `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo thinking, vision adicional ni audio.

## Casos de uso

- Control de calidad en linea de produccion: el modelo inspecciona imagenes de laminas metalicas capturadas por camaras industriales y marca defectos como poros o inclusiones en tiempo real, permitiendo descartar piezas defectuosas antes del empaquetado.
- Inspeccion de superficies en siderurgia: deteccion de arrugas (waist_folding) y lineas de soldadura defectuosas en bobinas de acero, con la ventaja de que el modelo ya esta especializado en esas clases concretas.
- Auditoria post-produccion por lotes: procesado batch de imagenes historicas para identificar defectos no detectados manualmente, usando el modelo como segunda opinion sobre el archivo fotografico de la planta.
- Integracion en pipelines de vision artificial existentes: al exportarse como checkpoint PyTorch y cargarse con la libreria `rfdetr`, puede insertarse en sistemas de inspeccion ya desplegados que usen OpenCV o Supervision para el post-procesado.
- Prototipado rapido de sistemas de inspeccion: gracias a su tamano reducido (33 M de parametros) y licencia Apache 2.0, sirve como base para validar una prueba de concepto de deteccion de defectos antes de invertir en un modelo propio a mayor escala.
- Investigacion comparativa de detectores: util como referencia reproducible en estudios que comparen RF-DETR con YOLO u otros detectores sobre el mismo benchmark GC10-DET, ya que DetectionBench publica recetas identicas.
- Deteccion de manchas de aceite y agua (oil_spot, water_spot): escenarios de mantenimiento predictivo donde la presencia de residuos liquidos indica fallos en el proceso de lubricacion o refrigeracion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 75,93 |
| mAP@50-95 | 41,93 |
| Precision | 78,25 |
| Recall | 67,76 |
| F1 | 72,63 |
| Parametros | 33,7 M |
| FLOPs | no disponible |

Comparativa dentro del zoo de modelos de DetectionBench sobre GC10-DET:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| **RF-DETR Medium (este)** | **75,93** | **41,93** | **78,25** | **67,76** |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,70 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,80 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 26,32 | 15,56 |
| crescent_gap | 96,50 | 60,33 |
| inclusion | 45,13 | 9,98 |
| oil_spot | 65,61 | 25,00 |
| punching_hole | 87,56 | 47,93 |
| rolled_pit | 100,00 | 70,00 |
| silk_spot | 63,55 | 29,36 |
| waist_folding | 91,21 | 50,75 |
| water_spot | 86,43 | 59,12 |
| welding_line | 96,96 | 51,31 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 33,4 M de parametros en precision FP32 el peso ronda los 134 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA moderna (RTX 3060, RTX 4090, A100, H100) es suficiente; el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: la model card solo documenta el uso via la libreria `rfdetr` con `RFDETRMedium` y descarga de pesos desde Hugging Face. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo). El checkpoint es un `.pth` de PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|
| RF-DETR Medium (este) | 33,4 M | 75,93 | Apache 2.0 | Hugging Face |
| RF-DETR Small | no disponible | 76,07 | Apache 2.0 (presumible, segun base) | Hugging Face |
| RF-DETR Nano | no disponible | 70,17 | Apache 2.0 (presumible, segun base) | Hugging Face |
| YOLO26s | no disponible | 75,77 | no disponible | no disponible |
| YOLOv8s | no disponible | 72,54 | no disponible | no disponible |

El modelo se situa en la parte alta de la tabla de DetectionBench: solo RF-DETR Small le supera ligeramente en mAP@50 (76,07 frente a 75,93), aunque este ultimo tiene mayor precision y menor recall. Frente a YOLO26s, la diferencia en mAP@50 es minima (0,16 puntos), pero la ventaja en mAP@50-95 es notable (41,93 frente a 38,15).

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las diez clases de defectos de GC10-DET; no generaliza a otros tipos de defectos ni a otras superficies sin reentrenamiento.
- El rendimiento es muy desigual por clase: `crease` (26,32 mAP@50) e `inclusion` (45,13 mAP@50) son claramente debiles, mientras que `rolled_pit` alcanza 100,0. En produccion, estas clases requeririan umbrales o modelos complementarios.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- No se documentan sesgos, pero al entrenarse sobre un dataset industrial concreto puede heredar sesgos de iluminacion, material o camara del dataset original.
- Riesgo de alucinacion: como todo detector, puede producir falsos positivos en texturas que se parezcan a defectos; el umbral de confianza debe calibrarse por clase.
- No hay informacion sobre el numero de imagenes de entrenamiento, la resolucion ni el regimen de aumento, lo que dificulta estimar su robustez fuera del dominio.
- Licencia Apache 2.0 permite uso comercial, pero el dataset GC10-DET tiene su propia licencia y procedencia que conviene revisar en su dataset card antes de un despliegue productivo.
- No soporta entrada de texto ni instrucciones en lenguaje natural: es un detector puro, no un modelo multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-rfdetr-medium
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Libreria Supervision: https://github.com/roboflow/supervision
- Paper de referencia (arxiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper de referencia (arxiv:2304.07193): https://arxiv.org/abs/2304.07193
