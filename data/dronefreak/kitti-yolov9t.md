# dronefreak/kitti-yolov9t

## Resumen

kitti-yolov9t es un detector de objetos YOLOv9t afinado sobre el conjunto de datos KITTI para deteccion en escenas de calle, publicado por el usuario dronefreak bajo el ecosistema Ultralytics. El modelo parte del checkpoint base Ultralytics/YOLOv9 y se entrena mediante el pipeline DetectionBench, orientado a deteccion de objetos en imagenes de conduccion autonoma y sistemas avanzados de asistencia al conductor (ADAS).

Con 2.022.744 parametros y un coste computacional de 34,0 GFLOPs a 1280 px, es un detector muy ligero pensado para inferencia en tiempo real en hardware modesto. Detecta ocho clases de KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van) y alcanza un mAP@50 de 41,6 y un mAP@50-95 de 25,73 sobre el split de validacion.

Su relevancia actual radica en que forma parte de un zoo de modelos KITTI evaluados con una receta comun, lo que permite comparar familias YOLO (v8, v9, v11, v26) en igualdad de condiciones. La licencia AGPL-3.0 y la naturaleza no comercial del dataset KITTI condicionan fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9t (familia YOLOv9, red convolucional de deteccion de un solo paso) |
| Parametros totales | 2.022.744 (2,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision sin componente linguistico) |
| Licencia | AGPL-3.0 (el dataset KITTI es CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors y best.pt (Ultralytics) |
| Coste computacional | 34,0 GFLOPs a 1280 px |
| Tarea | object-detection |
| Modelo base | Ultralytics/YOLOv9 |
| Dataset de entrenamiento | dronefreak/KITTI (3.712 imagenes de train) |

## Arquitectura y entrenamiento

YOLOv9t es la variante mas pequena de la familia YOLOv9, presentada en el articulo "YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information" (Wang, Yeh y Liao, 2024). Se trata de un detector convolucional de un solo paso que incorpora mecanismos de informacion de gradiente programable (PGI) y el modulo GELAN para mitigar la perdida de informacion durante la propagacion en redes profundas. El modelo aqui publicado es un ajuste fino del checkpoint oficial de Ultralytics sobre el dataset KITTI.

El entrenamiento se realizo con DetectionBench durante 100 epocas (detenido en la 57 por early stopping, paciencia 20), con tamano de lote 4, resolucion de entrada de 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. El split utilizado sigue la convencion estandar de la literatura KITTI (Chen et al. 2015, 3DOP): 3.712 imagenes de entrenamiento y 3.769 de validacion, sin conjunto de test etiquetado publicamente. No se documenta el uso de tecnicas de aumento de datos, RLHF/DPO ni estrategias de destilacion en la informacion disponible.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con ocho clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en tiempo real gracias a su tamano reducido (2,1 M de parametros y 34,0 GFLOPs a 1280 px).
- Integracion directa con la libreria Ultralytics para prediccion, validacion y exportacion.
- Soporte de entrada a resolucion configurable (entrenado a 1280 px).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues: es un modelo exclusivamente de vision por computador.
- No se documentan capacidades de segmentacion, estimacion de profundidad, tracking nativo ni deteccion 3D.

## Casos de uso

- Deteccion de vehiculos en imagenes de trafico: el modelo identifica coches, furgonetas y camiones con un mAP@50 de 89,61 en la clase Car, lo que lo hace adecuado para conteo de trafico y analisis de flujo vehicular en imagenes capturadas por camaras fijas o embarcadas.
- Sistemas ADAS de bajo coste: con solo 2,1 M de parametros puede desplegarse en dispositivos embebidos o GPUs de gama baja para alertar de peatones y ciclistas cercanos, aunque con las precauciones de licencia y precision que se detallan mas abajo.
- Prototipado rapido de pipelines de conduccion autonoma: al compartir receta y evaluacion con el resto del zoo KITTI, sirve como linea base ligera para comparar arquitecturas antes de escalar a modelos mayores como YOLO26x o YOLO11s.
- Analisis de escenas urbanas en investigacion: util para estudios academicos sobre deteccion en dominios de conduccion, con la ventaja de que el modelo y la receta son reproducibles mediante DetectionBench.
- Filtrado y etiquetado asistido: puede usarse para pre-anotar imagenes de calle antes de una revision humana, acelerando la creacion de nuevos datasets de deteccion.
- Demostraciones y docencia: su reducido tamano permite ejecutarlo en portatiles o incluso CPU para ilustrar el funcionamiento de detectores YOLO en clases y talleres.
- Integracion en aplicaciones de videovigilancia vial: procesamiento de secuencias de camaras de trafico para detectar presencia de peatones, ciclistas y vehiculos en tiempo casi real.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de KITTI a 1280 px, con la funcion `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1.

| Metrica | Valor |
|---|---:|
| mAP@50 | 41,6 |
| mAP@50-95 | 25,73 |
| Precision | 48,3 |
| Recall | 44,2 |
| Parametros | 2,1 M |
| FLOPs | 34,0 B a 1280 px |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 89,61 | 67,58 |
| Cyclist | 50,36 | 29,31 |
| Misc | 14,43 | 7,68 |
| Pedestrian | 62,26 | 29,65 |
| Person_sitting | 9,69 | 3,62 |
| Tram | 30,13 | 16,36 |
| Truck | 36,82 | 25,12 |
| Van | 39,50 | 26,49 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote pequeno a 1280 px, dado el tamano de 2,1 M de parametros y 34,0 GFLOPs por imagen; no se publican mediciones exactas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o de datacenter (A100, H100) puede ejecutarlo con holgura; el modelo esta claramente sobredimensionado para GPUs de gama alta.
- Cabe en GPU consumer y previsiblemente en CPU para inferencia por lotes pequenos, aunque no se documentan latencias medidas.
- Opciones de despliegue: libreria Ultralytics (PyTorch) como via principal; exportacion a formatos compatibles con Ultralytics (ONNX, TensorRT, etc.) no documentada explicitamente en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Todos los modelos de la tabla pertenecen al zoo KITTI del mismo autor, entrenados con la misma receta DetectionBench y evaluados en el mismo split de validacion.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t (este modelo) | 41,60 | 25,73 | 48,30 | 44,20 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

YOLOv9t ocupa una posicion intermedia en mAP@50 dentro del zoo, superando a su hermano mayor YOLOv9s y a los modelos YOLOv8n/m y YOLO11n/x, pero por debajo de YOLO26n/x y YOLO11s. Destaca por su recall (44,2), el segundo mas alto de la tabla, a costa de una precision moderada. Todos comparten la misma licencia AGPL-3.0 y las mismas restricciones derivadas del dataset KITTI.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red, lo que puede resultar incompatible con productos propietarios.
- El dataset KITTI tiene licencia CC BY-NC-SA 3.0 (no comercial, share-alike), que se extiende a cualquier modelo entrenado con el, incluido este. El uso comercial no esta permitido sin autorizacion adicional.
- Fuerte desequilibrio de clases: Car representa el 70,8 % de las cajas, mientras que Person_sitting solo tiene 222 instancias (0,5 %) en 7.481 imagenes; las metricas de esa clase (mAP@50 de 9,69) se basan en muy pocos ejemplos y deben interpretarse con cautela.
- Dataset pequeno para la dificultad de la tarea (3.712 imagenes de entrenamiento), lo que explica puntuaciones absolutas modestas.
- Relacion de aspecto inusual de KITTI (~1242x375, ~3,3:1): el letterboxing cuadrado desperdicia resolucion en relleno; la resolucion de entrada de 1280 px compensa solo parcialmente.
- Sin etiquetas oficiales de test: las metricas se calculan sobre el split de validacion siguiendo la convencion 3DOP.
- Riesgo de alucinacion de detecciones en dominios distintos al de conduccion o con condiciones de iluminacion no representadas.
- El video de demostracion usa secuencias de tracking no etiquetadas y sus cajas son predicciones sin verificar contra ground truth.
- No se documentan sesgos especificos por subgrupos ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov9t
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLOv9 (Ultralytics): https://huggingface.co/Ultralytics/YOLOv9
- Articulo YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Benchmark KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
