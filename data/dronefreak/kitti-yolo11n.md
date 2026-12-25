# dronefreak/kitti-yolo11n

## Resumen

kitti-yolo11n es un modelo de deteccion de objetos derivado de YOLO11n (Ultralytics) y ajustado mediante fine-tuning sobre el conjunto de datos KITTI, orientado a escenas de trafico urbano y asistencia a la conduccion. Lo publica el usuario dronefreak en Hugging Face y se enmarca dentro de la iniciativa DetectionBench, que agrupa una familia de detectores entrenados con una receta y una evaluacion comunes sobre KITTI.

El modelo emplea la arquitectura YOLO11n de Ultralytics, una red de deteccion en una sola etapa con 2,6 millones de parametros, y predice ocho clases de KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van). Es relevante porque ofrece un punto de partida ligero y desplegable en tiempo real (1,29 ms de latencia de red en TensorRT bf16 sobre una RTX 4070 SUPER, unos 773 FPS) para tareas de deteccion en escenas de calle, y porque forma parte de un zoo comparativo que permite situar el rendimiento de YOLO11n frente a YOLOv8, YOLOv9 y YOLO26 bajo la misma evaluacion.

Los resultados publicados por el autor son modestos en terminos absolutos (38,77 mAP@50 y 23,97 mAP@50-95 en el split de validacion), lo que refleja la dificultad y el tamano reducido del conjunto de entrenamiento (3.712 imagenes) y la fuerte desproporcion entre clases. La licencia heredada de KITTI (CC BY-NC-SA 3.0) limita el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de una etapa tipo CNN |
| Parametros totales | 2.606.776 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, entrenado a 1280 px) |
| Tipos de cuantizacion | bf16 via TensorRT (mencionado en la model card); no se detallan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (modelo); KITTI CC BY-NC-SA 3.0 sobre los datos |
| Formato de pesos | safetensors / PyTorch (best.pt) via libreria ultralytics |
| Tarea | object-detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO11 |
| Dataset | dronefreak/KITTI |
| FLOPs | 26,4 GFLOPs @ 1280 px |
| Latencia (red, TensorRT bf16, batch 1, RTX 4070 SUPER) | 1,29 ms (~773 FPS) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint YOLO11n de Ultralytics, una arquitectura de deteccion en una sola etapa basada en redes convolucionales, con 2,6 millones de parametros y 26,4 GFLOPs a 1280 px. Sigue la receta de DetectionBench y se evalua con la herramienta `val` de Ultralytics (confianza 0,001, IoU 0,7).

El entrenamiento se realizo durante 100 epocas con parada anticipada en la epoca 43 y paciencia 20, con batch automatico, resolucion de 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. El conjunto de datos es KITTI, con 3.712 imagenes de entrenamiento y 3.769 de validacion (split 3DOP estandar de Chen et al. 2015). No se menciona el uso de RLHF, DPO ni tecnicas de destilacion. La model card no detalla innovaciones adicionales respecto al YOLO11 original.

## Capacidades

- Deteccion de objetos en imagenes de escenas de trafico y calle.
- Ocho clases de KITTI: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia muy ligera apta para tiempo real (sub-2 ms de red en GPU moderna con TensorRT bf16).
- Integracion con la API de Ultralytics (`YOLO(...)`, `predict`), incluyendo visualizacion de resultados.
- Entrada de imagen a resolucion variable; entrenado y evaluado a 1280 px.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje, al no ser un modelo de lenguaje.
- No dispone de modo thinking ni capacidades de vision-lenguaje; solo deteccion.

## Casos de uso

