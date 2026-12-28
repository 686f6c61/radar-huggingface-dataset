# dronefreak/visdrone-yolov9t

## Resumen
visdrone-yolov9t es un modelo de deteccion de objetos de la familia YOLOv9, en su variante tiny (t), ajustado sobre el conjunto de datos VisDrone-DET para imagenes aereas capturadas desde drones. Lo publica el usuario dronefreak y constituye el modelo mas pequeno de su zoo de modelos VisDrone-DET, entrenados todos con la misma receta de DetectionBench. Su proposito es la deteccion de objetos pequenos y densos en imagenes aereas: peatones, vehiculos, bicicletas, motos y triciclos vistos a gran altitud. Con 2,1 M de parametros, 34 GFLOPs a 1280 pixeles y una latencia de 1,95 ms en TensorRT bf16 sobre una RTX 4070 SUPER, es adecuado para inferencia embebida o en tiempo real en plataformas aereas con recursos limitados. Su relevancia actual estriba en la combinacion de bajo coste computacional y un rendimiento (40,67 mAP@50) que supera a los modelos nano de otras generaciones como YOLO11n o YOLOv8n en el mismo conjunto. La licencia es AGPL-3.0, y ademas el conjunto VisDrone original es CC BY-NC-SA 3.0, lo que condiciona su uso a investigacion no comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9 (variante tiny), red neuronal convolucional de una etapa para deteccion de objetos |
| Parametros totales | 2.023.329 (2,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen; evaluado a 1280 px) |
| Tipos de cuantizacion | no disponible en la model card (los pesos se distribuyen en safetensors/PyTorch; el autor reporta latencia con TensorRT bf16) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (mas la restriccion CC BY-NC-SA 3.0 del dataset VisDrone) |
| Formato de pesos | safetensors y PyTorch (best.pt) |

## Arquitectura y entrenamiento
El modelo se basa en Ultralytics/YOLOv9, un detector de objetos de una etapa de la familia YOLO. La variante tiny es la mas pequena de la serie, con 2,1 M de parametros y 34,0 GFLOPs a resolucion de 1280 pixeles. Es una red convolucional que predice cajas y clases en una pasada y aplica supresion no maxima (NMS) en post-procesado (no incluida en las mediciones de latencia del autor).

El ajuste fino se realizo con la receta de DetectionBench sobre Voxel51/VisDrone2019-DET: 100 epocas, paciencia de 25, batch automatico, resolucion de 1280 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. La evaluacion se hace en el split de test con la funcion val de Ultralytics (confianza 0,001, IoU 0,7); precision y recall se reportan en el umbral de mejor F1. No se indica en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, por lo que dichos datos no estan disponibles. El entrenamiento afronta un desbalance severo de clases y una gran densidad de objetos pequenos: aproximadamente 53 cajas anotadas por imagen en promedio, con alrededor del 69 % de las cajas cubriendo menos del 0,1 % del area de la imagen.

## Capacidades
- Deteccion de objetos en imagenes aereas y de drone en 11 clases: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Deteccion de objetos pequenos a gran altitud (resolucion de trabajo de 1280 px), con alta densidad de instancias por imagen.
- Inferencia muy rapida (1,95 ms de red en TensorRT bf16, equivalente a unos 512 FPS en batch 1 sobre RTX 4070 SUPER, sin NMS).
- Integracion directa con el paquete Ultralytics (carga via hf_hub_download y YOLO(model.predict()) y visualizacion con results[0].show()).
- Exportacion a TensorRT bf16 reportada por el autor; no se detallan otras opciones de exportacion.
- No dispone de soporte de tool calling, agentes, razonamiento multilingue ni capacidades de texto, ya que es un modelo puramente de vision.

## Casos de uso
- Vigilancia y conteo de trafico desde drones: el modelo puede detectar y contar vehiculos (car, bus, van, truck) en imagenes aereas de 1280 px con alta densidad de objetos, siendo adecuado por su bajo coste computacional (2,1 M de parametros) para ejecutarse en la propia aeronave.
- Busqueda y rescate en escenarios aereos: deteccion de peatones a grandes altitudes, donde el modelo logra 39,13 mAP@50 en la clase pedestrian, util para localizar personas en imagenes de drone.
- Monitorizacion de infraestructura vial o urbana: uso en pipelines de analisis de imagenes capturadas por drones para inventariar vehiculos y usuarios vulnerables (bicicletas, motos, triciclos).
- Sistemas embebidos en drones con GPU de baja potencia: su tamano de 2,1 M de parametros y la latencia de 1,95 ms en TensorRT bf16 lo hacen apto para plataformas con limitaciones de energia y computo.
- Investigacion academica en deteccion de objetos pequenos: modelo de referencia para comparar estrategias de aumento de datos, resolucion de entrada y desbalance de clases sobre VisDrone-DET, con receta uniforme y resultados publicados.
- Procesamiento por lotes de grabaciones aereas: el alto throughput (512 FPS, red sin NMS) permite procesar rapidamente miles de fotogramas de video de drone en un servidor con RTX 4070 SUPER o superior.
- Prototipado rapido con Ultralytics: al cargarse directamente con tres lineas de codigo usando hf_hub_download, sirve para validar ideas de deteccion aerea antes de escalar a variantes s o m del zoo.

