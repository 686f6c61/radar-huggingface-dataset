# dronefreak/visdrone-rfdetr-medium

## Resumen

`dronefreak/visdrone-rfdetr-medium` es un modelo de deteccion de objetos basado en RF-DETR Medium, un detector transformer en tiempo real desarrollado por Roboflow, afinado sobre el conjunto de datos VisDrone2019-DET para deteccion de objetos en imagenes aereas capturadas desde drones. El autor del fine-tuning es el usuario `dronefreak`, que ha publicado el modelo junto con el repositorio DetectionBench, una receta comun de entrenamiento y evaluacion para distintos modelos sobre VisDrone-DET.

El modelo resuelve el problema de detectar objetos pequenos y densos en imagenes aereas, un escenario especialmente dificil por la altitud de captura: el conjunto de entrenamiento contiene aproximadamente 53 cajas anotadas por imagen de media y cerca del 69 % de las cajas cubren menos del 0,1 % del area de la imagen. Con 33,7 millones de parametros, el modelo se posiciona en la gama media de detectores y ofrece un equilibrio entre precision y coste computacional.

Es relevante ahora porque RF-DETR es una arquitectura reciente (publicada en ICLR 2026) que combina un backbone DINOv2 con un decoder transformer, y este fine-tuning demuestra su aplicabilidad al dominio aereo con una licencia Apache 2.0 en el artefacto del modelo, aunque el dataset subyacente impone restricciones no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detection transformer con backbone DINOv2) |
| Parametros totales | 33,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 (artefacto del modelo); el dataset VisDrone es CC BY-NC-SA 3.0 |
| Formato de pesos | checkpoint PyTorch (`.pth`); el repo incluye safetensors segun tags |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Medium, un detector de objetos tipo detection transformer (DETR) en tiempo real desarrollado por Roboflow. La arquitectura emplea un backbone DINOv2 (Oquab et al., 2023) para la extraccion de caracteristicas visuales y un decoder transformer para la prediccion de cajas y clases, siguiendo el diseno descrito en el paper RF-DETR (Robinson et al., ICLR 2026). El modelo base fue afinado sobre VisDrone2019-DET utilizando la receta de DetectionBench.

El entrenamiento se realizo durante 100 epocas con parada temprana en la epoca 48 (paciencia 20), con un tamano de lote de 12, resolucion de 640 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. No se dispone de informacion sobre el numero total de tokens o imagenes procesadas, ni sobre el uso de tecnicas de aumento de datos o regularizacion especificas. La evaluacion se realiza con la libreria Supervision, calculando mAP a IoU 0,5 y 0,5-0,95, con precision y recall medidos en el umbral de confianza que maximiza F1.

## Capacidades

