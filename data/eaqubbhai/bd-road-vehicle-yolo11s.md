# eaqubbhai/bd-road-vehicle-yolo11s

## Resumen

bd-road-vehicle-yolo11s es un detector de objetos en tiempo real basado en la arquitectura YOLO11s de Ultralytics, especializado en la identificacion de 21 clases de vehiculos presentes en las carreteras de Bangladesh. Lo desarrolla el usuario eaqubbhai y esta publicado en Hugging Face con licencia AGPL-3.0. El modelo resuelve el problema de la deteccion de trafico en un contexto viario muy especifico, donde coexisten vehiculos convencionales con medios de transporte locales como rickshaws, auto rickshaws y human haulers, que los detectores genericos no suelen cubrir.

Se trata de un modelo de vision por computador de una sola etapa (single-stage), con 9,4 millones de parametros, entrenado sobre el Road Vehicle Images Dataset (DbCL v1.0) con imagenes de 640x640. Se distribuye en formato PyTorch (best.pt) y ONNX (best.onnx), lo que facilita su despliegue tanto en pipelines de Ultralytics como en entornos de inferencia agnosticos.

Su relevancia es acotada pero practica: es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a proyectos de analisis de trafico, videovigilancia o sistemas de transporte inteligente en Bangladesh. Ofrece un equilibrio razonable entre precision y velocidad (70 FPS en GPU, 126 ms por imagen en CPU) para un modelo de su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de una sola etapa |
| Parametros totales | 9,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX en precision original) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (best.pt) y ONNX (best.onnx) |
| Entrada | 1x3x640x640 RGB, rango 0-1 |
| Salida ONNX | [1, 25, 8400] (requiere NMS posterior) |
| Numero de clases | 21 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11s de Ultralytics, un detector de objetos de una sola etapa con backbone y cuello de tipo CNN y una cabeza de prediccion densa. Con 9,4 millones de parametros, se situa en la variante "small" de la familia YOLO11, disenada para equilibrar precision y latencia en comparacion con las variantes nano (n) y medium (m). La salida ONNX de forma [1, 25, 8400] corresponde a 4 coordenadas de caja mas 21 puntuaciones de clase sobre 8400 anclas, y requiere aplicar supresion no maxima (NMS) en el postprocesado.

El entrenamiento se realizo sobre el Road Vehicle Images Dataset (DbCL v1.0), con un split de 2434 imagenes de entrenamiento, 300 de validacion y 270 de test. Se configuraron 40 epocas con parada temprana a las 15, tamano de imagen 640, batch de 16 y Ultralytics 8.4.225, ejecutado en Kaggle. No se documenta el uso de RLHF, DPO ni tecnicas de destilacion; tampoco se especifica el numero total de tokens ni la composicion detallada del dataset mas alla del recuento por split. El autor incluye analisis de explicabilidad mediante mapas de atencion EigenCAM, sensibilidad por oclusion y analisis de errores.

## Capacidades

- Deteccion de objetos en tiempo real sobre imagenes y video, con 21 clases de vehiculos: ambulance, army vehicle, auto rickshaw, bicycle, bus, car, garbagevan, human hauler, minibus, minivan, motorbike, pickup, policecar, rickshaw, scooter, suv, taxi, three wheelers -CNG-, truck, van y wheelbarrow.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia en GPU a aproximadamente 70 FPS y en CPU a 126 ms por imagen (segun la model card).
- Exportacion a ONNX para despliegue en runtimes independientes de PyTorch.
- Analisis de explicabilidad incluido (EigenCAM, oclusion, analisis de errores por tamano de objeto).
- No soporta tool calling, function calling, razonamiento multi-paso, generacion de texto ni capacidades multimodales mas alla de la vision.

## Casos de uso

