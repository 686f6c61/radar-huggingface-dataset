# dronefreak/rdd2022-yolov8m

## Resumen

`dronefreak/rdd2022-yolov8m` es un detector de objetos YOLOv8m afinado por el usuario dronefreak sobre el conjunto de datos RDD2022 de danos en la carretera. El modelo parte de los pesos Ultralytics/YOLOv8 y se entrena mediante la receta y el arnes de evaluacion DetectionBench, con el objetivo de localizar cuatro tipos de deterioro del firme: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache.

Se trata de un detector denso de una sola etapa con 25,89 millones de parametros y un coste de 78,9 GFLOPs a 640 px. Sobre el split de test propio declara 62,03 de mAP@50 y 34,08 de mAP@50-95, con una latencia de red de 1,93 ms (518 FPS) medida en TensorRT bf16 sobre una RTX 4070 SUPER. Su relevancia practica esta en el mantenimiento de infraestructuras: permite inspeccionar carreteras con camaras de salpicadero, moviles o drones y priorizar reparaciones con un modelo ligero desplegable en GPU de consumo.

El modelo se publica bajo licencia AGPL-3.0 y con formato de pesos compatible con la libreria Ultralytics (safetensors y `best.pt`). Es importante senalar que la evaluacion no es comparable con el leaderboard oficial de CRDDC2022, ya que el test utilizado es una particion retenida del 15 % de las imagenes con etiquetas publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de una etapa, CNN con cuello PAN-FPN y cabeza desacoplada) |
| Parametros totales | 25.891.756 (25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`), libreria Ultralytics |
| Coste computacional | 78,9 GFLOPs a 640 px |
| Dataset de entrenamiento | dronefreak/RDD2022 (RDD2022, cuatro clases) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de una sola etapa de la familia Ultralytics, con backbone convolucional, cuello de agregacion multi-escala y cabeza de prediccion desacoplada para clasificacion y regresion de cajas. El modelo parte de los pesos preentrenados `Ultralytics/YOLOv8` y se afina sobre RDD2022 con la receta de DetectionBench: 50 epocas, paciencia de 10, batch 16, resolucion de entrada de 640 px, optimizador Adam con learning rate 0,001 y semilla 0.

El conjunto de datos se reparte en una particion 70/15/15 y utiliza una taxonomia de cuatro clases: `longitudinal_crack` (44,0 % de las cajas), `transverse_crack`, `alligator_crack` (17,9 %) y `pothole` (18,1 %). El autor descarta el quinto grupo "other" de los datos originales (grietas en bloque, reparaciones y codigos especificos de pais, unos 6,5k cajas) para alinearse con las cuatro clases que puntua el reto CRDDC2022. No se menciona el uso de RLHF, DPO ni tecnicas de aumento de datos especificas en la informacion disponible.

La evaluacion se realiza con el comando `val` de Ultralytics a 640 px, con confianza 0,001 e IoU 0,7; las cifras de precision y recall corresponden al umbral de mejor F1. La latencia reportada (1,93 ms, 518 FPS) se mide con TensorRT bf16, batch 1, en una RTX 4070 SUPER, solo red y sin NMS. La precision se midio en PyTorch, no sobre el motor bf16.

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases de dano: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache.
- Prediccion de cajas delimitadoras y etiquetas de clase con puntuaciones de confianza; no genera mascaras ni segmentacion.
- Inferencia por lotes y por imagen individual mediante la API de Ultralytics (`YOLO.predict`).
- Exportacion a formatos de despliegue propios de Ultralytics (TensorRT, ONNX y otros soportados por la libreria; el autor reporta latencia en TensorRT bf16).
- Procesamiento de imagenes de distintos dispositivos de captura (movil, camara de salpicadero y dron), segun la composicion del dataset.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Inspeccion de carreteras con camara de salpicadero: el modelo procesa fotogramas de video a 640 px y detecta baches y grietas en tiempo real, aprovechando su latencia de red de 1,93 ms en TensorRT bf16 para priorizar tramos con mayor densidad de dano.
- Inventario de firmes con drones: las imagenes aereas de carretera (presentes en RDD2022) se analizan por lotes para generar mapas de deterioro y planificar reparaciones por tramo.
- Mantenimiento predictivo municipal: un pipeline nocturno ejecuta el detector sobre fotografias de la red viaria y agrega detecciones por coordenada para estimar el coste de reparacion por distrito.
- Analisis comparativo con DetectionBench: al compartir receta y evaluacion con el resto de la zoo del autor, sirve como linea base reproducible para investigacion en deteccion de danos en pavimento.
- Integracion en flotas de vehiculos conectados: el modelo puede ejecutarse en un servidor GPU que recibe imagenes enviadas por los vehiculos y devuelve alertas de baches para la gestion de rutas.
- Control de calidad de obra publica: las fotos de recepcion de una carretera se pasan por el detector para comprobar la ausencia de grietas y baches dentro de la taxonomia de cuatro clases antes de certificar el tramo.
- Generacion de conjuntos de datos etiquetados asistidamente: las detecciones con confianza alta se usan como preetiquetado para acelerar la anotacion de nuevas imagenes de carretera.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de `dronefreak/RDD2022` (evaluacion Ultralytics a 640 px, conf 0,001, IoU 0,7; precision y recall en el mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 62,03 |
| mAP@50-95 | 34,08 |
| Precision | 65,61 |
| Recall | 57,42 |
| Parametros | 25,9 M |
| FLOPs | 78,9 GFLOPs @ 640 px |
| Latencia | 1,93 ms (518 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS |

Resultados por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 55,97 | 30,69 |
| transverse_crack | 55,52 | 26,60 |
| alligator_crack | 62,50 | 32,91 |
| pothole | 74,15 | 46,12 |

Zona de modelos del autor (misma receta DetectionBench, mismo test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m (este modelo) | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 | 1,21 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 | 0,44 |

Notas del autor sobre la medicion: latencias en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px; NMS de YOLOv8 no incluido; la precision se midio en PyTorch y no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 25,9 M de parametros (unos 52 MB en fp16 y ~100 MB en fp32) la huella de pesos es muy reducida y la VRAM real depende del tamano de lote y de la resolucion de entrada.
- GPU recomendadas: el autor reporta latencias en una RTX 4070 SUPER; el modelo es lo bastante pequeno para ejecutarse en cualquier GPU NVIDIA moderna.
- Cabe en GPU de consumo: si; por tamano de pesos es apto para GPUs de gama media y tambien para inferencia en CPU con la exportacion adecuada, aunque no se proporcionan cifras de latencia en CPU.
- Opciones de despliegue: libreria Ultralytics (PyTorch), exportacion a TensorRT (bf16 reportado por el autor) y ONNX; llama.cpp, Ollama o vLLM no aplican a un detector YOLOv8.
- Latencia y throughput estimados: 1,93 ms por imagen (518 FPS) con TensorRT bf16, batch 1, red neuronal aislada y sin NMS, en RTX 4070 SUPER.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8m (este modelo) | 25,9 M | 62,03 | 34,08 | 1,93 | AGPL-3.0 | Hugging Face (dronefreak/rdd2022-yolov8m) |
| YOLOv8s RDD2022 | No disponible | 61,45 | 33,53 | 0,79 | No disponible | Zoo RDD2022 del autor |
| RF-DETR Small RDD2022 | No disponible | 64,71 | 35,73 | 1,64 | No disponible | Zoo RDD2022 del autor |
| RF-DETR Medium RDD2022 | No disponible | 65,08 | 36,02 | 2,22 | No disponible | Zoo RDD2022 del autor |
| YOLOv8n RDD2022 | No disponible | 58,80 | 32,05 | 0,44 | No disponible | Zoo RDD2022 del autor |

Todos los modelos de la comparativa se evaluaron con la misma receta DetectionBench y el mismo test split, lo que hace las cifras directamente comparables entre si.

## Limitaciones y advertencias

- Los resultados no son comparables con el leaderboard oficial de CRDDC2022: el test es una particion retenida del 15 % de las imagenes con etiquetas publicas, fusionadas entre paises; solo son comparables dentro de la zona de modelos de la model card.
- Desequilibrio de clases: `longitudinal_crack` representa el 44,0 % de las cajas frente al 18,1 % de `pothole` y el 17,9 % de `alligator_crack`, con diferencias notables de precision por clase (mAP@50-95 de 26,60 en grietas transversales frente a 46,12 en baches).
- Taxonomia limitada a cuatro clases: el grupo "other" original (unos 6,5k cajas con grietas en bloque, reparaciones y codigos por pais) se excluyo, por lo que esos tipos de dano no se detectan.
- Objetos finos y dispersos: alrededor de un tercio de las imagenes no contienen dano dentro de la taxonomia y hay 1,5 cajas por imagen de media; las grietas son estructuras finas que se pierden al reducir imagenes de mas de 4000 px a la entrada de 640 px.
- Mezcla irregular de paises y dispositivos de captura (movil, salpicadero, dron) en proporciones muy distintas: el rendimiento puede variar sustancialmente por pais y la generalizacion a regiones o convenciones de dano no vistas no esta probada.
- Riesgo de falsos positivos y de detecciones imprecisas en imagenes de baja resolucion o con iluminacion adversa; no se han publicado analisis de sesgo especificos.
- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el codigo fuente derivado; conviene revisar la compatibilidad con el modelo base Ultralytics/YOLOv8.
- Los datos RDD2022 estan bajo CC BY-SA 4.0, lo que impone obligaciones de atribucion y comparticion de obras derivadas sobre los datos, no sobre los pesos.
- Las metricas de precision y recall corresponden al mejor F1 y no a un umbral de operacion concreto; en produccion habra que calibrar el umbral de confianza (el ejemplo de la model card usa 0,25).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolov8m
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Articulo RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