- Deteccion de objetos en imagenes aereas y capturas de dron, con 10 clases de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Deteccion de objetos pequenos y densos, con capacidad para identificar hasta decenas de objetos por imagen.
- Inferencia en tiempo real gracias a la arquitectura RF-DETR, disenada para deteccion rapida.
- Prediccion con umbral de confianza configurable (`threshold` en el metodo `predict`).
- Integracion con la libreria `rfdetr` de Python y descarga de pesos via `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision por computador.

## Casos de uso

- Vigilancia y monitorizacion aerea con drones: el modelo puede detectar vehiculos, peatones y ciclistas en imagenes capturadas desde altitud, aprovechando su entrenamiento especifico en VisDrone para escenarios de trafico urbano y multitudes.
- Analisis de trafico urbano: permite contar y clasificar vehiculos (car, van, truck, bus) en imagenes aereas, util para estudios de congestion y planificacion de infraestructuras.
- Busqueda y rescate: la deteccion de personas (`pedestrian`, `people`) en imagenes de dron facilita la localizacion de individuos en zonas de desastre o terreno abierto.
- Agricultura de precision: el modelo puede identificar vehiculos y personas en campos de cultivo, aunque su especializacion en clases de VisDrone limita su aplicacion a objetos no incluidos en el dataset.
- Seguridad y control de fronteras: la deteccion de vehiculos y personas en imagenes aereas permite monitorizar areas restringidas o zonas de paso no autorizado.
- Investigacion en vision aerea: sirve como punto de partida (fine-tuning) para dominios especificos, gracias a la licencia Apache 2.0 del artefacto y a la disponibilidad de la receta DetectionBench.
- Benchmarking de detectores: el modelo forma parte del zoo de VisDrone-DET de DetectionBench, util para comparar arquitecturas (RF-DETR frente a familias YOLO) bajo una receta comun de evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test split de VisDrone-DET a 640 px (mAP con Supervision; precision y recall en el umbral que maximiza F1, IoU 0,5):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 39,62 |
| mAP@50-95 (%) | 21,99 |
| Precision (%) | 70,62 |
| Recall (%) | 46,76 |
| Parametros | 33,7 M |
| FLOPs | no disponible |

Comparativa del zoo VisDrone-DET de DetectionBench (mismos datos, misma receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 |
| **RF-DETR Medium** | **39,62** | **21,99** | **70,62** | **46,76** |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 |

Resultados por clase de RF-DETR Medium:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 31,03 | 12,36 |
| people | 25,29 | 9,08 |
| bicycle | 18,60 | 7,41 |
| car | 75,62 | 46,26 |
| van | 42,95 | 26,97 |
| truck | 50,00 | 32,35 |
| tricycle | 27,39 | 13,83 |
| awning-tricycle | 23,19 | 13,06 |
| bus | 64,29 | 43,83 |
| motor | 37,89 | 14,70 |
| others | 0,00 | 0,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 33,7 M de parametros, la huella de pesos en FP32 es de aproximadamente 135 MB, pero no se especifica el consumo real de memoria en inferencia.
- GPU recomendadas: no disponible. Al ser un modelo de deteccion en tiempo real con 33,7 M de parametros, es plausible que funcione en GPUs consumer, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible (sin datos de VRAM verificados).
- Opciones de despliegue: la model card documenta el uso con la libreria `rfdetr` de Python (`rfdetr.RFDETRMedium`) y la descarga de pesos via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RF-DETR Medium (este) | 33,7 M | 39,62 | 21,99 | Apache 2.0 (artefacto); dataset CC BY-NC-SA 3.0 | Hugging Face |
| RF-DETR Small | no disponible | 39,13 | 21,68 | no disponible | Hugging Face / Roboflow |
| RF-DETR Nano | no disponible | 37,92 | 20,88 | no disponible | Hugging Face / Roboflow |
| YOLO11m | no disponible | 48,03 | 28,56 | no disponible | Ultralytics |
| YOLOv8m | no disponible | 45,47 | 26,94 | no disponible | Ultralytics |

RF-DETR Medium obtiene el mayor valor de precision (70,62 %) del zoo, pero su mAP@50 y mAP@50-95 quedan por debajo de los modelos YOLO de gama media (YOLO11m, YOLOv8m) y en linea con los modelos YOLO de gama nano (YOLO26n, YOLOv10n, YOLOv8n). La comparativa de parametros y licencias de los modelos YOLO no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases en el entrenamiento: `car` (42,21 %) y `pedestrian` (23,12 %) representan dos tercios de las cajas anotadas, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son clases raras.
- La clase `others` no tiene ninguna instancia anotada en el conjunto de entrenamiento y es efectivamente inutilizable (siempre 0 AP).
- La licencia del dataset VisDrone es CC BY-NC-SA 3.0 (uso no comercial solo para investigacion), lo que se aplica a cualquier modelo entrenado sobre el, incluido este, pese a que el artefacto del modelo declare Apache 2.0.
- El modelo esta especializado en imagenes aereas de VisDrone; su rendimiento fuera de ese dominio (objetos no aereos, otras clases) no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (aplicable a modelos generativos, no a este detector) ni sobre latencia en produccion.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- No se han publicado datos de cuantizacion ni de despliegue en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/visdrone-rfdetr-medium
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper VisDrone (Zhu et al., 2018): https://arxiv.org/abs/1804.07437
- Modelo base RF-DETR Medium (Roboflow): https://huggingface.co/Roboflow/rf-detr-medium
