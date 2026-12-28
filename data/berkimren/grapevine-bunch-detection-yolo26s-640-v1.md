# berkimren/grapevine-bunch-detection-yolo26s-640-v1

## Resumen

`grapevine-bunch-detection-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, ajustado para localizar racimos de uva en fotografias de vinedo. Lo publica el usuario `berkimren` en Hugging Face como checkpoint de una sola clase (`grape_bunch`) entrenado a 640 px de resolucion.

El modelo parte de pesos preentrenados en COCO y se entrena durante hasta 100 epocas sobre un conjunto derivado de 903 fotografias originales tomadas con movil (540x720 px), con 1.051 cajas etiquetadas. La relevancia practica es directa: ofrece un detector ligero y desplegable en GPU de consumo para tareas de viticultura, como conteo de racimos o estimacion de carga en parcela.

La ficha tecnica es escasa: no se detallan parametros, contexto ni idiomas porque no aplica en un detector, y los unicos datos de rendimiento son los declarados por el autor en la model card, con `mAP@50` de 0,97234 y `mAP@50-95` de 0,82224 sobre el split de validacion del propio conjunto. La licencia AGPL-3.0 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint `best.pt` en PyTorch; compatible con exportacion a ONNX/TensorRT via Ultralytics, no documentada por el autor) |
| Idiomas soportados | no disponible (no aplica: deteccion visual) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento en CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Resolucion de entrada | 640 px |
| Clases | 1 (`grape_bunch`) |
| Libreria | Ultralytics |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26S, variante pequena de la familia YOLO26 de Ultralytics, entrenado desde pesos preentrenados en COCO. El entrenamiento se realiza a 640 px durante un maximo de 100 epocas en una unica GPU, sobre la plataforma EVREN (`evren.ssyz.org.tr`).

El conjunto de datos proviene del dataset `berkimren/grapevine-bunch-detection-yolo`, derivado a su vez del Grapevine Bunch Detection Dataset de Isabel Pinheiro (Zenodo, DOI 10.5281/zenodo.7717055). De las 10.010 imagenes originales se descartan las versiones aumentadas y se conservan 903 fotografias de movil (540x720 px) con 1.051 cajas. Como las fotos consecutivas similares podian caer en splits distintos, el autor rehizo la particion en 57 bloques por instante de captura, con 650 imagenes de entrenamiento, 130 de validacion y 123 de prueba. La model card advierte de que algunos racimos en el fondo no estan etiquetados, lo que introduce ruido en las metricas.

## Capacidades

- Deteccion de objetos de una sola clase: localiza racimos de uva en imagenes de vinedo y devuelve cajas delimitadoras con puntuacion de confianza.
- Inferencia sobre imagenes a 640 px, coincidiendo con la resolucion de entrenamiento.
- Integracion nativa con la libreria Ultralytics (`YOLO(...).predict(...)`), incluyendo utilidades de visualizacion.
- Exportacion a otros formatos de despliegue a traves de Ultralytics (no documentada por el autor).
- No soporta generacion de texto, razonamiento, codigo ni tool calling: es exclusivamente un modelo de vision.
- No dispone de modo de pensamiento, vision de lenguaje ni capacidades multimodales mas alla de la deteccion.

## Casos de uso

- Conteo de racimos en parcela: ejecutar el detector sobre fotos de campo tomadas con movil para estimar el numero de racimos por cepa o por fila, con cajas a 640 px y una precision declarada del 93,1 %.
- Estimacion de carga y planificacion de vendimia: procesar lotes de imagenes de un vinedo concreto para priorizar parcelas con mayor densidad de racimos antes de la recoleccion.
- Integracion en aplicaciones moviles de viticultura: el modelo YOLO26S es lo bastante pequeno para ejecutarse en dispositivos con GPU limitada o mediante exportacion a formatos ligeros, ofreciendo deteccion en campo sin conexion.
- Automatizacion de inventario en bodegas: aplicar el detector a fotografias de cajas o remolques para contar racimos visibles y registrar entradas de forma semiautomatica.
- Etiquetado asistido de nuevos datasets: usar las predicciones como preetiquetado en herramientas de anotacion, reduciendo el trabajo manual antes de reentrenar con datos propios.
- Monitorizacion de parcelas con drones o camaras fijas: procesar secuencias de imagenes para seguir la evolucion del cultivo, siempre que la resolucion y el angulo se aproximen a los del conjunto de entrenamiento.
- Control de calidad en lineas de seleccion: combinado con una camara fija, detectar presencia y posicion de racimos en una cinta transportadora para activar actuadores de clasificacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (validacion sobre `berkimren/grapevine-bunch-detection-yolo`, verificacion `false` en el model-index):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,97234 (97,2 %) |
| box mAP@50-95 | 0,82224 (82,2 %) |
| Precision (clase `grape_bunch`) | 93,1 % |
| Recall (clase `grape_bunch`) | 93,5 % |
| AP@50 (clase `grape_bunch`) | 97,2 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explicitamente; por tratarse de una variante S de YOLO26 a 640 px, el consumo es reducido y cabe con holgura en GPU de consumo, aunque el autor no publica mediciones.
- GPU recomendadas: el entrenamiento se realizo en una unica GPU no especificada en la plataforma EVREN. Para inferencia, cualquier GPU moderna con CUDA es adecuada; no hay recomendaciones oficiales.
- GPU de consumo: si cabe en GPU de consumo; la model card no detalla modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: Ultralytics (Python), con exportacion potencial a ONNX, TensorRT u otros formatos soportados por la libreria, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como referencia de categoria, los detectores de la familia YOLO (YOLOv8, YOLO11) de Ultralytics a escala S y 640 px ocupan un rango similar, pero no hay datos en esta ficha para comparar metricas ni requisitos.

| Modelo | Tarea | Clases | Licencia | Datos publicados |
|---|---|---|---|---|
| grapevine-bunch-detection-yolo26s-640-v1 | Deteccion de racimos | 1 | AGPL-3.0 | mAP@50 97,2 %, mAP@50-95 82,2 % |
| YOLO26S base (COCO) | Deteccion general | 80 | AGPL-3.0 | no disponible en esta ficha |
| YOLOv8S | Deteccion general | 80 | AGPL-3.0 | no disponible en esta ficha |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics, segun indica la propia model card. Los datos de entrenamiento son CC BY 4.0 y exigen citar a Isabel Pinheiro (2023), DOI 10.5281/zenodo.7717055.
- Conjunto de datos muy pequeno (903 imagenes originales, 1.051 cajas) y procedente de fotos de movil a 540x720 px; el rendimiento puede degradarse con camaras, angulos, iluminacion o variedades distintas.
- Hay racimos en el fondo sin etiquetar, lo que puede provocar falsos negativos y sesgar la evaluacion.
- El split se rehizo manualmente por bloques de captura; las metricas declaradas no estan verificadas por un tercero.
- No hay informacion sobre sesgos por variedad de uva, region o condiciones de iluminacion.
- Al ser un detector de vision, no ofrece explicabilidad textual ni contexto; hay riesgo de detecciones espurias en imagenes con hojas o frutos de aspecto similar.
- No se documentan requisitos de hardware, latencia ni formatos de exportacion probados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/berkimren/grapevine-bunch-detection-yolo26s-640-v1)
- [Dataset de entrenamiento](https://huggingface.co/datasets/berkimren/grapevine-bunch-detection-yolo)
- [Dataset original en Zenodo (DOI)](https://doi.org/10.5281/zenodo.7717055)
- [Pagina del modelo en la plataforma EVREN](https://evren.ssyz.org.tr/models/u9f8927a84422/bagda-uzum-salkimi-tespiti-yolo26s)
