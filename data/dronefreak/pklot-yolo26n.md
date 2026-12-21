# dronefreak/pklot-yolo26n

## Resumen

pklot-yolo26n es un detector de objetos YOLO26n afinado por el usuario dronefreak sobre el conjunto de datos PKLot para estimar la ocupación de plazas de aparcamiento. Se apoya en la arquitectura Ultralytics YOLO26 (variante nano, 2,5 millones de parámetros) y clasifica cada plaza marcada en dos clases: `vacant` y `occupied`. El modelo se distribuye como pesos PyTorch (`best.pt`) con la librería Ultralytics y se ha entrenado y evaluado con el pipeline DetectionBench del autor.

El interés practico es que ofrece un detector muy ligero (2,6 M de parámetros, 13,7 GFLOPs a 960 px) con metricas muy altas sobre el split de test de PKLot: mAP@50 de 99,42 % y mAP@50-95 de 94,6 %. Es relevante para proyectos de aparcamiento inteligente y sistemas de vigilancia con camaras fijas, aunque sus resultados deben interpretarse con cautela: todas las imagenes provienen de tres camaras estaticas, por lo que el detector puede memorizar la disposicion de las plazas por camara.

El modelo no es un detector generico de vehiculos: trata cada plaza marcada como una caja a detectar y clasificar, una tarea mas sencilla y dependiente de la ubicacion que la deteccion libre de coches. La licencia es AGPL-3.0, lo que impone obligaciones copyleft en despliegues en red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante nano), detector de objetos de una etapa basado en CNN |
| Parametros totales | 2.523.572 (2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada de entrenamiento 960 px) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `best.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`); el repositorio tambien se etiqueta con safetensors |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 en su variante nano, una red convolucional de una etapa que predice cajas y clases en una sola pasada. El modelo base es `Ultralytics/YOLO26` y el afinado se ha realizado con el pipeline DetectionBench del autor sobre el dataset `dronefreak/PKLot`. La entrada de entrenamiento es de 960 px, con un coste computacional de 13,7 GFLOPs por imagen segun la model card.

El entrenamiento se realizo durante 60 epocas con paciencia de 15, batch automatico, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. El dataset PKLot contiene 12.417 imagenes procedentes de tres camaras fijas (PUCPR, UFPR04 y UFPR05), con particiones agrupadas por (aparcamiento, dia de captura), de modo que validacion y test miden la generalizacion a dias no vistos sobre camaras ya vistas. La tarea es de clasificacion por plaza: cada plaza marcada se representa como una caja que se clasifica como `vacant` u `occupied`. No se documentan innovaciones tecnicas adicionales ni detalles de aumentos de datos en la informacion disponible.

## Capacidades

