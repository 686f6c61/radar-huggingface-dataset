# dronefreak/visdrone-yolo11x

## Resumen

`dronefreak/visdrone-yolo11x` es un modelo de deteccion de objetos en imagenes aereas obtenido mediante fine-tuning del detector Ultralytics YOLO11x (variante extra-large) sobre el conjunto de datos VisDrone2019-DET, una coleccion de imagenes capturadas desde drones en entornos urbanos y rurales. Lo publica el usuario de Hugging Face `dronefreak` (Saumya Kumaar Saksena), autor tambien del kit de herramientas `VisDrone-dataset-python-toolkit` con el que se entrenó y evaluó el modelo.

El modelo resuelve la tarea de localizar y clasificar diez categorias habituales en vigilancia y fotogrametria aerea (peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, triciclos con toldo, autobuses y motocicletas) en escenarios con objetos pequenos, alta densidad y perspectivas cenitales u oblicuas. Su relevancia practica radica en que ofrece una linea base afinada especificamente para dominio aereo, con pesos listos para usar via Ultralytics, 57 millones de parametros y un rendimiento declarado de 38,44 de mAP@50 en el split de test.

Arquitectura: detector convolutional de la familia YOLO11 (backbone CSP + cuello PAN-FPN + cabeza anchor-free con asignacion TAL), sin mecanismos de atencion tipo transformer ni componente multimodal. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (detector convolutional anchor-free de Ultralytics) |
| Parametros totales | 56.979.985 (57,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, 1280 px en la evaluacion de latencia) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en `best.pt`; admiten exportacion a TensorRT, ONNX y otros formatos via Ultralytics) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 (y, segun el autor, restricciones adicionales derivadas de la licencia CC BY-NC-SA 3.0 del dataset VisDrone) |
| Formato de pesos | PyTorch (`best.pt`) con pesos en safetensors; tamano del repositorio 0,3 GB |
| Carga computacional | 196,0 GFLOPs (segun la model card) |
| Tarea | object-detection |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

YOLO11x es la variante de mayor capacidad de la familia YOLO11 de Ultralytics. Se trata de un detector de una sola etapa, completamente convolucional, con backbone basado en bloques C3k2 y atencion espacial ligera, cuello de agregacion multi-escala y cabeza de deteccion anchor-free que asigna objetivos mediante Task-Aligned Assigner. El modelo base `Ultralytics/YOLO11` se ha afinado sobre `Voxel51/VisDrone2019-DET` durante 300 epocas.

El entrenamiento se realizo con el `VisDrone Dataset Python Toolkit` del propio autor, no con la receta DetectionBench empleada en el resto de la tabla comparativa de la model card, por lo que el autor advierte explicitamente de que los resultados no son directamente comparables con los modelos del zoo que aparecen en su documentacion. No se detallan en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset, el esquema de aumento de datos ni si se emplearon tecnicas de refinamiento posteriores como reentrenamiento con hard negatives o pseudoetiquetado.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron en 10 clases: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por instancia, apta para pipelines de conteo, seguimiento y analitica de trafico.
- Inferencia en imagen individual o por lotes mediante la API `model.predict` de Ultralytics, con umbral de confianza configurable (`conf=0.25` en el ejemplo de la model card).
- Exportacion a formatos de despliegue optimizados (TensorRT, ONNX, etc.) a traves de Ultralytics, incluyendo precision bf16 segun la model card.
- Capacidad de procesar escenas con objetos muy pequenos y multiples escalas, propio del dominio VisDrone.
- No soporta tool calling, razonamiento multi-paso, agentes, vision-lenguaje, audio ni generacion de texto: es un detector puro.

## Casos de uso

- Vigilancia urbana con drones: deteccion en tiempo real de peatones, vehiculos y motocicletas sobre flujos de video capturados por UAV, aprovechando el entrenamiento especifico en perspectiva aerea para reducir falsos positivos frente a detectores genericos entrenados en COCO.
- Analisis de trafico y aforo: conteo de vehiculos por clase (`car`, `bus`, `truck`, `van`) en imagenes o secuencias aereas para estudios de movilidad, con la `car` como clase mas fiable (mAP@50 de 76,98).
- Gestion de aparcamientos y ocupacion: deteccion de coches y motos en imagenes fijas o periodicas tomadas desde dron para estimar ocupacion de superficies.
- Seguridad y respuesta ante emergencias: localizacion de `people` y `pedestrian` en zonas de catastrofe o concentraciones, como primera capa de triaje asistido por imagen.
- Agricultura e inspeccion de infraestructuras: deteccion de vehiculos y personas en parcelas, obras o corredores de carretera para inventario y control de accesos.
- Investigacion en vision aerea: linea base afinada para comparar tecnicas de deteccion de objetos pequenos sobre VisDrone, con pesos y toolkit disponibles para reproducir la evaluacion.
- Integracion en plataformas de analitica de video: exportacion a TensorRT para servir el modelo en GPUs de borde o en servidores con latencias del orden de milisegundos (la model card reporta 6,14 ms para YOLO11m en RTX 4070 SUPER con bf16, aunque no se da la cifra exacta de la variante x).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de test de VisDrone-DET, evaluados con el VisDrone Dataset Python Toolkit:

