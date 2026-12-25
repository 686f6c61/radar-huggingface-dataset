# dronefreak/bdd100k-yolov8n

## Resumen

`dronefreak/bdd100k-yolov8n` es un modelo de detección de objetos basado en YOLOv8n (la variante "nano" de Ultralytics) ajustado sobre el conjunto de datos BDD100K de escenas de conducción. Lo publica el usuario de Hugging Face `dronefreak` dentro de un zoo de modelos comparados bajo una receta común denominada DetectionBench, que abarca las familias YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR.

El modelo resuelve la tarea de detección 2D de diez clases relevantes para conducción autónoma: persona, ciclista, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de tráfico. Con 3,2 millones de parámetros y 19,6 GFLOPs a 960 px, está pensado para inferencia de muy baja latencia en hardware modesto, lo que lo hace relevante para prototipado rápido de sistemas de percepción embarcados o para servir de línea base en comparativas de detectores.

El ajuste se realizó durante 50 épocas con paciencia 10, a resolución de 960 px, con SGD y tasa de aprendizaje 0,01. La licencia del modelo es AGPL-3.0, pero los datos de BDD100K imponen además restricciones de redistribución no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de una etapa, red convolutional con cuello PAN-FPN) |
| Parametros totales | 3.023.198 (3,2 M segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 960 px en entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el autor reporta inferencia con TensorRT bf16, no cuantizacion especifica) |
| Idiomas soportados | No aplica (modelo de visión sin componente linguistico) |
| Licencia | AGPL-3.0 (modelo); datos BDD100K con licencia de redistribucion solo no comercial |
| Formato de pesos | safetensors en el repositorio; el ejemplo de uso descarga `best.pt` (PyTorch) |

## Arquitectura y entrenamiento

YOLOv8n es un detector de objetos de una etapa de Ultralytics, con backbone convolucional y cuello de agregacion de características tipo PAN-FPN, seguido de cabezas de prediccion desacopladas para clasificacion y regresion de cajas. El modelo base es `Ultralytics/YOLOv8` y este checkpoint es un ajuste fino sobre él con la receta de DetectionBench.

El entrenamiento se realizo durante 50 épocas con paciencia de 10, tamaño de lote automático, imágenes a 960 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. El conjunto de datos es BDD100K en su version de etiquetas de 2018, con solo las anotaciones de deteccion 2D (se descartan las de marcas viales y area transitable). La evaluacion se hizo sobre el split de validacion oficial de BDD100K (10.000 imágenes), reservando un 15% de la particion de entrenamiento oficial para validacion. La evaluacion de precision y recall se reporta en el punto de mejor F1, con Ultralytics `val` a confianza 0,001 e IoU 0,7.

## Capacidades

- Deteccion de objetos 2D en diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Funciona sobre imagenes de escenas de conduccion a resolucion nativa 1280x720, evaluado a 960 px.
- Pipeline de inferencia compatible con Ultralytics (`YOLO(...).predict(...)`) y descarga directa desde Hugging Face mediante `hf_hub_download`.
- Alto rendimiento en tiempo real: 0,77 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER (sin incluir NMS).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni vision generativa; es un detector puro.

## Casos de uso

