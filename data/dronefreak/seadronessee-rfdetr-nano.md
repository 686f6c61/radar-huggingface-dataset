# dronefreak/seadronessee-rfdetr-nano

## Resumen

`seadronessee-rfdetr-nano` es un modelo de deteccion de objetos en imagenes aereas maritimas obtenido por ajuste fino de [Roboflow/rf-detr-nano](https://huggingface.co/Roboflow/rf-detr-nano) sobre el conjunto de datos SeaDronesSee, un benchmark de vision por computador para deteccion de personas y embarcaciones en mar abierto capturado desde drones. Lo publica el usuario `dronefreak` dentro de su proyecto DetectionBench, que agrupa una familia de detectores entrenados con una receta y una evaluacion comunes para poder compararlos entre si.

El modelo resuelve la tarea de localizar y clasificar cinco categorias de interes en escenarios de busqueda y rescate maritimo: `swimmer`, `boat`, `jetski`, `life_saving_appliances` y `buoy`. Su interes practico esta en que ofrece un detector de 30,5 millones de parametros, sin necesidad de NMS, con una latencia de red de 1,20 ms (830 FPS) medida con TensorRT en bf16 sobre una RTX 4070 SUPER, lo que lo situa en el rango de despliegue en tiempo real sobre hardware de consumo.

En la particion de validacion a 384 px alcanza 72,38 de mAP@50 y 39,83 de mAP@50-95, por encima de YOLO11n (69,93 / 40,41) y YOLOv8n (69,22 / 40,35) en mAP@50, aunque por debajo de las variantes mayores de ambas familias. La licencia Apache 2.0 y el formato de pesos safetensors facilitan su integracion en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer); backbone derivado de DINOv2, segun las referencias citadas por el autor |
| Parametros totales | 30,5 M (dato declarado en la model card; el recuento del Hub no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor reporta latencia con TensorRT en bf16 |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en el repositorio; la guia de inicio rapido descarga `checkpoint_best_total.pth` (PyTorch) |
| Libreria | rfdetr |
| Entrada de imagen | 384 px (resolucion de entrenamiento y evaluacion) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Roboflow/rf-detr-nano |
| Dataset de ajuste | dronefreak/SeaDronesSee |
| Clases | swimmer, boat, jetski, life_saving_appliances, buoy |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Nano, un detector de la familia Real-Time Detection Transformer presentada por Robinson, Robicheaux, Popov, Ramanan y Peri en ICLR 2026 (arXiv:2511.09554). RF-DETR combina un backbone preentrenado con autosupervision del tipo DINOv2 (Oquab et al., 2023, arXiv:2304.07193) con un decodificador de deteccion de tipo transformer. La model card indica que la inferencia no requiere NMS, lo que simplifica el postprocesado respecto a los detectores YOLO clasicos.

El ajuste fino se realizo con la receta de DetectionBench sobre SeaDronesSee: 500 epocas configuradas, detenidas en la epoca 176 por paciencia de 100, tamano de lote 7, imagenes de 384 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. La model card no detalla el numero de tokens ni el desglose completo del conjunto de entrenamiento; si documenta su composicion por clases y el rango de altitudes de captura.

## Capacidades

- Deteccion de objetos en imagenes aereas sobre agua en cinco clases: nadadores, embarcaciones, motos de agua, elementos de salvamento y boyas.
- Deteccion de objetos pequenos: alrededor del 79 % de las cajas del conjunto cubren menos del 0,1 % del area de la imagen.
- Inferencia en tiempo real sin NMS, con 1,20 ms de latencia de red en TensorRT bf16 a lote 1.
- Uso programatico mediante la libreria `rfdetr`: `RFDETRNano(pretrain_weights=...)` y `model.predict("image.jpg", threshold=0.25)`.
- Salida evaluable con metricas de Supervision mAP (mAP@50 y mAP@50-95) y precision/recall al umbral de confianza que maximiza F1 con IoU 0,5.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de audio o lenguaje natural.

## Casos de uso

- Busqueda y rescate maritimo desde drone: el modelo detecta nadadores y elementos de salvamento en imagenes capturadas en vuelo y devuelve cajas con clase y confianza, de modo que un operador o un sistema de alerta puede priorizar las zonas con posibles personas en el agua.
- Vigilancia costera automatizada: integrado en la toma de video de un dron o de una camara fija en costa, permite contar y localizar embarcaciones y motos de agua, con la ventaja de que la ausencia de NMS reduce la latencia del postprocesado.
- Monitorizacion de playas y zonas de bano: la deteccion de boyas y nadadores posibilita generar avisos cuando una persona se aleja del area delimitada, siempre que las condiciones de agua e iluminacion se parezcan a las del conjunto de datos.
- Apoyo a operaciones de salvamento con multiples unidades: al ejecutarse a 830 FPS de red en una GPU de gama media-alta, el modelo puede alimentar varias camaras o varios drones simultaneamente en un mismo nodo de inferencia.
- Investigacion en deteccion aerea: el modelo sirve como linea base reproducible dentro de DetectionBench, con receta y particion de validacion compartidas con el resto de modelos del zoo (RF-DETR Small y Medium, YOLOv8, YOLO11 y YOLO26).
- Prototipado en borde con hardware modesto: con 30,5 M de parametros y un repositorio de 0,2 GB, es viable exportarlo y ejecutarlo en plataformas de inferencia embebidas o en portatiles con GPU, aunque el autor solo reporta latencias en TensorRT bf16 sobre RTX 4070 SUPER.
- Evaluacion comparativa de arquitecturas: al compartir receta, resolucion y metrica con otros detectores, permite comparar familias transformer y YOLO en un escenario maritimo concreto con un criterio homogeneo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la particion de validacion (sin verificar por un tercero), a 384 px y con Supervision mAP:

| Metrica | Valor | Verificada |
|---|---|---|
| mAP@50 | 72,38 | No |
| mAP@50-95 | 39,83 | No |
| Precision (mejor F1, IoU 0,5) | 81,37 | No |
| Recall (mejor F1, IoU 0,5) | 74,08 | No |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| swimmer | 64,81 | 22,55 |
| boat | 93,44 | 65,44 |
| jetski | 91,41 | 57,52 |
| life_saving_appliances | 43,20 | 14,53 |
| buoy | 69,06 | 39,14 |

Comparativa dentro del zoo de SeaDronesSee del autor (mAP@50 / mAP@50-95 / precision / recall / latencia en ms):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 | 2,20 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 | 1,63 |
| YOLO26s | 80,14 | 47,35 | 88,50 | 77,51 | 0,85 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano (este modelo) | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,30 | 61,01 | 1,93 |

Condiciones de medida declaradas por el autor: latencia con TensorRT bf16, lote 1, RTX 4070 SUPER, solo red; los modelos YOLO se evaluan a 640 px y RF-DETR Nano, Small y Medium a 384, 512 y 576 px respectivamente. La latencia de los YOLO no incluye NMS. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- El modelo tiene 30,5 M de parametros (~122 MB en fp32; ~61 MB en fp16 o bf16). No se infieren cifras de VRAM a partir del recuento del Hub, pero el repositorio ocupa 0,2 GB, lo que cabe con holgura en cualquier GPU con 2 GB o mas de memoria.
- GPU de referencia reportada por el autor: NVIDIA RTX 4070 SUPER, con 1,20 ms de latencia de red (830 FPS) en TensorRT bf16 a lote 1.
- Cabe en GPU de consumo; el autor no publica latencias para tarjetas de gama inferior (RTX 3060, RTX 4090, etc.), por lo que esos datos no estan disponibles.
- Despliegue: la guia oficial usa la libreria Python `rfdetr` y pesos PyTorch (`checkpoint_best_total.pth`) descargados del Hub. El autor reporta inferencia con TensorRT bf16. No se mencionan soporte de llama.cpp, Ollama, vLLM ni TGI, que en cualquier caso no aplican a un detector de imagenes.
- Throughput: 830 FPS de red a lote 1 en la configuracion citada. No se reportan mediciones de throughput por lotes ni de latencia de extremo a extremo con preprocesado y postprocesado.

## Comparativa con modelos similares

Comparacion con alternativas del mismo zoo evaluadas en las mismas condiciones (SeaDronesSee, val split, receta DetectionBench):

| Modelo | Parametros | Resolucion | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---:|---:|---:|---:|---|
| RF-DETR Nano (este modelo) | 30,5 M | 384 px | 72,38 | 39,83 | 1,20 | Apache 2.0 |
| RF-DETR Small | no disponible | 512 px | 80,97 | 45,31 | 1,63 | Apache 2.0 (segun el modelo base de Roboflow, no confirmado en la informacion disponible) |
| YOLO11n | no disponible | 640 px | 69,93 | 40,41 | 0,46 | no disponible |
| YOLOv8n | no disponible | 640 px | 69,22 | 40,35 | 0,44 | no disponible |
| YOLO26s | no disponible | 640 px | 80,14 | 47,35 | 0,85 | no disponible |

Lectura de la comparativa: frente a los detectores nano de YOLO, RF-DETR Nano gana en mAP@50 (72,38 frente a 69,93 y 69,22) pero pierde ligeramente en mAP@50-95 y en latencia. Frente a RF-DETR Small y YOLO26s, el modelo nano queda entre 8 y 10 puntos por debajo en mAP@50, a cambio de una latencia menor que RF-DETR Small y un tamano mucho mas reducido. La licencia de los modelos YOLO no se detalla en la informacion proporcionada.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `swimmer` (64,22 %) y `boat` (22,55 %) concentran cerca del 87 % de las cajas anotadas del entrenamiento, mientras que `life_saving_appliances` (1,60 %) es una clase rara cuyas metricas se calculan sobre muy pocos ejemplos. Su mAP@50 de 43,20 y mAP@50-95 de 14,53 deben interpretarse con cautela.
- Objetos pequenos y de bajo contraste: cerca del 79 % de las cajas ocupa menos del 0,1 % del area de la imagen; nadadores y boyas son especialmente pequenos frente al fondo de agua. El mAP@50-95 reducido (39,83 global; 22,55 en nadadores) refleja esta dificultad de localizacion precisa.
- No hay etiquetas publicas del split de test oficial: SeaDronesSee reserva `images/test/` para competicion sin ground truth publica, por lo que el autor evalua sobre `valid`. Sus cifras no son directamente comparables con el leaderboard oficial del benchmark.
- Generalizacion no evaluada fuera del dominio maritimo: no se ha probado el modelo en escenas aereas no maritimas, otras condiciones de agua o iluminacion, ni altitudes fuera del rango de captura del conjunto.
- Metricas no verificadas: los resultados del model-index estan marcados como `verified: false` y proceden del propio autor.
- Precision medida en PyTorch, no sobre el motor TensorRT bf16 usado para medir la latencia; el rendimiento numerico exacto del motor exportado puede diferir.
- Riesgo de falsos positivos y omisiones en agua con oleaje, reflejos, espuma o embarcaciones parcialmente sumergidas: no hay datos especificos en la informacion proporcionada, pero el rango de condiciones del conjunto es limitado.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y conservacion del aviso de licencia. Debe verificarse igualmente la licencia y las condiciones de uso de SeaDronesSee para el conjunto de datos, que no se detallan en la informacion proporcionada.
- Sesgos: la composicion del conjunto (mayoria de nadadores y embarcaciones, altitudes y camaras concretas de drone) condiciona las respuestas del modelo y puede producir un rendimiento inferior en poblaciones o escenarios subrepresentados.
- En produccion, la ausencia de NMS simplifica el pipeline pero no elimina la necesidad de calibracion del umbral de confianza por escena; el autor recomienda evaluar precision y recall al umbral que maximiza F1, lo que implica que no existe un umbral universal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-rfdetr-nano
- Dataset SeaDronesSee en Hugging Face: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Nano: https://huggingface.co/Roboflow/rf-detr-nano
- Paper SeaDronesSee (arXiv:2105.01922): https://arxiv.org/abs/2105.01922
- Paper RF-DETR: Real-Time Detection Transformer (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
