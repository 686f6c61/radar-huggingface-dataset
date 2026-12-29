# dronefreak/rdd2022-yolo26s

## Resumen

`dronefreak/rdd2022-yolo26s` es un detector de objetos YOLO26s (variante small) afinado por el usuario dronefreak sobre el conjunto de datos RDD2022 de danos en carreteras, empleando el marco de evaluacion DetectionBench. El modelo resuelve la deteccion de cuatro tipos de deterioro del firme: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache. Pertenece a la familia YOLO26 de Ultralytics y cuenta con 9.988.944 parametros, lo que lo situa en el segmento de modelos ligeros para inferencia en tiempo real.

Su relevancia radica en que ofrece un punto de partida listo para usar en tareas de inspeccion de infraestructura viaria, con un rendimiento declarado de 61,27 mAP@50 y 33,3 mAP@50-95 sobre el split de test, y una latencia de red de 0,85 ms en TensorRT bf16 sobre una RTX 4070 SUPER. Se distribuye bajo licencia AGPL-3.0 con pesos en formato PyTorch (safetensors) y se integra mediante la libreria `ultralytics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | 9.988.944 (aprox. 10,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | No disponible; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), safetensors en el repositorio |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `Ultralytics/YOLO26` y se afina sobre el conjunto RDD2022 de danos en carreteras. La arquitectura corresponde a la familia YOLO26 de Ultralytics, un detector de una etapa orientado a inferencia en tiempo real; la model card referencia el articulo "Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models" (arXiv:2606.03748) como descripcion de la arquitectura. No se detallan en la informacion disponible innovaciones internas adicionales (como decodificacion especulativa o atencion lineal) mas alla de las propias de la familia YOLO26.

El afinado se realizo con la receta de DetectionBench: 50 epocas, paciencia de 10, batch 16, entrada de 640 px, optimizador Adam con learning rate 0,001 y semilla 0. El conjunto RDD2022 se dividio en 70/15/15 (entrenamiento/validacion/test) sobre las imagenes con etiquetas publicas, fusionadas entre paises. Se empleo una taxonomia de cuatro clases, descartando la quinta categoria "other" del conjunto original (unas 6.500 cajas). No se reporta el numero total de tokens de entrenamiento por tratarse de un modelo de vision, ni el uso de RLHF/DPO.

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Inferencia en tiempo real con lantencia de red de 0,85 ms en TensorRT bf16 sobre RTX 4070 SUPER.
- Entrada de imagen a 640 px compatible con el pipeline de Ultralytics (`model.predict`).
- Integracion directa con la libreria `ultralytics` y `huggingface_hub`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al ser un modelo exclusivamente de vision para deteccion.
- No dispone de modo de razonamiento ni capacidad de audio.

## Casos de uso

- Inspeccion automatizada de firmes viarios: el modelo detecta las cuatro clases de dano sobre imagenes capturadas por camaras de salpicadero, drones o smartphones, permitiendo inventariar el estado del pavimento con un detector de 10 M de parametros apto para despliegue en borde.
- Monitorizacion de flotas de mantenimiento: integrado en un pipeline que procesa imagenes periodicas de carreteras, el modelo genera alertas de baches y grietas para priorizar reparaciones, aprovechando su baja latencia (0,85 ms de red).
- Procesamiento a bordo en vehiculos o drones: con 9,99 M de parametros y 22,8 GFLOPs a 640 px, cabe en GPUs de consumo y en plataformas embebidas, lo que permite deteccion en tiempo real durante la captura.
- Analisis de imagenes aereas con dron: la libreria `ultralytics` facilita el procesado por lotes de fotogramas de dron para mapear danos en tramos extensos de carretera.
- Benchmarking y base para reafinado: sirve como punto de partida para investigaciones que comparen familias de detectores (YOLO26, YOLOv8, RF-DETR) bajo una receta comun de DetectionBench.
- Sistemas de gestion de activos de infraestructura: alimenta bases de datos geoespaciales con el tipo y la ubicacion de danos detectados, apoyandose en la taxonomia de cuatro clases alineada con CRDDC2022.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RDD2022 a 640 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). Valores no verificados por terceros:

| Metrica | Valor |
|---|---|
| mAP@50 (test) | 61,27 % |
| mAP@50-95 (test) | 33,3 % |
| Precision (test) | 64,42 % |
| Recall (test) | 57,13 % |
| Parametros | 10,0 M |
| FLOPs | 22,8 B a 640 px |
| Latencia | 0,85 ms (1175 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 54,67 | 29,67 |
| transverse_crack | 53,81 | 25,94 |
| alligator_crack | 62,08 | 32,12 |
| pothole | 74,52 | 45,48 |

Comparativa dentro del zoo de modelos del autor (misma receta DetectionBench, test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| **YOLO26s** | **61,27** | **33,3** | **64,42** | **57,13** | **0,85** |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 | 1,21 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 | 0,44 |

Nota del autor: la latencia es de red en TensorRT bf16 a batch 1 sobre RTX 4070 SUPER, sin NMS; los YOLO a 640 px y los RF-DETR a 384/512/576 px segun tamano. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 10,0 M de parametros y 22,8 GFLOPs a 640 px, el modelo es muy ligero y cabe en GPUs de consumo de gama media y baja.
- GPU recomendadas: cualquier GPU NVIDIA con soporte a TensorRT bf16; el autor midio latencias sobre RTX 4070 SUPER.
- Cabe en GPU de consumo: si; por tamano, es apto para GPUs consumer como RTX 4070 SUPER (donde se midio 0,85 ms de red) y superiores, asi como para GPUs de gama inferior por su bajo conteo de parametros.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT bf16 (medido por el autor), y por ser formato `.pt` de Ultralytics es compatible con las exportaciones habituales del framework (ONNX, TensorRT); no se confirman otros formatos en la informacion disponible.
- Latencia y throughput estimados: 0,85 ms de red y 1175 FPS a batch 1 en TensorRT bf16 sobre RTX 4070 SUPER (sin NMS incluido).

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---|---|---|---|
| YOLO26s (este modelo) | 10,0 M | 61,27 | 33,3 | 0,85 | AGPL-3.0 |
| YOLOv8s | no disponible | 61,45 | 33,53 | 0,79 | AGPL-3.0 (Ultralytics) |
| YOLOv8n | no disponible | 58,8 | 32,05 | 0,44 | AGPL-3.0 (Ultralytics) |
| RF-DETR Small | no disponible | 64,71 | 35,73 | 1,64 | no disponible |
| RF-DETR Medium | no disponible | 65,08 | 36,02 | 2,22 | no disponible |

Dentro del zoo comparado, RF-DETR Small y Medium obtienen el mayor mAP pero con mayor latencia (1,64 y 2,22 ms) frente a los 0,85 ms de YOLO26s. YOLOv8s rinde de forma muy proxima (61,45 mAP@50, 0,79 ms). El contexto de comparacion se limita a los modelos listados en la model card con la misma receta DetectionBench; no se dispone de comparativas frente al leaderboard oficial de CRDDC2022.

## Limitaciones y advertencias

- No es comparable con el leaderboard oficial de CRDDC2022: el split de test es una particion retenida del 15 % de las imagenes con etiquetas publicas, fusionadas entre paises; las puntuaciones solo son comparables entre los modelos del zoo de la model card.
- Desbalance de clases: `longitudinal_crack` (44,0 %) es la clase mas frecuente, mientras que `pothole` (18,1 %) y `alligator_crack` (17,9 %) son las mas raras; la exactitud por clase difiere notablemente.
- Taxonomia limitada a cuatro clases: la quinta categoria "other" del conjunto original (grietas en bloque, reparaciones y codigos especificos de pais, unas 6.500 cajas) se descarto, por lo que esos danos no se detectan.
- Objetivos dispersos y finos: cerca de un tercio de las imagenes no contienen dano dentro de la taxonomia (imagenes de carretera limpia), con 1,5 cajas por imagen de media; las grietas son estructuras finas que se pierden al reescalar imagenes grandes (algunas de mas de 4000 px de ancho) al tamano de entrada.
- Mezcla desigual de paises y de configuraciones de captura: las imagenes proceden de seis paises y varias configuraciones (smartphone, camara de salpicadero, dron) en proporciones muy distintas; el rendimiento puede variar por pais y la generalizacion a regiones no vistas o a convenciones de dano distintas no esta probada.
- Riesgo de falsos negativos en grietas finas por el reescalado de imagenes de alta resolucion; conviene validar en el dominio de despliegue.
- Licencia AGPL-3.0: uso comercial sujeto a las obligaciones de esta licencia (apertura del codigo derivado y distribucion bajo la misma licencia). Los datos RDD2022 estan bajo CC BY-SA 4.0, con obligacion de atribucion y compartir igual.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados; la exactitud se midio en PyTorch, no sobre el motor bf16 usado para latencia.
- No disponible informacion sobre sesgos especificos mas alla del desbalance de paises y clases descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolo26s
- Conjunto de datos RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de RDD2022: https://arxiv.org/abs/2209.08538
- Paper de YOLO26: https://arxiv.org/abs/2606.03748
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
