# dronefreak/visdrone-yolo26l

## Resumen

VisDrone YOLO26l es un modelo de deteccion de objetos ajustado (fine-tuned) sobre la arquitectura Ultralytics YOLO26 en su variante "l" (large), especializado en imagenes aereas y de dron del conjunto de datos VisDrone. Lo publica el usuario dronefreak en Hugging Face y deriva del modelo base Ultralytics/YOLO26. Resuelve el problema de detectar objetos pequenos desde perspectivas cenitales y a gran altitud, un escenario especialmente dificil para los detectores genericos entrenados con COCO.

El modelo cuenta con 26,3 millones de parametros y 93,8 GFLOPs, y se ha entrenado durante 300 epocas con el VisDrone Dataset Python Toolkit, un pipeline propio distinto de la receta DetectionBench. Sobre el split de test de VisDrone-DET obtiene un mAP@50 de 37,65 y un mAP@50-95 de 21,75, con precision de 51,6 y recall de 40,42 (metricas declaradas por el autor y no verificadas por Hugging Face).

Su relevancia actual radica en que ofrece una alternativa lista para usar en tareas de vigilancia aerea, inspeccion con dron y analisis de trafico urbano, integrable directamente con la libreria `ultralytics`, aunque con una licencia AGPL-3.0 y un conjunto de datos de origen restringido a uso no comercial que condicionan su empleo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), red neuronal convolucional de deteccion de objetos en una etapa |
| Parametros totales | 26.263.834 (26,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |
| Carga computacional | 93,8 GFLOPs |
| Biblioteca principal | Ultralytics |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Ultralytics/YOLO26 |
| Conjunto de datos | Voxel51/VisDrone2019-DET |
| Tarea | object-detection (deteccion aerea) |
| Clases | 10 clases de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 en variante "large" de Ultralytics, con 26,3 millones de parametros y 93,8 GFLOPs. La arquitectura YOLO26 sigue el diseno de redes de deteccion en una etapa con cabezal especifico para deteccion de objetos; la model card no detalla innovaciones internas concretas de la arquitectura (como decodificacion especulativa o atencion lineal), por lo que solo se documenta lo publicado.

El ajuste fino se realizo durante 300 epocas sobre VisDrone, un conjunto de imagenes aereas capturadas desde drones que cubre diez clases de objetos (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor). El entrenamiento se llevo a cabo con el VisDrone Dataset Python Toolkit (version 2.0.0) del propio autor, una receta distinta a DetectionBench, motivo por el cual el autor advierte que las metricas del modelo no son directamente comparables con las de la tabla de su "model zoo". No se informa del numero de tokens ni de datos de texto (no aplica), ni se documentan etapas de RLHF o DPO, por ser un modelo de vision supervisado.

## Capacidades

- Deteccion de objetos en imagenes aereas y cenitales capturadas con dron.
- Localizacion y clasificacion de diez clases de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Inferencia sobre imagenes individuales mediante la API `YOLO(...).predict()` de Ultralytics, con umbral de confianza configurable (`conf=0.25` en el ejemplo de la model card).
- Visualizacion directa de resultados (`results[0].show()`).
- Compatible con el ecosistema Ultralytics para carga de pesos desde Hugging Face (`hf_hub_download`) y exportacion del modelo (mediante las utilidades de Ultralytics).
- No dispone de capacidades de lenguaje, tool calling, agentes, vision-lenguaje ni generacion de texto.

## Casos de uso

- Vigilancia y monitorizacion de trafico urbano desde dron: el modelo detecta coches (mAP@50 de 76,7%), autobuses (58,69%), furgonetas (39,34%) y camiones (44,38%), lo que permite contar y clasificar vehiculos en escenas urbanas capturadas desde el aire.
- Inspeccion aerea de infraestructuras y conteo de personas: con clases como "pedestrian" y "people" el modelo puede estimar densidad de personajes en recintos, calles o eventos a cielo abierto.
- Analisis de escenas complejas con clases especificas de moto y bicicleta: util para estudios de movilidad (bicycle 15,76%, tricycle 25,19%, awning-tricycle 19,34%, motor 38,71%) en mercados y zonas de alto trafico.
- Integracion en pipelines de vision con Ultralytics: gracias a la API estandar `YOLO(hf_hub_download(...))` se puede incorporar en scripts de procesamiento por lotes de imagenes de dron.
- Prototipado de sistemas de deteccion para investigacion academica: el repositorio incluye un showcase visual (GIF) y la matriz de confusion, lo que facilita la evaluacion rapida en proyectos de vision aerea.
- Benchmarking comparativo de detectores en imagenes aereas: sirve como punto de referencia frente a otros detectores (YOLO11, YOLOv9, YOLOv10, YOLOv8, RF-DETR) dentro del zoo del autor.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de VisDrone-DET con el VisDrone Dataset Python Toolkit (no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 | 37,65 |
| mAP@50-95 | 21,75 |
| Precision | 51,6 |
| Recall | 40,42 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 36,78 | 15,06 |
| people | 21,58 | 7,83 |
| bicycle | 15,76 | 6,70 |
| car | 76,70 | 49,33 |
| van | 39,34 | 26,53 |
| truck | 44,38 | 28,86 |
| tricycle | 25,19 | 13,43 |
| awning-tricycle | 19,34 | 11,35 |
| bus | 58,69 | 42,09 |
| motor | 38,71 | 16,34 |

Nota: estas metricas no son directamente comparables con la tabla del zoo del autor, que emplea la receta DetectionBench.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para este modelo. Con 26,3 M de parametros y 93,8 GFLOPs, la variante "l" es la mayor de la familia, pero la model card no publica requisitos de memoria.
- GPU recomendadas: no disponibles para este modelo concreto. El autor si mide latencias del zoo del propio entorno en una RTX 4070 SUPER (por ejemplo, YOLO26m a 6,31 ms en TensorRT bf16), lo que sugiere que el modelo cabe en GPUs de consumo.
- Cabe en GPU de consumo: si, previsiblemente en GPUs de gama media-alta como RTX 4070 SUPER, dado que la medicion del zoo se realizo sobre esa tarjeta.
- Opciones de despliegue: Ultralytics (PyTorch, `best.pt`), exportacion a TensorRT, ONNX y otros formatos soportados por Ultralytics; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput estimados: no disponible para este modelo; la tabla del zoo incluye latencias de otros modelos (YOLO26m 6,31 ms, YOLO26s 2,65 ms, YOLO26n 1,32 ms) en TensorRT bf16, batch 1, red neuronal unicamente y sin NMS, pero no de esta variante "l".

## Comparativa con modelos similares

El autor publica un "VisDrone model zoo" medido con la receta DetectionBench sobre el split de test. Como el modelo de esta ficha usa otra receta, la comparacion es orientativa y no estrictamente equivalente:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| visdrone-yolo26l (esta ficha, otro toolkit) | 37,65 | 21,75 | 51,60 | 40,42 | no disponible |
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no disponible |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Las latencias del zoo se midieron con TensorRT bf16, batch 1, RTX 4070 SUPER, red neuronal unicamente; YOLO a 1280 px y RF-DETR a 640 px; sin NMS en YOLOv8, YOLOv9, YOLO11 y YOLO26. Los guiones indican no medido. No se dispone de datos comparativos equivalentes para el modelo de esta ficha.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial puede requerir cumplir con las obligaciones copyleft de la AGPL, lo que afecta a servicios en red que exponen el modelo.
- Restriccion del conjunto de datos: los autores originales licencian VisDrone bajo CC BY-NC-SA 3.0 (solo uso no comercial en investigacion). El autor advierte que esta restriccion aplica a cualquier modelo entrenado sobre VisDrone, no solo a las imagenes.
- Metricas no verificadas: las cifras de mAP, precision y recall son declaradas por el autor (`verified: false`) y proceden de un toolkit propio no equivalente a DetectionBench, lo que limita la comparabilidad.
- Rendimiento degradado en escenas densas de personas, oclusiones fuertes, desenfoque de movimiento severo, objetos muy pequenos (de pocos pixeles) y escenas nocturnas o con poca luz.
- Riesgo de alucinacion en deteccion: al ser un detector, pueden aparecer detecciones falsas en escenas fuera de dominio, especialmente con objetos pequenos o condiciones adversas.
- Clases con rendimiento bajo: "bicycle" (mAP@50 15,76), "awning-tricycle" (19,34) y "people" (21,58) son las mas debiles; conviene validar el caso de uso antes de utilizar el modelo en produccion.
- No dispone de procesamiento de lenguaje ni de contexto de texto; no aplica a tareas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolo26l
- Toolkit de entrenamiento (VisDrone Dataset Python Toolkit): https://github.com/dronefreak/VisDrone-dataset-python-toolkit
- Conjunto de datos: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Articulo de VisDrone (Vision Meets Drones: A Challenge, IJCV 2021): no disponible como enlace directo en la informacion proporcionada.
