# dronefreak/rareplanes-rfdetr-nano

## Resumen

`dronefreak/rareplanes-rfdetr-nano` es un modelo de deteccion de objetos en imagenes aereas obtenido por ajuste fino de Roboflow/rf-detr-nano (familia RF-DETR, Real-Time Detection Transformer) sobre el conjunto de datos RarePlanes de imagenes satelitales WorldView-3. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa varios modelos de deteccion entrenados con una receta y evaluacion comunes para permitir comparaciones homogeneas.

Resuelve una tarea concreta: localizar aeronaves en recortes satelitales de 512 x 512 pixeles con resolucion de 0,31 a 0,40 m por pixel, clasificandolas en siete categorias civiles y militares. El modelo base emplea una arquitectura DETR con backbone DINOv2 (indicado por la referencia a Oquab et al. 2023 en la model card) y detector sin NMS, con un total de 30,5 millones de parametros.

Es relevante porque muestra que un modelo de la gama mas pequena de la familia RF-DETR, de tan solo 30,5 M de parametros, alcanza 84,96 % de mAP@50 y 63,04 % de mAP@50-95 en el split de test de RarePlanes, superando en mAP@50 a variantes YOLO26 y YOLOv8 mas grandes segun la comparativa del autor, con una latencia declarada de 2,32 ms en TensorRT bf16 sobre una RTX 4070 SUPER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion (RF-DETR, variante Nano) con backbone DINOv2 |
| Parametros totales | 30,5 M (dato declarado en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; resolucion de entrenamiento y evaluacion de 640 px |
| Tipos de cuantizacion | No disponible (la model card cita latencia en TensorRT bf16, sin detallar otras cuantizaciones) |
| Idiomas soportados | No disponible (modelo de vision; clases en ingles) |
| Licencia | Apache 2.0 (conjunto de datos RarePlanes bajo CC BY-SA 4.0) |
| Formato de pesos | `checkpoint_best_total.pth` (PyTorch) en el repositorio; el tag de Hugging Face indica safetensors, tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `Roboflow/rf-detr-nano`, un detector DETR en tiempo real cuyo backbone es DINOv2. Los detectores tipo DETR predicen las cajas directamente mediante matching bipartito, por lo que no requieren supresion de maximos no (NMS), algo que el autor confirma al indicar que la latencia medida es solo de la red. La model card no detalla capas, dimensiones ocultas ni datos del preentrenamiento de RF-DETR.

El ajuste fino se realizo durante 60 epocas, con tamano de lote 9, resolucion de 640 px, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 42. El conjunto de datos es RarePlanes (tiles WorldView-3 en RGB de 512 x 512, con metadatos del proyecto DetectionBench). Los tiles de entrenamiento y test proceden de escenas distintas. El autor mira una limitacion: el split de validacion tiene solo 5 cajas entre tres de las clases militares, insuficiente para seleccionar epoca, de modo que `checkpoint_best_total.pth` corresponde a la ultima epoca. No se indica en la informacion proporcionada si hubo tecnicas como RLHF, DPO o aumentos de datos; no hay informacion de datos de entrenamiento mas alla del nombre del conjunto.

## Capacidades

- Deteccion de objetos a nivel de caja delimitadora en imagenes aereas y satelitales (WorldView-3, RGB, resolucion ~0,31-0,40 m/px).
- Clasificacion en siete categorias de aeronaves: Small/Medium/Large Civil Transport/Utility, Military Transport/Utility/AWAC, Military Bomber, Military Fighter/Interceptor/Attack y Military Trainer.
- Inferencia en tiempo real (2,32 ms por imagen en TensorRT bf16, batch 1, RTX 4070 SUPER).
- Detector sin NMS: la salida del modelo es directamente el conjunto de detecciones, lo que simplifica el despliegue en pipelines de inferencia.
- Prediccion con umbral de confianza configurable (`threshold=0.25` en el ejemplo de uso de la model card).
- No se documentan capacidades de segmentacion, seguimiento, tool calling, agentes ni procesamiento de lenguaje.

## Casos de uso

- Inventario de aeronaves en imagenes de satelite: clasificar y contar aviones en tiles de 512 x 512 de WorldView-3, aprovechando el modelo para estimar tipos civiles y militares en todo tipo de escenarios.
- Monitorizacion de bases aereas: aplicar el modelo a imagenes satelitales historicamente comparadas para detectar cambios en el numero y tipo de aeronaves aparcadas.
- Evaluacion comparativa en DetectionBench: el modelo sirve como referencia Nano dentro de la comparativa del autor con RF-DETR Small/Medium/Large y varias variantes YOLO26 y YOLOv8, todos con la misma receta y metrica.
- Sistemas embarcados o de borde con GPU modesta: con 30,5 M de parametros y 2,32 ms por tile en TensorRT bf16, se puede integrar en estaciones locales de analisis de imagenes satelitales que no puedan enviar datos a la nube.
- Filtrado de escenas para analisis posterior: usar el modelo como primera etapa que descarta teselas sin aeronaves antes de pasar las candidatas a un modelo mayor (por ejemplo, RF-DETR Medium, 85,12 mAP@50) o a una revision humana.
- Investigacion sobre datos sinteticos frente a reales: RarePlanes contiene combinaciones de imagenes sinteticas y reales, y este ajuste permite estudiar el rendimiento de un detector de tipo DETR pequeno en presencia de datos sinteticos.
- Generacion de conjuntos de detecciones pseudoetiquetadas: usar las predicciones sobre nuevas teselas satelitales como punto de partida para refinar etiquetas en nuevos conjuntos de datos de aeronaves.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card, sobre el test split de RarePlanes a 640 px (Supervision mAP, precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). Los valores no estan verificados.

| Metrica | Valor (%) |
|---|---:|
| mAP@50 | 84,96 |
| mAP@50-95 | 63,04 |
| Precision | 92,53 |
| Recall | 91,37 |

Comparativa del zoo RarePlanes del autor (misma receta DetectionBench, test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Common | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|
| RF-DETR Medium | 85,12 | 64,05 | 92,77 | 91,78 | 74,8 | 2,42 |
| **RF-DETR Nano** | **84,96** | **63,04** | **92,53** | **91,37** | **73,8** | **2,32** |
| RF-DETR Small | 84,48 | 61,02 | 91,12 | 92,57 | 73,9 | 2,38 |
| YOLO26s | 81,8 | 63,08 | 79,95 | 78,06 | 74,2 | 0,85 |
| RF-DETR Large | 80,2 | 62,81 | 92,22 | 92,54 | 75,3 | 3,04 |
| YOLO26m | 75,02 | 62,47 | 76,4 | 73,39 | 75,2 | 1,74 |
| YOLOv8m | 74,53 | 62,21 | 69,03 | 75,81 | 74,6 | 1,94 |
| YOLO26n | 70,84 | 56,47 | 84,88 | 64,33 | 69,9 | 0,53 |
| YOLOv8s | 68,08 | 55,7 | 68,87 | 67,88 | 71,4 | 0,79 |
| YOLOv8n | 65,56 | 52,92 | 81,76 | 59,17 | 69,0 | 0,44 |
| YOLO11n | 62,76 | 50,11 | 79,58 | 60,81 | 68,5 | 0,46 |

Precision y recall se miden al umbral de confianza que maximiza F1 (IoU 0,5). La latencia se midio en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS (los YOLO excluyen NMS). La precision del modelo se midio en PyTorch, no sobre el motor bf16. RF-DETR Large se evaluo a 704 px; el resto a 640 px.

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Small Civil Transport/Utility | 96,43 | 76,61 |
| Medium Civil Transport/Utility | 95,03 | 83,66 |
| Large Civil Transport/Utility | 94,56 | 83,39 |
| Military Transport/Utility/AWAC | 89,36 | 74,32 |
| Military Bomber | 85,15 | 27,85 |
| Military Fighter/Interceptor/Attack | 78,15 | 51,17 |
| Military Trainer | 56,01 | 44,3 |

El autor advierte que Bomber tiene solo 4 cajas y Trainer 10 en el test, por lo que cada clase rara pesa un septimo del mAP; sobre las cinco clases comunes el modelo obtiene 73,8 mAP@50-95.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con 30,5 M de parametros y resolucion de 640 px, cabe en GPU de gama consumidor; el autor reporta mediciones en una RTX 4070 SUPER (12 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor solo cita RTX 4070 SUPER para las medidas de latencia.
- Cabe en GPU de consumidor: si, segun las medidas del autor sobre una RTX 4070 SUPER en TensorRT bf16.
- Opciones de despliegue: libreria `rfdetr` (PyTorch), `huggingface_hub` para descargar el checkpoint `checkpoint_best_total.pth` y exportacion a TensorRT bf16, usada por el autor para medir latencia. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no son aplicables a un detector de objetos).
- Latencia y throughput: 2,32 ms por imagen (430 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red sin NMS.

## Comparativa con modelos similares

Comparacion con los modelos del mismo zoo RarePlanes del autor (misma receta y evaluacion). No hay informacion en la fuente sobre terceros fuera de esta tabla.

| Modelo | Parametros | Contexto / resolucion | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| RF-DETR Nano (este modelo) | 30,5 M | 640 px | 84,96 | 63,04 | Apache 2.0 | Hugging Face (dronefreak) |
| RF-DETR Small | No disponible | 640 px | 84,48 | 61,02 | No disponible | Zoo del autor |
| RF-DETR Medium | No disponible | 640 px | 85,12 | 64,05 | No disponible | Zoo del autor |
| RF-DETR Large | No disponible | 704 px | 80,2 | 62,81 | No disponible | Zoo del autor |
| YOLO26s | No disponible | 640 px | 81,8 | 63,08 | No disponible | Zoo del autor |
| YOLO26n | No disponible | 640 px | 70,84 | 56,47 | No disponible | Zoo del autor |
| YOLO11n | No disponible | 640 px | 62,76 | 50,11 | No disponible | Zoo del autor |

## Limitaciones y advertencias

- Sesgos y limitaciones de datos: el test de Bomber (4 cajas) y Trainer (10 cajas) es muy pequeno; el mAP global esta fuertemente influido por clases raras, y los resultados por clase rara no son fiables.
- Seleccion de epoca: el split de validacion tiene solo 5 cajas entre tres clases militares, por lo que el checkpoint publicado corresponde a la ultima epoca, no a la mejor por validacion.
- Dominio limitado: entrenado y evaluado sobre tiles satelitales WorldView-3 de 512 x 512 y 0,31-0,40 m/px. No esta probado en fotos de dron ni en otras resoluciones.
- Artefactos de borde: las aeronaves cortadas en el borde de un tile no se detectan de forma fiable.
- Dependencia de escenas: los tiles de entrenamiento y test vienen de escenas diferentes; las demos del autor son del test, elegidas por sus etiquetas y no por el rendimiento del modelo.
- Riesgo de alucinacion: no disponible de forma explicita; al ser un detector de objetos, el riesgo se manifiesta como falsos positivos y cajas mal localizadas, especialmente en las clases poco representadas.
- Licencia: el modelo es Apache 2.0, pero RarePlanes es CC BY-SA 4.0; al usar este modelo ajustado hay que dar credito a los autores del conjunto de datos y compartir datos adaptados bajo la misma licencia.
- Observacion importante: precision y recall se miden al umbral que maximiza F1, y la comparativa de latencia no incluye NMS para los YOLO, por lo que no es una comparacion de sistema extremo a extremo.
- Fiabilidad de los datos: todas las metricas del model-index estan marcadas como no verificadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rareplanes-rfdetr-nano
- Conjunto de datos RarePlanes: https://huggingface.co/datasets/dronefreak/RarePlanes
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper RarePlanes (WACV 2021): https://doi.org/10.1109/WACV48630.2021.00025
- Poster de demo: https://huggingface.co/dronefreak/rareplanes-rfdetr-nano/resolve/main/assets/demo_banner_poster.jpg
- Video de demo: https://huggingface.co/dronefreak/rareplanes-rfdetr-nano/resolve/main/assets/demo_banner.mp4
