# dronefreak/kitti-yolo26x

## Resumen

YOLO26x finetuneado sobre el conjunto de datos KITTI es un modelo de deteccion de objetos orientado a escenas de conduccion, publicado por el usuario dronefreak en Hugging Face. Parte del modelo base Ultralytics/YOLO26 y se ha ajustado con el framework DetectionBench sobre el split de KITTI (3.712 imagenes de entrenamiento y 3.769 de validacion), cubriendo ocho clases: coche, ciclista, misc, peaton, persona sentada, tranvia, camion y furgoneta. El modelo esta pensado para tareas de conduccion autonoma y sistemas avanzados de asistencia al conductor (ADAS).

Con 58.932.840 parametros y un peso de repositorio de 0.2 GB, la version "x" es la variante mas grande de la familia YOLO26. En el split de validacion a 1280 px alcanza un mAP@50 del 43,73 % y un mAP@50-95 del 25,96 %, con una latencia medida de 16,35 ms (61 FPS) sobre una RTX 4070 SUPER con TensorRT en bf16, sin incluir NMS. La precision y el recall, medidos en el mejor punto de F1, son del 64,17 % y 41,28 % respectivamente.

Es relevante para desarrolladores que necesitan un detector preentrenado y listo para evaluar en escenas viales reales, con pesos en formato PyTorch (`best.pt`) compatibles con Ultralytics, y con una bateria de comparativas frente a otras variantes YOLO (YOLO11, YOLOv8, YOLOv9) bajo exactamente la misma receta. La licencia AGPL-3.0 junto con las restricciones del propio dataset KITTI (CC BY-NC-SA 3.0) condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (Ultralytics), familia de red convolucional de deteccion en una etapa |
| Parametros totales | 58.932.840 (~59,0M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen; evaluado a 1280 px) |
| Tipos de cuantizacion | no disponible (pesos originales PyTorch; el autor menciona exportacion a TensorRT bf16 para las mediciones de latencia) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (el dataset KITTI subyacente es CC BY-NC-SA 3.0) |
| Formato de pesos | PyTorch (`best.pt`); compatible con exportacion a TensorRT / formatos Ultralytics |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 de Ultralytics, en su variante de mayor tamano ("x"), que sigue la arquitectura de red convolucional de deteccion en una unica etapa propia de la familia YOLO. Los metadatos del Hub indican 58.932.840 parametros y el autor reporta 838,0 B de FLOPs a una resolucion de 1280 px. La tarea es deteccion de objetos con cajas delimitadoras sobre ocho clases de KITTI.

El ajuste fino se realizo con el framework DetectionBench sobre el dataset `dronefreak/KITTI`, con la siguiente receta: 100 epocas maximas (detenido en la epoca 26 por paciencia 20), batch 4, resolucion de 1280 px, optimizador AdamW con learning rate 0,001 y semilla 0. Se utilizo el split estandar de la literatura KITTI (Chen et al. 2015, 3DOP): 3.712 imagenes de entrenamiento y 3.769 de validacion. No se mencionan tecnicas de RLHF/DPO (no aplica en vision) ni innovaciones adicionales mas alla de la propia arquitectura YOLO26.

Una particularidad relevante del entrenamiento es la relacion de aspecto nativa de KITTI (aproximadamente 1242x375, cerca de 3,3:1), muy distinta del 4:3 o 16:9 habitual. El letterboxing cuadrado desperdicia lienzo en padding vertical, por lo que el autor sube la resolucion de entrada a 1280 px para compensar parte de la perdida de resolucion efectiva. El dataset tiene un fuerte desbalance de clases: la clase `Car` supone el 70,8 % de las cajas, mientras que `Person_sitting` solo cuenta con 222 instancias (0,5 %) en las 7.481 imagenes totales.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion, con cajas delimitadoras y clasificacion en ocho clases de KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van).
- Inferencia de una sola etapa con latencia baja (16,35 ms en RTX 4070 SUPER con TensorRT bf16, sin NMS).
- Integracion nativa con la libreria Ultralytics via `YOLO` y `model.predict`, con control del umbral de confianza (`conf`).
- Exportacion a formatos de despliegue de Ultralytics (por ejemplo TensorRT bf16), utilizada por el autor para las mediciones de latencia.
- No dispone de capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso ni multimodalidad textual. Es exclusivamente un modelo de vision para deteccion.
- No se documentan capacidades multilingues ni de otro tipo (audio, video nativo). El video de demostracion se procesa fotograma a fotograma.