- Deteccion de objetos y clasificacion por plaza de aparcamiento en dos clases: `vacant` y `occupied`.
- Deteccion muy densa: alrededor de 56 cajas por imagen de media (mediana 40, hasta 100).
- Inferencia en tiempo real sobre imagenes de camaras fijas de aparcamiento.
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`).
- Sin soporte de tool calling, agentes, razonamiento multilingue ni capacidades de vision generativa: es un detector puro.
- Sin modo de pensamiento ni capacidades de audio o texto.

## Casos de uso

- Monitorizacion de ocupacion en aparcamientos con camaras fijas: el modelo detecta cada plaza marcada y la clasifica como libre u ocupada en una sola pasada, con 2,6 M de parametros y 13,7 GFLOPs a 960 px, lo que permite procesar varios flujos de camara en una GPU de gama media.
- Cuadro de mando de disponibilidad en tiempo real: integrando la salida del detector en un pipeline de conteo se puede calcular el porcentaje de ocupacion por zona y alimentar paneles de gestion de aparcamiento.
- Sistemas de vigilancia y control de accesos: al tratar cada plaza como una caja etiquetada, se pueden detectar plazas ocupadas de forma indebida (reservadas, minusvalidos) si se combina con la geometria de las plazas.
- Analitica historica de ocupacion: procesando grabaciones de dias completos se pueden generar series temporales de ocupacion por plaza para estudios de demanda y planificacion de capacidad.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo nano, cabe en GPUs de consumo y permite iterar sobre nuevas camaras o configuraciones de plazas con coste bajo.
- Investigacion en deteccion densa: el modelo y el pipeline DetectionBench sirven como linea base reproducible para comparar familias YOLO y RF-DETR sobre PKLot.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de PKLot a 960 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). No verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 99,42 % |
| mAP@50-95 | 94,6 % |
| Precision | 99,66 % |
| Recall | 99,37 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 99,49 % | 97,03 % |
| occupied | 99,36 % | 92,17 % |

Comparativa del zoo PKLot del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 |
| YOLO26n (este modelo) | 99,42 | 94,6 | 99,66 | 99,37 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 |
| YOLO26m | 99,41 | 94,92 | 99,6 | 99,64 |
| YOLOv8s | 99,33 | 95,33 | 99,5 | 96,18 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 2,6 M de parametros y 13,7 GFLOPs a 960 px, el modelo es muy ligero y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU consumer reciente (por ejemplo RTX 3060 o superior) y GPUs de datacenter (A100, H100) son sobradamente suficientes; no hay datos oficiales de latencia.
- Cabe en GPU consumer: si, dado el reducido numero de parametros, aunque no se aportan mediciones concretas.
- Opciones de despliegue: libreria Ultralytics (PyTorch) mediante `YOLO(...).predict(...)`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo PKLot (mismos datos, misma receta de evaluacion):

| Modelo | Parametros | Contexto / entrada | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n (este modelo) | 2,6 M | 960 px | 94,6 % | AGPL-3.0 | Hugging Face |
| YOLO11n | no disponible | 960 px | 94,99 % | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLOv8n | no disponible | 960 px | 94,85 % | AGPL-3.0 (Ultralytics) | Hugging Face |
| RF-DETR Nano | no disponible | 960 px | 91,63 % | no disponible | Hugging Face |

En mAP@50 los tres YOLO nano empatan en 99,42 %, mientras que en mAP@50-95 YOLO11n (94,99 %) y YOLOv8n (94,85 %) superan ligeramente a YOLO26n (94,6 %). RF-DETR Nano queda por debajo en ambas metricas. Los datos de parametros y contexto de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es deteccion libre de coches: la tarea de PKLot es clasificacion por plaza en ubicaciones fijas y especificas de camara; las metricas reflejan esa tarea mas sencilla y dependiente de la ubicacion, no la deteccion generica de vehiculos.
- Memorizacion de camara fija: todas las imagenes provienen de tres camaras estaticas (PUCPR, UFPR04, UFPR05), de modo que cada plaza ocupa una posicion de pixel casi identica en las 12.417 imagenes. Las particiones se agrupan por (aparcamiento, dia de captura), por lo que test mide generalizacion a dias no vistos en camaras ya vistas, no a nuevos aparcamientos ni nuevas colocaciones de camara.
- mAP@50 saturado: como consecuencia de lo anterior, mAP@50 es muy alto y satura rapidamente; el autor recomienda usar mAP@50-95 como metrica discriminante.
- Densidad muy alta: unas 56 cajas por imagen de media (mediana 40, hasta 100); el aparcamiento PUCPR tiene mas de 100 plazas marcadas, por lo que cerca de un tercio de las imagenes alcanzan ese techo.
- Cajas mas laxas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) carecen de poligono de contorno en la publicacion y solo tienen rectangulo rotado, con IoU medio de ~0,85 frente a las cajas derivadas de contorno.
- Condiciones climaticas raras: dominan los dias soleados y nublados; las imagenes de lluvia son comparativamente escasas, por lo que el rendimiento bajo lluvia se mide con menos ejemplos.
- Licencia AGPL-3.0: impone obligaciones copyleft, incluida la publicacion del codigo fuente modificado en despliegues en red; revisar implicaciones antes de uso comercial en produccion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si el riesgo de falsos positivos/negativos en plazas parcialmente ocluidas o con condiciones de iluminacion no representadas.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolo26n
- Dataset PKLot (Hugging Face): https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper YOLO26 (arXiv): https://arxiv.org/abs/2606.03748
- Paper PKLot (DOI): https://doi.org/10.1016/j.eswa.2015.02.009
