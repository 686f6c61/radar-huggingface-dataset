# dronefreak/rareplanes-rfdetr-medium

## Resumen

rareplanes-rfdetr-medium es un modelo de deteccion de objetos ajustado (fine-tuning) sobre RF-DETR Medium de Roboflow, especializado en la deteccion de aeronaves en imagenes satelitales de muy alta resolucion del dataset RarePlanes. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa una zoo de modelos entrenados y evaluados con una receta comun sobre imagenes aereas WorldView-3 (RGB, 0,31-0,40 m por pixel).

El modelo resuelve un problema concreto de teledeteccion: localizar y clasificar aviones civiles y militares en recortes de 512x512 px, distinguiendo siete clases (transporte/utilidad civil pequeno, mediano y grande; transporte/utilidad/AWAC militar; bombardero militar; cazador/interceptor/ataque militar; y entrenador militar). Sobre el split de test alcanza 85,12 de mAP@50 y 64,05 de mAP@50-95, con 74,8 de mAP@50-95 en las cinco clases con mas de 100 cajas de test.

Es relevante por su relacion precision/latencia: con 33,7 M de parametros y 2,42 ms por imagen (412 FPS) en un motor TensorRT bf16 de red pura, sin NMS, compite con detectores YOLO mas ligeros en velocidad y los supera ampliamente en mAP@50. Su principal limitacion practica es que la licencia del dataset fuente, CC BY-SA 4.0, impone obligaciones de atribucion y de comparticion bajo la misma licencia de los datos adaptados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (detector transformer en tiempo real de Roboflow); detalles internos de capas no disponibles |
| Parametros totales | 33,7 M (segun la model card del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (resolucion de entrada de 640 px en inferencia; entrenado sobre tiles de 512x512 px) |
| Tipos de cuantizacion | no disponible; la latencia declarada se midio con TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de texto) |
| Licencia | apache-2.0 (pesos); el dataset RarePlanes es CC BY-SA 4.0 |
| Formato de pesos | safetensors en el repo; checkpoint `checkpoint_best_total.pth` para rfdetr |
| Biblioteca | rfdetr |
| Pipeline | object-detection |
| TamPN de repo | 0,3 GB |
| Modelo base | Roboflow/rf-detr-medium |
| FLOPs | no disponible |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Medium (Roboflow), un detector de la familia DETR que elimina la necesidad de NMS en postprocesado, segun se indica en la model card. Los detalles concretos de la arquitectura interna (backbone, numero de capas, mecanismo de atencion) no se especifican en la informacion disponible.

El ajuste fino se realizo con la receta de DetectionBench sobre el dataset RarePlanes: 60 epocas configuradas, detenidas en la 49, con paciencia 15, batch 9, resolucion 640 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El entrenamiento se hizo sobre tiles satelitales de 512x512 px del dataset RarePlanes (WorldView-3 RGB, 0,31-0,40 m por pixel). Los tiles de train y test provienen de escenas distintas. El fichero `checkpoint_best_total.pth` contiene los pesos de la ultima epoca, porque el split de validacion tiene solo 5 cajas para tres clases militares juntas, insuficiente para seleccionar una mejor epoca. No se documentan etapas de RLHF, DPO ni tecnicas de aumento especificas.

## Capacidades

- Deteccion de objetos en imagenes aereas y satelitales de muy alta resolucion (Sever: aviacion civil y militar).
- Clasificacion en siete clases de aeronaves: civilian transport/utility pequeno, medio y grande; military transport/utility/AWAC; military bomber; military fighter/interceptor/attack; military trainer.
- Inferencia en tiempo real: 2,42 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER, red pura, sin NMS.
- Salida compatible con libreria `rfdetr` (`model.predict(image, threshold=0.25)`).
- No se documenta soporte de tool calling, agentes, capacidades multilingues ni modos de razonamiento: es un modelo puramente de vision.

## Casos de uso