## Casos de uso

- Deteccion de vehiculos y peatones en pipelines ADAS: el modelo identifica coches, furgonetas, camiones, ciclistas y peatones en imagenes viales a 1280 px con un mAP@50 del 90,97 % en coches, lo que lo hace util como modulo de percepcion previo a la planificacion de trayectoria.
- Prototipado rapido de sistemas de conduccion autonoma: al estar entrenado sobre KITTI con la receta estandar de la literatura, sirve como linea base reproducible para comparar detectores en el split de validacion antes de pasar a datos propios.
- Monitorizacion de trafico en camaras de carretera: su latencia de 16,35 ms (61 FPS) en una GPU consumer permite procesar flujos de video en tiempo real en aplicaciones de conteo y seguimiento de vehiculos.
- Investigacion academica en deteccion de objetos: el zoologico de modelos del autor (YOLO26n/s/m/x, YOLO11, YOLOv8, YOLOv9) bajo la misma receta facilita estudios comparativos controlados de arquitecturas.
- Sistemas de alerta de colision o proximidad: la clase Car con mAP@50-95 del 66,22 % permite construir modulos de estimacion de proximidad a partir de las cajas detectadas en imagenes de camara frontal.
- Validacion de frameworks de evaluacion: sirve como caso de prueba para integrar DetectionBench o Ultralytics `val` (conf 0,001, IoU 0,7) en pipelines de CI de vision por computador.
- Benchmarking de hardware de inferencia: al proporcionar latencias con TensorRT bf16 y FLOPs (838 B a 1280 px), es util para comparar GPUs y configuraciones de despliegue en entornos de produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI (`dronefreak/KITTI`), evaluados con Ultralytics `val` (conf 0,001, IoU 0,7) a 1280 px. Precision y recall se miden en el mejor punto de F1. La exactitud se midio en PyTorch, no en el motor bf16.

