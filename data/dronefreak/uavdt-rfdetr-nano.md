# dronefreak/uavdt-rfdetr-nano

## Resumen

uavdt-rfdetr-nano es un modelo de deteccion de objetos en imagenes aereas tomadas desde drones (UAV), obtenido mediante fine-tuning del detector RF-DETR Nano de Roboflow sobre el dataset UAVDT (Unmanned Aerial Vehicle Benchmark). Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, un banco de pruebas que compara recetas de entrenamiento y frameworks de deteccion sobre un mismo conjunto de datos.

El modelo resuelve la deteccion de vehiculos (coche, camion y autobus) en escenas aereas con objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen. Con 30,5 millones de parametros y una resolucion de evaluacion de 640 px, es una alternativa ligera a las familias YOLO para despliegue en entornos con recursos limitados, como procesamiento a bordo de drones o vigilancia de trafico.

Su relevancia actual radica en que el autor publica una comparativa homogenea frente a mas de veinte variantes de YOLO (v8, v9, v10, v11 y YOLO26) bajo la misma receta y el mismo split de evaluacion, lo que permite leer los resultados como una comparacion relativa entre arquitecturas en un regimen de objetos pequenos y fuerte desbalance de clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector basado en DETR, transformer con backbone) |
| Parametros totales | 30,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`checkpoint_best_total.pth`); el repo incluye safetensors segun los tags |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos de la familia DETR (Detection Transformer): combina un backbone de extraccion de caracteristicas con un decoder transformer que predice conjuntos de cajas y clases de forma directa, sin necesidad de anclas ni de supresion de no maximos (NMS) posterior. La variante Nano es la mas pequena de la familia publicada por Roboflow y se usa aqui como punto de partida preentrenado (`Roboflow/rf-detr-nano`).

El fine-tuning se realizo con la receta de DetectionBench sobre el dataset UAVDT: 20 epocas configuradas con parada temprana a la epoca 6 (paciencia 5), batch de 14, resolucion de 640 px, optimizador AdamW con tasa de aprendizaje 5e-5 y semilla 42. El conjunto etiquetado ronda las 40.700 imagenes procedentes de 50 secuencias de video; el split de validacion se separa por secuencia (no por fotograma) para evitar fuga de informacion entre fotogramas casi duplicados. Las 50 secuencias de UAVDT dedicadas solo a tracking no tienen etiquetas de deteccion y quedan excluidas.

## Capacidades

