# dronefreak/uavdt-yolo26l

## Resumen

uavdt-yolo26l es un detector de objetos basado en YOLO26l, desarrollado por el usuario dronefreak, especializado en deteccion de vehiculos en imagenes aereas captadas desde drones (UAV). Se ha obtenido mediante ajuste fino del modelo base Ultralytics/YOLO26 sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking) utilizando el framework DetectionBench. El modelo resuelve la tarea de localizar y clasificar vehiculos (coche, camion y autobus) en escenas aereas con objetos extremadamente pequenos y alta densidad de instancias.

Con 26,3 millones de parametros y 240,1 GFLOPs a 1024 px, el modelo se posiciona en la gama "large" de la familia YOLO26, compitiendo con alternativas como RF-DETR, YOLOv9, YOLOv10, YOLOv11 y YOLOv8 en el mismo entorno de evaluacion. Su relevancia actual radica en que ofrece una receta reproducible y metricas comparativas publicas para el regimen dificil de deteccion de pequenos objetos aereos, un caso de uso creciente en vigilancia de trafico, inspeccion con drones y analisis de imagenes de satelite o UAV.

El modelo se distribuye en formato PyTorch (.pt) y safetensors, bajo licencia AGPL-3.0, y esta orientado a investigacion y prototipado, con advertencias explicitas del autor sobre desequilibrio de clases y baja calidad absoluta de deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia Ultralytics, detector de objetos de una etapa) |
| Parametros totales | 26.251.498 (26,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | bf16 mencionado para el motor TensorRT; otras cuantizaciones no disponibles |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch) y safetensors; tamano del repo 0,1 GB |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLO26 |
| Dataset de ajuste | dronefreak/UAVDT |
| FLOPs | 240,1 G @ 1024 px |
| Latencia | 5,13 ms (195 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Ultralytics/YOLO26 en variante "l" (large), un detector de objetos de una etapa basado en redes convolucionales con cabezal de prediccion sin necesidad de NMS (segun indica la model card, "no NMS needed"). La arquitectura conserva el backbone y el cuello del YOLO26 original y se ajusta exclusivamente el cabezal de deteccion sobre las tres clases del dataset UAVDT: coche, camion y autobus.

El entrenamiento se realizo con el siguiente recetario: 30 epocas configuradas (detenido en la epoca 10 por early stopping), paciencia 8, batch 16, resolucion 1024 px, optimizador AdamW con lr 0,0005 y semilla 0. El dataset UAVDT contiene aproximadamente 40,7k imagenes etiquetadas derivadas de 50 secuencias de video; las 50 secuencias de solo tracking se excluyeron. La validacion se separa por secuencia (no por fotograma) para evitar fuga de datos. Destaca el fuerte desequilibrio de clases: coche representa el 94,6% de las cajas anotadas, camion el 3,1% y autobus el 2,3%. Ademas, el objeto mediano ocupa solo el 0,14% del area de la imagen (media 0,26%), lo que define un regimen de objetos muy pequenos. No se menciona uso de RLHF/DPO ni de tecnicas de aumento especificas mas alla del recetario estandar.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron (UAV) en tres clases: coche, camion y autobus.
- Localizacion de objetos extremadamente pequenos (mediana de 0,14% del area de imagen).
- Inferencia sin NMS, lo que simplifica el postprocesado y reduce latencia.
- Ejecucion en formato TensorRT bf16 con 195 FPS en RTX 4070 SUPER (solo red, sin NMS).
- Entrada de imagenes a 1024 px de resolucion.
- Integracion con la libreria Ultralytics (API `YOLO`, `predict`, `val`).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas ni capacidades multilingues: es un modelo estrictamente de vision por computador.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo puede procesar fotogramas de video aereo a 1024 px para detectar y contar vehiculos en carreteras y areas urbanas, aprovechando su latencia de 5,13 ms en TensorRT para operar en tiempo real sobre flujos de video.
- Inspeccion de infraestructuras viarias: integrado en un pipeline de dron autonomo, permite inventariar vehiculos estacionados o en movimiento en autopistas y aparcamientos, aunque con la cautela de que la precision en camiones y autobuses es baja.
- Analisis forense de imagenes aereas: en investigacion academica, sirve como punto de partida reproducible (receta DetectionBench) para comparar arquitecturas en el regimen de objetos pequenos.
- Prototipado de sistemas de conteo de trafico: el modelo puede alimentar un contador de vehiculos por clase en secuencias de video UAV, siempre que se acepte la limitacion de recall (36,45%) y se combine con filtros temporales.
- Benchmarking de detectores: al estar evaluado con la misma receta que YOLOv8/v9/v10/v11 y RF-DETR, se usa como referencia para seleccionar arquitectura en proyectos de deteccion aerea.
- Educacion y formacion en vision por computador: ejemplo practico de fine-tuning de YOLO26 con Ultralytics y Hugging Face Hub, con codigo de inicio rapido incluido en la model card.
- Investigacion en deteccion de pequenos objetos: el modelo documenta un caso extremo (objetos de 0,14% del area) util para estudiar tecnicas de aumento de resolucion o reentrenamiento con clases balanceadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en el split de test de UAVDT, evaluados con Ultralytics `val` (conf 0,001, IoU 0,7), a 1024 px. Precision y recall se miden en el mejor F1.

| Metrica | Valor |
|---|---|
| mAP@50 | 32,64% |
| mAP@50-95 | 18,75% |
| Precision | 40,17% |
| Recall | 36,45% |
| Parametros | 26,3 M |
| FLOPs | 240,1 B @ 1024 px |
| Latencia | 5,13 ms (195 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Resultados por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 77,73 | 42,55 |
| truck | 10,66 | 6,85 |
| bus | 9,53 | 6,86 |

Comparativa dentro del zoo UAVDT del mismo autor (misma receta y evaluacion; latencia TensorRT bf16 en RTX 4070 SUPER, YOLO a 1024 px y RF-DETR a 640 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| **YOLO26l (este modelo)** | **32,64** | **18,75** | **40,17** | **36,45** | **5,13** |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no medido |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |

Nota: la latencia de YOLOv8, YOLOv9 y YOLO11 no incluye NMS. La precision y el recall de RF-DETR siguen una convencion distinta (mejor F1 por framework), por lo que no son directamente comparables entre familias. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 26,3 M de parametros y salida bf16 el peso ronda los 50-55 MB en precision completa, por lo que el modelo cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: RTX 4070 SUPER (rendimiento medido por el autor: 5,13 ms, 195 FPS en TensorRT bf16); GPU de gama superior (RTX 4090, A100, H100) escalarian la latencia; no se publican medidas para estas.
- Cabe en GPU consumer: si; el unico dato medido es en RTX 4070 SUPER, pero por tamano cabe en cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT bf16 (medido), y por compatibilidad con el ecosistema Ultralytics, exportaciones habituales a ONNX y otras (no verificadas en la model card). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector visual.
- Latencia y throughput: 5,13 ms y 195 FPS en RTX 4070 SUPER, TensorRT bf16, batch 1, solo red y sin NMS.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Parametros | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| YOLO26l (este modelo) | 32,64 | 18,75 | 26,3 M | 5,13 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO26m | 33,43 | 19,56 | no disponible en la info | 4,03 | AGPL-3.0 (base Ultralytics) | Hugging Face (zoo UAVDT) |
| YOLO26s | 32,98 | 19,61 | no disponible en la info | 1,79 | AGPL-3.0 (base Ultralytics) | Hugging Face (zoo UAVDT) |
| RF-DETR Medium | 33,28 | 20,54 | no disponible en la info | 2,43 | no disponible | Hugging Face (zoo UAVDT) |
| RF-DETR Small | 32,62 | 20,21 | no disponible en la info | 2,37 | no disponible | Hugging Face (zoo UAVDT) |
| YOLO11m | 30,47 | 17,71 | no disponible en la info | 3,95 | AGPL-3.0 (base Ultralytics) | Hugging Face (zoo UAVDT) |
| YOLOv8m | 31,42 | 18,80 | no disponible en la info | 4,16 | AGPL-3.0 (base Ultralytics) | Hugging Face (zoo UAVDT) |

Observaciones: dentro de la familia YOLO26, las variantes medium y small superan en mAP@50 al modelo large en este dataset, a costa de menor capacidad; RF-DETR Medium y Small obtienen mAP@50-95 superiores (20,54 y 20,21 frente a 18,75) y latencias menores, aunque su precision/recall no son directamente comparables por seguir otra convencion. YOLO26l queda en la zona media del zoo, por encima de YOLOv9s, YOLOv8m, YOLO11x/m y toda la gama YOLOv10 en mAP@50.

## Limitaciones y advertencias

- Desequilibrio severo de clases: coche supone el 94,6% de las cajas; camion (3,1%) y autobus (2,3%) son raros y sus metricas (mAP@50 de 10,66 y 9,53) son muy bajas, medidas sobre pocos ejemplos.
- Objetos extremadamente pequenos: la caja mediana cubre solo el 0,14% del area de la imagen; los valores absolutos de mAP son bajos para todas las arquitecturas y deben leerse como comparacion relativa, no como calidad de produccion (el propio autor lo advierte).
- Frames altamente correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video, con fotogramas casi duplicados; la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias/imagen en train, 28,0 en valid y 22,7 en test; las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin derecho de redistribucion; el dataset no se replica en Hugging Face y debe obtenerse de la fuente oficial. Verificar los terminos antes de cualquier uso.
- Licencia AGPL-3.0: uso comercial permitido solo si se cumple la copyleft (distribucion del codigo fuente derivado); muchos equipos empresariales la consideran restrictiva para productos cerrados. La model card termina truncada en la seccion de notas sobre la licencia del dataset, por lo que conviene consultar la fuente original.
- Riesgo de alucinacion de detecciones: precision del 40,17% implica una proporcion significativa de falsos positivos; en produccion haria falta umbrales de confianza cuidados y validacion por secuencia.
- Sin capacidades linguisticas ni multimodales: no genera texto, no soporta tool calling ni agentes; su unico uso es deteccion visual.
- Metricas no verificadas: el model-index marca `verified: false`; la exactitud se midio en PyTorch y no sobre el motor bf16 de TensorRT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26l
- Dataset UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper de referencia (arxiv:2606.03748, segun tag del Hub): https://arxiv.org/abs/2606.03748
- Demo en video: https://huggingface.co/dronefreak/uavdt-yolo26l/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolo26l/resolve/main/assets/demo_banner_poster.jpg
