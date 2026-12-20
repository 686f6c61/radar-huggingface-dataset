# dronefreak/visdrone-yolov10s

## Resumen

visdrone-yolov10s es un modelo de deteccion de objetos ajustado (fine-tuning) por el usuario dronefreak a partir de Ultralytics/YOLOv10, entrenado sobre el conjunto de datos VisDrone-DET (Voxel51/VisDrone2019-DET). Resuelve el problema de la deteccion de objetos pequenos y densos capturados desde drones a gran altitud, un escenario donde los modelos genericos rinden de forma pobre.

El modelo tiene 8,1 millones de parametros (8.117.170 segun los metadatos del Hub) y se evalua a 1280 px con 100,4 GFLOPs. En el split de test de VisDrone-DET alcanza un mAP@50 del 44,51 % y un mAP@50-95 del 26,28 %, con una precision del 55,97 % y un recall del 45,61 %.

Es relevante porque forma parte de un zoo comparativo de modelos YOLO y RF-DETR entrenados con la misma receta (DetectionBench), lo que permite comparar familias de detectores en condiciones equivalentes sobre el mismo dataset aereo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector de una sola etapa, end-to-end sin NMS) |
| Parametros totales | 8.117.170 (8,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (metadatos del Hub); el ejemplo de uso descarga `best.pt` (PyTorch) |
| Libreria | ultralytics |
| Tarea | object-detection |
| Modelo base | Ultralytics/YOLOv10 |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET |
| Resolucion de evaluacion | 1280 px |
| FLOPs | 100,4 GFLOPs a 1280 px |

## Arquitectura y entrenamiento

El modelo se basa en YOLOv10, un detector de objetos en una sola etapa que elimina la necesidad de supresion no maxima (NMS) mediante un entrenamiento dual con asignacion consistente, lo que permite inferencia end-to-end. La variante "s" (small) cuenta con 8,1 M de parametros y 100,4 GFLOPs a 1280 px.

El ajuste se realizo con la receta de DetectionBench sobre VisDrone-DET durante 100 epocas (detenido en la 84), con paciencia de 25, batch automatico, resolucion de 1280 px, optimizador SGD con learning rate 0,01 y semilla 0. El conjunto de entrenamiento presenta un desequilibrio severo de clases: `car` (42,21 %) y `pedestrian` (23,12 %) representan dos tercios de las cajas anotadas, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son raras; la clase `others` no tiene ninguna instancia anotada en entrenamiento. Ademas, hay una densidad extrema de objetos pequenos: unas 53 cajas por imagen de media, con aproximadamente el 69 % de las cajas cubriendo menos del 0,1 % del area de la imagen.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones, con 10 clases de VisDrone-DET: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Deteccion de objetos pequenos y densos (escenario de alta altitud).
- Inferencia end-to-end sin NMS gracias a la arquitectura YOLOv10.
- API de inferencia y visualizacion mediante la libreria Ultralytics (`model.predict`, `results[0].show()`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Vigilancia y monitorizacion de trafico aereo con drones: el modelo detecta vehiculos (car, van, truck, bus) y peatones en imagenes de alta resolucion, adecuado porque fue ajustado especificamente sobre imagenes aereas de VisDrone con objetos pequenos.
- Conteo de vehiculos y personas en imagenes de dron: la densidad media de ~53 cajas por imagen encaja con tareas de conteo en escenarios concurridos, aunque el recall del 45,61 % limita la exhaustividad.
- Analisis de imagenes de vigilancia urbana: deteccion de peatones y vehiculos en entornos urbanos capturados desde el aire, con la clase `car` alcanzando un mAP@50 del 82,15 %.
- Investigacion en deteccion de objetos pequenos: el modelo sirve como referencia del zoo DetectionBench para comparar familias YOLO y RF-DETR bajo la misma receta y evaluacion.
- Integracion en pipelines de vision con Ultralytics: el ejemplo de inicio rapido permite cargar `best.pt` desde el Hub y ejecutar predicciones con un umbral de confianza configurable (`conf=0.25`).
- Prototipado de sistemas de inspeccion aerea: util para validar la viabilidad de deteccion en escenarios de dron antes de invertir en modelos mayores (YOLO26m, YOLO11m) con mejor mAP.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split de test, 1280 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1). No verificados por el Hub.

| Metrica | Valor |
|---|---|
| mAP@50 (test split) | 44,51 % |
| mAP@50-95 (test split) | 26,28 % |
| Precision (test split) | 55,97 % |
| Recall (test split) | 45,61 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 45,08 | 19,12 |
| people | 28,09 | 10,43 |
| bicycle | 21,19 | 10,01 |
| car | 82,15 | 53,55 |
| van | 47,92 | 33,41 |
| truck | 53,03 | 35,53 |
| tricycle | 30,22 | 17,05 |
| awning-tricycle | 26,75 | 16,39 |
| bus | 64,83 | 47,10 |
| motor | 45,88 | 20,26 |
| others | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 8,1 M de parametros el modelo es ligero y cabe en cualquier GPU consumer, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con soporte CUDA es suficiente.
- Cabe en GPU consumer: si, por el reducido numero de parametros (8,1 M), aunque no se especifican modelos concretos.
- Opciones de despliegue: libreria Ultralytics (PyTorch) mediante `huggingface_hub` y `ultralytics`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparativa del zoo VisDrone-DET del autor (misma receta DetectionBench, split de test). Todos los modelos comparten la licencia y disponibilidad del zoo; los datos de parametros de los modelos alternativos no se detallan en la informacion disponible.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 |
| **YOLOv10s (este modelo)** | **44,51** | **26,28** | **55,97** | **45,61** |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 |
| YOLO26n | 39,9 | 22,95 | 51,14 | 42,08 |
| YOLOv10n | 39,8 | 23,08 | 51,22 | 41,5 |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 |

En la categoria de modelos pequenos, YOLOv10s se situa por detras de YOLOv9s (45,38 mAP@50) y YOLO26s (44,87) y por delante de YOLO11s (43,64) y YOLOv8s (43,47). Los modelos medianos (YOLO26m, YOLO11m, YOLOv9m, YOLOv10m) superan al modelo en mAP, pero con mayor coste computacional.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` y `pedestrian` dominan el entrenamiento; `awning-tricycle` y `tricycle` son raras y `others` no tiene ninguna instancia anotada, por lo que su AP es siempre 0 y la clase es efectivamente inutilizable.
- Rendimiento bajo en clases minoritarias: bicycle (21,19 mAP@50), awning-tricycle (26,75) y tricycle (30,22) tienen resultados muy inferiores a car (82,15).
- Objetos pequenos: el 69 % de las cajas cubren menos del 0,1 % del area de imagen, lo que limita el recall (45,61 %) en deteccion de objetos diminutos.
- Riesgo de alucinacion y falsos positivos: como detector de objetos, puede generar detecciones espurias en escenarios con confianza baja; se recomienda ajustar el umbral (`conf`) en produccion.
- Licencia: el modelo se publica bajo AGPL-3.0, pero el dataset VisDrone original se distribuye bajo CC BY-NC-SA 3.0 (solo uso no comercial en investigacion), lo que se aplica a cualquier modelo entrenado con el, incluido este. No es apto para uso comercial sin revisar las condiciones del dataset.
- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false` y proceden del propio autor.
- Disponibilidad limitada: 134 descargas y 0 likes en el Hub; no hay garantia de mantenimiento ni soporte.
- No es un modelo de lenguaje: no dispone de capacidades de texto, razonamiento, tool calling ni multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10s
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Modelo base Ultralytics YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
