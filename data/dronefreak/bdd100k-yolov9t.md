# dronefreak/bdd100k-yolov9t

## Resumen

`dronefreak/bdd100k-yolov9t` es un modelo de deteccion de objetos de la familia YOLOv9, en su variante mas pequena (sufijo `t`, "tiny"), afinado sobre el conjunto de datos de conduccion autonoma BDD100K. Lo publica el usuario `dronefreak` como parte de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluacion denominada DetectionBench, con el objetivo de ofrecer una linea base reproducible de deteccion en escenas de trafico.

El modelo parte de `Ultralytics/YOLOv9` y se entrena para detectar diez clases relevantes para conduccion: persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. Con aproximadamente 2,02 millones de parametros y 19,1 GFLOPs a 960 px, es un detector extremadamente ligero, pensado para inferencia en tiempo real en hardware modesto o embarcado.

Su relevancia practica radica en que permite disponer de un detector de trafico ya afinado con pesos en formato PyTorch (`best.pt`) y un flujo de uso directo mediante la libreria Ultralytics, ademas de servir como referencia comparativa frente a otras familias (YOLOv8, YOLOv10, YOLO11, YOLO26, RF-DETR) evaluadas con la misma receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9 (variante tiny, `t`), detector de objetos de una etapa |
| Parametros totales | 2.023.134 (aprox. 2,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision; etiquetas en ingles) |
| Licencia | AGPL-3.0 (modelo); datos BDD100K con licencia propia no comercial |
| Formato de pesos | `best.pt` (PyTorch, libreria Ultralytics); el repo declara `safetensors` en los tags del Hub |
| Modelo base | Ultralytics/YOLOv9 |
| Tarea | object-detection |
| Libreria | ultralytics |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Resolucion de evaluacion | 960 px |
| FLOPs | 19,1 GFLOPs @ 960 px |
| Clases | person, rider, car, truck, bus, train, motor, bike, traffic light, traffic sign |

## Arquitectura y entrenamiento

YOLOv9 es un detector de objetos de una etapa basado en redes convolucionales con un cabezal de prediccion densa. La variante `t` (tiny) reduce el numero de canales y bloques para minimizar coste computacional, quedando en unos 2,1 millones de parametros y 19,1 GFLOPs a 960 px. El modelo se inicializa desde los pesos de `Ultralytics/YOLOv9` y se afina sobre BDD100K mediante la receta de DetectionBench.

