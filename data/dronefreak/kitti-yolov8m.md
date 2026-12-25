# dronefreak/kitti-yolov8m

## Resumen

kitti-yolov8m es un detector de objetos YOLOv8m ajustado (fine-tuned) sobre el conjunto de datos KITTI para deteccion en escenas de trafico y conduccion autonoma. Lo publica el usuario dronefreak en Hugging Face y se apoya en la libreria Ultralytics, tomando como base el modelo Ultralytics/YOLOv8. Su proposito es ofrecer un detector especializado en las ocho clases de KITTI (coche, ciclista, peatón, persona sentada, tranvía, camion, furgoneta y miscelaneo) para tareas de vision por computador orientadas a ADAS y conduccion autonoma.

El modelo cuenta con aproximadamente 25,9 millones de parametros y sigue la arquitectura estandar de la familia YOLOv8 (detector de una sola etapa de tipo ancla libre, sin NMS obligatoria en su formulacion original). Se entrena con recetas reproducibles de DetectionBench, lo que facilita la comparacion con otros modelos del mismo zoo de KITTI (YOLO26, YOLO11, YOLO9 y otros).

Su relevancia ahora reside en que constituye una referencia practica y reproducible para deteccion en KITTI con metadatos completos de evaluacion (mAP@50 de 40,48 %, mAP@50-95 de 25,37 %, precision 50,81 %, recall 39,86 %) y latencias medidas en TensorRT. No obstante, la licencia AGPL-3.0 del modelo y las restricciones no comerciales de KITTI (CC BY-NC-SA 3.0) condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de una etapa, CNN con cuello PAN-FPN y cabeza desacoplada) |
| Parametros totales | 25.894.072 (~25,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen a 1280 px en evaluacion) |
| Tipos de cuantizacion | no disponible (formato de pesos safetensors y `best.pt` de Ultralytics; latencia reportada en TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (modelo); KITTI CC BY-NC-SA 3.0 (datos) |
| Formato de pesos | safetensors y PyTorch (`best.pt` de Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8m, el miembro medio de la familia YOLOv8 de Ultralytics: un detector de objetos de una sola etapa con backbone CNN, cuello de agregacion multiescala (PAN-FPN) y cabeza de deteccion desacoplada con prediccion sin anclas (anchor-free). Segun la informacion del autor, el modelo tiene 25,9 millones de parametros y consume 315,6 GFLOPs a 1280 px.

El entrenamiento se realizo con la receta de DetectionBench: 100 epocas configuradas, detenidas en la epoca 41 por early stopping con paciencia 20; batch de 4; resolucion de entrada de 1280 px; optimizador AdamW con tasa de aprendizaje 0,001; semilla 0. La evaluacion se realizo con el comando `val` de Ultralytics (confianza 0,001, IoU 0,7) y la precision/recall se reportan en el mejor F1. Se utilizo la particion estandar de la literatura KITTI (3.712 imagenes de entrenamiento y 3.769 de validacion). No se reporta el uso de RLHF, DPO u otras tecnicas de alineacion (no aplicables a un detector).

## Capacidades

- Deteccion de objetos en imagenes de escenas de trafico de KITTI en ocho clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Salida de cajas delimitadoras con clase y puntuacion de confianza, compatible con la API de Ultralytics (`model.predict`).
- Inferencia a alta resolucion (1280 px) orientada a objetos de tamano pequeno en escenas viales.
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a TensorRT, ONNX y otros formatos).
- Sin capacidades de generacion de texto, razonamiento linguistico, tool calling ni agentes: es exclusivamente un modelo de vision por computador.
- Capacidades multilingues: no disponible (no procesa lenguaje).

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas ADAS: el modelo se integra en pipelines de vision a bordo para identificar coches, furgonetas, camiones y peatones con alta resolucion (1280 px), aprovechando que la clase Car alcanza mAP@50 de 90,65 %.
- Analisis de escenas viales en investigacion academica: sirve como linea base reproducible para comparar detectores sobre KITTI con la misma receta y metrica (DetectionBench).
- Procesamiento por lotes de imagenes KITTI para generacion de anotaciones preliminares: las predicciones a confianza moderada (por ejemplo, 0,25) pueden filtrarse antes de revision humana en tareas de curaduria de datos.
- Prototipado de sistemas de monitorizacion de trafico en camaras fijas: la latencia de 6,51 ms (154 FPS) en TensorRT sobre RTX 4070 SUPER permite procesamiento en tiempo real de varios flujos de video.
- Evaluacion comparativa de familias YOLO (YOLOv8, YOLO11, YOLO26): el zoo de KITTI del autor incluye resultados homogeneos que permiten seleccionar el detector segun el compromiso entre precision y latencia.
- Integracion en pipelines de vision con Ultralytics: exportacion a TensorRT/ONNX para despliegue en GPUs de borde dentro de entornos de investigacion o prototipado, siempre respetando las restricciones de licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (split de validacion, 1280 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en el mejor F1; todos `verified: false`):

| Metrica | Valor |
|---|---:|
| mAP@50 | 40,48 % |
| mAP@50-95 | 25,37 % |
| Precision | 50,81 % |
| Recall | 39,86 % |
| Parametros | 25,9 M |
| FLOPs | 315,6B @ 1280 px |
| Latencia | 6,51 ms (154 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Comparativa con otros modelos del mismo zoo de KITTI (mismos datos y receta):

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
| **YOLOv8m (este modelo)** | **40,48** | **25,37** | **50,81** | **39,86** | **6,51** |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Resultados por clase de este modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,65 | 68,25 |
| Cyclist | 54,92 | 32,30 |
| Misc | 9,34 | 5,13 |
| Pedestrian | 64,68 | 30,68 |
| Person_sitting | 5,38 | 1,62 |
| Tram | 25,97 | 14,78 |
| Truck | 32,15 | 22,48 |
| Van | 40,72 | 27,71 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. Para un modelo de 25,9 M de parametros en bf16, la huella de pesos es inferior a 100 MB, y la memoria dominante sera la de activaciones a 1280 px; no obstante, el autor no publica cifras de VRAM.
- GPU de referencia del autor: RTX 4070 SUPER para medir la latencia de 6,51 ms (154 FPS) en TensorRT bf16 sin NMS.
- Cabe en GPU de consumo: si, por tamano de parametros; las latencias publicadas solo cubren la RTX 4070 SUPER. Otras GPU de consumo no tienen datos disponibles.
- Opciones de despliegue: Ultralytics (libreria original), exportacion a TensorRT (medicion reportada), ademas de formatos estandar de Ultralytics como ONNX; no se detalla soporte de llama.cpp, Ollama, vLLM o TGI (no aplicables a detectores de vision).
- Latencia y throughput: 6,51 ms por imagen (154 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red neuronal (sin NMS). Precision medida en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| YOLOv8m KITTI (este) | 25,9 M | 1280 px | 40,48 | 25,37 | 6,51 | AGPL-3.0 (modelo) + CC BY-NC-SA 3.0 (datos) | Hub: dronefreak/kitti-yolov8m |
| YOLOv8s KITTI | no disponible | 1280 px | 41,99 | 25,20 | 2,54 | AGPL-3.0 (base) | Mismo zoo DetectionBench |
| YOLO11s KITTI | no disponible | 1280 px | 42,00 | 25,10 | 2,49 | AGPL-3.0 (base) | Mismo zoo DetectionBench |
| YOLO26m KITTI | no disponible | 1280 px | 41,91 | 25,78 | 6,33 | AGPL-3.0 (base) | Mismo zoo DetectionBench |

Observacion: en el zoo del autor, varias alternativas mas pequenas (YOLOv8s, YOLO11s) o de generacion mas reciente (YOLO26m) superan ligeramente a YOLOv8m en mAP@50 y latencia, por lo que YOLOv8m no es la opcion dominante dentro del propio conjunto comparado.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en el modelo: impone obligaciones de copyleft y puede no ser adecuada para uso comercial propietario sin cumplir sus terminos.
- Restriccion de datos KITTI: KITTI se distribuye bajo CC BY-NC-SA 3.0 (no comercial, share-alike), lo que el autor extiende a cualquier modelo entrenado con esos datos, incluido este.
- Desequilibrio severo de clases: Car representa el 70,8 % de las cajas, mientras que Person_sitting tiene solo 222 instancias (0,5 %) en 7.481 imagenes, y Misc y Person_sitting obtienen mAP@50 de 9,34 % y 5,38 % respectivamente; estas puntuaciones deben leerse con cautela.
- Datos limitados: solo 3.712 imagenes de entrenamiento para una tarea de deteccion realista y exigente, lo que explica puntuaciones absolutas moderadas (recall global de 39,86 %).
- Relacion de aspecto nativa inusual (~1242x375, ~3,3:1): el letterbox cuadrado desperdicia lienzo y reduce la resolucion efectiva, parcialmente compensada por el entrenamiento a 1280 px.
- Sin etiquetas oficiales de test: la evaluacion se limita a la particion train/valid segun la convencion de Chen et al. (2015) 3DOP; la "valid" se usa tanto para early stopping como para metricas, lo que puede introducir optimismos.
- Riesgo de alucinacion: propio de detectores de objetos; falsos positivos y confusiones entre clases (por ejemplo, Tram frente a Truck) son posibles, y el autor advierte que la demo no esta contrastada con ground truth.
- Resultados no verificados (`verified: false` en el model-index): los datos proceden del autor y no de una evaluacion independiente.
- Sin informacion sobre sesgos demograficos o geograficos mas alla del propio conjunto KITTI (escenas alemanas principalmente).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov8m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Conjunto de datos KITTI (Hugging Face): https://huggingface.co/datasets/dronefreak/KITTI
- Sitio oficial de KITTI: https://www.cvlibs.net/datasets/kitti/
- Paper KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Ultralytics YOLO (libreria y documentacion): https://github.com/ultralytics/ultralytics
- Demo banner: https://huggingface.co/dronefreak/kitti-yolov8m/resolve/main/assets/demo_banner.mp4
