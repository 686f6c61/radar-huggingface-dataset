# dronefreak/visdrone-yolo26s

## Resumen

visdrone-yolo26s es un modelo de deteccion de objetos ajustado (fine-tuned) sobre VisDrone-DET, un conjunto de datos de imagenes aereas capturadas desde drones. Lo publica el usuario dronefreak en Hugging Face y parte de Ultralytics/YOLO26, la arquitectura YOLO26 en su variante "s" (small), con 9.994.362 parametros.

El modelo resuelve el problema de la deteccion de objetos pequenos y densos en imagenes aereas: VisDrone contiene de media unas 53 cajas anotadas por imagen y cerca del 69% de ellas cubren menos del 0,1% del area de la imagen. Con 44,87 de mAP@50 y 26,43 de mAP@50-95 en el split de test a 1280 px, supone una alternativa muy ligera (10,0 M de parametros, 91,2 GFLOPs) y rapida (2,65 ms, 377 FPS con TensorRT bf16 en una RTX 4070 SUPER) para despliegue en sistemas con drones o vigilancia aerea.

Es relevante ahora porque forma parte de un zoo de modelos VisDrone-DET publicado con la receta y evaluacion comunes de DetectionBench, lo que permite comparar directamente YOLO26, YOLO11, YOLOv9, YOLOv10, YOLOv8 y RF-DETR bajo las mismas condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante small, red neuronal convolucional de deteccion de objetos en una etapa) |
| Parametros totales | 9.994.362 (10,0 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada evaluada a 1280 px |
| Tipos de cuantizacion | no disponible de forma explicita en la ficha; la latencia declarada usa TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | agpl-3.0 (con advertencia adicional por el dataset VisDrone, CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors y PyTorch (best.pt); libreria ultralytics |

## Arquitectura y entrenamiento

La arquitectura base es Ultralytics YOLO26 en su variante small, un detector en una etapa con 10,0 M de parametros y 91,2 GFLOPs a 1280 px. El entrenamiento parte de los pesos preentrenados de Ultralytics/YOLO26 y se ajusta sobre Voxel51/VisDrone2019-DET siguiendo la receta de DetectionBench.

Los hiperparametros declarados por el autor son: 100 epocas (entrenamiento detenido en la 87), paciencia de 25, batch automatico, resolucion de 1280 px, optimizador SGD con learning rate 0,01 y semilla 0. No se indica el numero total de tokens ni de imagenes procesadas en la informacion disponible.

La evaluacion declarada usa el comando `val` de Ultralytics con confianza 0,001 e IoU 0,7 sobre el split de test a 1280 px. Precision y recall se reportan en el punto de mejor F1. La latencia se midio con TensorRT bf16, batch 1, en una RTX 4070 SUPER, considerando solo la red y excluyendo NMS; la exactitud se midio en PyTorch, no sobre el motor bf16.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones, con 10 clases de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor (mas la clase "others", sin instancias en entrenamiento).
- Deteccion de objetos pequenos y de alta densidad, escenario para el que fue ajustado.
- Inferencia de muy baja latencia (2,65 ms con TensorRT bf16 en RTX 4070 SUPER), adecuada para procesamiento en tiempo real.
- Integracion con la libreria Ultralytics: prediccion, validacion y exportacion a formatos como TensorRT.
- No dispone de soporte de tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de texto o audio: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Vigilancia aerea con drones: deteccion en tiempo real de vehiculos, peatones y ciclistas en grabaciones aereas; la latencia de 2,65 ms por fotograma a 1280 px permite procesar video en directo en una GPU de consumo.
- Analisis de trafico urbano: conteo y clasificacion de coches, autobuses, camiones y motocicletas en imagenes de camaras elevadas o drones, aprovechando el mAP@50 de 82,57 en la clase car.
- Monitorizacion de aparcamientos y vias: identificacion de vehiculos y motocicletas en imagenes de gran angular; el modelo esta optimizado para objetos pequenos con cobertura inferior al 0,1% del area.
- Sistemas de busqueda y rescate: localizacion de personas (clase pedestrian y people) en imagenes aereas; util como primer filtro sobre imagenes de dron aunque la precision en grupos de personas es limitada (mAP@50 de 29,61 en people).
- Procesamiento por lotes de imagenes capturadas por drones: analisis post-vuelo de miles de imagenes en un servidor con GPU, donde los 91,2 GFLOPs del modelo permiten alto rendimiento con TensorRT.
- Investigacion en deteccion de objetos aereos: punto de partida o linea base en el zoo de DetectionBench para comparar arquitecturas YOLO y RF-DETR bajo una receta comun.
- Control de calidad de infraestructuras viarias: deteccion de vehiculos y elementos de trafico sobre imagenes aereas de carreteras; el modelo es pequeno (10 M de parametros) y facil de desplegar en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET a 1280 px (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 | 44,87% |
| mAP@50-95 | 26,43% |
| Precision | 56,44% |
| Recall | 45,41% |
| Parametros | 10,0 M |
| FLOPs | 91,2 GFLOPs a 1280 px |
| Latencia | 2,65 ms (377 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| pedestrian | 47,26 | 20,22 |
| people | 29,61 | 10,95 |
| bicycle | 21,21 | 9,97 |
| car | 82,57 | 53,88 |
| van | 48,04 | 33,48 |
| truck | 51,47 | 34,43 |
| tricycle | 30,29 | 17,39 |
| awning-tricycle | 26,65 | 16,17 |
| bus | 63,91 | 46,69 |
| motor | 47,72 | 21,11 |
| others | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 10,0 M de parametros (unos 40 MB en fp32 o 20 MB en bf16/fp16 para los pesos), el modelo cabe con espacio de sobra para las activaciones a 1280 px en tarjetas de consumo de 8 GB o mas.
- GPU recomendadas: RTX 4070 SUPER es la GPU de referencia de la medicion del autor; tambien funciona en cualquier GPU NVIDIA moderna con soporte TensorRT o CUDA. Se valora especialmente en GPUs de consumo (RTX 30/40/50, GTX con soporte CUDA) y en GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Rendimiento medido: 2,65 ms por imagen (377 FPS) con TensorRT bf16 y batch 1 en RTX 4070 SUPER, solo red y sin NMS.
- Opciones de despliegue: la libreria ultralytics (PyTorch) y exportacion a TensorRT; el autor no documenta otros formatos (ONNX, OpenVINO, llama.cpp no aplican).
- El checkpoint se distribuye como best.pt; el repositorio ocupa 0,1 GB.

## Comparativa con modelos similares

Comparativa dentro del zoo de VisDrone-DET publicado por el autor (misma receta DetectionBench, split de test, latencia TensorRT bf16 en RTX 4070 SUPER):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s (este modelo) | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLO26n | 39,9 | 22,95 | 51,14 | 42,08 | 1,32 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 | 1,3 |

Frente a YOLO11s, YOLO26s gana 1,23 puntos de mAP@50 con latencia muy similar (2,65 frente a 2,49 ms). Frente a YOLOv8s, gana 1,40 puntos de mAP@50. Los modelos de la familia "m" (YOLO26m, YOLO11m) ofrecen entre 3 y 4 puntos mas de mAP@50 a cambio de mas del doble de latencia; los modelos "n" son mas rapidos pero pierden unos 5 puntos de mAP@50. Decisiones de compromiso a tener en cuenta: precision y recall estan definidos en puntos de mejor F1 y la latencia excluye NMS en YOLO y se mide a 640 px en RF-DETR (a 1280 px en YOLO).

## Limitaciones y advertencias

- Desbalance severo de clases en VisDrone: car (42,21%) y pedestrian (23,12%) suman dos tercios de las cajas anotadas, mientras que awning-tricycle (0,95%) y tricycle (1,40%) son raras. La clase "others" tiene cero instancias en entrenamiento y su AP es siempre 0,0: no es utilizable.
- Alto riesgo en clases poco representadas: bicycle con 21,21 de mAP@50 y people con 29,61, frente a 82,57 en car; el rendimiento cae drasticamente en categorias minoritarias.
- Escenario muy especifico: el modelo esta entrenado para imagenes aereas con objetos pequenos y densos; no se garantiza su rendimiento en imagenes de camara frontal o en dominios distintos a VisDrone.
- Riesgo de alucinacion y falsos positivos/negativos en objetos muy pequenos, especialmente con los umbrales de confianza bajos usados en validacion (conf 0,001); en produccion hay que ajustar el umbral de confianza.
- Metricas no verificadas: los resultados del model-index tienen `verified: false`; precision y recall corresponden al punto de mejor F1 y la exactitud se midio en PyTorch, no en el motor TensorRT bf16 usado para la latencia.
- Restriccion de licencia importante: aunque el modelo se publica bajo AGPL-3.0, el dataset VisDrone original se distribuye bajo CC BY-NC-SA 3.0, solo para uso no comercial en investigacion; segun el propio autor, esta restriccion aplica a cualquier modelo entrenado con el dataset. Verificar antes de cualquier uso comercial.
- La licencia AGPL-3.0 impone obligaciones de apertura de codigo en aplicaciones servidas por red, caveat relevante para despliegues en produccion.
- No se han publicado datos sobre sesgos de genero, iluminacion o geografia en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolo26s
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Paper YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