El entrenamiento se realizo durante 50 epocas con paciencia de 10, batch automatico, resolucion de entrada de 960 px, optimizador SGD con learning rate 0.01 y semilla 0. La evaluacion se hace con la funcion `val` de Ultralytics a 960 px, con confianza 0.001 e IoU 0.7; las cifras de precision y recall corresponden al umbral de confianza de mejor F1. El split denominado `test` en esta evaluacion es en realidad el conjunto de validacion oficial de BDD100K (10.000 imagenes), ya que el test oficial no tiene etiquetas publicas; ademas se reservo un 15% del split de entrenamiento oficial (con semilla fija) como validacion.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion, con diez clases de trafico.
- Localizacion mediante cajas delimitadoras con puntuacion de confianza por clase.
- Inferencia de alta velocidad gracias a su tamano reducido (2,1 M de parametros).
- Funciona a distintas resoluciones de entrada; el rendimiento en objetos pequenos depende fuertemente de la resolucion.
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`), incluyendo visualizacion de resultados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un modelo de vision.
- No incluye anotaciones de lineas de carril ni de area transitable de BDD100K; solo deteccion de objetos.

## Casos de uso

- Prototipado rapido de sistemas ADAS: el modelo detecta coches, peatones, ciclistas y senales en fotogramas de camara con un coste computacional minimo, adecuado para validar pipelines de percepcion antes de pasar a modelos mayores.
- Deteccion embarcada en dispositivos de bajo consumo: con 2,1 M de parametros y 19,1 GFLOPs a 960 px, puede ejecutarse en GPUs integradas, Jetson o incluso CPU para aplicaciones de vigilancia de trafico en tiempo real.
- Analisis de video de trafico urbano: procesar grabaciones de camaras fijas para contar vehiculos, peatones y bicicletas por intervalo de tiempo, aprovechando la inferencia rapida del modelo.
- Linea base en investigacion comparativa: al compartir receta y evaluacion con el resto del zoo de DetectionBench, sirve como referencia para medir mejoras de arquitecturas mayores (YOLOv8s/m, YOLOv10, YOLO11, YOLO26, RF-DETR).
- Filtrado previo en pipelines de datos: usar el detector para etiquetar o descartar imagenes de escenas de conduccion antes de un procesamiento mas costoso, por ejemplo en la curacion de datasets.
- Demostraciones educativas de deteccion de objetos: la carga mediante `hf_hub_download` y Ultralytics permite montar una demo funcional en pocas lineas de codigo para ensenar conceptos de vision por computador.
- Monitorizacion de senales y semaforos en escenarios controlados: aunque con limitaciones por el tamano reducido de estos objetos, el modelo ofrece clases especificas (`traffic light`, `traffic sign`) utiles en pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test descrito (validacion oficial de BDD100K a 960 px, `val` de Ultralytics con conf 0.001 e IoU 0.7; precision y recall en el mejor F1). No verificados por un tercero.

| Metrica | Valor |
|---|---|
| mAP@50 | 52,04 |
| mAP@50-95 | 29,46 |
| Precision | 71,34 |
| Recall | 46,72 |
| Parametros | 2,1 M |
| FLOPs | 19,1 G @ 960 px |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 61,88 | 31,17 |
| rider | 43,07 | 21,55 |
| car | 79,57 | 49,36 |
| truck | 62,21 | 45,41 |
| bus | 60,59 | 46,77 |
| train | 0,00 | 0,00 |
| motor | 38,15 | 18,46 |
| bike | 43,89 | 21,69 |
| traffic light | 63,74 | 24,45 |
| traffic sign | 67,34 | 35,77 |

Comparativa dentro del zoo BDD100K del mismo autor (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t (este modelo) | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 2,1 M de parametros, el peso en precision completa ocupa del orden de 8 MB, por lo que el consumo dominado por activaciones a 960 px es muy bajo, del orden de cientos de MB a 1-2 GB segun batch y resolucion.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo esta pensado para GPUs de gama baja, integradas o dispositivos embarcados (Jetson). En GPUs de datacenter (A100, H100) el cuello de botella sera el propio modelo, no la memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y en muchas integradas; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: Ultralytics (PyTorch, `best.pt`), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante las utilidades de Ultralytics (no se documenta en la model card, pero es el flujo habitual de la libreria). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv9t (este modelo) | 2,1 M | no aplica | 52,04 | AGPL-3.0 | Hugging Face (`dronefreak/bdd100k-yolov9t`) |
| YOLO11n | no disponible en la ficha | no aplica | 51,63 | no disponible | mismo zoo DetectionBench |
| YOLOv8n | no disponible en la ficha | no aplica | 51,67 | no disponible | mismo zoo DetectionBench |
| YOLO26n | no disponible en la ficha | no aplica | 52,25 | no disponible | mismo zoo DetectionBench |
| RF-DETR Nano | no disponible en la ficha | no aplica | 56,90 | no disponible | mismo zoo DetectionBench |

Frente a las variantes `n` de otras familias, YOLOv9t se situa en un rango muy similar de mAP@50 (52,04 frente a 51,63-52,25), con un mAP@50-95 ligeramente superior al de YOLO26n, YOLOv10n, YOLOv8n y YOLO11n. Las variantes `s` y `m` del mismo zoo superan claramente al modelo `t` (entre 57 y 61 de mAP@50) a cambio de mayor coste computacional.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` (55,4%), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan las cajas, mientras que `rider` (0,4%), `motor` (0,2%) y sobre todo `train` (unas 150 cajas en todo el dataset) son muy raras; la metrica de `train` es 0,0 y cercana a ruido.
- Objetos pequenos: la caja mediana cubre solo el 0,09% del fotograma 1280x720, y semaforos y senales son las clases mas dificiles (medianas de unos 16 px y 21 px a resolucion nativa), por lo que su rendimiento depende criticamente de la resolucion de entrada.
- Evaluacion no oficial: el split `test` usado es la validacion oficial de BDD100K (10.000 imagenes), no el test-server oficial, cuyas etiquetas no son publicas; los resultados no son comparables con el leaderboard oficial.
- Sin desglose por condiciones: las imagenes abarcan clima, hora del dia y escenas diversas, pero las metricas estan agregadas y la generalizacion fuera de escenas de carretera de EE. UU. no esta probada.
- Solo deteccion de objetos: no se incluyen anotaciones de lineas de carril ni de area transitable.
- Licencia de datos restrictiva: la licencia de BDD100K permite redistribucion solo con fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley.
- Licencia del modelo AGPL-3.0: impone obligaciones de copyleft que pueden afectar a productos derivados o servicios en red; conviene revisarla antes de uso comercial.
- Etiquetas de 2018: las anotaciones de deteccion corresponden a la publicacion original de 2018, obtenidas a traves de un espejo en Kaggle.
- Riesgo de falsos positivos y negativos en clases raras y objetos pequenos; no se documentan umbrales recomendados mas alla del ejemplo con `conf=0.25`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov9t
- Dataset BDD100K (espejo del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLOv9
- Articulo YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Paper BDD100K (Yu et al., CVPR 2020): https://arxiv.org/abs/1805.04687
- Demo en video del modelo: https://huggingface.co/dronefreak/bdd100k-yolov9t/resolve/main/assets/demo_banner.mp4
