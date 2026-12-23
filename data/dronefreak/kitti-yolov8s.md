# dronefreak/kitti-yolov8s

## Resumen

`dronefreak/kitti-yolov8s` es un modelo de deteccion de objetos YOLOv8s (variante "small" de Ultralytics) afinado sobre el dataset KITTI de conduccion autonoma, publicado por el usuario dronefreak. El ajuste se realizo con el framework DetectionBench, un recetario reproducible que el autor aplica de forma uniforme a toda una familia de detectores YOLO (v8, v9, v11, v26) para permitir comparaciones homogeneas sobre el mismo split de validacion.

El modelo resuelve la tarea de deteccion de objetos en escenas de calle (coches, peatones, ciclistas, furgonetas, camiones, tranvias y personas sentadas) con una unica clase de salida por instancia y bounding boxes 2D. Es relevante porque ofrece una linea base ligera (11,2 M de parametros, 114,4 GFLOPs a 1280 px) con metricas publicadas y trazables (mAP@50 de 41,99 %) dentro de un zoo comparativo abierto, lo que facilita la evaluacion rapida de detectores en el dominio de ADAS y vehiculos autonomos.

Arquitectura YOLOv8 (CNN de una etapa, anchor-free, con cabeza desacoplada), 11.158.728 parametros, pesos en formato PyTorch (`best.pt`) y safetensors, licencia AGPL-3.0. No es un modelo de lenguaje: no tiene contexto, idiomas ni capacidad de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (CNN de una etapa, anchor-free, cabeza desacoplada; Ultralytics) |
| Parametros totales | 11.158.728 (11,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (deteccion de objetos, sin componente linguistico) |
| Licencia | AGPL-3.0 (con restricciones adicionales por el dataset KITTI, CC BY-NC-SA 3.0) |
| Formato de pesos | PyTorch (`best.pt`) y safetensors; repo de 0,1 GB |
| Tarea (pipeline) | object-detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset de entrenamiento | dronefreak/KITTI (split train 3.712 / valid 3.769) |
| Resolucion de entrenamiento/evaluacion | 1280 px |
| FLOPs | 114,4 GFLOPs a 1280 px |
| Clases | 8: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van |
| Descargas / likes en el Hub | 160 descargas, 0 likes |

## Arquitectura y entrenamiento

YOLOv8s es un detector de objetos de una sola etapa basado en una red convolucional con backbone CSPDarknet y cabeza de deteccion desacoplada (separacion de ramas de clasificacion y regresion), prediccion anchor-free y asignacion dinamica de etiquetas. La variante "s" (small) escala el backbone y la cabeza para situarse en torno a 11 M de parametros, un punto intermedio entre las variantes "n" y "m".

El ajuste fino se realizo con el recetario DetectionBench sobre el dataset KITTI (imagenes de trafico real captadas desde vehiculo). La configuracion documentada es: 100 epocas maximas con parada temprana en la epoca 28, paciencia de 20, batch automatico, resolucion de entrada de 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. No se documenta el numero de tokens (no aplica) ni la composicion detallada del dataset mas alla del reparto train/valid. No se reporta uso de RLHF/DPO (no aplica a vision).

Detalles tecnicos relevantes: KITTI no dispone de etiquetas publicas para su conjunto de test oficial, por lo que el autor emplea el reparto estandar de la literatura (Chen et al. 2015, 3DOP) con 3.712 imagenes de entrenamiento y 3.769 de validacion; todas las metricas de la model card se calculan sobre ese split de validacion. Las imagenes tienen una relacion de aspecto inusual (~1242x375, ~3,3:1), lo que penaliza el relleno (padding) en entrenamiento e inferencia con letterbox cuadrado; el autor compensa parcialmente subiendo la resolucion de entrada a 1280 px.

## Capacidades

- Deteccion de objetos 2D en escenas de trafico con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Localizacion mediante bounding boxes con puntuacion de confianza por instancia.
- Inferencia de una sola etapa, apta para tiempo real en GPU de consumo (modelo de 11,2 M de parametros).
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`), con soporte de umbral de confianza, IoU y visualizacion de resultados.
- No dispone de tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingues (es un modelo de vision puro).
- No dispone de modo "thinking", vision multimodal, audio ni generacion de texto.
- Soporta entrenamiento adicional y evaluacion con el flujo estandar de Ultralytics (`train`, `val`, `predict`).

## Casos de uso

- Deteccion de vehiculos y peatones en pipelines ADAS: el modelo identifica coches, furgonetas, camiones, ciclistas y peatones en imagenes de camara frontal con 11,2 M de parametros, lo que permite ejecutarlo en vehiculos o unidades de computo embebidas con GPU modesta.
- Prototipado rapido de sistemas de conduccion autonoma: al estar integrado en el zoo comparativo de DetectionBench, sirve como linea base reproducible (mAP@50 de 41,99 %) frente a la que medir variantes propias o modelos de mayor tamano.
- Analisis de trafico y aforo en imagenes de camara fija: las clases Car, Truck, Van y Tram permiten contar y clasificar vehiculos en secuencias de carretera, con la cautela de la baja precision en clases minoritarias.
- Investigacion academica en deteccion sobre KITTI: el modelo emplea el split estandar 3DOP (train 3.712 / valid 3.769), por lo que sus resultados son directamente comparables con la literatura de deteccion 2D sobre KITTI.
- Sistemas de alerta de colision o proximidad: la deteccion de peatones y ciclistas con bounding boxes y confianza permite disparar avisos cuando un objeto entra en una region de interes, ajustando el umbral `conf` segun la tolerancia a falsos positivos.
- Evaluacion comparativa de detectores YOLO: el zoo publicado (YOLO26x, YOLO26n, YOLO11s, YOLOv9t, YOLOv8m, YOLOv8n, etc.) permite seleccionar el compromiso tamano/precision adecuado para un despliegue concreto sin reentrenar desde cero.
- Generacion de conjuntos de pseudoetiquetas: las predicciones del modelo sobre imagenes sin anotar de KITTI (por ejemplo, secuencias de tracking no etiquetadas) pueden usarse como preetiquetado para revisión humana y entrenamiento posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI a 1280 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). No verificados por un tercero (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 41,99 |
| mAP@50-95 (%) | 25,2 |
| Precision (%) | 49,02 |
| Recall (%) | 43,66 |
| Parametros | 11,2 M |
| FLOPs | 114,4 GFLOPs @ 1280 px |

Comparativa dentro del zoo KITTI del mismo autor (mismo recetario DetectionBench, mismo split de validacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 |
| **YOLOv8s (este modelo)** | **41,99** | **25,2** | **49,02** | **43,66** |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

Resultados por clase de este modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 91,12 | 67,99 |
| Cyclist | 54,75 | 32,35 |
| Misc | 9,95 | 4,48 |
| Pedestrian | 62,43 | 27,11 |
| Person_sitting | 14,18 | 5,28 |
| Tram | 32,1 | 19,5 |
| Truck | 28,9 | 17,69 |
| Van | 42,49 | 27,18 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 11,2 M de parametros y 114,4 GFLOPs a 1280 px, el modelo es de tamano muy reducido y cabe holgadamente en cualquier GPU de consumo actual; la VRAM real dependera del tamano de batch y de la resolucion de entrada, no documentados.
- GPU recomendadas: no hay recomendaciones explicitas del autor. Por tamano, es apto para GPU de consumo (gama RTX 30/40, e incluso integradas con CUDA), asi como para A100/H100 si se busca throughput masivo.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (11,2 M) y el tamano del repo (0,1 GB).
- Opciones de despliegue: libreria Ultralytics (`YOLO(...).predict(...)`), exportacion a formatos de Ultralytics (ONNX, TensorRT, etc., segun la documentacion de la libreria; no se documenta en la model card que se hayan publicado exportaciones concretas). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector CNN).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (KITTI val) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv8s (este modelo) | 11,2 M | no aplica | 41,99 | 25,2 | AGPL-3.0 (+ KITTI CC BY-NC-SA 3.0) | Hugging Face, repo 0,1 GB |
| YOLO11s (mismo zoo) | no disponible en la informacion | no aplica | 42,0 | 25,1 | no disponible en la informacion | mismo zoo DetectionBench |
| YOLO26n (mismo zoo) | no disponible en la informacion | no aplica | 42,54 | 25,43 | no disponible en la informacion | mismo zoo DetectionBench |
| YOLOv9t (mismo zoo) | no disponible en la informacion | no aplica | 41,6 | 25,73 | no disponible en la informacion | mismo zoo DetectionBench |
| YOLOv8n (mismo zoo) | no disponible en la informacion | no aplica | 40,11 | 24,75 | no disponible en la informacion | mismo zoo DetectionBench |

Nota: los modelos comparados pertenecen al mismo zoo del autor y comparten recetario y split, por lo que la comparacion es homogenea en metodologia. No se dispone de datos de parametros ni licencias de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de licencia critica: el modelo se distribuye bajo AGPL-3.0, pero ademas esta entrenado sobre KITTI, cuyo dataset es CC BY-NC-SA 3.0 (no comercial y share-alike). El autor advierte explicitamente de que esta restriccion se aplica a cualquier modelo entrenado con KITTI, no solo a las imagenes originales; el uso comercial queda, por tanto, condicionado.
- Desequilibrio severo de clases: `Car` representa el 70,8 % de todas las cajas, mientras que `Person_sitting` solo tiene 222 instancias (0,5 %) en las 7.481 imagenes. Las metricas de clases minoritarias (Misc 9,95, Person_sitting 14,18) se calculan sobre muy pocos ejemplos y deben interpretarse con cautela.
- Relacion de aspecto inusual de KITTI (~1242x375, ~3,3:1): el letterbox cuadrado desperdicia resolucion en padding; el autor lo compensa parcialmente con 1280 px de entrada, pero persiste una perdida de resolucion efectiva.
- Dataset pequeno para la dificultad de la tarea: solo 3.712 imagenes de entrenamiento en una tarea real de deteccion en escenas de calle, lo que explica unos resultados absolutos mas bajos que en datasets mas grandes o tareas mas sencillas.
- Sin etiquetas oficiales de test: KITTI no tiene ground truth publico para su test oficial; todas las metricas proceden del split de validacion, que ademas se uso como senal de parada temprana, lo que puede introducir un sesgo optimista en las cifras.
- Riesgo de sobreajuste y de falsos positivos en clases raras: la precision global es del 49,02 % y el recall del 43,66 %, valores moderados; en produccion conviene ajustar el umbral de confianza y validar por clase.
- El video de demostracion no usa datos etiquetados de KITTI: emplea secuencias de tracking no etiquetadas y las cajas mostradas son predicciones en bruto sin comprobar contra ground truth.
- No se documentan sesgos especificos, cobertura geografica del dataset ni comportamiento fuera del dominio de KITTI (condiciones meteorologicas, camaras distintas, resoluciones distintas).
- No es un modelo de lenguaje: no tiene capacidades de texto, contexto, idiomas ni tool calling; cualquier uso que requiera esas funciones queda fuera de su alcance.
- Metricas no verificadas: los resultados del model-index figuran con `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov8s
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Demo banner (video): https://huggingface.co/dronefreak/kitti-yolov8s/resolve/main/assets/demo_banner.mp4
- Poster del demo: https://huggingface.co/dronefreak/kitti-yolov8s/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/kitti-yolov8s/blob/main/confusion_matrix_normalized.png
- Paper KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
