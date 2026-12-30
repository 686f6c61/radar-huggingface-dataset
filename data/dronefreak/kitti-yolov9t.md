# dronefreak/kitti-yolov9t

## Resumen
`dronefreak/kitti-yolov9t` es un detector de objetos YOLOv9t (variante "tiny") afinado por el usuario `dronefreak` sobre el conjunto de datos KITTI, orientado a escenas de calle y conduccion autonoma. El modelo parte del checkpoint oficial `Ultralytics/YOLOv9` y se ha reentrenado con la receta del proyecto DetectionBench, que unifica el proceso de entrenamiento y evaluacion para todos los modelos del zoo publicado.

Con solo 2,02 millones de parametros y 34,0 GFLOPs a 1280 px, esta pensado para inferencia de baja latencia en sistemas de asistencia a la conduccion (ADAS): el autor reporta 1,96 ms por imagen (511 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER a batch 1. Detecta 8 clases de KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van) y alcanza un mAP@50 de 41,6 % en la particion de validacion.

Su relevancia practica reside en que es un punto de referencia reproducible y ligero para deteccion sobre KITTI con metricas comparables frente a otras familias (YOLOv8, YOLO11, YOLO26) bajo el mismo protocolo. Conviene tener presente que KITTI se distribuye bajo CC BY-NC-SA 3.0, por lo que la licencia efectiva del modelo derivado arrastra esa restriccion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9t (variante tiny de la familia YOLOv9) |
| Parametros totales | 2.022.744 (2,1 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin ventana de contexto) |
| Tipos de cuantizacion | bf16 (medido en TensorRT); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | agpl-3.0 (repositorio); restriccion adicional CC BY-NC-SA 3.0 por el dataset KITTI |
| Formato de pesos | PyTorch (`best.pt`) y `safetensors` segun las etiquetas del repositorio |

## Arquitectura y entrenamiento
Arquitectura YOLOv9 en su configuracion tiny, una red convolucional de deteccion de una etapa sin mecanismos de atencion explicitos (no es transformer ni MoE). Genera predicciones de cajas y clases en multiples escalas sobre imagenes de 1280 px y requiere 34,0 GFLOPs por imagen a esa resolucion.

El entrenamiento parte del modelo base `Ultralytics/YOLOv9` y se reentrena sobre KITTI con la receta common de DetectionBench: 100 epocas planificadas (parada temprana en 57), paciencia 20, batch 4, resolucion 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. No se documentan datos de RLHF/DPO (no aplica). La particion de validacion sigue la convencion estandar de la literatura KITTI (split 3DOP): 3.712 imagenes de entrenamiento y 3.769 de validacion; no se usa el conjunto de test oficial porque carece de etiquetas publicas.

## Capacidades
- Deteccion de objetos en imagenes de escenas de calle con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia de baja latencia apta para pipelines en tiempo real (511 FPS en red, sin NMS, a 1280 px).
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`).
- Evaluacion reproducible mediante el protocolo Ultralytics `val` (conf 0,001, IoU 0,7).
- No soporta texto, idiomas, tool calling ni razonamiento multi-paso; es exclusivamente un modelo de vision por computador.
- No se documentan capacidades de segmentacion, clasificacion o deteccion de puntos clave.

## Casos de uso
- Asistencia a la conduccion en tiempo real (ADAS): el modelo detecta coches, peatones y ciclistas en fotogramas de 1280 px con 1,96 ms de latencia en RTX 4070 SUPER, suficiente para procesar flujos de camara a mas de 30 FPS con margen amplio.
- Analisis offline de trazas viarias: procesado batch de conjuntos de imagenes KITTI o capturas propias para anotar objetos de interes y generar estadisticas de trafico (conteo de vehiculos, densidad de peatones).
- Prototipado academico de deteccion en escenas reales: sirve como linea base reproducible en estudios comparativos gracias a la receta comun de DetectionBench.
- Sistemas de vigilancia de cruces peatonales: mAP@50 de 62,26 en la clase Pedestrian, util para alertas de presencia de personas en pasos de cebra.
- Validacion de datasets propios: al ser tan ligero (2,1 M de parametros), permite iteraciones rapidas de reentrenamiento o afinado con datos locales en GPU de consumo.
- Comparacion de arquitecturas YOLO bajo un mismo protocolo: el zoo publicado por el autor expone resultados de YOLOv8, YOLO11, YOLO26 y YOLOv9 con la misma receta, facilitando la eleccion de arquitectura para un despliegue concreto.
- Filtro preliminar en pipelines de conduccion autonoma: deteccion de baja latencia que decide que fotogramas pasan a un modulo mas pesado de planificacion o segmentacion.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre la particion de validacion de KITTI a 1280 px (protocolo Ultralytics `val`, conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---:|
| mAP@50 | 41,6 % |
| mAP@50-95 | 25,73 % |
| Precision (mejor F1) | 48,3 % |
| Recall (mejor F1) | 44,2 % |
| Parametros | 2,1 M |
| FLOPs | 34,0 GFLOPs @ 1280 px |
| Latencia | 1,96 ms (511 FPS, TensorRT bf16, RTX 4070 SUPER, batch 1, sin NMS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 89,61 | 67,58 |
| Pedestrian | 62,26 | 29,65 |
| Cyclist | 50,36 | 29,31 |
| Van | 39,5 | 26,49 |
| Truck | 36,82 | 25,12 |
| Tram | 30,13 | 16,36 |
| Misc | 14,43 | 7,68 |
| Person_sitting | 9,69 | 3,62 |

Comparativa del zoo KITTI publicado por el autor (misma receta, misma resolucion):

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
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

## Requisitos de hardware
- Con 2,02 millones de parametros, el modelo cabe holgadamente en cualquier GPU de consumo actual, incluso en tarjetas con 4 GB de VRAM.
- VRAM estimada para inferencia no disponible en la model card; por tamano, el peso en bf16 o fp16 es de pocos megabytes, y el cuello de botella es la memoria de activaciones a 1280 px.
- GPU recomendadas: RTX 4070 SUPER (dato medido por el autor); cualquier GPU NVIDIA Ampere/Ada/Hopper es valida. No hay mediciones publicadas en A100, H100 ni en equipos de borde (Jetson).
- Latencia medida: 1,96 ms por imagen en TensorRT bf16, batch 1, red sola (sin NMS), RTX 4070 SUPER.
- El autor indica que la precision se midio en PyTorch, no sobre el motor bf16.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict`) es la via documentada; no se citan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de deteccion). El autor si reporta exportacion a TensorRT.
- No se documentan requisitos de CPU, memoria RAM ni throughput con NMS incluido.