- **Monitorizacion de bases aereas en imagenes satelitales**: el modelo localiza y clasifica aeronaves por tipo sobre tiles WorldView-3 de 512x512 px, lo que permite inventariar presencia de aviacion militar y civil en escenas recurrentes con un coste de inferencia de milisegundos.
- **Analisis de trafico aereo en aeropuertos**: con 92,77 % de precision y 91,78 % de recall en el umbral que maximiza F1, es adecuado para contar y catalogar aviones en pistas y plataformas de tiles de alta resolucion, reduciendo el trabajo manual de anotacion.
- **Pipelines de procesado por lotes de imagenes de satelite**: al no requerir NMS, la inferencia se simplifica y se abarata el postprocesado; con 412 FPS en una RTX 4070 SUPER, se pueden procesar miles de tiles por hora en un solo equipo.
- **Investigacion en teledeteccion y benchmarking**: forma parte de la zoo RarePlanes de DetectionBench y sirve como linea base reproducible para comparar detectores (RF-DETR, YOLO26, YOLOv8, YOLO11) con receta y evaluacion comunes.
- **Generacion de etiquetas asistida para nuevos datasets**: el modelo puede proponer cajas y clases sobre tiles aereos y usarse como preanotador, revisando manualmente las clases minoritarias (bomber y trainer), donde la fiabilidad es menor.
- **Sistemas de vigilancia de espacios aereos con actualizacion periodica**: la latencia de 2,42 ms por tile permite integrar inferencia casi en tiempo real en flujos de imagenes satelitales que se refrescan con frecuencia, acotando el analisis a resoluciones de 640 px.
- **Deteccion de aeronaves en escenas con clases raras**: con 96,27 de mAP@50 en transporte/utilidad civil pequeno y 95,5 en mediano, es util para tareas donde el tamano del avion varía y las clases comunes dominan el inventario.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados), medidos en PyTorch sobre el split de test de RarePlanes a 640 px con Supervision mAP. Precision y recall se calculan en el umbral de confianza que maximiza F1 (IoU 0,5).

