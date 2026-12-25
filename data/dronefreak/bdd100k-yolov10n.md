# dronefreak/bdd100k-yolov10n

## Resumen

`dronefreak/bdd100k-yolov10n` es un detector de objetos YOLOv10n afinado sobre el conjunto de datos BDD100K para conduccion autonoma. Lo publica el usuario dronefreak (repositorio `DetectionBench`) partiendo de los pesos base Ultralytics/YOLOv10 y aplicando una receta de entrenamiento comun reproducible a toda una familia de modelos comparados bajo las mismas condiciones de evaluacion.

El problema que aborda es la deteccion en escenas de trafico reales de EE. UU. (vehiculos, peatones, ciclistas, senales y semaforos) con un modelo de solo 2,8 millones de parametros, pensado para ejecucion en tiempo real en hardware modesto. Su relevancia es metodologica: publica mAP, precision y recall de 13 arquitecturas distintas bajo la misma receta y el mismo split, lo que permite comparar familias (YOLOv8, YOLO11, YOLO26, YOLOv10, RF-DETR) sin la heterogeneidad habitual en los resultados autoinformados.

El modelo se distribuye como checkpoint de Ultralytics (`best.pt`) y se evalua a 960 px, con 10 clases de deteccion 2D. No es un modelo de lenguaje: no tiene ventana de contexto, cuantizaciones oficiales ni soporte multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10n (detector de objetos de una etapa, family nano) |
| Parametros totales | 2.731.068 (~2,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones en la model card) |
| Idiomas soportados | no disponible (vision; las etiquetas son 10 clases de trafico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | checkpoint PyTorch de Ultralytics (`best.pt`); el repo declara `safetensors` entre las librerias/tags |
| Modelo base | Ultralytics/YOLOv10 |
| Dataset de entrenamiento | dronefreak/BDD100K (10 clases) |
| Libreria de inferencia | ultralytics |
| Coste computacional | 19,6 GFLOPs a 960 px |
| Resolucion de evaluacion | 960 px |

## Arquitectura y entrenamiento

YOLOv10n es un detector de una etapa con asignacion de etiquetas libre de NMS (la innovacion principal de YOLOv10 frente a YOLOv8), lo que elimina el postprocesado de supresion de no maximos en inferencia. La variante nano reduce profundidad y ancho de la red hasta 2,8 M de parametros para maximizar velocidad.

El afinado se realizo durante 50 epocas con paciencia de 10, batch automatico, entrada de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. El split de test declarado corresponde en realidad al conjunto de validacion oficial de BDD100K (10.000 imagenes) mas un 15% reservado del train oficial, porque el split de test oficial no tiene etiquetas publicas. Solo se usan anotaciones de deteccion 2D: se descartan las de marcas de carril y area transitable. Las etiquetas provienen de la version de anotaciones de 2018 de BDD100K, obtenidas via un espejo de Kaggle de dos saltos.

## Capacidades

- Deteccion de objetos 2D en 10 clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia sin NMS mediante la cabecera consistente de YOLOv10.
- Funciona sobre imagenes individuales y permite procesamiento por lotes en flujos de video.
- Sin cabida para texto, codigo, matematicas, tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingues ni modo de razonamiento: el modelo es exclusivamente visual.

## Casos de uso

- Percepcion en prototipos de conduccion autonoma o ADAS: deteccion en tiempo real de vehiculos, peatones y semaforos a 960 px con un coste de 19,6 GFLOPs, adecuada para validaciones academicas o pruebas en vehiculo.
- Analisis de trafico urbano en grabaciones de camara: identificar densidad de vehiculos, tipos (camion, autobus, moto) y usuarios vulnerables en videos de trafico rodado.
- Segmentacion de escenas de trafico para pipelines de anotacion asistida: usar el detector como preetiquetado y revisar manualmente las detecciones de baja confianza, donde la precision (71,58%) es mucho mayor que el recall (46,62%).
- Benchmarking reproducible de arquitecturas de deteccion: comparar YOLOv10n con YOLOv8n, YOLO11n, YOLO26n o RF-DETR Nano sobre la misma receta, aprovechando que el autor publica la tabla completa.
- Educacion e investigacion en vision por computador: estudiar el efecto de la resolucion de entrada en clases de objetos pequenos (semaforos, ~16 px de mediana; senales, ~21 px) o la distribucion de errores del modelo (matriz de confusion normalizada).
- Deteccion de senales y semaforos para sistemas de asistencia a la conduccion en escenarios similares a los de EE. UU., evaluando explicitamente su comportamiento en las clases con mejor mAP@50 (senal: 67,48; semaforo: 64,58).

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`). Split de test = validacion oficial de BDD100K (10.000 imagenes) + 15% retenido del train oficial, a 960 px; precision y recall medidos en la confianza del mejor F1.

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no disponible |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | no disponible |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| **YOLOv10n (este modelo)** | **51,95** | **29,31** | **71,58** | **46,62** | **no disponible** |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo la red; YOLO a 960 px y RF-DETR a 576 px; la latencia de YOLOv8, YOLOv9 y YOLO11 no incluye NMS.

Resultados por clase de `bdd100k-yolov10n`:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 60,9 | 30,39 |
| rider | 42,03 | 21,44 |
| car | 79,34 | 49,14 |
| truck | 61,53 | 44,66 |
| bus | 60,44 | 46,56 |
| train | 0,0 | 0,0 |
| motor | 40,0 | 18,88 |
| bike | 43,25 | 21,6 |
| traffic light | 64,58 | 24,6 |
| traffic sign | 67,48 | 35,84 |

## Requisitos de hardware

- El modelo ocupa ~2,8 M de parametros: en FP32 alrededor de 11 MB y en FP16 unos 5,5 MB. Cabe con holgura en cualquier GPU consumer y tambien en CPU y placas embebidas.
- GPU recomendadas: la model card solo reporta latencias en una RTX 4070 SUPER con TensorRT bf16; no se documentan pruebas en A100, H100, RTX 4090 ni otros aceleradores.
- No se publica latencia para el modelo nano concreto (el campo figura como "no disponible" en la tabla del autor). Como referencia del mismo zoo, las variantes nano equivalentes roundan 0,77-1,38 ms en RTX 4070 SUPER con TensorRT bf16 a 960 px.
- Despliegue via Ultralytics Python (`YOLO(...)`), exportacion a TensorRT, ONNX o TorchScript no documentada en la model card pero soportada por la libreria; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Para produccion en GPU integrada o Jetson se depende de la exportacion a TensorRT no documentada en la ficha; hay que verificarla manualmente.

## Comparativa con modelos similares

Todos de la misma familia nano, sumala a 960 px sobre el mismo split (datos del autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| YOLOv10n (este) | 51,95 | 29,31 | 71,58 | 46,62 | no disponible | AGPL-3.0 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 | no disponible en la ficha |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 | no disponible en la ficha |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 | no disponible en la ficha |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 | no disponible en la ficha |

En mAP el modelo queda en ultimo lugar del grupo nano, con una diferencia de ~0,3 puntos respecto a YOLO26n y una ventaja de ~0,3 puntos sobre YOLOv8n. La precision es competitiva y el recall es el segundo mas bajo tras YOLO11n.

## Limitaciones y advertencias

- **Clases con datos escasos:** fuerte desequilibrio. `car` (55,4%), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan las cajas; `rider` (0,4%), `motor` (0,2%) y `train` (unos 150 boxes en todo el dataset) son raras. La clase `train` obtiene 0,0 en mAP y es practicamente ruido estadistico.
- **Objetos pequenos:** la mediana de caja cubre solo un 0,09% del fotograma 1280x720. Semaforos (~16 px) y senales (~21 px) son las clases mas dificiles y su rendimiento depende fuertemente de la resolucion de entrada.
- **Cobertura tarea:** solo deteccion 2D; se descartan marcas de carril y area transitable. No se desglosan resultados por clima, hora del dia o condicion de escena, y la generalizacion fuera de escenas viales de EE. UU. no esta probada.
- **Evaluacion no oficial:** el split "test" corresponde a validacion oficial + 15% de train retenido; no es comparable con el leaderboard oficial de BDD100K. Las metricas estan marcadas como no verificadas.
- **Vintage de etiquetas:** las anotaciones corresponden a la version de 2018, obtenida via espejo de Kaggle de dos saltos, no a una version mas reciente.
- **Licencia:** el modelo hereda AGPL-3.0, y el dataset BDD100K permite redistribucion solo para fines educativos, de investigacion y sin animo de lucro, con aviso. El uso comercial del dataset requiere permiso expreso de UC Berkeley (Office of Technology Licensing). No asumir un uso comercial sin revisar ambas licencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov10n
- Dataset: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio de receta y evaluacion: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLOv10
- Demo (video): https://huggingface.co/dronefreak/bdd100k-yolov10n/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/bdd100k-yolov10n/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/bdd100k-yolov10n/resolve/main/confusion_matrix_normalized.png
