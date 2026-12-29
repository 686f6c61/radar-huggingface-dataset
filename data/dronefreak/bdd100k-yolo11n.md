# dronefreak/bdd100k-yolo11n

## Resumen

dronefreak/bdd100k-yolo11n es un modelo de deteccion de objetos obtenido mediante ajuste fino de YOLO11n (la variante nano de la familia YOLO11 de Ultralytics) sobre el conjunto de datos BDD100K, orientado a escenas de conduccion autonoma. Lo publica el usuario dronefreak en Hugging Face y forma parte de un zoo de modelos comparados bajo una misma receta de entrenamiento (DetectionBench) y una misma evaluacion.

El modelo resuelve la deteccion 2D de diez clases relevantes para conduccion: persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. Su relevancia practica radica en que ofrece un detector muy ligero (2,6 millones de parametros, 14,8 GFLOPs a 960 px) con latencias sub-milisegundo en GPU de gama alta con TensorRT, lo que permite integrarlo en pipelines de percepcion embebida o en prototipos de vehiculos autonomos a bajo coste computacional.

Al tratarse de un ajuste fino sobre YOLO11n, hereda la arquitectura de la familia YOLO11 (red convolutional con cuello PAN y cabeza de deteccion anclaje-libre) y la licencia AGPL-3.0 de Ultralytics, con la restriccion adicional de no redistribucion comercial derivada de la licencia de BDD100K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), red convolutional con cuello PAN y cabeza de deteccion anclaje-libre |
| Parametros totales | 2.607.166 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | bf16 en TensorRT segun los datos del autor; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (el ejemplo de uso carga best.pt con Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de YOLO11n, el modelo mas pequeno de la familia YOLO11 de Ultralytics: una red convolutional de 2,6 millones de parametros y 14,8 GFLOPs por inferencia a 960 pixeles de resolucion de entrada. La evaluacion se realizo en PyTorch, y la latencia se midio sobre un motor TensorRT en bf16 (solo red, sin NMS).

El entrenamiento se realizo con la receta de DetectionBench sobre el split de entrenamiento de BDD100K: 50 epocas, paciencia de early stopping de 10, tamano de imagen de 960 px, batch automatico, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. El autor advierte que el split "test" usado corresponde en realidad a la validacion oficial de BDD100K (10.000 imagenes), con un 15% de train reservado como validacion; por tanto, los resultados no son comparables con la leaderboard oficial del test server de BDD100K.

## Capacidades

- Deteccion de objetos 2D en escenas de conduccion para diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Salida de cajas delimitadoras con etiqueta de clase y puntuacion de confianza, compatible con el pipeline `object-detection` de Ultralytics.
- Inferencia de alta velocidad (0,84 ms por imagen, 1194 FPS, en TensorRT bf16 sobre RTX 4070 SUPER, sin NMS).
- Evaluacion estandarizada con `val` de Ultralytics (conf 0,001, IoU 0,7), con precision y recall calculados en el punto de mejor F1.
- No dispone de capacidades de generacion de texto, tool calling, agentes ni vision multimodal: es exclusivamente un detector ConvNet.

## Casos de uso

- Prototipado de percepcion en vehiculos autonomos: como detector nano, puede ejecutarse a bordo en hardware de bajo consumo para deteccion de vehiculos, peatones y senalizacion en tiempo real, integrandose en un pipeline de percepcion que despues fusione con lidar o radar.
- Sistemas de asistencia a la conduccion (ADAS): detectar peatones, coches y semaforos en camaras de cuadro delantero para avisos de colision o de salida de carril (en su parte de vision).
- Analitica de trafico aereo o en carretera: procesar grabaciones con deteccion de vehiculos, autobuses y semaforos para conteo de flujo y analisis de ocupacion, aprovechando el alto throughput del modelo (mas de 1000 FPS en GPU).
- Clasificacion de infraestructura de trafico: deteccion de semaforos y senales en imagenes para inventariado automatico de infraestructura vial, aunque el modelo es mas debil en estas clases (mAP50 de 64,21 y 67,19 respectivamente y tamano de objeto muy pequeno).
- Generacion sintetica de datos o data augmentation: usar el modelo como etiquetador automatico de imagenes de carretera para crear datasets de deteccion o filtrar imagenes no etiquetadas por presencia de vehiculos.
- Benchmarking de modelos: como punto de comparacion dentro del zoo de DetectionBench para evaluar variantes YOLO y RF-DETR bajo la misma receta, util en investigacion sobre deteccion de objetos.
- Aplicaciones embedded: despliegue en dispositivos con pocos recursos (por ejemplo Jetson o Raspberry Pi con GPU) donde un modelo de 2,6M de parametros y bajo coste FLOPs es viable en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de BDD100K (test = validacion oficial, 10.000 imagenes), desconocidos y no verificados oficialmente:

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 51,63 |
| mAP@50-95 (%) | 29,06 |
| Precision (%) | 71,68 |
| Recall (%) | 46,34 |
| Parametros | 2,6 M |
| FLOPs | 14,8 B @ 960 px |
| Latencia | 0,84 ms (1194 FPS), TensorRT bf16, RTX 4070 SUPER |

Resultados por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 60,53 | 30,32 |
| rider | 40,86 | 20,37 |
| car | 79,28 | 49,08 |
| truck | 61,50 | 44,39 |
| bus | 59,73 | 46,07 |
| train | 0,00 | 0,00 |
| motor | 41,01 | 19,35 |
| bike | 42,01 | 20,75 |
| traffic light | 64,21 | 24,62 |
| traffic sign | 67,19 | 35,70 |

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 2,6 M de parametros, el requisito es minimo; en bf16 el peso ocupa apenas unos megabytes y el cuello de botella es la resolucion de entrada (960 px) y el buffer de activaciones, no el tamano del modelo.
- GPU recomendadas: el autor midio latencia en una RTX 4070 SUPER (0,84 ms, TensorRT bf16). Cualquier GPU consumer moderna es suficiente; modelos como RTX 3060/4060 o incluso GPUs integradas pueden ejecutarlo para aplicaciones de menor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA, y tambien en dispositivos embedded como Jetson.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (medicion del autor), ONNX y otros formatos soportados por Ultralytics. No esta pensado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 0,84 ms por imagen a 1 muestra y 1194 FPS en TensorRT bf16 sobre RTX 4070 SUPER, sin incluir NMS.

## Comparativa con modelos similares

Dentro del mismo zoo de DetectionBench del autor (misma receta y evaluacion, test split a 960 px, latencia TensorRT bf16 en RTX 4070 SUPER):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no medida |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n (este) | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 | 2,10 (a 576 px) |

En la comparativa de igualdad de parametros, YOLO11n queda ligeramente por debajo de YOLOv8n, YOLOv10n y YOLO26n en mAP@50 y mAP@50-95, aunque es el segundo mas rapido despues de YOLOv8n. RF-DETR Nano obtiene puntuaciones superiores pero a menor resolucion (576 px) y con latencia mayor. Dentro de la misma familia, YOLO11s y YOLO11m superan ampliamente a YOLO11n (57,63 y 61,1 de mAP@50) a cambio de mas parametros y latencia (1,61 y 3,61 ms).

## Limitaciones y advertencias

- Los resultados no son comparables con la leaderboard oficial de BDD100K: el split "test" usado es la validacion oficial (10.000 imagenes) y no hay etiquetas de test publicas.
- Fuerte desequilibrio de clases: car (55,4%), traffic sign (18,6%) y traffic light (14,5%) dominan las cajas; rider (0,4%), motor (0,2%) y sobre todo train (unas 150 cajas en todo el dataset) son raros. La clase train obtiene mAP 0,0 por falta de ejemplos.
- Objetos pequenos: la mediana de las cajas ocupa solo el 0,09% del fotograma de 1280x720, y semaforos y senales son las clases mas pequenas y dificiles (medianas de ~16 px y ~21 px a resolucion nativa); su rendimiento depende criticamente de la resolucion de entrada.
- Solo etiquetas de deteccion: se descartan las anotaciones de marcado de carril y area conductible de BDD100K, de modo que el modelo solo cubre deteccion 2D.
- Condiciones no desglosadas: las imagenes cubren clima, hora del dia y escenas variadas, pero las metricas estan agregadas; no se ha probado la generalizacion fuera de las escenas de carretera de EE. UU. que cubre BDD100K.
- Restricciones de licencia: el codigo y pesos heredan AGPL-3.0 de Ultralytics (copyleft fuerte); ademas, la licencia de los datos BDD100K solo permite redistribucion para uso educativo, de investigacion y sin animo de lucro, y el uso comercial exige permiso separado de UC Berkeley Office of Technology Licensing.
- Antiguedad de las etiquetas: las etiquetas son de la version de 2018 de BDD100K, no de la publicacion de 2020, segun indica el autor.
- Riesgo de alucinacion en sentido amplio: como cualquier detector, puede producir falsos positivos a confianzas bajas; se recomienda ajustar el umbral de confianza en produccion (el autor usa conf 0,001 en evaluacion y 0,25 en el ejemplo de inferencia).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo11n
- Dataset: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
- Paper referenciado (arXiv 2410.17725): https://arxiv.org/abs/2410.17725
