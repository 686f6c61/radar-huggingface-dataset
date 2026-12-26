# dronefreak/kitti-yolo26m

## Resumen

YOLO26m finetuneado sobre KITTI es un modelo de deteccion de objetos en imagenes de escenas de calle, desarrollado por el usuario dronefreak a partir del modelo base Ultralytics/YOLO26 y publicado en Hugging Face. Resuelve la tarea de deteccion de 8 clases propias del dataset KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van), orientado a conduccion autonoma y sistemas avanzados de asistencia al conductor (ADAS).

El modelo tiene 21,84 millones de parametros, un tamano de repositorio de 0,1 GB y se distribuye en formato safetensors y PyTorch (best.pt) bajo la libreria Ultralytics. Su relevancia radica en que ofrece una referencia reproducible: todos los modelos del zoo KITTI del autor comparten la misma receta de entrenamiento y evaluacion (DetectionBench), lo que permite comparar familias YOLO bajo condiciones identicas. Con 210 descargas y 0 likes en el momento de la consulta, es un modelo de nicho orientado a investigacion aplicada en vision por computador para automocion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia Ultralytics, detector de objetos de una etapa) |
| Parametros totales | 21.841.416 (21,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 1280 px en entrenamiento) |
| Tipos de cuantizacion | No disponible (el autor reporta latencia con TensorRT bf16, sin detallar cuantizaciones INT8/FP16 publicadas) |
| Idiomas soportados | No aplica (modelo de vision; etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (best.pt) |

Datos adicionales: coste computacional de 301,6 GFLOPs a 1280 px, 8 clases de deteccion y tamano de repositorio de 0,1 GB.

## Arquitectura y entrenamiento

YOLO26m es un detector de objetos de una etapa de la familia Ultralytics YOLO26, con 21,9 M de parametros y 301,6 GFLOPs a resolucion de 1280 px. Se trata de un finetune del modelo base Ultralytics/YOLO26 sobre el dataset dronefreak/KITTI. La model card no detalla la arquitectura interna del backbone ni la composicion exacta del conjunto de datos de preentrenamiento del modelo base.

El entrenamiento se realizo con 100 epocas configuradas y parada temprana en la epoca 29, paciencia de 20, batch de 4, resolucion de 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. El conjunto sigue la particion estandar de la literatura (Chen et al. 2015, 3DOP) con 3.712 imagenes de entrenamiento y 3.769 de validacion, sin conjunto de test etiquetado publico. La evaluacion se hizo con Ultralytics `val` (confianza 0,001, IoU 0,7). No se mencionan etapas de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en PyTorch via Ultralytics (`model.predict`), con salida de cajas, etiquetas y puntuaciones.
- Compatibilidad con exportacion y ejecucion en TensorRT bf16 (el autor reporta latencia medida en ese backend).
- No requiere NMS en el backend TensorRT segun la model card (latencia de red solo, sin NMS).
- Adecuado para pipelines de vision por computador en automocion y ADAS.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multimodalidad de lenguaje.

## Casos de uso

- Deteccion de vehiculos en escenas de carretera para sistemas ADAS: el modelo identifica clases Car, Truck y Van con mAP@50 de 90,71 para Car, adecuado para estimacion de presencia de trafico en imagenes frontales de camara.
- Analisis de peatones y ciclistas en entornos urbanos: las clases Pedestrian (mAP@50 65,66) y Cyclist (58,33) permiten construir alertas de proximidad en video monocular.
- Prototipado e investigacion academica sobre KITTI: las particiones train/valid (3.712/3.769) siguen la convencion de la literatura, lo que facilita reproducir resultados y comparar con trabajos previos.
- Evaluacion comparativa de familias YOLO: el zoo KITTI del autor comparte receta y evaluacion, por lo que este modelo sirve como referencia para medir el impacto de la variante YOLO26m frente a YOLO26n/x, YOLO11 y YOLOv8/v9.
- Sistemas de conteo y monitorizacion de trafico: las detecciones por clase (Car, Tram, Truck, Van) pueden agregarse por fotograma para analisis estadistico de flujo vehicular.
- Benchmarking de despliegue en hardware de borde: con 6,33 ms de latencia (158 FPS) en RTX 4070 SUPER con TensorRT bf16, es util como caso de prueba para pipelines de inferencia en tiempo real.
- Generacion de etiquetas preliminares en datasets propios de conduccion autonoma: las predicciones del modelo pueden emplearse como preanotacion para revision humana, dado el bajo coste de ejecucion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion a 1280 px con Ultralytics `val` (conf 0,001, IoU 0,7). Precision y recall medidos en la mejor confianza F1 (no verificados de forma independiente).

| Metrica | Valor |
|---|---|
| mAP@50 (val split) | 41,91 % |
| mAP@50-95 (val split) | 25,78 % |
| Precision (val split) | 63,34 % |
| Recall (val split) | 39,71 % |
| Parametros | 21,9 M |
| FLOPs | 301,6 G @ 1280 px |
| Latencia | 6,33 ms (158 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa del zoo KITTI del autor (todas las filas con la misma receta, a 1280 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| **YOLO26m** | **41,91** | **25,78** | **63,34** | **39,71** | **6,33** |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Resultados por clase de YOLO26m:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,71 | 68,18 |
| Cyclist | 58,33 | 31,46 |
| Misc | 12,87 | 6,31 |
| Pedestrian | 65,66 | 31,38 |
| Person_sitting | 5,35 | 1,55 |
| Tram | 24,44 | 13,9 |
| Truck | 34,98 | 24,36 |
| Van | 42,93 | 29,12 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 21,9 M de parametros y 0,1 GB de pesos, la huella es muy reducida (del orden de cientos de MB en FP32/FP16 y algo menos en bf16).
- GPU recomendada segun el autor: RTX 4070 SUPER es la referencia medida (6,33 ms, 158 FPS con TensorRT bf16, batch 1, solo red).
- Cabe en GPU consumer: si, por el tamano reducido del modelo; el autor demuestra ejecucion en RTX 4070 SUPER y no reporta requisitos minimos.
- Opciones de despliegue: Ultralytics con PyTorch (`YOLO.predict`) y exportacion a TensorRT bf16 segun la documentacion del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: 6,33 ms y 158 FPS en RTX 4070 SUPER con TensorRT bf16, batch 1, a 1280 px; la precision se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (KITTI val) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26m (este) | 21,9 M | 41,91 | 6,33 | AGPL-3.0 | Hugging Face (dronefreak/kitti-yolo26m) |
| YOLO26s | no disponible | 41,79 | 2,65 | AGPL-3.0 (modelo base) | Zoo KITTI del autor |
| YOLO26x | no disponible | 43,73 | 16,35 | AGPL-3.0 (modelo base) | Zoo KITTI del autor |
| YOLOv8m | no disponible | 40,48 | 6,51 | AGPL-3.0 (Ultralytics) | Zoo KITTI del autor |

Todos los modelos comparados provienen del mismo zoo, comparten receta de entrenamiento y evaluacion, y usan la misma licencia AGPL-3.0. La latencia es de red solo con TensorRT bf16 en RTX 4070 SUPER; para YOLOv8, YOLOv9 y YOLO11 no se incluye NMS.

## Limitaciones y advertencias

- Licencia y uso comercial: el modelo se publica bajo AGPL-3.0, pero el dataset KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike); la model card advierte que esta restriccion se aplica a cualquier modelo entrenado con KITTI, no solo a las imagenes. El uso comercial queda seriamente restringido.
- Desequilibrio severo de clases: Car concentra el 70,8 % de las cajas, mientras Person_sitting tiene solo 222 instancias (0,5 %) en 7.481 imagenes. Su mAP@50 es de 5,35 y debe interpretarse con cautela por el escaso numero de ejemplos.
- Dataset pequeno: solo 3.712 imagenes de entrenamiento en una tarea de deteccion real, por lo que las puntuaciones absolutas son bajas en comparacion con datasets mayores o tareas mas sencillas.
- Relacion de aspecto inusual: los fotogramas son de aproximadamente 1242x375 (cerca de 3,3:1), por lo que el letterbox cuadrado desperdicia lienzo en relleno; la resolucion de entrada de 1280 px compensa parcialmente la perdida de resolucion efectiva.
- Sin conjunto de test etiquetado publico: todos los resultados de la card se calculan en el split de validacion, que tambien se usa como senal de parada temprana, lo que puede introducir optimismo en las metricas.
- Riesgo de alucinacion y falsos positivos: la precision de 63,34 % y el recall de 39,71 % implican un numero apreciable de detecciones falsas y omisiones; no es adecuado como unico sistema de seguridad critica en produccion sin validacion adicional.
- Latencia medida en red solo y sin NMS en TensorRT bf16; en PyTorch o con postprocesado anadido la latencia real sera mayor.
- El video de demostracion usa secuencias no etiquetadas del benchmark de tracking de KITTI y las cajas son predicciones sin verificar contra ground truth.
- Sesgos conocidos no documentados en la informacion disponible; la model card no detalla sesgos por condiciones de iluminacion, clima o geografia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26m
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper KITTI (Geiger et al. 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Paper referenciado en tags (arXiv:2606.03748): no disponible en la informacion proporcionada
- Demo banner (poster y video): https://huggingface.co/dronefreak/kitti-yolo26m/resolve/main/assets/demo_banner_poster.jpg y https://huggingface.co/dronefreak/kitti-yolo26m/resolve/main/assets/demo_banner.mp4
