# dronefreak/visdrone-rfdetr-nano

## Resumen

visdrone-rfdetr-nano es un modelo de deteccion de objetos en imagenes aereas obtenido mediante fine-tuning de Roboflow/rf-detr-nano sobre el conjunto VisDrone2019-DET. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que aplica una receta y una evaluacion homogeneas a una familia de detectores sobre el mismo dataset. El modelo resuelve la deteccion de objetos pequenos y densos capturados desde dron (vehiculos, peatones, bicicletas, motocicletas, autobuses y clases afines), un escenario donde los detectores genericos pierden recall por la baja resolucion aparente de cada instancia.

La arquitectura es un Detection Transformer (DETR) en tiempo real de la familia RF-DETR, con backbone derivado de DINOv2, y cuenta con 30,5 millones de parametros. Se distribuye como un checkpoint PyTorch (`checkpoint_best_total.pth`) compatible con la libreria `rfdetr`, con licencia Apache 2.0 en el repositorio, aunque el dataset de entrenamiento impone restricciones adicionales para uso comercial. Es relevante ahora porque RF-DETR propone una alternativa transformer a las familias YOLO con precision competitiva en objetos pequenos, y esta ficha permite comparar su variante Nano frente a detectores YOLO de distintos tamanos bajo una misma evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection Transformer en tiempo real (RF-DETR) con backbone DINOv2 |
| Parametros totales | 30,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se documenta checkpoint PyTorch en float) |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes) |
| Licencia | Apache 2.0 en el repositorio; dataset VisDrone bajo CC BY-NC-SA 3.0 (uso no comercial) |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`); tamano del repo 0,4 GB |
| Tarea / pipeline | object-detection |
| Libreria | rfdetr |
| Resolucion de entrenamiento/evaluacion | 640 px |
| FLOPs | no disponible |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET |
| Modelo base | Roboflow/rf-detr-nano |

## Arquitectura y entrenamiento

El modelo parte de Roboflow/rf-detr-nano, un detector DETR en tiempo real que combina un backbone DINOv2 con un decoder transformer para prediccion de cajas y clases sin anclas ni NMS. El fine-tuning se realizo con la receta de DetectionBench sobre VisDrone2019-DET: 100 epocas planificadas con parada temprana en la epoca 68 (patience 20), batch 14, imagenes a 640 px, optimizador AdamW con learning rate 0,0001 y semilla 42. No se documenta en la informacion disponible el numero de tokens ni el uso de tecnicas de RLHF/DPO, que no aplican a un detector.

El dataset presenta dos caracteristicas que condicionan el entrenamiento: un desequilibrio de clases severo (`car` con el 42,21 % y `pedestrian` con el 23,12 % de las cajas anotadas, frente a `awning-tricycle` con el 0,95 % y `tricycle` con el 1,40 %) y una densidad extrema de objetos pequenos (unas 53 cajas anotadas por imagen, con aproximadamente el 69 % de las cajas ocupando menos del 0,1 % del area de la imagen). La clase `others` no tiene ninguna instancia anotada en el conjunto de entrenamiento, por lo que su AP es siempre 0.

## Capacidades

- Deteccion de objetos en imagenes aereas y de dron a 640 px, con las once clases de VisDrone-DET (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor, others).
- Deteccion de objetos pequenos y muy densos, con un promedio de unas 53 instancias por imagen en el dominio de entrenamiento.
- Inferencia en tiempo real propia de la familia RF-DETR, con prediccion directa de cajas y clases mediante decoder transformer.
- API de inferencia sencilla mediante `rfdetr.RFDETRNano` y `model.predict("image.jpg", threshold=0.25)`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo estrictamente de vision.
- No se documentan capacidades de segmentacion, vision-lenguaje ni seguimiento temporal en la informacion disponible.

## Casos de uso

- Vigilancia y monitorizacion con drones: el modelo detecta vehiculos y peatones en imagenes capturadas desde altitud, aprovechando su entrenamiento especifico sobre objetos que ocupan menos del 0,1 % del area de la imagen.
- Analisis de trafico aereo urbano: la clase `car` alcanza 74,24 de mAP@50 y `bus` 62,48, lo que permite contar y clasificar vehiculos en imagenes de camaras de dron para estudios de congestion.
- Conteo de peatones en eventos o espacios publicos: las clases `pedestrian` y `people` (30,04 y 23,86 de mAP@50) permiten estimar afluencia en imagenes aereas, siempre con umbrales de confianza ajustados por la densidad de objetos.
- Prototipado rapido en pipelines de vision: al cargarse con `rfdetr.RFDETRNano(pretrain_weights=...)` en pocas lineas de Python, sirve para validar ideas de deteccion aerea antes de invertir en modelos mayores como RF-DETR Medium o YOLO26m.
- Investigacion comparativa de detectores: el modelo forma parte de un zoo evaluado con la misma receta y split de test, por lo que es util como linea base reproducible para comparar familias transformer y YOLO.
- Deteccion embebida en plataformas de dron con recursos limitados: sus 30,5 M de parametros y el formato de checkpoint unico de 0,4 GB lo hacen apto para despliegues donde no cabe un detector de mayor tamano, siempre que la precision de deteccion de objetos pequenos sea suficiente.
- Filtrado previo en pipelines de analitica de video aereo: su precision del 69,02 % a la confianza de mejor F1 permite usarlo como etapa de cribado para descartar fotogramas sin objetos de interes antes de un modelo mas costoso.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de VisDrone-DET a 640 px, con metrica mAP de Supervision; precision y recall se calculan a la confianza que maximiza F1 con IoU 0,5.

| Metrica | Valor |
|---|---|
| mAP@50 | 37,92 |
| mAP@50-95 | 20,88 |
| Precision | 69,02 |
| Recall | 46,21 |
| Parametros | 30,5 M |
| FLOPs | no disponible |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 30,04 | 12,08 |
| people | 23,86 | 8,43 |
| bicycle | 16,54 | 6,70 |
| car | 74,24 | 45,23 |
| van | 39,92 | 24,77 |
| truck | 48,56 | 30,87 |
| tricycle | 25,28 | 12,42 |
| awning-tricycle | 21,91 | 11,85 |
| bus | 62,48 | 42,59 |
| motor | 36,35 | 13,84 |
| others | 0,00 | 0,00 |

## Requisitos de hardware

- No se proporciona en la informacion disponible una estimacion de VRAM para inferencia; el modelo tiene 30,5 M de parametros y un checkpoint de 0,4 GB, pero no se documenta el consumo exacto.
- GPU recomendadas: no disponible de forma especifica; al ser un detector en tiempo real de 30,5 M de parametros es plausible su ejecucion en GPU de consumo, aunque el autor no publica mediciones.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: libreria `rfdetr` (PyTorch) con carga del checkpoint mediante `huggingface_hub.hf_hub_download`; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Todos los modelos de la tabla usan la receta de DetectionBench sobre el mismo split de test de VisDrone-DET; los valores de precision y recall siguen la convencion de mejor F1 de cada framework.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 |
| RF-DETR Nano (este modelo) | 37,92 | 20,88 | 69,02 | 46,21 |

Observaciones: RF-DETR Nano obtiene el mAP@50 mas bajo de la tabla, por debajo de todos los YOLO de la comparativa, pero su precision (69,02) es superior a la de todos los YOLO y solo la supera RF-DETR Medium (70,62). Frente a sus hermanos de familia, RF-DETR Medium y Small le sacan 1,7 y 1,2 puntos de mAP@50 respectivamente, con recall superior en ambos casos. La comparativa de parametros, contexto y licencia de los modelos YOLO no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de uso comercial: aunque el repositorio declara Apache 2.0, el dataset VisDrone se distribuye bajo CC BY-NC-SA 3.0 (uso no comercial, solo investigacion), y el autor advierte de que esta restriccion se extiende a cualquier modelo entrenado con el.
- La clase `others` no tiene instancias anotadas en el conjunto de entrenamiento y su AP es siempre 0; no debe usarse en produccion.
- Desequilibrio severo de clases: `car` y `pedestrian` concentran dos tercios de las cajas anotadas, mientras que `awning-tricycle` y `tricycle` son raras, lo que penaliza su deteccion.
- Rendimiento bajo en clases de personas: `pedestrian` (30,04 de mAP@50) y `people` (23,86) estan muy por debajo de `car` (74,24), lo que limita aplicaciones centradas en conteo de personas.
- Recall moderado (46,21): el modelo omite aproximadamente la mitad de los objetos a la confianza de mejor F1, un punto critico en escenarios de seguridad donde los falsos negativos son costosos.
- mAP@50-95 de 20,88, el mas bajo del zoo comparado, indica localizacion de cajas menos precisa que los detectores YOLO.
- Las metricas declaradas no estan verificadas (`verified: false`) y proceden del propio autor.
- Dominio restringido a imagenes aereas de dron a 640 px; no se documenta su comportamiento en imagenes terrestres, otras resoluciones u otras clases.
- No se documentan sesgos demograficos ni geograficos del dataset, aunque VisDrone procede de escenarios urbanos y rurales de China, lo que puede limitar la generalizacion a otras regiones.
- No hay informacion sobre cuantizacion ni despliegue en formatos ligeros, lo que dificulta su integracion en pipelines no PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-rfdetr-nano
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base RF-DETR Nano: https://huggingface.co/Roboflow/rf-detr-nano
- Articulo VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Articulo RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Articulo DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Demo en video del modelo: https://huggingface.co/dronefreak/visdrone-rfdetr-nano/resolve/main/assets/demo_banner.mp4
