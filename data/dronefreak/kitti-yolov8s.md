# dronefreak/kitti-yolov8s

## Resumen

`dronefreak/kitti-yolov8s` es un detector de objetos YOLOv8s (Ultralytics) afinado sobre el conjunto de datos KITTI para deteccion en escenas de calle. Lo publica el usuario de Hugging Face `dronefreak` y forma parte de un zoo de modelos KITTI entrenados con la misma receta de su utilidad DetectionBench. Tiene 11.158.728 parametros (11,2 M), 8 clases de trafico y un tamano de repositorio de 0,1 GB. Resuelve la deteccion de vehiculos, peatones y ciclistas en imagenes de conduccion autonoma o ADAS, una tarea con requisitos de latencia muy estrictos.

Su relevancia actual es practica: es un modelo pequeno (11,2 M de parametros, 114,4 GFLOPs a 1280 px) que alcanza 394 FPS en TensorRT bf16 sobre una RTX 4070 SUPER, medidos solo en red (sin NMS), con 41,99 de mAP@50 y 25,2 de mAP@50-95 en el split de validacion. La model card detalla que las imagenes de KITTI tienen una relacion de aspecto nativa atipica (unos 1242x375) y que solo se usaron 3.712 imagenes de entrenamiento, lo que explica que los valores absolutos de mAP sean moderados en comparacion con otros conjuntos de datos mas grandes. La licencia del modelo es AGPL-3.0, pero los datos de KITTI son CC BY-NC-SA 3.0, con restriccion no comercial y share-alike que se propaga a cualquier modelo entrenado con ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics), detector de objetos de una sola etapa de la familia YOLOv8; arquitectura exacta no detallada en la model card |
| Parametros totales | 11.158.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen escalada a 1280 px en validacion) |
| Tipos de cuantizacion | no disponible en la informacion; se cita TensorRT bf16 para medir latencia |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | agpl-3.0 (el modelo); el conjunto de datos KITTI es CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors (tag declarado en Hub); la model card usa `best.pt` de Ultralytics en el ejemplo de inferencia |

Datos adicionales: tamano de repo 0,1 GB; biblioteca `ultralytics`; pipeline `object-detection`; 238 descargas y 0 likes en el momento de consulta; creado el 2026-09-24 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo es un YOLOv8s de Ultralytics de 11,2 M de parametros y 114,4 GFLOPs a 1280 px, afinado para deteccion en KITTI con la herramienta DetectionBench del mismo autor. La model card no detalla la estructura interna de la red (backbone, neck ni cabeza) mas alla de identificarla como YOLOv8s. La receta de entrenamiento fue de 100 epocas con parada temprana en la epoca 28 (patience 20), batch automatico, resolucion de entrada de 1280 px, optimizador AdamW con lr 0,001 y semilla 0. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision.

En cuanto a los datos, se usa el conjunto KITTI con el split estandar de Chen et al. (2015) para 3DOP: 3.712 imagenes de entrenamiento y 3.769 de validacion, sin etiquetas publicas del test real. Hay un desequilibrio de clases severo: `Car` representa el 70,8% de las cajas y `Person_sitting` solo tiene 222 instancias (0,5%) en las 7.481 imagenes. Las imagenes nativas tienen aproximadamente 1242x375 (relacion ~3,3:1), de modo que el letterbox cuadrado usado en entrenamiento e inferencia desaprovecha lienzo en relleno; los autores indican que la resolucion de 1280 px compensa en parte esa perdida de resolucion efectiva. Las metricas de la model card se midieron en PyTorch, no sobre el motor bf16 de TensorRT.

## Capacidades

- Deteccion de objetos en escenas de calle en 8 clases de KITTI: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia sobre imagenes individuales mediante `model.predict("image.jpg", conf=0.25)` con la libreria Ultralytics.
- Integracion directa con el ecosistema Ultralytics: carga desde `best.pt`, exportacion a TensorRT y visualizacion con `results[0].show()`.
- Deteccion a alta resolucion de entrada (1280 px en la configuracion de validacion).
- Metadatos de evaluacion (`model-index`) con mAP@50, mAP@50-95, precision y recall.
- Soporte de procesamiento por lotes en el pipeline de Ultralytics (la latencia publicada es batch 1).
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento multimodal, audio ni etiquetas think: es un modelo puramente de vision por computador.
- No se ha publicado informacion sobre capacidades multilingues (no aplica) ni sobre seguimiento temporal de objetos, aunque la demo usa secuencias de tracking de KITTI.