## Benchmarks y rendimiento
Resultados declarados por el autor en VisDrone-DET (test split, 1280 px, val de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en el umbral de mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 40,67 |
| mAP@50-95 (%) | 23,73 |
| Precision (%) | 52,84 |
| Recall (%) | 41,78 |
| Parametros | 2,1 M |
| FLOPs | 34,0 B a 1280 px |
| Latencia | 1,95 ms (512 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Comparativa dentro del zoo VisDrone-DET del mismo autor (misma receta y misma evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no disponible |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no disponible |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t (este modelo) | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | no disponible |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Resultados por clase del modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 39,13 | 16,39 |
| people | 24,05 | 8,52 |
| bicycle | 18,61 | 7,90 |
| car | 79,66 | 51,38 |
| van | 45,80 | 31,47 |
| truck | 47,35 | 31,55 |
| tricycle | 24,48 | 13,42 |
| awning-tricycle | 24,04 | 14,05 |
| bus | 62,05 | 44,78 |
| motor | 41,55 | 17,80 |
| others | 0,00 | 0,00 |

Notas de medicion del autor: la latencia se mide con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red y sin NMS; YOLO evaluado a 1280 px y RF-DETR a 640 px. La precision se midio en PyTorch, no en el motor bf16. El guion indica que no se midio latencia.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra explicita; con 2,1 M de parametros y 34 GFLOPs a 1280 px, el modelo es muy ligero y cabe con holgura en cualquier GPU con varios GB de VRAM (la model card no desglosa consumo de memoria).
- GPU recomendadas: el autor mide latencia en una RTX 4070 SUPER; por su tamano, cabe tambien en GPUs consumer de gama media y baja, tarjetas embebidas y aceleradores tipo Jetson (no verificado por el autor).
- Cabe en GPU consumer: si, dado que 2,1 M de parametros y 34 GFLOPs resultan bajos incluso para GPUs consumer; no se publican cifras de VRAM por tarjeta.
- Opciones de despliegue: Ultralytics (carga directa via hf_hub_download), exportacion a TensorRT bf16 reportada por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo, ni otras opciones como ONNX.
- Latencia y throughput: 1,95 ms por imagen (512 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS; precision medida en PyTorch, no en bf16.
- Evaluacion a resolucion de 1280 px, lo que condiciona el coste de inferencia en imagenes de mayor tamano.

## Comparativa con modelos similares
| Modelo | Parametros | mAP@50 (VisDrone-DET) | Latencia (ms) | Licencia | Notas |
|---|---:|---:|---:|---|---|
| YOLOv9t (este) | 2,1 M | 40,67 | 1,95 | AGPL-3.0 + CC BY-NC-SA 3.0 del dataset | Variante tiny de YOLOv9 |
| YOLO11n | no disponible | 39,52 | 1,30 | no disponible | Mas rapido, algo menos preciso |
| YOLOv8n | no disponible | 39,69 | 1,18 | no disponible | Mas rapido, algo menos preciso |
| YOLO26n | no disponible | 39,90 | 1,32 | no disponible | Mas rapido, precision cercana |
| RF-DETR Medium | no disponible | 39,62 | 2,42 | no disponible | Precision/recall altas, mAP similar |
| YOLOv9s | no disponible | 45,38 | 3,31 | no disponible | Version superior del mismo modelo base, +4,71 mAP@50 |

Contexto: entre los modelos nano comparados, YOLOv9t obtiene el mayor mAP@50 (40,67), por delante de YOLO26n (39,90), YOLOv10n (39,80) y YOLOv8n (39,69), a cambio de una latencia algo superior (1,95 ms frente a 1,18-1,32 ms). Frente a YOLOv9s, la variante tiny pierde 4,71 puntos de mAP@50 pero reduce la latencia de 3,31 a 1,95 ms.

## Limitaciones y advertencias
- Desbalance severo de clases en的训练: `car` (42,21 %) y `pedestrian` (23,12 %) concentran dos tercios de las cajas anotadas en entrenamiento, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son muy raras; las metricas por clase son bajas en bicycle (18,61 mAP@50), people (24,05), tricycle (24,48) y awning-tricycle (24,04).
- La clase `others` tiene cero instancias anotadas en el conjunto de entrenamiento y su AP es siempre 0; es inutilizable en la practica.
- Densidad extrema de objetos pequenos: en promedio unas 53 cajas por imagen, con cerca del 69 % de las cajas cubriendo menos del 0,1 % del area; el modelo puede perder instancias muy pequenas o con solapamiento.
- Licencia: el modelo se distribuye bajo AGPL-3.0, y el conjunto VisDrone original se licencia bajo CC BY-NC-SA 3.0 (uso no comercial de investigacion), restriccion que el autor senala que aplica a cualquier modelo entrenado sobre el, no solo a las imagenes.
- Riesgo de alucinacion: como detector de objetos, el riesgo se manifiesta como falsos positivos; la precision global (52,84 %) y el recall (41,78 %) indican margen apreciable para ambos tipos de error.
- Mediciones: los resultados del model-index no estan verificados (`verified: false`) y la precision se midio en PyTorch, no sobre el motor TensorRT bf16; la latencia no incluye NMS.
- No se reportan datos de robustez frente a condiciones adversas (lluvia, baja luz, vuelos nocturnos) ni de sesgo geodesico o de camara, por lo que dichos datos no estan disponibles.
- Requiere validacion en el dominio objetivo: los datos son de imagenes aereas y altitudes concretas, por lo que el rendimiento fuera de ese dominio (camara a pie, CCTV, vehiculos terrestres) no esta documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov9t
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Paper YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Repositorio base Ultralytics/YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
- Demo en video (poster y mp4): https://huggingface.co/dronefreak/visdrone-yolov9t/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/visdrone-yolov9t/resolve/main/confusion_matrix_normalized.png
