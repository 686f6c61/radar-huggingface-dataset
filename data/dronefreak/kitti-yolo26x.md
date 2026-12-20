# dronefreak/kitti-yolo26x

## Resumen

kitti-yolo26x es un modelo de deteccion de objetos basado en YOLO26x de Ultralytics, afinado por dronefreak sobre el conjunto de datos KITTI (escenas de calle para conduccion autonoma). Emplea la libreria Ultralytics y se distribuye en formato safetensors, con un total de 58.932.840 parametros (59,0M segun la model card) y una carga computacional declarada de 838,0 GFLOPs a 1280 px.

El modelo resuelve la deteccion de ocho clases de objetos propios de KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van) en imagenes de escenas de trafico con una relacion de aspecto inusual (~1242x375). Es relevante para desarrolladores que trabajan en sistemas avanzados de asistencia a la conduccion (ADAS) y vision por computador en entornos de conduccion autonoma, y sirve como referencia reproducible dentro del zoo de modelos KITTI de DetectionBench, que comparte receta de entrenamiento y evaluacion.

El entrenamiento se realizo durante 100 epocas con parada temprana en la 26, batch 4, resolucion 1280 px, optimizador AdamW con lr 0,001 y semilla 0. La licencia del modelo es AGPL-3.0, pero el conjunto de datos KITTI impone CC BY-NC-SA 3.0 (no comercial, share-alike), lo que condiciona cualquier uso derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x (familia Ultralytics YOLO26, deteccion de objetos en una etapa) |
| Parametros totales | 58.932.840 (59,0M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | agpl-3.0 (modelo); KITTI: CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors (repo de 0,2 GB); la model card usa best.pt con Ultralytics |
| Carga computacional | 838,0 GFLOPs a 1280 px |
| Resolucion de entrenamiento | 1280 px |
| Pipeline | object-detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO26 |

## Arquitectura y entrenamiento

kitti-yolo26x es un detector de objetos de una etapa de la familia YOLO26x de Ultralytics, afinado sobre el modelo base Ultralytics/YOLO26. La arquitectura sigue el diseno YOLO (backbone CNN, cuello de agregacion de caracteristicas y cabeza de deteccion densa), con 59,0M de parametros y 838,0 GFLOPs a 1280 px. No es un modelo de lenguaje ni un MoE, por lo que no tiene parametros activos ni ventana de contexto.

El afinado se realizo con la receta de DetectionBench: 100 epocas (detenido en la 26), paciencia 20, batch 4, resolucion 1280 px, optimizador AdamW con lr 0,001 y semilla 0. El conjunto de datos es KITTI con la particion estandar de Chen et al. (2015) 3DOP: 3.712 imagenes de entrenamiento y 3.769 de validacion. No se menciona el uso de RLHF/DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo de texto. La model card advierte que las imagenes tienen una relacion de aspecto nativa inusual (~1242x375, ~3,3:1), por lo que el letterboxing cuadrado desperdicia lienzo en relleno y la resolucion de entrada elevada (1280 px) compensa parcialmente la perdida de resolucion efectiva.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con ocho clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en una etapa con la API de Ultralytics (`YOLO(...).predict(...)`) a resolucion configurable (entrenado a 1280 px).
- Salida de cajas delimitadoras con puntuaciones de confianza; umbral de confianza configurable (ejemplo de la model card con conf=0,25).
- Evaluacion integrada con Ultralytics `val` (conf 0,001, IoU 0,7) y calculo de mAP@50, mAP@50-95, precision y recall.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo de razonamiento (thinking mode), vision multimodal, audio ni generacion de texto.

## Casos de uso

- Deteccion de vehiculos en ADAS: el modelo identifica coches, furgonetas y camiones en fotogramas de camara frontal; su mAP@50 de 90,97 en la clase Car lo hace adecuado para alertas de colision y seguimiento de carril en prototipos de asistencia a la conduccion.
- Deteccion de peatones y ciclistas para sistemas de frenado de emergencia: las clases Pedestrian (mAP@50 65,83) y Cyclist (61,15) permiten construir avisos de proximidad en entornos urbanos, aunque con recall global del 41,28 conviene combinarlo con otros sensores.
- Analisis offline de grabaciones de trafico: procesar secuencias de video de KITTI (como las secuencias de tracking 0000-0028 usadas en la demo) para extraer estadisticas de flujo vehicular y peatonal en estudios de movilidad.
- Linea base de investigacion en deteccion sobre KITTI: el modelo forma parte del zoo de DetectionBench con receta y evaluacion comunes, por lo que sirve como punto de comparacion reproducible frente a YOLO26n/s/m, YOLO11, YOLOv8 y YOLOv9.
- Prototipado rapido con Ultralytics: la integracion directa con `ultralytics` y `huggingface_hub` permite cargar `best.pt` en pocas lineas y desplegar inferencia en pipelines de vision existentes.
- Etiquetado asistido y pre-anotacion: usar las predicciones del modelo para pre-anotar nuevas imagenes de escenas de calle antes de la revision humana, acelerando la creacion de datasets propios.
- Evaluacion de robustez en condiciones de relacion de aspecto extrema: al estar entrenado a 1280 px sobre imagenes ~3,3:1, es util para estudiar el efecto del letterboxing y la resolucion en detectores YOLO.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de KITTI a 1280 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 43,73 |
| mAP@50-95 (%) | 25,96 |
| Precision (%) | 64,17 |
| Recall (%) | 41,28 |
| Parametros | 59,0M |
| FLOPs | 838,0B @ 1280 px |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,97 | 66,22 |
| Cyclist | 61,15 | 33,96 |
| Misc | 13,24 | 8,05 |
| Pedestrian | 65,83 | 29,83 |
| Person_sitting | 17,08 | 5,87 |
| Tram | 20,35 | 10,03 |
| Truck | 37,73 | 26,21 |
| Van | 43,48 | 27,53 |

Comparacion dentro del zoo KITTI de DetectionBench (misma receta y split de validacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26x (este modelo) | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 59,0M de parametros en precision FP32 los pesos ocupan aproximadamente 236 MB, por lo que el modelo es pequeno en memoria; el consumo real dependera de la resolucion de entrada (1280 px) y del tamano de batch.
- GPU recomendadas: no se especifican en la model card. Por tamano y carga (838 GFLOPs a 1280 px), es viable en GPU de consumo y en aceleradores de datacenter; no hay datos concretos de rendimiento por GPU.
- Cabe en GPU de consumo: si, por el numero de parametros (59,0M), aunque no se aportan mediciones especificas por modelo de GPU.
- Opciones de despliegue: Ultralytics (libreria oficial, con `best.pt`), exportacion a formatos soportados por Ultralytics (no detallados en la informacion); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo KITTI (misma receta DetectionBench y mismo split de validacion):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLO26x (este modelo) | 59,0M | 43,73 | 25,96 | AGPL-3.0 (KITTI: CC BY-NC-SA 3.0) | Hugging Face, repo 0,2 GB |
| YOLO26n | no disponible | 42,54 | 25,43 | AGPL-3.0 | Zoo KITTI DetectionBench |
| YOLO26s | no disponible | 41,79 | 26,54 | AGPL-3.0 | Zoo KITTI DetectionBench |
| YOLO11s | no disponible | 42,0 | 25,1 | AGPL-3.0 | Zoo KITTI DetectionBench |
| YOLOv8s | no disponible | 41,99 | 25,2 | AGPL-3.0 | Zoo KITTI DetectionBench |
| YOLOv9t | no disponible | 41,6 | 25,73 | AGPL-3.0 | Zoo KITTI DetectionBench |

El modelo YOLO26x obtiene el mejor mAP@50 del zoo (43,73) y la mejor precision (64,17), mientras que YOLO26s logra el mejor mAP@50-95 (26,54) y YOLOv9t el mejor recall (44,2). Los parametros y FLOPs de las alternativas no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y desequilibrio de clases: `Car` concentra el 70,8% de todas las cajas, mientras que `Person_sitting` tiene solo 222 instancias (0,5%) en 7.481 imagenes; su puntuacion por clase (mAP@50 17,08) se mide sobre muy pocos ejemplos y debe interpretarse con cautela.
- Riesgo de falsos positivos y negativos: el recall global es bajo (41,28%) y clases como `Misc` (13,24) y `Tram` (20,35) presentan mAP@50 muy reducidos.
- Limitaciones de datos: solo 3.712 imagenes de entrenamiento para una tarea de deteccion en escenas reales, lo que produce puntuaciones absolutas inferiores a las de datasets mas grandes.
- Relacion de aspecto inusual (~1242x375, ~3,3:1): el letterboxing cuadrado desperdicia lienzo en relleno y reduce la resolucion efectiva; se recomienda entrenar e inferir a resolucion elevada (1280 px).
- Sin etiquetas oficiales de test: KITTI no tiene ground truth publico para su test real; todas las metricas se calculan sobre el split de validacion (3.769 imagenes), que tambien se usa como senal de parada temprana.
- Restricciones de licencia: el modelo es AGPL-3.0, pero KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike), lo que se aplica a cualquier modelo entrenado sobre el, no solo a las imagenes; el uso comercial requiere revisar ambas licencias.
- La demo de la model card usa secuencias de tracking no etiquetadas de KITTI y muestra predicciones sin verificar contra ground truth; no debe tomarse como evaluacion.
- Metricas no verificadas: los resultados del model-index tienen `verified: false` y proceden del propio autor.
- No apto para usos fuera de vision por computador: no genera texto, no soporta tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26x
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Paper YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Paper KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Demo banner (video): https://huggingface.co/dronefreak/kitti-yolo26x/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/kitti-yolo26x/resolve/main/assets/demo_banner_poster.jpg
