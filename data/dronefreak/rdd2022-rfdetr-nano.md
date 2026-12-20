# dronefreak/rdd2022-rfdetr-nano

## Resumen

rdd2022-rfdetr-nano es un modelo de deteccion de objetos especializado en danos en la carretera (grietas longitudinales, grietas transversales, grietas de cocodrilo y baches), obtenido mediante fine-tuning de Roboflow/rf-detr-nano sobre el dataset RDD2022. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa una familia de detectores entrenados con la misma receta y evaluados sobre el mismo split.

El modelo resuelve la deteccion automatica de deterioro del firme en imagenes de carretera capturadas con smartphone, camara de salpicadero o dron, un caso de uso habitual en inspeccion de infraestructuras y conduccion autonoma. Se distribuye con licencia Apache 2.0, tiene 30,5 millones de parametros y se ejecuta a 384 px de resolucion de entrada, lo que lo situa en la gama de detectores en tiempo real ligeros.

Su relevancia actual radica en que ofrece una alternativa de arquitectura transformer (RF-DETR, basada en DINOv2) a las familias YOLO tradicionales, con resultados competitivos frente a YOLOv8n y YOLOv8s en el mismo split de evaluacion, y con un flujo de uso sencillo a traves de la libreria rfdetr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) Nano, con backbone DINOv2 |
| Parametros totales | 30,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (.pth); el repo incluye safetensors segun los tags |
| Tarea | Deteccion de objetos (object-detection) |
| Resolucion de entrada | 384 px |
| Libreria | rfdetr |
| Tamano del repo | 0,2 GB |
| Modelo base | Roboflow/rf-detr-nano |
| Dataset de entrenamiento | dronefreak/RDD2022 (RDD2022 Road Damage) |
| Clases | longitudinal_crack, transverse_crack, alligator_crack, pothole |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en transformer (DETR) disenado para inferencia en tiempo real, publicado por Roboflow y presentado en ICLR 2026. La variante Nano emplea un backbone DINOv2 y 30,5 millones de parametros. El modelo aqui descrito es un fine-tuning de esa variante base sobre el dataset RDD2022, que contiene imagenes de carretera de seis paises capturadas con distintos dispositivos.

El entrenamiento se realizo con DetectionBench durante 50 epocas (detenido en la epoca 35 por early stopping, paciencia 10), batch de 7, resolucion de 384 px, optimizador AdamW con learning rate 0,0001 y semilla 42. La taxonomia se redujo a cuatro clases: se descarto el quinto grupo "other" del dataset original (grietas en bloque, reparaciones y codigos especificos de pais, unos 6.500 bounding boxes) para alinearse con las cuatro clases que puntua el reto CRDDC2022.

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache.
- Inferencia a 384 px de resolucion, adecuada para despliegue en tiempo real o casi real.
- Salida de bounding boxes con puntuacion de confianza, con umbral configurable en la llamada a predict (por ejemplo, threshold=0.25).
- Integracion directa con la libreria rfdetr y descarga de pesos desde Hugging Face con huggingface_hub.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision multimodal generativa ni audio.

## Casos de uso

- Inspeccion automatizada de firmes: procesar lotes de imagenes de carretera para localizar y clasificar grietas y baches, priorizando las zonas que requieren reparacion. El modelo esta entrenado especificamente sobre RDD2022, por lo que la taxonomia coincide con la usada en evaluacion de deterioro.
- Sistemas embarcados en vehiculos o drones: con 30,5 M de parametros y entrada de 384 px, el modelo es viable en hardware de borde para deteccion en tiempo real durante la conduccion o el vuelo.
- Monitorizacion continua de infraestructura: integrar el detector en un pipeline que reciba imagenes de camaras de salpicadero o drones y genere alertas cuando la confianza supera un umbral.
- Analisis de mantenimiento predictivo: agregar detecciones por tramo de via para estimar densidad de danos y planificar intervenciones.
- Investigacion en vision por computador: servir como baseline reproducible (receta y split fijos de DetectionBench) para comparar arquitecturas DETR frente a YOLO en deteccion de danos.
- Prototipado rapido con rfdetr: el codigo de inicio requiere pocas lineas (descarga del checkpoint y llamada a predict), lo que facilita pruebas de concepto en entornos de investigacion.
- Generacion de datasets etiquetados: usar las detecciones como preetiquetado para acelerar la anotacion manual en nuevos paises o campanas de captura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split de test, 384 px, metrica Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). No verificados.

| Metrica | Valor |
|---|---|
| mAP@50 | 60,85 |
| mAP@50-95 | 33,22 |
| Precision | 65,49 |
| Recall | 54,3 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 51,24 | 26,12 |
| transverse_crack | 55,01 | 26,95 |
| alligator_crack | 64,45 | 34,2 |
| pothole | 72,71 | 45,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 30,5 M de parametros y entrada de 384 px, el modelo es ligero, pero no se han publicado cifras de VRAM.
- GPU recomendadas: no disponible. Por tamano, es apto para GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo (30,5 M de parametros), pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: libreria rfdetr (flujo oficial mostrado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa dentro del mismo zoo de DetectionBench sobre RDD2022 (test split, 384 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 |
| RF-DETR Nano (este modelo) | 60,85 | 33,22 | 65,49 | 54,3 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 |

RF-DETR Nano supera a YOLOv8n en mAP@50 y mAP@50-95 y se queda ligeramente por debajo de YOLOv8s y YOLO26s/m, con un recall algo inferior. Las cifras solo son comparables entre los modelos listados en este zoo.

## Limitaciones y advertencias

- No comparable con el leaderboard oficial de CRDDC2022: el conjunto de test del reto no tiene etiquetas publicas; el split "test" aqui es un 15% reservado de las imagenes etiquetadas publicamente (split 70/15/15) mezclado entre paises.
- Desequilibrio de clases: longitudinal_crack es la clase mas frecuente (44,0%), mientras que pothole (18,1%) y alligator_crack (17,9%) son las mas raras; la precision por clase varia notablemente.
- Taxonomia de cuatro clases: se descarto el grupo "other" del dataset original (unos 6.500 boxes de grietas en bloque, reparaciones y codigos por pais), por lo que esos tipos de dano no se detectan.
- Objetivos dispersos y finos: cerca de un tercio de las imagenes no contienen dano dentro de la taxonomia, con 1,5 boxes por imagen de media; las grietas son estructuras finas que se pierden al reducir imagenes grandes (algunas de mas de 4.000 px de ancho) a la entrada del modelo.
- Mezcla desigual de paises y dispositivos: imagenes de seis paises y varios sistemas de captura (smartphone, camara de salpicadero, dron) en proporciones muy distintas; el rendimiento puede variar por pais y la generalizacion a regiones o convenciones no vistas no esta probada.
- Datos con share-alike: las imagenes de RDD2022 son CC BY-SA 4.0, con obligaciones de atribucion y comparticion que deben revisarse en la dataset card.
- Licencia del modelo Apache 2.0, pero el uso comercial debe respetar tambien las condiciones de la licencia de los datos de entrenamiento.
- Riesgo de alucinacion en deteccion: el modelo puede producir detecciones falsas o perder grietas finas; conviene calibrar el umbral de confianza segun el escenario.
- Metricas no verificadas: los resultados del model-index estan marcados como no verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-nano
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Paper RDD2022: https://arxiv.org/abs/2209.08538
- Paper RF-DETR: https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