## Casos de uso

- Deteccion de vehiculos y peatones en ADAS embarcado: con 11,2 M de parametros y 2,54 ms de latencia de red en TensorRT bf16 sobre una RTX 4070 SUPER, el modelo cabe en un presupuesto de tiempo real (394 FPS teoricos) y puede procesar flujos de camara de un vehiculo en un sistema de planificacion de trafico o alerta de colision.
- Prototipado rapido de pipelines de conduccion autonoma: al estar empaquetado como `.pt` de Ultralytics, se puede cargar con `hf_hub_download` y `YOLO(...)` en unas pocas lineas, lo que permite validar ideas de deteccion antes de invertir en modelos mayores o en etiquetado propio.
- Evaluacion comparativa de detectores sobre KITTI: los 12 modelos del zoo KITTI publicados por el autor (YOLO26x/n/m/s, YOLO11s/n/x, YOLOv9t/s, YOLOv8s/m/n) comparten receta y evaluacion, de modo que este modelo sirve como referencia base (41,99 mAP@50) para elegir entre precision y coste computacional.
- Analisis de trafico en video no etiquetado: la demo de la model card usa las secuencias oficiales de tracking de KITTI (0000-0028.mp4), asi que el modelo es util para extraer detecciones brutas de coches, camiones, peatones y ciclistas en video de carretera sin necesitar ground truth.
- Investigacion academica en deteccion de objetos en escenas reales con desequilibrio de clases: los resultados por clase (por ejemplo, Car con 91,12 de mAP@50 frente a Person_sitting con 14,18) sirven de punto de partida para estudiar reequilibrado de datos o tecnicas de aumento.
- Prototipado de deteccion en entornos limitados por memoria: 11,2 M de parametros y 0,1 GB de repositorio permiten desplegar el modelo en GPUs de consumo o incluso en dispositivos de borde con exportacion a TensorRT, aprovechando la latencia de 2,54 ms como cota inferior.
- Benchmarking interno de pipeline de vision: la model card documenta con detalle el protocolo de evaluacion (Ultralytics `val`, conf 0,001, IoU 0,7, split de validacion a 1280 px, precision y recall en el mejor F1), lo que facilita reproducir la evaluacion contra otros detectores propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split de validacion, 1280 px, Ultralytics `val`, conf 0,001, IoU 0,7; sin verificacion independiente):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 41,99 |
| mAP@50-95 (%) | 25,2 |
| Precision (%) | 49,02 |
| Recall (%) | 43,66 |
| Parametros | 11,2 M |
| FLOPs | 114,4 B @ 1280 px |
| Latencia | 2,54 ms (394 FPS) |

La latencia es TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS); la precision y el recall se midieron en PyTorch, no en el motor bf16.

Resultados por clase del mismo modelo, segun la model card:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 91,12 | 67,99 |
| Cyclist | 54,75 | 32,35 |
| Misc | 9,95 | 4,48 |
| Pedestrian | 62,43 | 27,11 |
| Person_sitting | 14,18 | 5,28 |
| Tram | 32,1 | 19,5 |
| Truck | 28,9 | 17,69 |
| Van | 42,49 | 27,18 |

Comparativa con otros modelos del zoo KITTI del mismo autor (misma receta y evaluacion; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, 1280 px, sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s (este modelo) | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 11,2 M de parametros y 114,4 GFLOPs a 1280 px, el modelo es pequeno y el cuello de botella real es el coste de la entrada a 1280 px y el postprocesado NMS.
- GPU de referencia para latencia declarada: RTX 4070 SUPER (TensorRT bf16, batch 1, 2,54 ms solo red).
- Cabe en GPU de consumo: si, por su tamano; la model card solo aporta mediciones en RTX 4070 SUPER, sin detallar otras tarjetas.
- GPU de centro de datos (A100, H100): no hay datos de latencia publicados para estas tarjetas.
- Formatos de despliegue: paquete `ultralytics` en PyTorch (`.pt`); exportacion a TensorRT bf16 documentada en la model card. No se menciona soporte en la informacion para llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo de vision).
- Latencia y throughput: 2,54 ms por imagen (394 FPS) en TensorRT bf16, batch 1, solo red y sin NMS, medido a 1280 px.

