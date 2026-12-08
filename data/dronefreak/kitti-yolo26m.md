# dronefreak/kitti-yolo26m

## Resumen

kitti-yolo26m es un detector de objetos YOLO26m afinado sobre el conjunto de datos KITTI para deteccion en escenas de calle, publicado por el usuario dronefreak dentro del proyecto DetectionBench. El modelo parte de los pesos de Ultralytics/YOLO26 y se especializa en las ocho clases de KITTI (Car, Van, Truck, Pedestrian, Person_sitting, Cyclist, Tram y Misc), lo que lo orienta a aplicaciones de conduccion autonoma y sistemas avanzados de asistencia al conductor (ADAS).

Se trata de un modelo de vision por computador puramente convolucional, sin componente de lenguaje: 21,84 millones de parametros y 75,4 GFLOPs a 640 px de resolucion de entrada. Su relevancia radica en que forma parte de un esfuerzo de evaluacion reproducible: todas las variantes del zoo de DetectionBench se entrenan con la misma receta y se evaluan con el mismo pipeline, lo que permite comparaciones homogeneas entre familias YOLO (v8, v9, v11, v26) sobre KITTI.

En la validacion de KITTI alcanza un mAP@50 de 41,91 % y un mAP@50-95 de 25,78 %, con una precision de 63,34 % y un recall de 39,71 %. Son cifras modestas en terminos absolutos, coherentes con la dificultad del benchmark y con el hecho de que el modelo no esta pensado como producto final, sino como punto de referencia reproducible dentro de un marco de benchmarking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (detector de objetos de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 21.841.416 (21,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos `best.pt` en PyTorch) |
| Idiomas soportados | no disponible (sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`); el repositorio incluye tambien safetensors segun los tags de Hugging Face |
| Resolucion de entrada | 640 px (FLOPs declarados a esa resolucion) |
| FLOPs | 75,4 GFLOPs a 640 px |
| Tarea | Deteccion de objetos (`object-detection`) |
| Dataset de entrenamiento | KITTI (`dronefreak/KITTI`) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la de YOLO26m de Ultralytics: un detector de una etapa con backbone y cuello convolucionales y una cabeza de prediccion densa que emite cajas y puntuaciones de clase directamente sobre una rejilla multi-escala. No hay transformer, ni modulo de atencion global, ni componentes de tipo SSM; el modelo es puramente CNN y su coste computacional es de 75,4 GFLOPs por imagen a 640 px, lo que lo situa en el rango medio de la familia (21,9 M de parametros, frente a las variantes n, s y x).

El entrenamiento consiste en un ajuste fino supervisado sobre KITTI partiendo de los pesos preentrenados de Ultralytics/YOLO26. La model card no detalla el numero de tokens o imagenes vistas, la composicion exacta del split, ni si se aplicaron tecnicas de aumento de datos mas alla de las habituales del framework Ultralytics; esos datos figuran como no disponibles. La innovacion metodologica no esta en el modelo sino en el marco: DetectionBench impone una receta de entrenamiento y un pipeline de evaluacion identicos (`detectionbench-evaluate`) para todas las variantes, de modo que las diferencias de rendimiento reflejan la arquitectura y no decisiones de ajuste dispares. No se documenta RLHF, DPO ni ningun otro ajuste por preferencias, algo por otra parte ajeno a la tarea.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con ocho clases: Car, Van, Truck, Pedestrian, Person_sitting, Cyclist, Tram y Misc.
- Localizacion con cajas delimitadoras y puntuacion de confianza por clase, con umbral de confianza configurable en inferencia.
- Inferencia sobre imagen individual o lotes mediante la API `model.predict` de Ultralytics.
- Soporte de video y streaming a traves de las fuentes de entrada de Ultralytics (el autor publica una demo con dos clips de KITTI).
- Exportacion a otros formatos de despliegue a traves del ecosistema Ultralytics (ONNX, TensorRT, etc.), aunque el repositorio solo distribuye pesos PyTorch.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision.
- Sin modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Percepcion en prototipos de conduccion autonoma: el modelo detecta coches, peatones, ciclistas y camiones en imagenes de calle, y su coste de 75,4 GFLOPs a 640 px permite integrarlo en bucles de percepcion a decenas de FPS en GPU de gama media.
- ADAS de aviso de colision: al detectar vehiculos y peatones con cajas y confianza, puede alimentar logica de distancia aproximada y alertas tempranas en sistemas de asistencia, usando el umbral `conf` para ajustar la sensibilidad.
- Benchmarking reproducible de detectores: sirve como referencia fija dentro de DetectionBench para comparar familias YOLO bajo una receta identica, util en articulos y evaluaciones internas.
- Analisis de trafico y aforo: procesamiento por lotes de imagenes o video de camaras de calle para contar vehiculos por clase (Car, Van, Truck, Tram) y estudiar patrones de movilidad.
- Anotacion asistida: preetiquetado de nuevos conjuntos de datos de escenas de calle con clases compatibles con KITTI, reduciendo el trabajo manual de revision.
- Robotica movil y vehiculos de interior/exterior: deteccion de obstaculos y personas en entornos viales controlados donde el dominio visual se parezca al de KITTI.
- Educacion e investigacion: punto de partida ligero (0,1 GB de repositorio) para experimentos de ajuste fino y comparacion de arquitecturas en un solo GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI, con el pipeline de evaluacion de DetectionBench. No estan verificados de forma independiente.

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 41,91 |
| mAP@50-95 | 25,78 |
| Precision | 63,34 |
| Recall | 39,71 |
| F1 | 48,81 |

Comparativa dentro del zoo de KITTI publicado por el mismo autor:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 |
| **YOLO26m (este modelo)** | **41,91** | **25,78** | **63,34** | **39,71** |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

Rendimiento por clase de este checkpoint:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Car | 90,71 | 68,18 |
| Pedestrian | 65,66 | 31,38 |
| Cyclist | 58,33 | 31,46 |
| Van | 42,93 | 29,12 |
| Truck | 34,98 | 24,36 |
| Tram | 24,44 | 13,90 |
| Misc | 12,87 | 6,31 |
| Person_sitting | 5,35 | 1,55 |

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 para los 21,9 M de parametros y las activaciones a 640 px; en la practica, menos de 2 GB incluyendo el runtime de PyTorch y el buffer de imagen.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente. Una RTX 3060, RTX 4060, RTX 4090 o T4 cubren de sobra el modelo; para despliegues de servidor, A100 o H100 no aportan ventaja por capacidad sino solo por paralelismo de lotes.
- Cabe holgadamente en GPU de consumo, incluidas las integradas de portatiles modernos con 8 GB de memoria compartida.
- Opciones de despliegue: Ultralytics (PyTorch) de forma nativa; exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; tambien es viable servir el modelo con TorchServe o un wrapper FastAPI propio. No hay soporte nativo documentado en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles como cifras medidas por el autor. Por el perfil de 75,4 GFLOPs a 640 px, es esperable un rendimiento de decenas de FPS en GPU de gama media-alta, pero no se aporta ninguna medicion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP@50 (KITTI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitti-yolo26m (este) | 21,9 M | 640 px | 41,91 | AGPL-3.0 | Hugging Face |
| YOLO26s (mismo zoo) | no disponible | 640 px | 41,79 | AGPL-3.0 | Hugging Face |
| YOLO26x (mismo zoo) | no disponible | 640 px | 43,73 | AGPL-3.0 | Hugging Face |
| YOLO11s (mismo zoo) | no disponible | 640 px | 42,00 | AGPL-3.0 | Hugging Face |

La comparacion mas informativa es interna al zoo de DetectionBench: YOLO26m supera ligeramente a YOLO26s en mAP@50 (41,91 frente a 41,79) y queda por detras de YOLO26x (43,73), mientras que en mAP@50-95 YOLO26s le supera (26,54 frente a 25,78). Destaca su precision relativamente alta (63,34 %) frente a la de las variantes n y s, a costa de un recall mas bajo (39,71 %). No se dispone de datos comparativos con detectores de otras familias (DETR, Faster R-CNN) sobre KITTI en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento por clase muy desigual: Car alcanza 90,71 de mAP@50, pero Person_sitting se queda en 5,35 y Misc en 12,87; el modelo no es fiable para esas clases.
- Recall bajo (39,71 %): con el umbral por defecto se pierden objetos reales, algo critico en aplicaciones de seguridad como ADAS.
- Sesgo de dominio: entrenado exclusivamente sobre KITTI, cuyas imagenes provienen de un numero limitado de secuencias y condiciones de captura; es probable una degradacion notable en camaras, paises, climatologia o iluminacion distintas.
- Riesgo de falsos negativos y falsos positivos en escenas nocturnas, con lluvia o con oclusiones, no cuantificado en la model card.
- Licencia AGPL-3.0: el uso comercial en un servicio en red obliga a liberar el codigo fuente derivado bajo la misma licencia; conviene revisar la compatibilidad con el producto antes de desplegar.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- No se documentan sesgos demograficos ni de representacion del dataset KITTI, pero la composicion del conjunto condiciona la deteccion de peatones y ciclistas en grupos diversos.
- El repositorio solo distribuye pesos `best.pt`; no hay garantia de que existan artefactos exportados (ONNX, TensorRT) listos para produccion.
- Sin capacidades de lenguaje, razonamiento ni tool calling: no debe confundirse con un modelo multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo26m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Demo (video): https://huggingface.co/dronefreak/kitti-yolo26m/resolve/main/assets/demo_banner.mp4
- Referencia arXiv citada en los tags: arxiv:2606.03748 (no verificada)