| Metrica | Valor |
|---|---:|
| mAP@50 | 38,44 |
| mAP@50-95 | 22,60 |
| Precision | 52,41 |
| Recall | 41,43 |
| Parametros | 57,0 M |
| FLOPs | 196,0 G |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 35,06 | 14,49 |
| people | 19,25 | 6,69 |
| bicycle | 15,96 | 6,97 |
| car | 76,98 | 49,82 |
| van | 42,72 | 29,16 |
| truck | 48,57 | 32,27 |
| tricycle | 26,03 | 14,31 |
| awning-tricycle | 21,08 | 12,66 |
| bus | 60,59 | 43,60 |
| motor | 38,15 | 15,98 |

Zoo comparativo publicado por el autor (receta DetectionBench, split de test; no directamente comparable con el modelo afinado segun el propio autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |

Condiciones de latencia indicaas: TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1280 px y RF-DETR a 640 px; NMS no incluido en YOLOv8, YOLOv9, YOLO11 y YOLO26.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 57 M de parametros, en FP32 los pesos ocupan unos 228 MB; en FP16/BF16 unos 114 MB; en INT8 unos 57 MB. A ello hay que sumar activaciones; con un detector de esta tamano y entrada de 1280 px, el consumo realista se situa en el rango de 1 a 3 GB en FP16, aunque no hay cifra oficial.
- GPU recomendadas: el autor reporta latencias con una RTX 4070 SUPER; para servir en produccion son adecuadas GPUs consumer de gama alta (RTX 4070/4080/4090) y GPUs de datacenter como A100, L40S o H100, con margen sobrado dado el tamano del modelo.
- Cabe en GPU consumer: si; cualquier GPU con al menos 4 GB de VRAM puede ejecutar inferencia en FP16.
- Opciones de despliegue: Ultralytics Python API, exportacion a TensorRT con bf16 (cifras publicadas por el autor), ONNX Runtime y otros backends soportados por Ultralytics. Despliegue en CPU posible mediante exportacion y ejecucion con ONNX Runtime.
- Latencia y throughput: la informacion disponible solo incluye latencias del zoo comparable (YOLO11m 6,14 ms, YOLO11s 2,49 ms en RTX 4070 SUPER, TensorRT bf16, batch 1, red sin NMS). No se proporciona la latencia especifica de YOLO11x en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mAP@50 / mAP@50-95 en VisDrone) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visdrone-yolo11x (este) | 57,0 M | no aplica | 38,44 / 22,60 (test, toolkit) | AGPL-3.0 + restriccion dataset | Hugging Face, 0,3 GB |
| YOLO11m (zoo DetectionBench) | no indicado | no aplica | 48,03 / 28,56 | AGPL-3.0 | repo del autor |
| YOLO11s (zoo DetectionBench) | no indicado | no aplica | 43,64 / 25,88 | AGPL-3.0 | repo del autor |
| RF-DETR Medium (zoo DetectionBench) | no indicado | no aplica | 39,62 / 21,99 | no disponible | repo del autor |

Nota: el autor advierte de que su YOLO11x afinado usa el VisDrone Dataset Python Toolkit y no la receta DetectionBench, por lo que su mAP no es directamente comparable con las filas del zoo. A igualdad de receta, los modelos de la familia m (YOLO11m, YOLO26m, YOLOv9m) superan en mAP@50 a la cifra reportada para esta variante x.

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a liberar el codigo que la integre si se distribuye o se ofrece como servicio en red; revisar antes de uso comercial cerrado.
- Restriccion adicional del dataset: el autor senala que VisDrone se distribuye bajo CC BY-NC-SA 3.0, de uso no comercial y solo para investigacion, y que esa restriccion alcanza a cualquier modelo entrenado con el.
- Advertencia explicita del autor sobre degradacion del rendimiento en: multitudes extremadamente densas, oclusiones severas, desenfoque de movimiento intenso, objetos muy pequenos (de pocos pixeles) y escenarios nocturnos o con baja iluminacion.
- Rendimiento muy desigual por clase: `car` y `bus` son fiables (76,98 y 60,59 de mAP@50), mientras que `people`, `bicycle` y `awning-tricycle` quedan por debajo de 22, lo que limita su uso en analitica de peatones y ciclistas.
- Ausencia de resultados verificados: todas las metricas del model-index figuran con `verified: false`; se basan en la evaluacion declarada por el autor con su propio toolkit.
- No soporta texto, dialogos ni tareas multimodales; cualquier flujo de razonamiento o tool calling requiere emparejarlo con otro modelo.
- No se documenta el esquema de entrenamiento (augmentation, hiperparametros, resolucion de entrenamiento, composicion del split); la reproducibilidad depende del toolkit publicado.
- Sin informacion sobre sesgos demograficos ni geograficos; VisDrone esta capturado en China y otras localizaciones asiaticas, por lo que el rendimiento en entornos europeos no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolo11x
- Repositorio del toolkit de entrenamiento y evaluacion: https://github.com/dronefreak/VisDrone-dataset-python-toolkit
- Dataset VisDrone2019-DET en el Hub: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper de VisDrone (Zhu et al., IJCV 2021): https://arxiv.org/abs/1804.07437