- Asistencia a la conduccion embebida: el modelo detecta coches, peatones y ciclistas con una latencia de red de 1,29 ms en TensorRT bf16, lo que permite ejecutar deteccion en tiempo real en vehiculos con GPU de gama media.
- Analisis de video de trafico en camaras fijas: al entrenarse a 1280 px y mantener un coste de 26,4 GFLOPs, puede procesar flujos de escenas de calle en servidores con una sola GPU.
- Prototipado academico de deteccion en KITTI: forma parte del zoo de DetectionBench con la misma receta y evaluacion, por lo que sirve como baseline reproducible para comparar arquitecturas YOLO.
- Sistemas de conteo y clasificacion por categoria en escenas urbanas: la distribucion de clases favorita (Car) y el soporte de Truck o Van lo hacen util para inventarios de vehiculos en carretera.
- Integracion en pipelines de investigacion de conduccion autonoma no comercial: la licencia KITTI (CC BY-NC-SA 3.0) encaja con entornos academicos.
- Evaluacion rapida de modelos ligeros en GPU de consumo: con 2,6 M de parametros cabe holgadamente en GPUs de gama media y permite pruebas de despliegue en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI a 1280 px (Ultralytics `val`, confianza 0,001, IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 | 38,77 % |
| mAP@50-95 | 23,97 % |
| Precision (mejor F1) | 52,84 % |
| Recall (mejor F1) | 40,19 % |

Rendimiento por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,53 | 67,3 |
| Pedestrian | 58,64 | 27,81 |
| Truck | 44,22 | 28,73 |
| Cyclist | 43,88 | 25,04 |
| Van | 37,83 | 25,34 |
| Tram | 21,32 | 11,5 |
| Misc | 9,56 | 4,77 |
| Person_sitting | 4,19 | 1,28 |

Comparativa del zoo KITTI (misma receta de DetectionBench, mismo split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n (este modelo) | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

## Requisitos de hardware

- Inferencia en GPU de consumo: 2,6 M de parametros y 26,4 GFLOPs a 1280 px; cabe en cualquier GPU moderna (RTX 3060, RTX 4070 SUPER, RTX 4090).
- VRAM estimada: no disponible de forma explicita; por tamano de modelo es muy baja, aunque la resolucion de 1280 px y el batch determinan el consumo real.
- GPU recomendadas: las pruebas del autor usan RTX 4070 SUPER con TensorRT bf16, batch 1, con 1,29 ms de red.
- Opciones de despliegue: PyTorch via Ultralytics, TensorRT bf16 (usado por el autor). Otras opciones como ONNX, OpenVINO o llama.cpp no se mencionan (llama.cpp no aplica).
- Latencia y throughput: 1,29 ms de red y ~773 FPS en RTX 4070 SUPER; sin incluir NMS. El autor advierte que la precision se midio en PyTorch y no sobre el motor bf16.
- Tambien puede ejecutarse en CPU, aunque no hay datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto/entrada | mAP@50 (KITTI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitti-yolo11n (este) | 2,6 M | 1280 px | 38,77 | AGPL-3.0 + KITTI CC BY-NC-SA | Hugging Face |
| kitti-yolo11s | no disponible (mayor que n) | 1280 px | 42,0 | AGPL-3.0 + KITTI CC BY-NC-SA | Zoo DetectionBench |
| kitti-yolo26n | no disponible | 1280 px | 42,54 | AGPL-3.0 / KITTI | Zoo DetectionBench |
| kitti-yolov8n | no disponible | 1280 px | 40,11 | AGPL-3.0 / KITTI | Zoo DetectionBench |

Todas las variantes citadas comparten receta y evaluacion sobre el mismo split de KITTI, lo que permite comparar directamente sus mAP; la latencia variara segun el modelo y la GPU.

## Limitaciones y advertencias

- Licencia KITTI CC BY-NC-SA 3.0: restringe el uso a fines no comerciales y exige compartir igual; se aplica al modelo entrenado, no solo a las imagenes.
- AGPL-3.0 para el modelo: obliga a liberar el codigo derivado si se usa en red; condiciones importantes para produccion.
- Sin etiquetas oficiales de test: KITTI no tiene ground truth publico para test; todas las metricas son sobre el split de validacion (3.769 imagenes), que actua tambien como senal de parada anticipada.
- Fuerte desbalance de clases: Car representa el 70,8% de las cajas, mientras que Person_sitting solo tiene 222 instancias (0,5%) en 7.481 imagenes; sus metricas deben interpretarse con precaucion.
- Relacion de aspecto inusual (~1242x375, ~3,3:1): el letterbox cuadrado desperdicia resolucion en padding; se compensa parcialmente con 1280 px de entrada.
- Dataset de entrenamiento pequeno para la dificultad de la tarea (3.712 imagenes), lo que explica puntuaciones absolutas bajas.
- Riesgo de falsos positivos y negativos en clases minoritarias; la precision (52,84%) y el recall (40,19%) son moderados.
- La precision se midio en PyTorch y no sobre el motor bf16, por lo que puede haber pequenas discrepancias.
- La demo de la model card usa secuencias de tracking no etiquetadas; las cajas mostradas no estan contrastadas con ground truth.
- Sesgos no detallados en la model card; el modelo hereda los sesgos de KITTI (escenas de conduccion de Alemania y zonas urbanas).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/kitti-yolo11n
- Dataset KITTI (dronefreak): https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper citado en tags (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- KITTI benchmark suite (Geiger et al. 2012): https://doi.org/10.1109/CVPR.2012.6248074