## Comparativa con modelos similares

La comparativa natural es el zoo KITTI publicado por el propio autor (ver tabla de benchmarks). Frente a las alternativas del mismo zoo:

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| YOLOv8s (este) | 11,2 M | no disponible | 41,99 | 25,2 | 2,54 | agpl-3.0 | Hugging Face (238 descargas) |
| YOLO11s | no disponible | no disponible | 42,0 | 25,1 | 2,49 | no disponible | en el zoo del autor |
| YOLO26n | no disponible | no disponible | 42,54 | 25,43 | 1,35 | no disponible | en el zoo del autor |
| YOLO26s | no disponible | no disponible | 41,79 | 26,54 | 2,65 | no disponible | en el zoo del autor |
| YOLOv8n | no disponible | no disponible | 40,11 | 24,75 | 1,18 | no disponible | en el zoo del autor |

Frente a YOLO11s (42,0 mAP@50, 2,49 ms), el YOLOv8s afinado es practicamente equivalente en precision global y algo inferior en latencia; el mejor equilibrio precision/latencia del zoo corresponde a YOLO26n (42,54 mAP@50 en 1,35 ms). Faltan datos de parametros, licencia y disponibilidad detallada del resto de modelos del zoo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva en la practica: el modelo se distribuye como AGPL-3.0, pero los datos KITTI son CC BY-NC-SA 3.0; la model card advierte de que esa restriccion no comercial y share-alike se aplica a cualquier modelo entrenado con KITTI, no solo a las imagenes. El uso comercial de este modelo no esta claro y requiere revision legal.
- Fuerte desequilibrio de clases: `Car` supone el 70,8% de las cajas y `Person_sitting` solo 222 instancias (0,5%) en 7.481 imagenes; los resultados de clases raras (`Person_sitting` 14,18, `Misc` 9,95, `Truck` 28,9 mAP@50) se deben leer con cautela.
- Tamano de datos reducido para la dificultad de la tarea: solo 3.712 imagenes de entrenamiento, lo que produce puntuaciones absolutas mas bajas que en conjuntos con mas datos o tareas mas sencillas.
- Relacion de aspecto atipica de KITTI (unos 1242x375): el letterbox cuadrado desperdicia lienzo en relleno por arriba y por abajo y reduce la resolucion efectiva, algo que se compensa solo parcialmente con la entrada a 1280 px.
- Ausencia de etiquetas publicas del test real de KITTI: todas las metricas corresponden al split de validacion, que tambien se uso como senal de parada temprana; no hay evaluacion independiente en el test.
- Metricas no verificadas: el `model-index` marca `verified: false` y la model card indica que la precision se midio en PyTorch, no sobre el motor bf16 de TensorRT, por lo que la precision en el motor desplegado puede diferir de la publicada.
- Latencia medida solo en red y sin NMS: el coste real de inferencia sera mayor cuando se anada el postprocesado.
- Demo ilustrativa sin ground truth: el video usa secuencias de tracking de KITTI no etiquetadas (0000-0028.mp4) y las cajas son predicciones sin verificar.
- Riesgo de falsos positivos y negativos: el modelo tiene precision 49,02% y recall 43,66% en validacion; no es adecuado como unico sistema de seguridad critico sin un umbral de confianza calibrado y redundancia.
- No hay informacion sobre sesgos demograficos, condiciones de iluminacion adversas ni rendimiento en dominios distintos a KITTI (por ejemplo, camaras con otra aspect ratio o paises con otro tipo de trafico).
- Es un modelo de vision: no tiene capacidades de lenguaje, agentes ni tool calling; cualquier integracion en un pipeline mayor requiere un componente adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov8s
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Demo banner (poster): https://huggingface.co/dronefreak/kitti-yolov8s/resolve/main/assets/demo_banner_poster.jpg
- Demo banner (video): https://huggingface.co/dronefreak/kitti-yolov8s/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/kitti-yolov8s/blob/main/confusion_matrix_normalized.png
- Articulo original de KITTI (Geiger et al., CVPR 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Documentacion de Ultralytics YOLOv8: no disponible en la informacion proporcionada