| Metrica | Valor |
|---|---|
| mAP@50 | 85,12 % |
| mAP@50-95 | 64,05 % |
| Precision | 92,77 % |
| Recall | 91,78 % |
| mAP@50-95 en las 5 clases comunes | 74,8 % |
| Parametros | 33,7 M |
| Latencia | 2,42 ms / 412 FPS (TensorRT bf16, batch 1, RTX 4070 SUPER, red pura, sin NMS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Small Civil Transport/Utility | 96,27 | 77,23 |
| Medium Civil Transport/Utility | 95,5 | 84,5 |
| Large Civil Transport/Utility | 95,1 | 83,96 |
| Military Transport/Utility/AWAC | 89,15 | 75,58 |
| Military Bomber | 100,0 | 40,1 |
| Military Fighter/Interceptor/Attack | 78,84 | 52,77 |
| Military Trainer | 40,95 | 34,2 |

Comparacion dentro de la zoo RarePlanes (misma receta y evaluacion; latencia TensorRT bf16, batch 1, RTX 4070 SUPER):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Clases comunes | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|
| RF-DETR Medium (este modelo) | 85,12 | 64,05 | 92,77 | 91,78 | 74,8 | 2,42 |
| RF-DETR Nano | 84,96 | 63,04 | 92,53 | 91,37 | 73,8 | 2,32 |
| RF-DETR Small | 84,48 | 61,02 | 91,12 | 92,57 | 73,9 | 2,38 |
| RF-DETR Large | 80,2 | 62,81 | 92,22 | 92,54 | 75,3 | 3,04 |
| YOLO26s | 81,8 | 63,08 | 79,95 | 78,06 | 74,2 | 0,85 |
| YOLO26m | 75,02 | 62,47 | 76,4 | 73,39 | 75,2 | 1,74 |
| YOLOv8m | 74,53 | 62,21 | 69,03 | 75,81 | 74,6 | 1,94 |
| YOLO26n | 70,84 | 56,47 | 84,88 | 64,33 | 69,9 | 0,53 |
| YOLOv8s | 68,08 | 55,7 | 68,87 | 67,88 | 71,4 | 0,79 |
| YOLOv8n | 65,56 | 52,92 | 81,76 | 59,17 | 69,0 | 0,44 |
| YOLO11n | 62,76 | 50,11 | 79,58 | 60,81 | 68,5 | 0,46 |

Nota de la model card: la latencia de los modelos YOLO no incluye NMS; RF-DETR Nano/Small/Medium se midieron a 640 px y RF-DETR Large a 704 px.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita. El repo ocupa 0,3 GB y el modelo tiene 33,7 M de parametros; el autor no publica cifras de VRAM ni de consumo.
- **GPU recomendadas**: el autor reporta latencia sobre RTX 4070 SUPER con TensorRT bf16. No hay datos de A100, H100 u otras GPU.
- **GPU consumer**: con 33,7 M de parametros y pesos en el rango de cientos de MB, cabe con holgura en GPU consumer, incluida la RTX 4070 SUPER usada para medir latencia; no se detallan otras tarjetas.
- **Opciones de despliegue**: libreria `rfdetr` en PyTorch via `RFDETRMedium`; el autor midio la latencia con TensorRT bf16. No se documentan soporte de llama.cpp, Ollama, vLLM ni TGI (no son aplicables a un detector).
- **Latencia y throughput**: 2,42 ms por imagen (412 FPS) a batch 1 en TensorRT bf16 sobre RTX 4070 SUPER, red pura y sin NMS. La precision se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP@50 (RarePlanes) | mAP@50-95 (RarePlanes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rareplanes-rfdetr-medium | 33,7 M | 640 px (entrenado a 512 px) | 85,12 | 64,05 | apache-2.0 (dataset CC BY-SA 4.0) | Hugging Face (dronefreak) |
| RF-DETR Nano | no disponible | 640 px | 84,96 | 63,04 | no disponible | misma zoo |
| RF-DETR Large | no disponible | 704 px | 80,2 | 62,81 | no disponible | misma zoo |
| YOLO26s | no disponible | 640 px | 81,8 | 63,08 | no disponible | misma zoo |
| YOLOv8m | no disponible | 640 px | 74,53 | 62,21 | no disponible | misma zoo |

Comparado con los detectores YOLO de la propia zoo, RF-DETR Medium obtiene el mayor mAP@50 y la mayor precision/recall, a cambio de una latencia mayor (2,42 frente a 0,85 ms de YOLO26s) y sin requisito de NMS. Frente a RF-DETR Nano y Small, el mas de mAP es modesto; frente a RF-DETR Large, este modelo obtiene mejor mAP@50 y algo mejor mAP@50-95, con menor latencia.

## Limitaciones y advertencias

- **Clases minoritarias poco fiables**: bomber (4 cajas de test) y trainer (10 cajas) cuentan cada una un septimo del mAP; el trainer obtiene solo 40,95 de mAP@50 y 34,2 de mAP@50-95.
- **Validacion insuficiente para seleccionar epoca**: el split de validacion tiene 5 cajas para tres clases militares juntas, por lo que no se pudo elegir una mejor epoca; `checkpoint_best_total.pth` corresponde a la ultima epoca entrenada.
- **Dominio de aplicacion estricto**: entrenado sobre tiles satelitales de 512x512 px de WorldView-3 (RGB, 0,31-0,40 m/px). No se ha probado con fotografias de dron ni con otras resoluciones.
- **Objetos en bordes**: las aeronaves cortadas por los bordes del tile no se detectan correctamente.
- **Metricas no verificadas**: los resultados del model-index declaran `verified: false`; la precision se midio en PyTorch, no sobre el motor TensorRT bf16 de la latencia.
- **Restricciones de licencia del dataset**: RarePlanes es CC BY-SA 4.0; hay que acreditar a los autores del dataset y compartir los datos adaptados bajo la misma licencia. La licencia apache-2.0 de los pesos no exime de esas obligaciones sobre los datos.
- **Sesgos**: no hay informacion sobre sesgos; el dataset RarePlanes incluye datos sinteticos, segun su publicacion.
- **Sin capacidades de texto**: no es apto para tareas linguisticas, de razonamiento o de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rareplanes-rfdetr-medium
- Dataset RarePlanes en Hugging Face: https://huggingface.co/datasets/dronefreak/RarePlanes
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Medium: https://huggingface.co/Roboflow/rf-detr-medium
- Demo banner: https://huggingface.co/dronefreak/rareplanes-rfdetr-medium/resolve/main/assets/demo_banner.mp4
- Paper de RarePlanes (WACV 2021): https://doi.org/10.1109/WACV48630.2021.00025
- Paper arXiv sobre RarePlanes/deteccion aerea: https://arxiv.org/abs/2511.09554
- Paper arXiv sobre deteccion (referencia de la model card): https://arxiv.org/abs/2304.07193
