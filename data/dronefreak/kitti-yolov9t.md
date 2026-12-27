# dronefreak/kitti-yolov9t

## Resumen

kitti-yolov9t es un detector de objetos YOLOv9t afinado sobre el conjunto de datos KITTI, publicado por el usuario dronefreak bajo el paraguas de su proyecto DetectionBench. Se trata de un modelo de vision por computador orientado a deteccion de objetos en escenas de calle y conduccion autonoma, con 2.022.744 parametros totales y una arquitectura derivada de Ultralytics/YOLOv9 en su variante "t" (tiny). Resuelve el problema de localizar y clasificar ocho categorias tipicas de KITTI (Car, Cyclist, Pedestrian, Misc, Person_sitting, Tram, Truck, Van) en imagenes de carretera con una relacion de aspecto inusual de aproximadamente 1242x375 pixeles.

El modelo es relevante ahora porque forma parte de un zoo comparativo de la misma familia (YOLOv8, YOLOv9, YOLO11, YOLO26) evaluado con una receta identica, lo que permite comparar de forma homogenea familias de detectores en un caso de uso realista como es ADAS. Con 41.6 de mAP@50 y 25.73 de mAP@50-95 en el split de validacion a 1280 px, y una latencia de red de 1.96 ms (511 FPS) con TensorRT bf16 sobre una RTX 4070 SUPER, el modelo se posiciona como una opcion muy ligera y rapida dentro de su categoria.

