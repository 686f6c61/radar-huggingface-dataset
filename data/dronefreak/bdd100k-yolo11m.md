# dronefreak/bdd100k-yolo11m

## Resumen

`dronefreak/bdd100k-yolo11m` es un modelo de deteccion de objetos YOLO11m (variante media de la familia Ultralytics YOLO11) ajustado mediante fine-tuning sobre el conjunto de datos BDD100K, orientado a escenas de conduccion autonoma. Lo publica el usuario dronefreak dentro de un zoo de modelos gestionado con su utilidad DetectionBench, que aplica una receta de entrenamiento y evaluacion comun a todas las arquitecturas comparadas.

El modelo resuelve la tarea de deteccion 2D de diez clases relevantes para conduccion: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico. Con 20,1 millones de parametros, se posiciona como una opcion de tamano medio con un equilibrio entre precision y latencia: alcanza un mAP@50 de 61,1 % y un mAP@50-95 de 35,57 % sobre el split de test definido por el autor, con una latencia de red de 3,61 ms (277 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Es relevante ahora porque ofrece una referencia reproducible y comparable frente a otras familias (YOLOv8, YOLOv9, YOLOv10, YOLO26, RF-DETR) bajo la misma receta y el mismo protocolo de evaluacion, algo poco habitual en la literatura de deteccion en escenas de trafico. La licencia del codigo es AGPL-3.0 y la de los datos de BDD100K restringe la redistribucion a fines educativos, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (familia Ultralytics YOLO11, red convolucional de deteccion en una etapa) |
| Parametros totales | 20.106.670 (20,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrenado y evaluado a 960 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (se menciona ejecucion en TensorRT bf16 para medir latencia) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (codigo/modelo); datos BDD100K con licencia propia no comercial |
| Formato de pesos | safetensors y PyTorch (`best.pt`); libreria Ultralytics |

## Arquitectura y entrenamiento

La arquitectura es YOLO11m de Ultralytics, un detector convolucional en una etapa con 20,1 M de parametros y 154,1 GFLOPs a 960 px. Se parte del modelo base `Ultralytics/YOLO11` y se aplica fine-tuning supervisado sobre BDD100K con la receta de DetectionBench: 50 epocas, paciencia de 10, batch de 16, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. No se menciona uso de RLHF, DPO ni tecnicas de preferencia, dado que no es un modelo de lenguaje.

El conjunto de datos son las anotaciones de deteccion de BDD100K (etiquetas originales de 2018), con diez clases y un fuerte desequilibrio: `car` concentra el 55,4 % de las cajas, `traffic sign` el 18,6 % y `traffic light` el 14,5 %, mientras que clases raras como `rider` (0,4 %), `motor` (0,2 %) y `train` (unas 150 cajas en todo el dataset) tienen muy poca representacion. El split de test usado por el autor corresponde al conjunto de validacion oficial de BDD100K (10.000 imagenes), con un 15 % muestreado con semilla del train oficial reservado para validacion. La evaluacion se realiza con `val` de Ultralytics (conf 0,001, IoU 0,7), y la precision y el recall se reportan en la confianza de mejor F1. Los resultados de precision se midieron en PyTorch, no sobre el motor bf16.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de trafico para diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia en tiempo real: 3,61 ms por imagen (277 FPS) de red en TensorRT bf16, batch 1, RTX 4070 SUPER, sin incluir NMS.
- Entrada de imagen a 960 px (resolucion de entrenamiento y evaluacion), adaptable a otras resoluciones con la API de Ultralytics.
- Integracion directa con el ecosistema Ultralytics (`YOLO(...).predict(...)`), incluyendo visualizacion y exportacion a formatos de despliegue.
- Capacidades de deteccion especificas de escenas de conduccion: vehiculos, peatones, ciclistas, semaforos y senales de trafico.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No cubre tareas adicionales de BDD100K como segmentacion de marcas viales o area transitable, ya que esas anotaciones se descartaron.

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas ADAS: el modelo identifica coches, camiones, autobuses, bicicletas y personas en imagenes de camara frontal con 20,1 M de parametros y 3,61 ms de latencia, lo que permite integrarlo en lazos de percepcion a decenas de FPS en una GPU de gama media.
- Reconocimiento de semaforos y senales de trafico: las clases `traffic light` (72,23 mAP@50) y `traffic sign` (76,64 mAP@50) tienen buen rendimiento, utiles para modulos de asistencia que avisan de senales y estados de semaforo en cuadros de 1280x720.
- Conteo y clasificacion de trafico urbano: con `car` (84,39 mAP@50), `truck` (70,07) y `bus` (69,52), el modelo sirve para analitica de aforo y clasificacion de flujo vehicular en camaras fijas, siempre que el dominio de la escena se parezca al de BDD100K.
- Prototipado academico y benchmarks reproducibles: gracias a DetectionBench y al zoo comparativo, es util como baseline reproducible en investigacion sobre deteccion en conduccion autonoma antes de entrenar variantes propias.
- Filtrado previo en pipelines de video para conduccion: al ejecutarse a 277 FPS de red en TensorRT bf16, puede actuar como detector de primera etapa que descarte fotogramas sin objetos relevantes y ahorre computo en etapas mas costosas.
- Deteccion de ciclistas y motociclistas en entornos de micromovilidad: aunque las clases `rider` (54,52 mAP@50) y `motor` (53,13 mAP@50) son mas debiles y con pocas cajas de entrenamiento, el modelo sirve para prototipos de alerta de usuarios vulnerables en camaras de trafico.
- Integracion en sistemas embebidos con TensorRT: la exportacion a TensorRT bf16 y el tamano de 0,1 GB del repositorio facilitan el despliegue en plataformas con GPU NVIDIA de perfil bajo para demos y pruebas de campo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test definido en la model card (validacion oficial de BDD100K, 10.000 imagenes), evaluados en PyTorch con Ultralytics `val` (conf 0,001, IoU 0,7). No estan verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 61,1 |
| mAP@50-95 | 35,57 |
| Precision (mejor F1) | 66,78 |
| Recall (mejor F1) | 55,61 |
| Parametros | 20,1 M |
| FLOPs | 154,1 G @ 960 px |
| Latencia de red (TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) | 3,61 ms (277 FPS) |

Comparativa dentro del zoo de BDD100K del mismo autor, bajo la misma receta de DetectionBench y el mismo split de test:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no disponible |
| YOLO11m (este modelo) | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | no disponible |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 (a 576 px) |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no disponible |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 73,08 | 39,0 |
| rider | 54,52 | 28,76 |
| car | 84,39 | 53,02 |
| truck | 70,07 | 51,77 |
| bus | 69,52 | 54,52 |
| train | 0,7 | 0,42 |
| motor | 53,13 | 26,66 |
| bike | 56,68 | 30,06 |
| traffic light | 72,23 | 29,3 |
| traffic sign | 76,64 | 42,21 |

## Requisitos de hardware

- Inferencia en GPU NVIDIA: latencia medida de 3,61 ms por imagen (277 FPS) de red en TensorRT bf16, batch 1, sobre una RTX 4070 SUPER, a 960 px y sin contar NMS.
- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Orientativamente, un modelo de 20,1 M de parametros en bf16 ocupa del orden de 40 MB de pesos, mas las activaciones y el buffer de la imagen de entrada, por lo que es asequible en GPU consumer con 8 GB o mas.
- GPU recomendadas: RTX 4070 SUPER es la plataforma de referencia medida; cualquier GPU NVIDIA reciente con soporte TensorRT (RTX 30/40/50, A100, H100, L4) es adecuada. Para entrenamiento se recomienda una GPU con al menos 12-16 GB de VRAM por las imagenes a 960 px y batch 16.
- GPU consumer: si, cabe sin problema en GPUs consumer de gama media y alta; el autor no documenta pruebas en GPUs por debajo de 8 GB.
- Opciones de despliegue: libreria Ultralytics en PyTorch, exportacion a TensorRT (bf16 o fp16) y formatos soportados por Ultralytics como ONNX. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,61 ms y 277 FPS de red en la configuracion citada; el NMS anade un coste adicional no cuantificado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (BDD100K, mismo protocolo) | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---:|---:|---:|---|
| YOLO11m (este modelo) | 20,1 M | 61,1 | 35,57 | 3,61 | AGPL-3.0 |
| YOLO26m | no disponible | 61,55 | 35,88 | 3,71 | no disponible |
| YOLOv10m | no disponible | 61,13 | 35,63 | no disponible | no disponible |
| YOLOv8m | no disponible | 60,89 | 35,47 | 3,87 | no disponible |
| RF-DETR Nano | no disponible | 56,9 | 31,58 | 2,10 (576 px) | no disponible |

Dentro de la familia de tamanos medios, YOLO11m queda a una decima o dos de YOLO26m y YOLOv10m en mAP, con una latencia ligeramente menor que YOLO26m y YOLOv8m en la plataforma medida. Frente a los modelos mas pequenos (YOLO11s, YOLOv8s, YOLO26s) gana unos 2-3 puntos de mAP@50 a cambio de aproximadamente el doble de latencia. Las precision/recall no son directamente comparables entre familias, porque el autor indica que la convencion de F1 de cada framework difiere (por ejemplo, YOLO26m reporta 77,04 de precision frente a 66,78 de YOLO11m con recall casi identico, 56,05 frente a 55,61).

## Limitaciones y advertencias

- Reproducibilidad del test: los resultados no son comparables con el leaderboard oficial de BDD100K, porque el test oficial no tiene etiquetas publicas; el split usado es la validacion oficial (10.000 imagenes) y un 15 % del train oficial. Las metricas estan marcadas como no verificadas.
- Desequilibrio de clases severo: `car`, `traffic sign` y `traffic light` dominan las anotaciones; `train` (unos 150 ejes en todo el dataset) tiene un mAP@50 de 0,7 y es practicamente ruido, y las metricas de `rider` y `motor` se calculan sobre muy pocos ejemplos.
- Objetos pequenos: la mediana de las cajas cubre solo el 0,09 % del fotograma de 1280x720, y los semaforos y senales son las clases mas dificiles (medianas de unos 16 y 21 px), por lo que la puntuacion depende mucho de la resolucion de entrada.
- Solo deteccion 2D: las anotaciones de marcas viales y area transitable de BDD100K se descartaron, de modo que el modelo no soluciona segmentacion ni tareas de mapeo.
- Generalizacion no evaluada: las condiciones climaticas, de iluminacion y de escena no se desglosan en las metricas, y no se ha probado la generalizacion fuera de las carreteras de EE. UU. cubiertas por BDD100K.
- Riesgo de alucinacion: como todo detector en una etapa, puede generar detecciones falsas en objetos pequenos o de percepcion ambigua y omitir objetos ocluidos; su precision de 66,78 % y recall de 55,61 % implican una tasa de falsos negativos y positivos apreciable.
- Licencia: el modelo se distribuye bajo AGPL-3.0, con obligaciones de copyleft para uso en red. Los datos BDD100K permiten redistribucion solo para educacion, investigacion y fines sin animo de lucro con aviso; el uso comercial requiere permiso separado de la oficina de transferencia de tecnologia de UC Berkeley. La etiqueta de licencia 2018 corresponde a anotaciones de 2018 obtenidas via un mirror de Kaggle.
- Latencia sin NMS: el valor de 3,61 ms mide solo la red; el postprocesado de NMS no esta incluido y debe sumarse en produccion.
- Sin capacidades de lenguaje ni interaccion: no admite prompts de texto, tool calling ni razonamiento multi-paso, por lo que no puede usarse como base de agentes o chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo11m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset BDD100K (mirror en HF): https://huggingface.co/datasets/dronefreak/BDD100K
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper referenciado en las etiquetas (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Demo de detecciones: https://huggingface.co/dronefreak/bdd100k-yolo11m/resolve/main/assets/demo_banner.mp4