## Comparativa con modelos similares
Modelo de la misma familia y receta (todas las cifras del zoo del autor):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---:|---:|---:|---|
| YOLOv9t (este) | 2,1 M | 41,6 | 25,73 | 1,96 | agpl-3.0 (repo) |
| YOLO26n | no disponible | 42,54 | 25,43 | 1,35 | no disponible |
| YOLO11s | no disponible | 42,0 | 25,1 | 2,49 | no disponible |
| YOLOv8s | no disponible | 41,99 | 25,2 | 2,54 | no disponible |

Frente a YOLO26n, mas rapido (1,35 ms) y ligeramente superior en mAP@50, YOLOv9t ofrece mejor recall (44,2 vs 42,84) y un mejor mAP@50-95 (25,73 vs 25,43). Respecto a YOLO11s y YOLOv8s, YOLOv9t mantiene un mAP@50 competitivo (41,6 frente a ≈42) con menor latencia. Los parametros y licencias de las alternativas no estan documentados en la informacion disponible.

## Limitaciones y advertencias
- Licencia: el repositorio se publica bajo agpl-3.0, pero el dataset KITTI es CC BY-NC-SA 3.0, por lo que el modelo entrenado sobre el hereda una restriccion no comercial y de share-alike. Uso comercial bloqueado salvo autorizacion expresa.
- Desequilibrio severo de clases: Car supone el 70,8 % de las cajas; Person_sitting tiene solo 222 instancias (0,5 %) en 7.481 imagenes, de modo que su mAP (9,69 / 3,62) se mide sobre muy pocos ejemplos y es poco fiable.
- Sin test oficial: no existe ground truth publica de KITTI test, por lo que todas las metricas proceden de la particion de validacion (split 3DOP), tambien usada para parada temprana; riesgo de sesgo por seleccion del checkpoint.
- Relacion de aspecto nativa inusual (~3,3:1, 1242x375): el letterbox cuadrado desperdicia lienzo y reduce la resolucion efectiva; usar input a 1280 px compensa parcialmente.
- Dataset pequeno (3.712 imagenes de entrenamiento), con puntuaciones absolutas inferiores a modelos entrenados en datasets mas grandes.
- Riesgo de alucinacion/error de deteccion en clases raras (Misc, Tram, Person_sitting) y en condiciones de iluminacion o clima no representadas en KITTI.
- El video de demostracion usa secuencias de tracking no etiquetadas; las cajas mostradas son predicciones crudas sin verificar.
- Las metricas declaradas tienen `verified: false`: no han sido validadas de forma independiente.
- No soporta tareas fuera de deteccion 2D (sin segmentacion, profundidad, tracking ni estimacion 3D).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov9t
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Paper de YOLOv9 (arXiv 2402.13616, referenciado en las etiquetas): https://arxiv.org/abs/2402.13616
- Paper KITTI (Geiger et al., CVPR 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Base model Ultralytics/YOLOv9: https://github.com/WongKinYiu/yolov9
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
