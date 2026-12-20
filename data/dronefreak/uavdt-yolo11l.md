# dronefreak/uavdt-yolo11l

## Resumen

`dronefreak/uavdt-yolo11l` es un modelo de deteccion de objetos derivado de Ultralytics YOLO11l (variante grande de la familia YOLO11), afinado especificamente sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark) para detectar vehiculos en imagenes aereas captadas por drones. Lo publica el usuario dronefreak dentro de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluacion denominada DetectionBench. El modelo tiene 25,4 millones de parametros y se distribuye en formato PyTorch (`.pt`) compatible con la libreria Ultralytics, con pesos en safetensors en el repositorio.

El problema que aborda es la deteccion de objetos muy pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen) en escenarios de vigilancia de trafico aereo, donde los vehiculos aparecen a gran distancia y con fuerte desequilibrio de clases: el 94,6 % de las cajas anotadas son coches, frente al 3,1 % de camiones y el 2,3 % de autobuses. Es relevante porque proporciona una referencia reproducible y comparable con otras arquitecturas (YOLOv8, YOLOv9, YOLOv10, YOLO26, RF-DETR) bajo exactamente la misma receta, lo que permite leer los resultados como comparativa relativa entre familias mas que como un detector listo para produccion.

El modelo se evalua a 1024 px con el comando `val` de Ultralytics (confianza 0,001, IoU 0,7) y obtiene un mAP@50 de 28,64 % y un mAP@50-95 de 17,16 % en el split de test. La licencia es AGPL-3.0, heredada de Ultralytics, y el conjunto de datos UAVDT se distribuye solo para fines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11l (detector de objetos de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 25.375.129 (25,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en `.pt` y safetensors; no se documentan recetas de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase son `car`, `truck`, `bus`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors |
| Carga computacional | 224,3 GFLOPs a 1024 px |
| Tarea | object-detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de afinado | dronefreak/UAVDT |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 199 descargas, 0 likes |

## Arquitectura y entrenamiento

YOLO11l es un detector de objetos de una etapa de la familia YOLO11 de Ultralytics, con backbone y cuello convolucionales y cabeza de deteccion densa. El modelo parte de los pesos preentrenados de `Ultralytics/YOLO11` y se afina sobre UAVDT con la receta de DetectionBench. No se documenta en la informacion disponible si la arquitectura incorpora innovaciones especificas de atencion o modulos concretos mas alla de los propios de YOLO11.

El afinado se realizo durante 30 epocas con parada temprana en la epoca 10 (paciencia 8), tamano de lote 16, resolucion de entrada de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. El conjunto UAVDT contiene aproximadamente 40,7 mil imagenes etiquetadas procedentes de 50 secuencias de video, con fotogramas consecutivos altamente correlacionados; las 50 secuencias solo de seguimiento (sin etiquetas de deteccion) quedan excluidas. El split de validacion se separa por secuencia (no por fotograma) para evitar fuga de informacion, aunque la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes. La densidad de instancias por imagen difiere entre splits: 15,7 en entrenamiento, 28,0 en validacion y 22,7 en test.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas por drones (UAV) en las clases `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos en regimen de baja relacion senal-ruido visual (caja mediana de 0,14 % del area de imagen).
- Inferencia sobre imagenes individuales y, por extension de Ultralytics, sobre flujos de video o lotes de imagenes.
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`) y con `huggingface_hub` para descarga de pesos.
- Salida estandar de deteccion: cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni de capacidades de audio o vision multimodal mas alla de la deteccion.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo puede procesar fotogramas de video captados por UAV en tiempo real para localizar vehiculos en carretera, aprovechando su entrenamiento especifico sobre imagenes aereas de UAVDT y su resolucion de trabajo de 1024 px.
- Analisis retrospectivo de grabaciones de dron: permite anotar automaticamente secuencias de video ya grabadas para estudios de flujo vehicular, conteo aproximado de coches y localizacion de puntos de congestion, aunque con la advertencia de que la precision en camiones y autobuses es muy baja.
- Linea base de investigacion en deteccion de objetos pequenos: sirve como referencia reproducible frente a otras arquitecturas del zoo de DetectionBench (YOLOv8, YOLOv9, YOLOv10, YOLO26, RF-DETR) bajo la misma receta, util para comparar familias en un regimen de objetos diminutos.
- Prototipado de sistemas de conteo de vehiculos en imagenes aereas: con la clase `car` alcanzando un mAP@50 de 69,98 %, el modelo puede emplearse para contar coches en imagenes de carretera captadas desde dron en escenarios controlados.
- Deteccion de vehiculos en imagenes de satelite o teledeteccion de baja altitud: aunque entrenado con UAVDT, el modelo puede evaluarse como punto de partida para tareas de deteccion aerea en dominios cercanos, siempre que se valide previamente el rendimiento en el dominio objetivo.
- Evaluacion comparativa de recetas de entrenamiento: al compartir receta y evaluacion con el resto del zoo, permite estudiar el efecto de variaciones de arquitectura o hiperparametros en un conjunto de datos con desequilibrio de clases severo.
- Docencia y experimentacion en vision por computador: por su tamano moderado (25,4 M de parametros) y su integracion con Ultralytics, es adecuado para practicas de afinado de detectores y analisis de metricas por clase.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px, con `val` de Ultralytics (confianza 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1. Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 28,64 % |
| mAP@50-95 | 17,16 % |
| Precision | 34,75 % |
| Recall | 34,02 % |
| Parametros | 25,4 M |
| FLOPs | 224,3 GFLOPs a 1024 px |

Resultados por clase del modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 69,98 % | 40,06 % |
| truck | 8,86 % | 6,16 % |
| bus | 7,08 % | 5,28 % |

Comparativa dentro del zoo de UAVDT (misma receta y mismo split de test; se muestran los modelos mas relevantes):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l (este modelo) | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 25,4 M de parametros y pesos en punto flotante de 32 bits, el modelo ocupa aproximadamente 100 MB en memoria, por lo que la VRAM necesaria depende sobre todo de la resolucion de entrada (1024 px) y del tamano de lote.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del modelo y la carga computacional (224,3 GFLOPs a 1024 px), es razonable esperar que funcione en GPU de gama media y alta, pero no hay datos oficiales que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el modelo es lo bastante pequeno para caber en GPU de consumo, pero no se aportan mediciones.
- Opciones de despliegue: la via documentada es Ultralytics (`YOLO(...).predict(...)`) con pesos `best.pt` descargados de Hugging Face. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo de UAVDT (misma receta, mismo split de test). Los datos de precision y recall siguen la convencion de mejor F1 de cada framework.

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO11l (este modelo) | 25,4 M | no aplica | 28,64 | 17,16 | AGPL-3.0 | Hugging Face, 199 descargas |
| YOLO11m | no disponible | no aplica | 30,47 | 17,71 | AGPL-3.0 (familia YOLO11) | en el mismo zoo |
| YOLO11x | no disponible | no aplica | 31,05 | 18,31 | AGPL-3.0 (familia YOLO11) | en el mismo zoo |
| YOLO26m | no disponible | no aplica | 33,43 | 19,56 | no disponible | en el mismo zoo |
| RF-DETR Medium | no disponible | no aplica | 33,28 | 20,54 | no disponible | en el mismo zoo |

En terminos de mAP@50, este YOLO11l queda por debajo de YOLO11m (30,47), YOLO11x (31,05), YOLO26m (33,43) y RF-DETR Medium (33,28), y solo ligeramente por encima de YOLO11n (28,56) y YOLOv9e (28,1). En mAP@50-95 (17,16) empata con YOLO11s y queda por debajo de YOLO11m (17,71) y de las variantes RF-DETR (20,21-20,54). La precision y el recall de este modelo (34,75 y 34,02) son inferiores a los de RF-DETR (73,03 y 70,03 en Medium) y a los de YOLO26m (38,14 y 39,84).

## Limitaciones y advertencias

- Desequilibrio de clases severo: `car` concentra el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son clases raras. El rendimiento en las clases minoritarias es muy bajo (mAP@50 de 8,86 % en truck y 7,08 % en bus) y se mide sobre pocos ejemplos.
- Objetos muy pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen (media 0,26 %), un regimen dificil en el que todas las arquitecturas obtienen mAP bajos. Los numeros deben leerse como comparativa relativa entre modelos, no como calidad de produccion.
- Fotogramas altamente correlacionados: las aproximadamente 40,7 mil imagenes etiquetadas provienen de 50 secuencias de video, por lo que la diversidad efectiva es mucho menor de lo que sugiere el recuento.
- Densidad distinta por split: 15,7 instancias por imagen en entrenamiento, 28,0 en validacion y 22,7 en test, porque los splits contienen secuencias diferentes; las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que el conjunto de datos no se replica en el repositorio y debe obtenerse de la fuente oficial comprobando sus terminos antes de cualquier uso mas alla de la investigacion.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo y los pesos derivados; el uso comercial puede estar restringido segun el contexto de despliegue y debe revisarse con atencion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el detector puede producir falsos positivos y falsos negativos, especialmente en las clases minoritarias y en objetos diminutos.
- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false`, es decir, son declaraciones del autor.
- No se documentan cuantizaciones, latencias ni requisitos de hardware en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11l
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Articulo arXiv referenciado en las etiquetas: https://arxiv.org/abs/2410.17725
- Demo (video de detecciones): https://huggingface.co/dronefreak/uavdt-yolo11l/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolo11l/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolo11l/resolve/main/confusion_matrix_normalized.png
