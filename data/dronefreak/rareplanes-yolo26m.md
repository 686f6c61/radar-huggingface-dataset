# dronefreak/rareplanes-yolo26m

## Resumen

rareplanes-yolo26m es un modelo de deteccion de objetos de la familia YOLO26, en su variante media (m), afinado por el usuario dronefreak sobre el conjunto de datos RarePlanes para detectar aeronaves en imagenes de satelite. Se apoya en los pesos preentrenados de Ultralytics/YOLO26 y se distribuye a traves de Hugging Face con la libreria ultralytics, lo que permite cargarlo y ejecutar inferencia con unas pocas lineas de Python.

El modelo resuelve un problema especifico de teledeteccion: localizar y clasificar aeronaves civiles y militares en recortes de satelite WorldView-3 en color RGB con resolucion de 0,31 a 0,40 metros por pixel. Con 21,8 millones de parametros y 75,4 FLOPs a 640 pixeles, es un detector de tamano medio disenado para un equilibrio entre precision y coste computacional.

Su relevancia actual radica en que forma parte de un zoo comparativo de detectores (RF-DETR, YOLOv8, YOLO11, YOLO26) evaluados con una misma receta y un mismo split de test mediante DetectionBench. El modelo alcanza 75,02 de mAP@50 y 62,47 de mAP@50-95 en el split de test, con un rendimiento especialmente alto en aeronaves civiles y mas limitado en clases militares poco representadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 21.839.874 (21,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch/safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es YOLO26, un detector de objetos de una etapa de la familia Ultralytics descrito en el articulo arXiv:2606.03748. El modelo parte de los pesos Ultralytics/YOLO26 y se ajusta fino sobre el conjunto RarePlanes durante 150 epocas, con tamano de batch 16, imagenes de 640 pixeles, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. Los pesos publicados en best.pt corresponden a la ultima epoca, ya que el split de validacion contiene solo 5 cajas para tres de las clases militares en conjunto, insuficiente para seleccionar una mejor epoca.

Los datos de entrenamiento son teselas de satelite WorldView-3 en RGB de 512x512 pixeles con una resolucion de 0,31 a 0,40 metros por pixel. Las teselas de entrenamiento y de test provienen de escenas distintas. El modelo se evalua con Ultralytics 8.4.153, que ejecuta YOLO26 con NMS por defecto; con la cabeza sin NMS (nms=False) obtiene 60,67 de mAP@50-95. Se documenta 75,4B de FLOPs a 640 pixeles.

## Capacidades

- Deteccion de objetos en imagenes aereas y de satelite, en concreto aeronaves sobre teselas WorldView-3 RGB.
- Clasificacion en siete clases de aeronaves: transporte/utilidad civil (pequeno, mediano y grande), transporte/utilidad/AWAC militar, bombardero militar, caza/interceptor/ataque militar y entrenador militar.
- Inferencia mediante la libreria ultralytics con la API de predict, incluyendo umbral de confianza configurable.
- Ejecucion con y sin NMS, gracias a la cabeza de YOLO26 (relevante para pipelines de inferencia de baja latencia).
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: es exclusivamente un modelo de vision.
- No dispone de modo de razonamiento, vision multimodal ni audio.

## Casos de uso

- Seguimiento de flota aeronautica en imagenes de satelite: el modelo detecta y clasifica aeronaves civiles y militares en teselas WorldView-3, lo que permite inventariar presencia de aeronaves en bases y aeropuertos a partir de imagenes periodicas.
- Analisis de trafico aereo en aeropuertos: con su rendimiento en las clases de transporte civil (mAP@50 superior a 94 en las tres tallas), es adecuado para contar y localizar aeronaves en plataformas y pistas.
- Aplicaciones de defensa y observacion: las clases militares de caza/interceptor y entrenador presentan mAP@50 de 73,08 y 68,34 respectivamente, utiles para tareas de reconocimiento donde las clases de bombardero pueden ser irrelevantes.
- Investigacion en teledeteccion: el modelo sirve como linea base reproducida con DetectionBench, con receta y split documentados, para comparar familias de detectores en un mismo entorno.
- Integracion en pipelines de procesado por lotes: al ser un YOLO de una etapa con 21,9 M de parametros, se puede procesar un gran volumen de teselas 512x512 en hardware modesto mediante ultralytics.
- Prototipado rapido con Hugging Face: la descarga de best.pt via hf_hub_download y la API predict permiten integrar el detector en scripts de Python en pocas lineas.
- Evaluacion comparativa de arquitecturas: forma parte del zoo RarePlanes, lo que permite a equipos investigar diferencias entre YOLOv8, YOLO11, YOLO26 y RF-DETR bajo una misma evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset RarePlanes, split de test a 640 px, val de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 75,02 |
| mAP@50-95 | 62,47 |
| Precision | 76,4 |
| Recall | 73,39 |

Comparativa del zoo RarePlanes (mismos datos, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Common (5 clases) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 85,12 | 64,05 | 92,77 | 91,78 | 74,8 |
| RF-DETR Nano | 84,96 | 63,04 | 92,53 | 91,37 | 73,8 |
| RF-DETR Small | 84,48 | 61,02 | 91,12 | 92,57 | 73,9 |
| YOLO26s | 81,8 | 63,08 | 79,95 | 78,06 | 74,2 |
| RF-DETR Large | 80,2 | 62,81 | 92,22 | 92,54 | 75,3 |
| **YOLO26m** | **75,02** | **62,47** | **76,4** | **73,39** | **75,2** |
| YOLOv8m | 74,53 | 62,21 | 69,03 | 75,81 | 74,6 |
| YOLO26n | 70,84 | 56,47 | 84,88 | 64,33 | 69,9 |
| YOLOv8s | 68,08 | 55,7 | 68,87 | 67,88 | 71,4 |
| YOLOv8n | 65,56 | 52,92 | 81,76 | 59,17 | 69,0 |
| YOLO11n | 62,76 | 50,11 | 79,58 | 60,81 | 68,5 |

Resultados por clase de YOLO26m:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Small Civil Transport/Utility | 94,76 | 78,02 |
| Medium Civil Transport/Utility | 95,82 | 85,81 |
| Large Civil Transport/Utility | 95,52 | 85,56 |
| Military Transport/Utility/AWAC | 86,63 | 73,46 |
| Military Bomber | 10,97 | 3,52 |
| Military Fighter/Interceptor/Attack | 73,08 | 52,95 |
| Military Trainer | 68,34 | 57,93 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 21,9 M de parametros es un detector pequeno-medio que cabe en GPUs de consumo, aunque no se indica una cifra concreta.
- GPUs recomendadas: no se indican modelos concretos en la documentacion; el soporte de ultralytics (PyTorch) permite ejecutar en CUDA o CPU.
- Cabe en GPU de consumo: si, por el tamano del modelo (21,9 M de parametros) y su uso mediante ultralytics, aunque no se especifican modelos concretos.
- Opciones de despliegue: libreria ultralytics (PyTorch, CUDA/CPU), carga de best.pt via hf_hub_download. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un detector de vision).
- Latencia y throughput: no medidos todavia segun la model card (la columna Latency figura vacia en el zoo).

## Comparativa con modelos similares

| Modelo | mAP@50-95 (RarePlanes) | mAP@50 (RarePlanes) | Notas |
|---|---:|---:|---|
| RF-DETR Medium | 64,05 | 85,12 | Mejor mAP@50 y exactitud alta |
| RF-DETR Nano | 63,04 | 84,96 | Mas ligero con mejor mAP@50-95 |
| YOLO26s | 63,08 | 81,8 | Mismo familia, mejor mAP@50 |
| YOLO26m (este) | 62,47 | 75,02 | Common 75,2 sobre 5 clases |
| YOLOv8m | 62,21 | 74,53 | Comparable en mAP@50-95 |

En el conjunto RarePlanes, YOLO26m queda en una posicion intermedia en mAP@50-95 (62,47) y por debajo de RF-DETR y YOLO26s en mAP@50. Su ventaja relativa aparece en la metrica "Common" sobre las cinco clases con mas de 100 cajas de test (75,2), donde supera a RF-DETR y a las variantes YOLOv8 y YOLO26n. La licencia AGPL-3.0 y la base Ultralytics YOLO26 son compartidas por la familia; los RF-DETR se listan con su propia licencia (no detallada en la informacion disponible).

## Limitaciones y advertencias

- Sesgos y desequilibrio de clases: las clases Military Bomber (4 cajas de test) y Trainer (10) son muy raras, pero cada una pesa un septimo en el mAP; el bombardero obtiene solo 10,97 de mAP@50 y 3,52 de mAP@50-95, lo que refleja escaso soporte de datos.
- Riesgo de alucinacion: al ser un modelo de vision, el riesgo se traduce en falsos positivos y negativos en deteccion; precision 76,4 y recall 73,39 indican margen de error considerable.
- Dominio restringido: entrenado con teselas de satelite WorldView-3 en RGB a 0,31-0,40 m/px y 512x512 px; no se ha probado con fotos de dron ni con otras resoluciones.
- Artefactos de muestreo: las aeronaves en los bordes de las teselas aparecen cortadas.
- Seleccion de epoca: best.pt contiene los pesos de la ultima epoca porque la validacion tiene solo 5 cajas para tres clases militares en conjunto.
- Diferencia NMS vs sin NMS: con la cabeza sin NMS (nms=False) la puntuacion baja a 60,67 de mAP@50-95 frente a 62,47 con NMS.
- Licencia: AGPL-3.0 para el modelo; RarePlanes es CC BY-SA 4.0, por lo que exige acreditar a los autores del dataset y compartir datos adaptados bajo la misma licencia. Para uso comercial conviene revisar las obligaciones de AGPL-3.0.
- Idiomas: no aplica; el modelo no tiene componente linguistico.
- Split de evaluacion: las teselas de entrenamiento y test provienen de escenas distintas; las teselas de demo se eligieron por etiquetas, no por rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/rareplanes-yolo26m
- Dataset RarePlanes: https://huggingface.co/datasets/dronefreak/RarePlanes
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Articulo RarePlanes (WACV 2021): https://doi.org/10.1109/WACV48630.2021.00025
- Articulo Ultralytics YOLO26: https://arxiv.org/abs/2606.03748