- Monitorizacion de trafico urbano: el modelo puede procesar flujos de video de camaras de vigilancia y contar vehiculos por clase (rickshaws, autobuses, motocicletas) para alimentar paneles de aforo y planificacion de movilidad en ciudades de Bangladesh.
- Sistemas de peaje o control de acceso: deteccion automatica de la categoria del vehiculo (taxi, suv, camion, CNG) para aplicar tarifas diferenciadas o registrar entradas y salidas en infraestructuras viarias.
- Analisis de seguridad vial: identificacion de vehiculos no motorizados (bicycle, rickshaw, wheelbarrow) que circulan mezclados con trafico motorizado, util para estudios de accidentalidad y diseno de carriles segregados.
- Gestion de flotas y logistica: seguimiento de camiones, furgonetas y pickups en imagenes de carretera para estimacion de volumen de mercancias o auditoria de rutas.
- Investigacion academica en vision por computador: el modelo sirve como linea base reproducible para experimentos de deteccion en dominios de trafico no occidentales, con pesos y configuracion publicados.
- Prototipado rapido en edge: gracias a sus 9,4 M de parametros y a la exportacion ONNX, puede desplegarse en dispositivos con recursos limitados o en navegador mediante el demo en linea del autor.
- Aplicaciones de ciudad inteligente: integracion en pipelines de analitica de video para generar estadisticas de ocupacion viaria por franja horaria y tipo de vehiculo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido, segun la model card del autor:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | FPS GPU | ms CPU | Params (M) |
|---|---|---|---|---|---|---|---|
| yolo11s (este modelo) | 0,455 | 0,299 | 0,667 | 0,407 | 70 | 126 | 9,4 |
| yolov8s | 0,429 | 0,289 | 0,700 | 0,402 | 59 | 134 | 11,1 |
| yolov8n | 0,410 | 0,266 | 0,598 | 0,375 | 67 | 60 | 3,1 |
| yolo12n | 0,401 | 0,261 | 0,572 | 0,353 | 54 | 75 | 2,6 |
| yolo11n | 0,384 | 0,257 | 0,659 | 0,366 | 69 | 60 | 2,6 |

Recall por tamano de objeto en el test: pequeno (<32²) 0,507; mediano (32²-96²) 0,756; grande (>96²) 0,831.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para lotes pequenos, dado el tamano de 9,4 M de parametros y la entrada de 640x640.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM. Funciona en RTX 4090, A100, H100 y tambien en GPUs de gama media como RTX 3060 o T4.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo reciente, e incluso en CPU con latencias de 126 ms por imagen.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT, OpenVINO y otros runtimes compatibles con ONNX. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de vision.
- Latencia y throughput: aproximadamente 70 FPS en GPU y 126 ms por imagen en CPU, segun la model card. El rendimiento exacto dependera del hardware y del backend de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros (M) | mAP@50 | mAP@50-95 | FPS GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yolo11s (este modelo) | 9,4 | 0,455 | 0,299 | 70 | AGPL-3.0 | Hugging Face |
| yolov8s | 11,1 | 0,429 | 0,289 | 59 | AGPL-3.0 | Ultralytics / Hugging Face |
| yolov8n | 3,1 | 0,410 | 0,266 | 67 | AGPL-3.0 | Ultralytics / Hugging Face |
| yolo11n | 2,6 | 0,384 | 0,257 | 69 | AGPL-3.0 | Ultralytics / Hugging Face |

La comparativa se limita a los modelos evaluados por el propio autor sobre el mismo conjunto de test. No se dispone de comparaciones con detectores especializados en trafico de otros dominios ni con modelos como Faster R-CNN o DETR en esta informacion.

## Limitaciones y advertencias

- El dataset esta desbalanceado; clases raras como garbagevan o policecar presentan menor precision, segun reconoce el autor.
- El recall en objetos pequenos es bajo (0,507), lo que limita la deteccion de vehiculos lejanos o de pequeno tamano en la imagen.
- El modelo esta entrenado especificamente para el contexto viario de Bangladesh; su generalizacion a otros paises o condiciones de iluminacion no esta documentada.
- Riesgo de falsos positivos y confusion entre clases visualmente similares (por ejemplo, minibus frente a bus, o scooter frente a motorbike).
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede requerir la publicacion del codigo fuente derivado. Es necesario revisar las implicaciones antes de un uso comercial propietario.
- No se documentan sesgos demograficos ni geograficos mas alla del origen del dataset; la recogida de datos en una region concreta puede introducir sesgos de dominio.
- El modelo no incluye capacidades de texto, razonamiento ni agentes; cualquier sistema que lo integre debe aportar la logica de postprocesado, NMS y decision.
- No se han publicado resultados de benchmarks en la informacion disponible mas alla de los del conjunto de test del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eaqubbhai/bd-road-vehicle-yolo11s
- Demo en linea: https://site-virid-zeta-71.vercel.app
- Dataset de entrenamiento (Kaggle): https://www.kaggle.com/datasets/ashfakyeafi/road-vehicle-images-dataset
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