Su principal limitacion practica es la licencia: el conjunto KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike) y esa restriccion se extiende a cualquier modelo entrenado con el. Ademas, el propio autor advierte de que el split "valid" se usa simultaneamente como senal de early stopping y como conjunto de evaluacion, y de un fuerte desbalanceo entre clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9t (familia YOLOv9 de Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2.022.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | no disponible en la model card; el autor reporta una engine TensorRT en bf16 |
| Idiomas soportados | no disponible (modelo de vision, no procesa lenguaje) |
| Licencia | agpl-3.0 (del modelo); el dataset KITTI subyacente es CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors en el repo del Hub y best.pt para Ultralytics; engine TensorRT bf16 para inferencia medida |

Datos adicionales de la model card: 34.0B FLOPs a 1280 px, latencia de red de 1.96 ms (511 FPS) con TensorRT bf16 batch 1 sobre RTX 4070 SUPER (sin NMS), modelo base Ultralytics/YOLOv9, tamano del repo 0.0 GB, 108 descargas y 0 likes en el Hub.

## Arquitectura y entrenamiento

El modelo parte de Ultralytics/YOLOv9 en la variante tiny y se afina sobre el dataset dronefreak/KITTI, una version adaptada de KITTI (Geiger et al., 2012) con 8 clases de deteccion en escenas de calle. La arquitectura es un detector de una etapa con backbone y cabeza YOLOv9, y segun la model card el entrenamiento se realizo con la receta de DetectionBench: 100 epocas con parada temprana a la 57, paciencia 20, batch 4, resolucion de entrada 1280 px, optimizador AdamW con learning rate 0.001 y semilla 0. El modelo tiene 2.1M parametros y un coste computacional de 34.0B FLOPs a 1280 px.

La evaluacion se hace con la utilidad `val` de Ultralytics con confianza 0.001 e IoU 0.7, y precision/recall se calculan en la confianza de mejor F1. El autor usa la convencion estandar del campo (split 3DOP de Chen et al. 2015): 3,712 imagenes de entrenamiento y 3,769 de validacion, sin test publico etiquetado. No se menciona RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo de lenguaje. Las metricas de exactitud se midieron en PyTorch, no sobre la engine bf16 de TensorRT usada para la latencia.

## Capacidades

- Deteccion de objetos en imagenes de calles y carreteras en 8 clases: Car, Cyclist, Pedestrian, Misc, Person_sitting, Tram, Truck y Van.
- Generacion de cajas delimitadoras y etiquetas de clase con puntuaciones de confianza, en el formato estandar de Ultralytics.
- Inferencia muy rapida: 1.96 ms de red (511 FPS) con TensorRT bf16 a 1280 px en una RTX 4070 SUPER, sin incluir NMS.
- Integracion directa con la libreria ultralytics (carga con `YOLO(hf_hub_download(...))` y `model.predict`) y exportacion a TensorRT.
- Entrenamiento y evaluacion reproducibles mediante la receta DetectionBench compartida por todo el zoo de modelos.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modalidades distintas de la imagen: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Conduccion autonoma y ADAS en vehiculos de investigacion: el modelo detecta coches, peatones, ciclistas, camiones y tranvias en imagenes de camara frontal con un coste de 34.0B FLOPs a 1280 px, adecuado para prototipos de percepcion en tiempo real sobre GPU de gama media.
- Demos y prototipos academicos sobre KITTI con la receta DetectionBench: al compartir receta y metricas con el resto del zoo, sirve para comparar familias YOLO bajo condiciones identicas en un mismo articulo o TFM.
- Sistemas de alerta previa en camaras de trafico: la latencia de 1.96 ms de red permite procesar unos 511 FPS en una RTX 4070 SUPER, suficiente para multiplexar varias fuentes de video a 25-30 FPS por camara.
- Analisis de datos de conduccion en fase de investigacion no comercial: el modelo puede etiquetar automaticamente secuencias de la benchmark de tracking de KITTI (como las secuencias 0000-0028 usadas en la demo del autor) sin ground truth, para tareas de exploracion.
- Deteccion de peatones y ciclistas como modulo especifico de seguridad: aunque las clases Car (mAP@50 89.61) y Pedestrian (62.26) van mejor que Person_sitting (9.69), el modelo puede usarse como primera etapa de un sistema de alerta en escenas de calle con abundancia de peatones.
- Base para fine-tuning sobre datasets propios de escenas de calle: al ser un YOLOv9t con solo 2.1M parametros y compatibilidad total con Ultralytics, sirve de punto de partida barato para adaptar a dominios especificos de investigacion, siempre respetando la licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de dronefreak/KITTI a 1280 px, medidos con la utilidad `val` de Ultralytics (conf 0.001, IoU 0.7); precision y recall a la confianza de mejor F1. La metrica `verified: false` indica que no han sido verificadas de forma independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 41.6 % |
| mAP@50-95 | 25.73 % |
| Precision | 48.3 % |
| Recall | 44.2 % |

Rendimiento por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 89.61 | 67.58 |
| Cyclist | 50.36 | 29.31 |
| Misc | 14.43 | 7.68 |
| Pedestrian | 62.26 | 29.65 |
| Person_sitting | 9.69 | 3.62 |
| Tram | 30.13 | 16.36 |
| Truck | 36.82 | 25.12 |
| Van | 39.50 | 26.49 |

Comparativa con el resto del zoo KITTI del mismo autor (misma receta y mismo split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43.73 | 25.96 | 64.17 | 41.28 | 16.35 |
| YOLO26n | 42.54 | 25.43 | 48.62 | 42.84 | 1.35 |
| YOLO11s | 42.00 | 25.10 | 47.27 | 43.71 | 2.49 |
| YOLOv8s | 41.99 | 25.20 | 49.02 | 43.66 | 2.54 |
| YOLO26m | 41.91 | 25.78 | 63.34 | 39.71 | 6.33 |
| YOLO26s | 41.79 | 26.54 | 59.64 | 42.42 | 2.65 |
| YOLOv9t (este modelo) | 41.60 | 25.73 | 48.30 | 44.20 | 1.96 |
| YOLOv9s | 40.84 | 25.92 | 54.27 | 41.51 | 3.32 |
| YOLOv8m | 40.48 | 25.37 | 50.81 | 39.86 | 6.51 |
| YOLOv8n | 40.11 | 24.75 | 46.05 | 41.85 | 1.18 |
| YOLO11x | 39.18 | 23.60 | 46.28 | 41.69 | 16.23 |
| YOLO11n | 38.77 | 23.97 | 52.84 | 40.19 | 1.29 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) y a 1280 px; NMS no se incluye para YOLOv8, YOLOv9 y YOLO11.

## Requisitos de hardware

- El modelo es muy pequeno (2.1M parametros, 34.0B FLOPs a 1280 px). Los pesos en el repo del Hub ocupan practicamente 0.0 GB, por lo que el requisito de VRAM viene dominado por los mapas de activacion a 1280 px y por el runtime, no por el peso del modelo.
- El autor no publica una estimacion de VRAM. Como referencia, la latencia se midio en una RTX 4070 SUPER con TensorRT bf16, batch 1; otras GPU (A100, H100, RTX 4090) no se han reportado.
- El modelo cabe con holgura en GPU de consumo, incluida la RTX 4070 SUPER empleada por el autor; el autor no detalla otras consumer GPU concretas.
- Opciones de despliegue: la libreria ultralytics (carga directa de `best.pt`), exportacion a TensorRT (engine bf16 usada para la latencia), y por extension cualquier pipeline que consuma pesos YOLO. No se menciona soporte especifico de ONNX Runtime, llama.cpp, Ollama, vLLM ni TGI en la model card.
- Latencia de red reportada: 1.96 ms (511 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER, a 1280 px, sin NMS. El throughput y la latencia con NMS o con otros runtimes no se han publicado.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Notas |
|---|---:|---:|---:|---|---|
| YOLOv9t (este modelo) | 41.60 | 25.73 | 1.96 | agpl-3.0 (modelo) + CC BY-NC-SA 3.0 (KITTI) | 2.1M parametros, 34.0B FLOPs a 1280 px |
| YOLO26n | 42.54 | 25.43 | 1.35 | no disponible | Mas rapido y con mAP@50 algo mayor; el numero de parametros no se detalla en la card |
| YOLO11s | 42.00 | 25.10 | 2.49 | no disponible | Ligeramente superior en mAP@50 pero mas lento |
| YOLOv8s | 41.99 | 25.20 | 2.54 | no disponible | Comparable en mAP, mas lento |
| YOLOv8n | 40.11 | 24.75 | 1.18 | no disponible | Mas rapido (1.18 ms) pero con mAP@50 inferior |

Todas las cifras provienen de la misma receta DetectionBench y del mismo split de validacion de KITTI, por lo que son directamente comparables en mAP. En latencia, todas las cifras son TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS.

## Limitaciones y advertencias

- Licencia: el modelo se publica bajo agpl-3.0 y el dataset KITTI bajo CC BY-NC-SA 3.0 (no comercial, share-alike). El autor advierte explicitamente de que esta ultima restriccion se aplica a cualquier modelo entrenado con KITTI, no solo a las imagenes originales, lo que impide el uso comercial sin licencia adicional.
- Split sin test independiente: no existe test publico etiquetado en KITTI, y el "valid" del split 3DOP (3,769 imagenes) se usa a la vez como senal de parada temprana y como conjunto de evaluacion de todas las metricas publicadas. Las cifras pueden estar ligeramente optimistas respecto a un test verdadero.
- Fuerte desbalanceo de clases: Car supone el 70.8 % de las cajas, mientras que Person_sitting solo tiene 222 instancias (0.5 %) en 7,481 imagenes. Su mAP@50 de 9.69 debe interpretarse con mucha cautela; Misc (14.43) y Tram (30.13) tambien sufren de pocos ejemplos o baja separabilidad.
- Relacion de aspecto inusual: los fotogramas de KITTI son de aproximadamente 1242x375 (~3.3:1). Si se hace letterbox cuadrado, se desperdicia lienzo en relleno por arriba y por abajo; el autor entrena a 1280 px en parte para compensar la perdida de resolucion efectiva.
- Conjunto de entrenamiento pequeno: 3,712 imagenes para una tarea de deteccion en escenas de calle reales, lo que explica que las puntuaciones absolutas sean bajas en comparacion con datasets mas grandes.
- Riesgo de falsos positivos y negativos en clases raras: la precision (48.3 %) y el recall (44.2 %) del conjunto son moderados, por lo que en produccion seria necesario ajustar el umbral de confianza y anadir NMS y validacion en video.
- La demo publicada por el autor usa secuencias no etiquetadas del benchmark de tracking de KITTI (0000-0028.mp4) y muestra predicciones sin comprobar contra ground truth, por lo que no debe tomarse como evidencia cuantitativa de calidad.
- Las metricas de exactitud se midieron en PyTorch, no sobre la engine bf16 de TensorRT usada para la latencia; en despliegue bf16 puede haber una deriva menor de precision.
- No se dispone de resultados para otros datasets (por ejemplo, Cityscapes, nuScenes o BDD100K), por lo que no se debe asumir generalizacion fuera de la distribuucion de KITTI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov9t
- Dataset: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLOv9
- Paper de referencia de YOLOv9: arXiv 2402.13616
- Paper de KITTI: Geiger et al., "Are we ready for autonomous driving? The KITTI vision benchmark suite", CVPR 2012, doi 10.1109/CVPR.2012.6248074
- Repositorio de Ultralytics: no disponible en la model card, aunque la libreria se cita como dependencia (`pip install ultralytics huggingface_hub`)