- Deteccion de objetos en imagenes aereas: devuelve cajas delimitadoras con clase y confianza para las clases coche, camion y autobus.
- Deteccion de objetos pequenos: entrenado y evaluado en un regimen donde la caja mediana ocupa el 0,14 % del area de la imagen.
- Inferencia sobre imagenes individuales mediante la API de `rfdetr`: `model.predict("image.jpg", threshold=0.25)`.
- Umbral de confianza configurable en la prediccion.
- Integracion con el ecosistema Hugging Face Hub mediante `hf_hub_download`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision por computador.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en fotogramas capturados por UAV y permite contar y localizar coches, camiones y autobuses en carreteras; su tamano de 30,5 M de parametros facilita la ejecucion a bordo o en estaciones base con GPU modesta.
- Procesamiento por lotes de video aereo: al ser un detector DETR sin NMS, el postprocesado es sencillo y se integra bien en pipelines que recorren secuencias de video y agregan detecciones por fotograma.
- Prototipado de sistemas de aparcamiento o congestion: util como linea base rapida en estudios academicos que comparan detectores sobre UAVDT antes de invertir en un modelo mayor (RF-DETR Medium o Small).
- Investigacion comparativa de detectores: el modelo forma parte de un zoo con receta y evaluacion compartidas, por lo que sirve como referencia reproducible frente a variantes YOLO en publicaciones y benchmarks internos.
- Filtrado previo en sistemas de analisis de escenas aereas: su alta precision (73,6 %) a umbral de mejor F1 permite usarlo como primera etapa para descartar fotogramas sin vehiculos antes de pasar a un modelo mas costoso.
- Educacion y demostraciones: la carga en pocas lineas con la libreria `rfdetr` y un checkpoint de 0,4 GB lo hacen adecuado para talleres y tutoriales sobre deteccion con transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 640 px (metrica Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| mAP@50 | 32,78 % |
| mAP@50-95 | 20,31 % |
| Precision | 73,6 % |
| Recall | 66,98 % |
| Parametros | 30,5 M |
| FLOPs | no disponible |

Resultados por clase en el mismo split:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 72,1 | 42,36 |
| truck | 6,81 | 4,42 |
| bus | 19,42 | 14,15 |

Comparativa del zoo UAVDT publicado por el autor (misma receta y mismo split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un detector de 30,5 M de parametros en precision FP32 ocupa del orden de 120 MB de pesos, pero no se ha publicado una medicion concreta.
- GPU recomendadas: no disponible. La libreria `rfdetr` ejecuta sobre PyTorch y puede correr en GPUs NVIDIA con CUDA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado en la documentacion; por tamano de parametros es plausible en GPUs de gama media, pero no hay datos publicados que lo acrediten.
- Opciones de despliegue: la model card solo documenta la libreria `rfdetr` con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (este modelo) | 30,5 M | 32,78 | 20,31 | Apache 2.0 | Hugging Face |
| RF-DETR Small | no disponible | 32,62 | 20,21 | no disponible | Hugging Face |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | no disponible | Hugging Face |
| YOLO26m | no disponible | 33,43 | 19,56 | no disponible | no disponible |
| YOLOv8n | no disponible | 27,8 | 15,34 | no disponible | no disponible |

RF-DETR Nano obtiene un mAP@50-95 (20,31) superior al de todas las variantes YOLO listadas y solo ligeramente inferior al de RF-DETR Medium (20,54), con una precision y un recall muy por encima de las variantes YOLO en la misma receta.

## Limitaciones y advertencias

- Fuerte desbalance de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras; el rendimiento en camion (mAP@50 de 6,81) y autobus (19,42) es muy bajo y se mide sobre pocos ejemplos.
- Objetos muy pequenos: la caja mediana cubre el 0,14 % del area de la imagen, lo que produce valores absolutos de mAP bajos en todas las arquitecturas; el autor advierte que los numeros deben leerse como comparacion relativa, no como detector de calidad de produccion.
- Fotogramas altamente correlacionados: las ~40.700 imagenes provienen de 50 secuencias de video, por lo que la diversidad efectiva es mucho menor que el numero de imagenes sugiere.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test, de modo que las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el dataset no se replica en el repo y debe obtenerse de la fuente oficial revisando sus terminos antes de cualquier uso que exceda la investigacion.
- Licencia del modelo Apache 2.0, pero el uso comercial queda condicionado por los terminos del dataset de entrenamiento.
- Metricas no verificadas: el model-index marca los resultados como no verificados; no hay evaluacion independiente.
- Riesgo de alucinacion en deteccion: como cualquier detector, puede producir falsos positivos o cajas espurias, especialmente con umbrales de confianza bajos; el umbral debe calibrarse por aplicacion.
- Uso limitado a las tres clases del dataset (coche, camion, autobus) y a imagenes aereas de caracteristicas similares a UAVDT; no se garantiza generalizacion a otras perspectivas o dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-nano
- Dataset UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Nano: https://huggingface.co/Roboflow/rf-detr-nano
- Paper RF-DETR: https://arxiv.org/abs/2511.09554
- Paper DETR: https://arxiv.org/abs/2304.07193 (referencia de la arquitectura DETR)
- Paper UAVDT (ECCV 2018): citado en la model card, sin URL directa proporcionada
- Demo (video en el repo del modelo): https://huggingface.co/dronefreak/uavdt-rfdetr-nano/resolve/main/assets/demo_banner.mp4
