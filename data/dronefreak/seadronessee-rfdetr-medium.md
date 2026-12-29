# dronefreak/seadronessee-rfdetr-medium

## Resumen

Seadronessee-rfdetr-medium es un modelo de deteccion de objetos en imagenes aereas maritimas, obtenido al afinar el detector RF-DETR Medium de Roboflow sobre el conjunto de datos SeaDronesSee (seguimiento de nadadores, embarcaciones, motos de agua, boyas y equipos de salvamento desde drones sobre mar abierto). Lo publica el usuario dronefreak bajo licencia Apache 2.0, con receta unica de entrenamiento y evaluacion documentada en el repositorio DetectionBench. Es relevante porque cubre un nicho operativo (busqueda y rescate maritimo con UAV) donde los detectores genericos pierden precision ante objetos diminutos y de bajo contraste sobre agua, y porque ofrece latencia sub-3 ms por imagen en TensorRT bf16, apta para procesamiento a bordo.

Arquitectura basada en Detection Transformer (familia RF-DETR, backbone DINOv2 y deteccion en tiempo real sin NMS), con 33,7 M de parametros y evaluacion a 576 px. La ficha tecnica recoge los valores declarados por el autor en la model card y en el model-index (mAP@50 83,47, mAP@50-95 47,49, precision 87,01, recall 83,33 sobre el split de validacion), sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection Transformer en tiempo real (RF-DETR, backbone DINOv2) |
| Parametros totales | 33,7 M (cifra declarada en la model card por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen evaluada a 576 px) |
| Tipos de cuantizacion | no disponible (el autor reporta latencia con TensorRT bf16; el repositorio incluye pesos safetensors) |
| Idiomas soportados | no disponible (modelo de vision, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint .pth del framework rfdetr (checkpoint_best_total.pth) |
| Tarea | object-detection (pipeline_tag) |
| Libreria | rfdetr |
| Modelo base | Roboflow/rf-detr-medium |
| Dataset de entrenamiento | dronefreak/SeaDronesSee |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

RF-DETR es un detector transformer en tiempo real de Roboflow (ICLR 2026) que combina un backbone preentrenado DINOv2 con un decoder de deteccion tipo DETR, eliminando la necesidad de Non-Maximum Suppression en inferencia. El modelo aqui publicado corresponde a la variante Medium afinada sobre SeaDronesSee, un benchmark de vision para drones sobre mar abierto con cinco clases: swimmer, boat, jetski, life_saving_appliances y buoy.

Receta de entrenamiento declarada por el autor: 500 epocas maximas (detenido en la epoca 124), paciencia 100, batch 5, resolucion 576 px, optimizador AdamW con lr 0,0001 y semilla 42; infraestructura de entrenamiento y evaluacion en DetectionBench. El split de evaluacion es el de validacion (`valid`), no el de test.

## Capacidades

- Deteccion de objetos a nivel de caja delimitadora en imagenes aereas y maritimas con cinco clases especificas: nadador, embarcacion, moto de agua, equipo de salvamento y boya.
- Deteccion en tiempo real: latencia declarada de 2,20 ms por imagen (455 FPS) en TensorRT bf16 con RTX 4070 SUPER, batch 1, solo red.
- Inferencia sin NMS (propio de RF-DETR), lo que simplifica el pipeline post-procesado.
- Deteccion de objetos pequenos: la model card senala que ~79% de las cajas anotadas ocupan menos del 0,1% del area de imagen.
- Interfaz de prediccion sencilla en Python via `rfdetr`, con umbral de confianza configurable (`model.predict("image.jpg", threshold=0.25)`).
- No contempla entrada textual, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision. "Idiomas soportados" no aplica / no disponible.

## Casos de uso

- Busqueda y rescate maritimo con drones: procesar fotogramas de video aereo en bordo para detectar nadadores y boyas en tiempo real, con 2,20 ms de latencia en RTX 4070 SUPER, lo que permite flujos de 30-60 FPS con margen para el resto del pipeline.
- Vigilancia costera y control de embarcaciones: clasificar boats y jetskis en trayectos aereos para alerta de intrusion o control de zonas de baño; la metrica por clase boat 95,71 mAP@50 / 69,35 mAP@50-95 es la mas alta del modelo.
- Localizacion de equipos de salvamento en escena: detectar life_saving_appliances (mAP@50 de 70,55) como apoyo a coordinacion de medios acuaticos, teniendo en cuenta la baja frecuencia de ejemplos en entrenamiento (1,60% de cajas).
- Gestion de riesgos en playas y reservas naturales: identificar nadadores y boyas como capa de triaje previa a un operador humano, aprovechando el umbral ajustable (`threshold`) para priorizar recall o precision segun politica.
- Monitorizacion automatica tras eventos meteorologicos: analizar vuelos de dron tras maremotos o tormentas en busca de personas y embarcaciones a la deriva, apoyada en la robustez del backbone DINOv2.
- Benchmarking interno frente a YOLO: usar el modelo como referencia en evaluaciones internas de precision (mAP@50 83,47 en val) contra YOLO26m (82,38), YOLO11x (74,82) y YOLOv8s (72,94), comparativa ya presente en la model card.
- Integracion en pipelines de analitica de video offline: correr el detector sobre secuencias completas en servidor para anotar y revisar incidentes con posterioridad.

## Benchmarks y rendimiento

Resultados declarados por el autor (evaluacion en split `valid`, 576 px, Supervision mAP, precision/recall a la confianza que maximiza F1 con IoU 0,5; no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 | 83,47 |
| mAP@50-95 | 47,49 |
| Precision | 87,01 |
| Recall | 83,33 |
| Parametros | 33,7 M |
| FLOPs | no disponible |
| Latencia (TensorRT bf16, RTX 4070 SUPER, batch 1, solo red) | 2,20 ms (455 FPS) |

Resultados por clase (val split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 76,06 | 30,44 |
| boat | 95,71 | 69,35 |
| jetski | 93,55 | 64,16 |
| life_saving_appliances | 70,55 | 25,24 |
| buoy | 81,49 | 48,26 |

Zoo comparativo del autor (mismo split de validacion, mAP en %; latencias TensorRT bf16 en RTX 4070 SUPER, YOLO a 640 px, RF-DETR Nano/Small/Medium a 384/512/576 px; sin NMS en YOLO):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **RF-DETR Medium (este modelo)** | **83,47** | **47,49** | **87,01** | **83,33** | **2,20** |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 | 1,63 |
| YOLO26s | 80,14 | 47,35 | 88,5 | 77,51 | 0,85 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,3 | 61,01 | 1,93 |

Nota del autor sobre las cifras: la exactitud se midio en PyTorch, no sobre el motor bf16; la comparacion con el leaderboard oficial de SeaDronesSee no es directa porque el split de test es de competicion sin etiquetas publicas.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion; con 33,7 M de parametros en bf16 el peso ronda los 67 MB (valor calculado por regla de tres, no declarado por el autor). El repositorio completo ocupa 0,3 GB.
- GPU recomendadas: RTX 4070 SUPER es la tarjeta de referencia medida por el autor para TensorRT bf16 (2,20 ms). Modelos superiores (RTX 4090, A100, H100) no aparecen medidos en la informacion disponible.
- Cabe en GPU de consumo: si; la evaluacion publicada se hizo sobre una RTX 4070 SUPER sin problemas de memoria aparentes, aunque no se dan cifras exactas.
- Opciones de despliegue: la model card usa el framework `rfdetr` (`pip install rfdetr huggingface_hub`) y su exportacion a TensorRT bf16. No menciona vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput: 2,20 ms / 455 FPS en RTX 4070 SUPER con TensorRT bf16, batch 1 y solo red (sin NMS). No hay datos de latencia en PyTorch ni en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (val) | mAP@50-95 (val) | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Medium (este modelo) | 33,7 M | 83,47 | 47,49 | 2,20 | Apache 2.0 | Hugging Face (dronefreak) |
| YOLO26m | no disponible | 82,38 | 49,57 | 1,73 | no disponible (info del zoo) | no disponible |
| RF-DETR Small | no disponible | 80,97 | 45,31 | 1,63 | no disponible (info del zoo) | no disponible |
| YOLO11x | no disponible | 74,82 | 45,56 | 4,32 | no disponible (info del zoo) | no disponible |
| YOLOv8s | no disponible | 72,94 | 43,05 | 0,79 | no disponible (info del zoo) | no disponible |

Todas las cifras provienen del zoo publicado por el mismo autor en el README, con el mismo protocolo de evaluacion. Este modelo consigue el mejor mAP@50 del zoo, mientras que YOLO26m mantiene ventaja en mAP@50-95 (49,57 frente a 47,49) y en velocidad (1,73 ms frente a 2,20 ms).

## Limitaciones y advertencias

- Fuerte desequilibrio de clases en entrenamiento: swimmer (64,22%) y boat (22,55%) suman cerca del 87% de las cajas anotadas; life_saving_appliances representa solo 1,60%, de modo que la precision sobre clases minoritarias se mide sobre muy pocos ejemplos.
- Predominio de objetos pequenos (~79% de las cajas ocupan menos del 0,1% del area de imagen), lo que suele degradar la mAP@50-95 (47,49 global) respecto a la mAP@50 (83,47).
- No hay etiquetas publicas del split de test: la evaluacion se realiza en `valid`, por lo que los resultados no son comparables de forma directa con el leaderboard oficial de SeaDronesSee.
- Dominio muy acotado (escenas aereas maritimas del benchmark): la generalizacion a escenas no maritimas, distintas condiciones de iluminacion o agua, o altitudes fuera del rango de captura del dataset no esta probada.
- Metricas no verificadas (`verified: false` en el model-index) y evaluadas en PyTorch, no sobre el motor TensorRT bf16.
- Sesgos conocidos: no se documentan sesgos demograficos ni geograficos explicitos, pero el sesgo de muestreo del dataset (clase nadador dominante en condiciones concretas de agua y altitud) es relevante para produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de la licencia del modelo base Roboflow/rf-detr-medium y del dataset SeaDronesSee; verificar los terminos del dataset si se usa con datos derivados.
- Riesgo de falsos positivos en entornos con objetos similares a los del dominio (embarcaciones recreativas, rocas, espuma) no cuantificado en la informacion disponible.
- Al ser un detector puramente de vision, no admite entrada textual ni razonamiento; "limitaciones de idioma" no aplican.
- Advertencia del propio autor: los parametros declarados no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-rfdetr-medium
- Dataset SeaDronesSee en Hugging Face: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper SeaDronesSee (arXiv 2105.01922): https://arxiv.org/abs/2105.01922
- Paper RF-DETR (arXiv 2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv 2304.07193): https://arxiv.org/abs/2304.07193
