# dronefreak/kitti-yolov8n

## Resumen

`dronefreak/kitti-yolov8n` es un modelo de deteccion de objetos obtenido por fine-tuning de Ultralytics YOLOv8n sobre el conjunto de datos KITTI, orientado a escenas de conduccion autonoma y sistemas avanzados de asistencia al conductor (ADAS). Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, que agrupa una zoo de detectores entrenados con una receta y una evaluacion comunes sobre KITTI. El modelo detecta 8 clases de trafico: coche, ciclista, peatonal, persona sentada, tranvia, camion, furgoneta y "misc".

Con apenas 3.022.808 parametros y 34,8 GFLOPs a 1280 px, es la variante mas ligera de la zoo y esta pensada para inferencia en tiempo real sobre hardware modesto: el autor reporta 1,18 ms por imagen (849 FPS) en TensorRT bf16 con una RTX 4070 SUPER, sin incluir NMS. Sobre el split de validacion (3.769 imagenes) alcanza 40,11 % mAP@50 y 24,75 % mAP@50-95.

Su relevancia practica radica en que sirve como linea base reproducible y barata para deteccion en escenas de calle con resolucion nativa muy panoramica (aproximadamente 1242x375, relacion 3,3:1), y en que la model card documenta de forma explicita las limitaciones del split y el desequilibrio de clases. La licencia, no obstante, condiciona seriamente su uso: AGPL-3.0 para el artefacto y CC BY-NC-SA 3.0 para los datos KITTI, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector CNN de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 3.022.808 (3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 1280 px) |
| Tipos de cuantizacion | no disponible en la model card; exportable a TensorRT en bf16 segun los datos publicados |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | agpl-3.0 (artefacto); datos KITTI bajo CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors en el repositorio del Hub; `best.pt` (PyTorch) para Ultralytics |

Datos adicionales: FLOPs 34,8 B a 1280 px; 8 clases (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van); libreria `ultralytics`; modelo base `Ultralytics/YOLOv8`; 179 descargas y 0 likes en el Hub; repositorio actualizado el 28 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo es un YOLOv8n, el tamano "nano" de la familia YOLOv8 de Ultralytics: un detector de una etapa con columna vertebral y cuello tipo CSP/panet y una cabeza de prediccion sin anchors, con asignacion dinamica de etiquetas. Se ha inicializado desde pesos preentrenados de YOLOv8 y se ha ajustado sobre el dataset `dronefreak/KITTI` de 8 clases mediante el pipeline DetectionBench.

La receta documentada es: 100 epocas con parada temprana en la epoca 64 (paciencia 20), batch automatico, resolucion de entrada de 1280 px, optimizador AdamW con lr 0,001 y semilla 0. No se documenta el numero de tokens (no aplica), la composicion exacta del dataset mas alla de los recuentos declarados, ni el uso de RLHF/DPO (no aplica a un detector). El split empleado es el estandar de la literatura KITTI (Chen et al., 2015, 3DOP): 3.712 imagenes de entrenamiento y 3.769 de validacion, sin conjunto de test etiquetado publicamente.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con 8 clases: coche, ciclista, peatonal, persona sentada, tranvia, camion, furgoneta y misc.
- Entrada de imagen de resolucion panoramica a 1280 px, proporcionada para la relacion de aspecto nativa de KITTI (aproximadamente 3,3:1).
- Prediccion de cajas delimitadoras con etiqueta de clase y puntuacion de confianza; requiere postprocesado NMS.
- Inferencia en tiempo real: 1,18 ms por imagen sin NMS en TensorRT bf16 sobre RTX 4070 SUPER, batch 1.
- Integracion directa con Ultralytics (`model.predict`, `results[0].show()`), con trazado de video y serializacion de cajas.
- No soporta tool calling, agentes, texto, audio ni vision generativa: es exclusivamente un detector.

## Casos de uso

- Prototipado rapido de ADAS: al ser un YOLOv8n de 3,2 M de parametros con latencia de 1,18 ms, permite validar pipelines de deteccion de vehiculos y peatones en un portatil o en una GPU de gama media antes de pasar a modelos mayores de la zoo.
- Linea base de referencia en investigacion: sirve como cota inferior reproducible para comparar variantes (YOLOv8s/m, YOLOv9, YOLO11, YOLO26) entrenadas con la misma receta DetectionBench.
- Deteccion embebida en vehiculo o dron: el presupuesto de 34,8 GFLOPs a 1280 px y 3,2 M de parametros permite despliegue en dispositivos con pocos recursos, incluido borde, siempre que se respete la licencia.
- Monitorizacion de trafico sobre camaras de carretera: deteccion de coches, camiones, furgonetas y ciclistas en secuencias de video con resolucion panoramica, donde la mAP@50 de 89,95 para coche ofrece deteccion fiable de vehiculos.
- Analisis de escenas de interior y exterior con peatones: la mAP@50 de 59,14 para peatonal lo hace util para conteo y seguimiento aproximado de personas en aceras, con cautela por el recall moderado (41,85 % global).
- Contribucion a benchmarks abiertos de KITTI: los codigos y metricas publicados permiten reproducir resultados y anadir nuevas familias de detectores a la zoo comparativa.
- Casos academicos y no comerciales: por la licencia CC BY-NC-SA 3.0 de KITTI y la AGPL-3.0 del artefacto, encaja en docencia, tesis y experimentacion de investigacion no comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de KITTI a 1280 px (metodologia Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). No estan verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 40,11 % |
| mAP@50-95 | 24,75 % |
| Precision | 46,05 % |
| Recall | 41,85 % |
| Parametros | 3,2 M |
| FLOPs | 34,8 B @ 1280 px |
| Latencia | 1,18 ms (849 FPS) |