- Prototipado de percepcion para conduccion autonoma: el modelo detecta coches, peatones, ciclistas y señales a 1294 FPS en TensorRT, lo que permite construir bucles de control en tiempo real sobre hardware de gama media.
- Sistemas de alerta a conductor (ADAS) en vehículo: la deteccion de peatones, ciclistas y semáforos con latencia sub-milisegundo encaja en pipelines embebidos donde el presupuesto de computo es muy ajustado.
- Analisis de trafico a partir de video: procesar grabaciones de camaras de trafico para contar vehiculos por clase (car, truck, bus, motor, bike) aprovechando el throughput alto por imagen.
- Linea base para investigación en deteccion: el zoo de DetectionBench incluye este modelo junto a YOLO26n, YOLOv9t, YOLOv10n, YOLO11n y RF-DETR Nano, lo que permite comparar familias bajo la misma receta y conjunto de datos.
- Selección automática de recortes en pipelines de anotación: usar el detector para pre-etiquetar imagenes de escenas de conduccion y reducir el trabajo manual de anotadores.
- Monitorizacion de infraestructura vial: detectar semáforos y señales de tráfico en imagenes capturadas por vehiculos o drones para inventariar señalización, aunque las clases pequeñas tienen menos precision.
- Educacion y demostraciones: el ejemplo de uso en la model card descarga el checkpoint y ejecuta `predict` en una imagen, lo que lo hace adecuado para talleres y tutoriales de deteccion de objetos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (validacion oficial de BDD100K, 10.000 imagenes), a 960 px, con Ultralytics `val` (confianza 0,001, IoU 0,7):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 51,67 |
| mAP@50-95 (%) | 29,09 |
| Precision (%) | 70,95 |
| Recall (%) | 46,59 |
| Parametros | 3,2 M |
| FLOPs | 19,6 B a 960 px |
| Latencia | 0,77 ms (1294 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Estos resultados no son verificados por el Hub (`verified: false` en el model-index) y no son comparables con la tabla oficial del servidor de test de BDD100K, porque el split de test oficial no tiene etiquetas publicas.

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 61,65 | 30,82 |
| rider | 41,33 | 20,69 |
| car | 79,67 | 49,26 |
| truck | 61,86 | 44,77 |
| bus | 60,43 | 46,63 |
| train | 0,0 | 0,0 |
| motor | 37,35 | 17,59 |
| bike | 42,38 | 20,71 |
| traffic light | 64,45 | 24,58 |
| traffic sign | 67,55 | 35,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 3,2 M de parametros y pesos en bf16, el modelo ocupa del orden de decenas de MB, pero el autor no reporta consumo de memoria.
- GPU recomendadas: el autor reporta mediciones en una RTX 4070 SUPER con TensorRT bf16 a 0,77 ms por imagen (sin NMS). No se han publicado resultados en A100, H100 ni otras GPU.
- Cabe en cualquier GPU consumer moderna con soporte de TensorRT o PyTorch; al ser un modelo de 3,2 M de parametros es apto tambien para hardware embebido, aunque no se aportan mediciones concretas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (medido por el autor). No se reportan despliegues en vLLM, llama.cpp, Ollama ni TGI (no aplican a detectores de visión convencionales).
- Latencia y throughput: 0,77 ms por imagen (1294 FPS) en RTX 4070 SUPER, TensorRT bf16, batch 1, solo red. No se reporta latencia en PyTorch ni en otras configuraciones.

## Comparativa con modelos similares

El autor publica un zoo de modelos evaluados con la misma receta en BDD100K:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| **YOLOv8n (este)** | **51,67** | **29,09** | **70,95** | **46,59** | **0,77** |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Comparativa resumida con los modelos nano mas cercanos:

| Modelo | Parametros | Contexto (entrada) | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n (este) | 3,2 M | 960 px | 51,67 | AGPL-3.0 + datos BDD100K no comerciales | Hub |
| YOLO26n | no disponible en la informacion | 960 px | 52,25 | no disponible | Zoo DetectionBench |
| YOLOv9t | no disponible en la informacion | 960 px | 52,04 | no disponible | Zoo DetectionBench |
| RF-DETR Nano | no disponible en la informacion | 576 px | 56,9 | no disponible | Zoo DetectionBench |

En las latencias, YOLOv8n es el mas rapido del zoo (0,77 ms), aunque esa cifra no incluye NMS. Las cifras de latencia de las otras filas tampoco incluyen NMS para YOLOv8, YOLOv9 y YOLO11.

## Limitaciones y advertencias

- El modelo no es comercialmente redistribuible tal cual: la licencia propia es AGPL-3.0 y, ademas, los datos BDD100K solo permiten redistribucion con fines educativos, de investigación y sin animo de lucro, con aviso. El uso comercial requiere permiso de la UC Berkeley Office of Technology Licensing.
- Las etiquetas de BDD100K son de 2018, no de la publicacion de 2020 del articulo; provienen de una copia intermedia via Kaggle.
- No es comparable con la tabla oficial del servidor de test de BDD100K: el split de test oficial no tiene etiquetas publicas, por lo que el "test" usado es la validacion oficial (10.000 imagenes).
- Desequilibrio severo de clases: `car` supone el 55,4% de las cajas, `traffic sign` el 18,6% y `traffic light` el 14,5%, mientras que `rider` (0,4%) y `motor` (0,2%) son raras y `train` tiene unas 150 cajas en todo el conjunto. El rendimiento en `train` es 0,0 en mAP@50 y mAP@50-95.
- Objetos pequeños: la caja mediana cubre solo el 0,09% de un fotograma 1280x720; semaforos y señales tienen medianas de ~16 px y ~21 px a resolucion nativa, y su mAP depende fuertemente de la resolucion de entrada.
- El modelo solo cubre deteccion 2D de objetos: las anotaciones de marcas viales y area transitable se descartaron.
- No hay desglose por condiciones ambientales (clima, hora del dia, escena); las metricas estan agregadas y la generalizacion fuera de las escenas viales de EE. UU. que cubre BDD100K no se ha probado.
- No hay informacion sobre sesgos del modelo.
- Riesgo de alucinacion no aplica en el sentido de un LLM, pero si hay falsos positivos y falsos negativos propios de un detector con recall 46,59%.
- No se reporta cuantizacion ni consumo de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8n
- Conjunto de datos: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLOv8 (en Hugging Face)
