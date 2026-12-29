# dronefreak/rdd2022-yolov8s

## Resumen
`dronefreak/rdd2022-yolov8s` es un modelo de deteccion de objetos YOLOv8s (Ultralytics) afinado por el usuario dronefreak sobre el conjunto de datos RDD2022 de danos en la carretera (grietas longitudinales, grietas transversales, grietas en piel de cocodrilo y baches). Resuelve la tarea de inspeccion automatica de pavimento a partir de imagenes capturadas con smartphone, camara de salpicadero o dron, y se publica como referencia dentro del zoo de modelos del proyecto DetectionBench.

El modelo tiene 11,2 millones de parametros y 28,6 GFLOPs a 640 px, y declara mAP@50 de 61,45 % y mAP@50-95 de 33,53 % en el split de test de RDD2022. Su relevancia actual reside en su baja latencia: 0,79 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER (1262 FPS, sin NMS), lo que permite procesamiento en tiempo real o casi real de flujos de video. Se distribuye con licencia AGPL-3.0 y la taxonomia de cuatro clases de dano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics, red neuronal convolucional de deteccion de una etapa) |
| Parametros totales | 11.157.180 (11,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | no disponible (el autor reporta latencia en TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (best.pt) |

## Arquitectura y entrenamiento
YOLOv8s es un detector convolucional de una etapa de la familia YOLOv8 de Ultralytics, con backbone C2f, cuello PAN-FPN y cabecera decoupled de deteccion sin anclas. El modelo afinado recibe imagenes a 640 px y devuelve cajas delimitadoras con cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.

El entrenamiento se realizo con la receta DetectionBench durante 50 epocas, paciencia 10, batch 16, resolucion 640 px, optimizador Adam con learning rate 0.001 y semilla 0. El autor indica que el split `test` usado para evaluar corresponde a una particion retenida del 15 % (split 70/15/15) de las imagenes con etiquetas publicas de RDD2022 agregadas entre paises, por lo que las cifras no son comparables con el leaderboard oficial de CRDDC2022. No se reporta el uso de tecnicas como decodificacion especulativa ni atencion lineal, al no aplicar a este tipo de modelo.

## Capacidades
- Deteccion de objetos en imagenes de carretera con cuatro clases de dano de pavimento.
- Devuelve cajas delimitadoras con puntuaciones de confianza; salida compatible con `ultralytics.results`.
- Inferencia numérica en PyTorch y exportacion a TensorRT bf16 reportada por el autor.
- Ajuste de umbral de confianza (`conf`) en el metodo `predict`.
- Sin capacidades de texto, codigo, matemáticas, vision generativa, tool calling, agentes ni multilingües.

## Casos de uso
- Inspeccion de carreteras con vehiculo instrumentado: procesar fotogramas de camara de salpicadero a 640 px en tiempo real; la latencia de 0,79 ms (red sola, sin NMS) sobre RTX 4070 SUPER lo hace adecuado para deteccion sobre video en bucle cerrado.
- Auditoria de flotas con drones: clasificar imagenes aereas de pavimento en lotes para inventariar grietas y baches en tramos extensos, con la salvedad de que el propio autor advierte de riesgo de perdida de grietas finas al reescalar imagenes grandes (algunas superiores a 4000 px de ancho).
- Cuadro de mando de mantenimiento: integrar el modelo en un pipeline que agregue detecciones por tramo y priorice reparaciones segun densidad y severidad estimada.
- Validacion en campo con smartphone: el tamano de 11,2 M de parametros permite ejecucion en GPU de consumo, portatiles y dispositivos con TensorRT, util para tecnicos con captura movil.
- Estudio comparativo de detectores en un mismo banco: al formar parte del zoo DetectionBench (junto a RF-DETR Nano/Small/Medium, YOLOv8n/m y YOLO26s/m), sirve como linea base para evaluar cambios de arquitectura o resolucion.
- Aprendizaje e investigacion: ejemplo reproducible de fine-tuning con Ultralytics sobre un dataset multinacional (RDD2022) y referencia de citacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (mAP@50, mAP@50-95, precision y recall en el split de test, 640 px, `val` de Ultralytics con conf 0.001 e IoU 0.7; precision y recall en el umbral de mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 61,45 |
| mAP@50-95 (%) | 33,53 |
| Precision (%) | 64,55 |
| Recall (%) | 57,18 |
| Parametros | 11,2 M |
| FLOPs | 28,6 B a 640 px |
| Latencia | 0,79 ms (1262 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, red sola sin NMS) |

Comparativa del zoo RDD2022 (mismos datos, misma receta DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| **YOLOv8s** | **61,45** | **33,53** | **64,55** | **57,18** | **0,79** |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 | 1,21 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 | 0,44 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 54,95 | 29,83 |
| transverse_crack | 54,18 | 25,89 |
| alligator_crack | 62,91 | 32,82 |
| pothole | 73,77 | 45,6 |

Nota del autor: la latencia se mide con TensorRT bf16, batch 1, RTX 4070 SUPER, red sola (sin NMS); las metricas de precision se midieron en PyTorch, no sobre el motor bf16.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible numericamente en la informacion; por tamano (11,2 M de parametros) es apta para GPUs de consumo basicas.
- GPU recomendadas: RTX 4070 SUPER es la unica con medicion reportada (0,79 ms en TensorRT bf16, red sola). No se reportan mediciones en A100, H100 ni otras tarjetas.
- Cabida en GPU de consumo: si, dado el tamano de 11,2 M de parametros; no se detallan modelos adicionales.
- Opciones de despliegue: ultralytics (PyTorch) y exportacion a TensorRT bf16 citada por el autor; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: 0,79 ms por imagen (1262 FPS) en RTX 4070 SUPER con TensorRT bf16, batch 1, sin NMS.
- Resolucion de entrada de referencia: 640 px.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| RF-DETR Medium | no disponible | 65,08 | 36,02 | 2,22 | no disponible |
| RF-DETR Small | no disponible | 64,71 | 35,73 | 1,64 | no disponible |
| YOLOv8m | no disponible | 62,03 | 34,08 | 1,93 | no disponible |
| YOLOv8s (este) | 11,2 M | 61,45 | 33,53 | 0,79 | AGPL-3.0 |
| YOLO26s | no disponible | 61,27 | 33,3 | 0,85 | no disponible |
| YOLOv8n | no disponible | 58,8 | 32,05 | 0,44 | no disponible |

Las comparaciones son validas solo dentro del zoo de la model card: mismo dataset, mismo split y misma receta DetectionBench.

## Limitaciones y advertencias
- Los resultados no son comparables con el leaderboard oficial de CRDDC2022: el split de test es una particion retenida del 15 % de imagenes con etiquetas publicas, no el test oficial (sin etiquetas publicas).
- Taxonomia reducida: solo se detectan cuatro clases; el bucket "other" de la fuente (grietas en bloque, reparaciones, codigos por pais, ~6,5k cajas) se excluyo y no se detecta.
- Desequilibrio de clases: `longitudinal_crack` representa el 44,0 %, mientras `pothole` (18,1 %) y `alligator_crack` (17,9 %) son las mas raras; la precision por clase difiere notablemente.
- Objetivos finos y dispersos: aproximadamente un tercio de las imagenes no contiene danos dentro de la taxonomia (1,5 cajas por imagen de media); las grietas finas se pierden con frecuencia al reescalar imagenes grandes (algunas >4000 px) a la entrada del modelo.
- Mezcla desigual de paises y capturas (smartphone, camara de salpicadero, dron) en proporciones muy diferentes; la generalizacion a regiones o convenciones de dano no vistas no esta evaluada.
- Riesgo de falsos positivos y falsos negativos inherente a un mAP@50-95 de 33,53 y un recall de 57,18; no se han publicado estudios de calibracion ni matriz de confusion distinta de la imagen de la model card.
- Licencia AGPL-3.0: uso comercial permitido bajo obligaciones de copyleft de red; conviene revisar con asesoria legal antes de integrarlo en productos propietarios.
- Dataset con licencia CC BY-SA 4.0: obligaciones de atribucion y share-alike sobre los datos derivados.
- No se ha publicado idioma ni soporte multilingüe (no aplica a un detector de objetos), y no hay resultados en otros datasets.
- Las metricas se midieron en PyTorch y la latencia en TensorRT bf16: no hay evaluacion de precision sobre el motor bf16.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolov8s
- Dataset RDD2022 en Hugging Face: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