Comparativa con otras familias de la zoo KITTI del mismo autor (misma receta DetectionBench, mismo split, latencia TensorRT bf16 batch 1 en RTX 4070 SUPER sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n (este modelo) | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Resultados por clase del propio modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 89,95 | 67,33 |
| Cyclist | 44,36 | 26,29 |
| Misc | 15,51 | 9,32 |
| Pedestrian | 59,14 | 28,22 |
| Person_sitting | 19,23 | 6,59 |
| Tram | 20,14 | 11,25 |
| Truck | 37,68 | 25,19 |
| Van | 34,89 | 23,79 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial en la model card; por tamano (3,2 M de parametros y 34,8 GFLOPs a 1280 px) es un modelo que cabe holgadamente en cualquier GPU con 4-8 GB de VRAM en FP32 y aun hara mejor en bf16/FP16.
- GPU recomendadas: RTX 4070 SUPER es la referencia medida por el autor (1,18 ms por imagen). Para despliegue de servidor, cualquier A100, H100 o L40S esta sobredimensionada; para borde, Jetson Orin Nano o plataformas similares son adecuadas dado el presupuesto de parametros.
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo reciente con al menos 4 GB de VRAM; con 2 GB tambien es viable en FP16.
- Opciones de despliegue: Ultralytics SDK (PyTorch), exportacion a TensorRT (bf16, configuracion usada por el autor), y por la arquitectura YOLOv8 tambien exportable a ONNX, OpenVINO y otros formatos estandar de Ultralytics. No se documentan pesos GGUF ni soporte explicito de llama.cpp, Ollama, vLLM o TGI, que no son aplicables a un detector.
- Latencia y throughput: 1,18 ms por imagen y 849 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, a 1280 px, red neuronal solo, sin NMS; la exactitud se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8n KITTI (este) | 3,2 M | 40,11 | 24,75 | 1,18 | AGPL-3.0 + datos CC BY-NC-SA 3.0 | Hub, 179 descargas |
| YOLO11n KITTI (misma zoo) | no disponible | 38,77 | 23,97 | 1,29 | no disponible | zoo DetectionBench |
| YOLO26n KITTI (misma zoo) | no disponible | 42,54 | 25,43 | 1,35 | no disponible | zoo DetectionBench |
| YOLOv9t KITTI (misma zoo) | no disponible | 41,60 | 25,73 | 1,96 | no disponible | zoo DetectionBench |
| YOLOv8s KITTI (misma zoo) | no disponible | 41,99 | 25,20 | 2,54 | no disponible | zoo DetectionBench |

Frente a las alternativas "nano" de la zoo, YOLOv8n es la mas rapida (1,18 ms) pero queda por detras de YOLO26n (42,54 mAP@50), YOLO11s y YOLOv8s en exactitud, a cambio de un coste de computo menor. Para el presupuesto de 3,2 M de parametros, las cifras de YOLOv8n son competitivas.

## Limitaciones y advertencias

- Licencia restrictiva en dos capas: el artefacto esta bajo AGPL-3.0 y los datos KITTI bajo CC BY-NC-SA 3.0 (no comercial y share-alike). El autor advierte explicitamente que la licencia de los datos se hereda a cualquier modelo entrenado con ellos, lo que impide el uso comercial sin autorizacion adicional.
- Sin conjunto de test etiquetado: todas las metricas provienen del split de validacion (3.769 imagenes); no hay evaluacion sobre las imagenes de test oficiales de KITTI, cuyo ground truth no es publico.
- Fuerte desequilibrio de clases: `Car` supone el 70,8 % de las cajas, mientras `Person_sitting` solo tiene 222 instancias (0,5 %) en 7.481 imagenes. Su mAP@50 de 19,23 % se mide sobre muy pocos ejemplos y debe interpretarse con cautela; el desequilibrio tambien explica las bajas puntuaciones en `Misc` (15,51 %) y `Tram` (20,14 %).
- Relacion de aspecto inusual: los fotogramas KITTI son de aproximadamente 1242x375 (3,3:1). Las tecnicas de letterboxing cuadradas desperdician canvas en relleno arriba y abajo; la entrada a 1280 px solo compensa parcialmente la perdida de resolucion efectiva.
- Dataset pequeno para la dificultad de la tarea: 3.712 imagenes de entrenamiento, lo que produce metricas absolutas mas bajas que modelos entrenados sobre datasets mayores o tareas mas faciles.
- Precision y recall moderados (46,05 % y 41,85 %), lo que implica falsos positivos y falsos negativos relevantes en produccion si no se ajusta el umbral de confianza.
- La demo publicada usa secuencias del benchmark de tracking de KITTI (0000-0028.mp4) sin etiquetas; las cajas mostradas son predicciones del modelo no contrastadas con ground truth.
- Riesgo de sobreajuste y sesgo de dominio: solo cubre escenas de calle con las 8 clases KITTI y el estilo de camara del dataset; no se documenta generalizacion a otras camaras, paises, condiciones meteorologicas o de iluminacion.
- No se documentan sesgos etnicos, de genero ni de edad en la model card; al tratarse de un detector de peatones, debe evaluarse el rendimiento diferencial por condicion antes de cualquier uso sensible.
- La latencia reportada excluye NMS y se midio sobre TensorRT bf16; la exactitud se midio en PyTorch, no sobre el motor bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov8n
- Dataset KITTI de dronefreak: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper original de KITTI: https://doi.org/10.1109/CVPR.2012.6248074 (Geiger, Lenz y Urtasun, 2012)
- Demo banner en video: https://huggingface.co/dronefreak/kitti-yolov8n/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/kitti-yolov8n/resolve/main/assets/demo_banner_poster.jpg