| Metrica | Valor |
|---|---|
| mAP@50 | 43,73 % |
| mAP@50-95 | 25,96 % |
| Precision | 64,17 % |
| Recall | 41,28 % |
| Parametros | 59,0M |
| FLOPs | 838,0 B @ 1280 px |
| Latencia | 16,35 ms (61 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS |

Resultados por clase (mismo split de validacion):

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| Car | 90,97 | 66,22 |
| Cyclist | 61,15 | 33,96 |
| Misc | 13,24 | 8,05 |
| Pedestrian | 65,83 | 29,83 |
| Person_sitting | 17,08 | 5,87 |
| Tram | 20,35 | 10,03 |
| Truck | 37,73 | 26,21 |
| Van | 43,48 | 27,53 |

Comparativa dentro del zoologico KITTI del autor (misma receta DetectionBench, split de validacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **YOLO26x** | **43,73** | **25,96** | **64,17** | **41,28** | **16,35** |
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
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, a 1280 px, sin incluir NMS para YOLOv8, YOLOv9, YOLO11 y YOLO26.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con ~59M parametros en precision completa (fp32) el peso ocupa aproximadamente 236 MB, y en bf16/fp16 aproximadamente 118 MB, a lo que habria que sumar activaciones y buffer de inferencia; estos calculos son estimaciones y no cifras publicadas por el autor.
- GPU de referencia en las mediciones del autor: NVIDIA RTX 4070 SUPER, con TensorRT bf16, batch 1, alcanzando 16,35 ms (61 FPS) sin NMS.
- Compatibilidad con GPU consumer: por el tamano del modelo (~0,2 GB en repositorio y ~59M parametros), es previsible que quepa en GPUs consumer de gama media y alta; el autor lo ejecuta en una RTX 4070 SUPER. No hay cifras publicadas para otras GPUs concretas (A100, H100, RTX 4090).
- Opciones de despliegue: la libreria nativa es Ultralytics (PyTorch); el autor exporta a TensorRT bf16 para las mediciones. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision de este tipo).
- Latencia y throughput: 16,35 ms por imagen (61 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS, a 1280 px. La exactitud se midio en PyTorch, no sobre el motor bf16.
- FLOPs: 838,0 B a 1280 px, dato util para dimensionar recursos de computo.

## Comparativa con modelos similares

Comparativa dentro del mismo zoologico y misma receta de evaluacion (KITTI, split de validacion, 1280 px). Los datos de parametros y FLOPs solo estan disponibles para YOLO26x en la informacion proporcionada; para el resto se indica "no disponible".

| Modelo | mAP@50 | mAP@50-95 | Parametros | Contexto (entrada) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| YOLO26x (este) | 43,73 | 25,96 | 59,0M | 1280 px | AGPL-3.0 | Hugging Face (`dronefreak/kitti-yolo26x`) |
| YOLO26s | 41,79 | 26,54 | no disponible | 1280 px | AGPL-3.0 (base Ultralytics) | Zoologico del autor, no disponible el enlace directo |
| YOLO11x | 39,18 | 23,6 | no disponible | 1280 px | AGPL-3.0 (base Ultralytics) | Zoologico del autor |
| YOLOv8s | 41,99 | 25,2 | no disponible | 1280 px | AGPL-3.0 (base Ultralytics) | Zoologico del autor |
| YOLOv9t | 41,6 | 25,73 | no disponible | 1280 px | no disponible | Zoologico del autor |

Observaciones: YOLO26x logra el mayor mAP@50 del zoologico (43,73) pero paga un coste de latencia de 16,35 ms frente a 1,35 ms de YOLO26n o 2,65 ms de YOLO26s. En mAP@50-95, YOLO26s (26,54) supera ligeramente a YOLO26x (25,96), lo que sugiere que el tamano "x" mejora la deteccion a IoU bajo pero no necesariamente la localizacion precisa.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft de red en caso de uso como servicio; hay que revisar el cumplimiento antes de integrarlo en productos propietarios.
- Restriccion adicional por dominio de datos: el dataset KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike) y, segun el propio autor, esta restriccion se aplica a cualquier modelo entrenado sobre el, no solo a las imagenes originales. Esto limita el uso comercial del modelo entrenado.
- Riesgo de sobreajuste y sesgos de clase: `Car` representa el 70,8 % de las cajas; `Person_sitting` solo tiene 222 instancias (0,5 %) en 7.481 imagenes, con un mAP@50 de 17,08 % medido sobre muy pocos ejemplos.
- Clases con rendimiento bajo: Misc (13,24 %), Person_sitting (17,08 %) y Tram (20,35 %) tienen resultados muy inferiores a Car (90,97 %), lo que debe tenerse en cuenta en aplicaciones que dependan de esas categorias.
- Tamano de dataset reducido: 3.712 imagenes de entrenamiento para una tarea real de deteccion en escenas viales, lo que explica puntuaciones absolutas menores que en datasets con mas datos.
- Relacion de aspecto nativa extrana (aprox. 1242x375): el letterbox cuadrado desperdicia padding vertical; el autor compensa parcialmente con resolucion de entrada de 1280 px, pero la resolucion efectiva puede ser insuficiente para objetos pequenos.
- Sin particion de test oficial: KITTI no tiene etiquetas publicas de test; todas las metricas se calculan sobre el split de validacion, que ademas se usa para early stopping. Existe riesgo de optimismo en las cifras reportadas.
- Metricas no verificadas: los resultados del model-index tienen `verified: false`. La exactitud se midio en PyTorch y no sobre el motor TensorRT bf16.
- Nota sobre latencias: las latencias del zoologico no incluyen NMS; el throughput en produccion con postprocesado sera menor.
- Video de demostracion: el banner usa secuencias no etiquetadas de KITTI (muestras de tracking 0000-0028), sus cajas son predicciones sin verificar contra ground truth.
- Riesgo de alucinacion / falsos positivos: no aplica la nocion de alucinacion textual, pero si el riesgo de detecciones erroneas en clases poco representadas y en condiciones de imagen distintas a las de KITTI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26x
- Dataset KITTI (usado para el ajuste): https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLO26
- Paper KITTI (Geiger, Lenz, Urtasun, 2012, CVPR): https://doi.org/10.1109/CVPR.2012.6248074
- Cita arXiv referenciada en los tags del modelo: arxiv:2606.03748 (enlace directo no disponible en la informacion proporcionada)
