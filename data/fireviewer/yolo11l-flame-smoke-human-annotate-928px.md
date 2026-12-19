# fireviewer/yolo11l-flame-smoke-human-annotate-928px

## Resumen

Fire Viewer · YOLO11L Human Annotate es un detector de objetos basado en YOLO11L (Ultralytics) especializado en la localizacion de llama y humo en imagenes RGB, orientado a la deteccion temprana de incendios forestales. Lo desarrolla el usuario fireviewer y se distribuye como checkpoint `best.pt` bajo licencia AGPL-3.0, con la libreria Ultralytics como dependencia de inferencia.

El modelo resuelve la tarea de deteccion de dos clases (0 = llama, 1 = humo) sobre imagenes de 928 px de lado tras letterbox, entrenado sobre un conjunto pequeno de anotaciones revisadas manualmente. Su relevancia actual reside en que publica una evaluacion reproducible sobre el subconjunto FASDD_CV V9 (13.789 imagenes tras excluir 2.095 IDs con solapamiento conocido), lo que permite compararlo con otros detectores del catalogo FireViewer y medir tanto la recuperacion de cajas como la tasa de disparo sobre imagenes negativas.

Los resultados publicados son modestos: 15,28 % mAP50-95, 40,81 % de recall de cajas a confianza 0,25 / IoU 0,50 y 1.902 de 4.863 imagenes negativas (39,11 %) con al menos una deteccion. El autor lo posiciona explicitamente como herramienta de investigacion offline, no apta para decisiones de emergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11L (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en `best.pt`, evaluado en FP32) |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (formato nativo Ultralytics) |

Datos adicionales del repositorio: ID `fireviewer/yolo11l-flame-smoke-human-annotate-928px`, pipeline `object-detection`, libreria `ultralytics`, tamano del repo 39,9 GB, 2.470 descargas, 0 likes, creado el 14 de noviembre de 2026 y actualizado el 18 de diciembre de 2026. Revision del checkpoint evaluado: `fba01dbc61b00519ccb9bc6ea949f180ddaae770`.

## Arquitectura y entrenamiento

Se trata de un detector YOLO11 en variante grande (L), una arquitectura de deteccion de objetos de una sola etapa con backbone convolucional, cuello de agregacion multiescala y cabeza de prediccion de cajas y clases. La entrada es una imagen RGB redimensionada con el letterbox de Ultralytics a `imgsz=928`; la salida son cajas delimitadoras con dos clases: `0 = flame` y `1 = smoke`.

El entrenamiento se realizo sobre un conjunto pequeno de anotaciones revisadas manualmente, segun indica la model card. No se publican en la informacion disponible el numero de imagenes de entrenamiento, el numero de epocas, la composicion del dataset, la funcion de perdida ni si hubo tecnicas de aumento de datos o regularizacion especificas. Tampoco se documenta el uso de tecnicas como decodificacion especulativa, atencion lineal o destilacion, que no aplican de forma directa a un detector convolucional de este tipo.

La evaluacion publicada el 9 de diciembre de 2026 se realizo con Ultralytics 8.4.210 sobre una NVIDIA L4 en FP32, con NMS class-aware a IoU 0,70, sin aumento de datos, suelo de confianza 0,001 y hasta 300 detecciones por imagen para el calculo de AP nativo. El recall de cajas agrega cajas emparejadas y la metrica de imagenes negativas cuenta imagenes con una o mas detecciones.

## Capacidades

- Deteccion de objetos en imagenes RGB con dos clases: llama (`0`) y humo (`1`).
- Localizacion mediante cajas delimitadoras con puntuacion de confianza por deteccion.
- Inferencia configurable en resolucion (`imgsz=928` en la evaluacion), umbral de confianza (`conf`), IoU de NMS (`iou`), numero maximo de detecciones (`max_det`) y opcion de aumento en test (`augment`).
- Funciona sobre fotografias reales de incendios, como demuestran los ejemplos de inferencia sobre Wedge Fire y KNP Complex (fotografias de dominio publico del U.S. National Park Service).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por ser un detector de objetos puro.
- No dispone de modo de pensamiento (thinking mode), audio ni otras modalidades distintas de la imagen.
- Integracion directa con el ecosistema Ultralytics (`YOLO(weights).predict(...)`) y descarga del checkpoint mediante `huggingface_hub.hf_hub_download`.

## Casos de uso

- Vigilancia forestal offline con camaras fijas: el modelo puede procesar fotogramas RGB de torres de vigilancia o camaras de parques naturales para marcar regiones con llama o humo, y su entrada de 928 px permite detectar columnas de humo a distancia en imagenes de alta resolucion.
- Triaje de archivos fotograficos historicos o de agencias: permite etiquetar automaticamente grandes volumenes de imagenes (por ejemplo, fondos de parques nacionales) para localizar escenas de incendio y priorizar su revision humana, aprovechando que el checkpoint se descarga con una sola llamada a `hf_hub_download`.
- Investigacion sobre deteccion temprana de incendios: sirve como linea base reproducible sobre el subconjunto FASDD_CV V9 filtrado, con metricas publicadas de mAP50-95, recall de cajas y disparo en imagenes negativas, para comparar arquitecturas o estrategias de anotacion.
- Analisis post-incendio y documentacion de eventos: el modelo puede extraer cajas de llama y humo de fotografias de campo para construir inventarios visuales de un evento, con la salvedad de que las cajas y puntuaciones son salidas del modelo y no etiquetas de referencia.
- Filtrado previo en pipelines de vision por computador: al ser un detector ligero de una etapa, puede actuar como primer filtro para descartar imagenes sin indicios de fuego antes de pasar a modelos mas costosos o a revision humana, aunque con la cautela de que el 39,11 % de imagenes negativas del test disparan al menos una deteccion a confianza 0,25.
- Docencia y experimentacion con YOLO11: el repositorio incluye un ejemplo de inferencia completo con `ultralytics==8.4.210`, lo que facilita reproducir la evaluacion y estudiar el efecto de umbrales de confianza y NMS en un caso real de deteccion de incendios.
- Prototipado de sistemas de alerta no criticos: puede integrarse en cuadros de mando o visores internos que muestren detecciones candidatas para que un operador las valide, siempre que no se use para decisiones de emergencia.

## Benchmarks y rendimiento

Evaluacion publicada sobre FASDD_CV V9 test filtrado por solapamientos conocidos: 13.789 imagenes tras excluir 2.095 IDs con solapamiento conocido (puede quedar solapamiento residual). Configuracion: Ultralytics 8.4.210, NVIDIA L4, FP32, NMS class-aware a IoU 0,70, sin aumento, suelo de confianza 0,001 y hasta 300 detecciones por imagen para AP nativo.

| Metrica | Valor |
|---|---|
| mAP50-95 | 15,28 % |
| Recall de cajas (conf. 0,25 / IoU 0,50) | 40,81 % |
| Imagenes negativas con deteccion (conf. 0,25) | 1.902 / 4.863 (39,11 %) |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un detector de objetos) ni comparativas numericas con otros modelos en esta ficha. La model card enlaza a una pagina de comparacion de modelos del catalogo FireViewer, pero los valores concretos de esa comparacion no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. La evaluacion se ejecuto en una NVIDIA L4 en FP32 con entrada de 928 px; el tamano del repo (39,9 GB) incluye artefactos y no refleja el peso del checkpoint `best.pt`.
- GPU recomendadas: NVIDIA L4 es la GPU usada en la evaluacion publicada; por el perfil de un YOLO11L a 928 px, cabria esperar que funcionase tambien en GPUs de gama media-alta (por ejemplo, RTX 4090, A100, H100), aunque no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no disponible. No se documenta si cabe en GPUs consumer concretas ni con que cuantizacion.
- Opciones de despliegue: inferencia mediante la libreria Ultralytics (`ultralytics==8.4.210`) con `YOLO(weights).predict(...)`; descarga del checkpoint con `huggingface_hub`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. No se publican tiempos por imagen ni FPS en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos numericos de modelos comparables del mismo catalogo ni de terceros. La model card enlaza a una pagina de comparacion del catalogo FireViewer, pero sus cifras no se incluyen aqui. Como referencia cualitativa, las alternativas naturales serian otros detectores YOLO (por ejemplo, YOLO11 en variantes S, M o X) entrenados para deteccion de fuego y humo, o detectores de dos etapas tipo Faster R-CNN adaptados a la misma tarea; sin embargo, no hay datos publicados en esta ficha para comparar parametros, contexto (no aplica), rendimiento, licencia y disponibilidad de forma rigurosa.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fire Viewer · YOLO11L Human Annotate | no disponible | no aplica | 15,28 % mAP50-95; 40,81 % recall de cajas; 39,11 % disparo en negativas | AGPL-3.0 | Hugging Face, checkpoint `best.pt` |
| Alternativas YOLO11 (S/M/X) para fuego y humo | no disponible | no aplica | no disponible | no disponible | no disponible |
| Detectores de dos etapas para fuego y humo | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso previsto restrictivo: el autor indica explicitamente que es para investigacion offline y no para decisiones de emergencia. No debe emplearse como sistema de alerta temprana critico ni para activar protocolos de emergencia.
- Riesgo de falsos positivos elevado: el 39,11 % de las imagenes negativas del test (1.902 de 4.863) producen al menos una deteccion a confianza 0,25. El autor advierte de que esta metrica no equivale a una tasa de falsas alarmas de emergencia.
- Recall limitado: 40,81 % de recall de cajas a confianza 0,25 / IoU 0,50 y 15,28 % de mAP50-95, lo que implica que una fraccion importante de llamas y humos visibles no se detecta con los umbrales evaluados.
- Entrenamiento con un conjunto pequeno de anotaciones revisadas manualmente: puede generalizar peor fuera de la distribucion de las imagenes de entrenamiento y del subconjunto FASDD_CV evaluado.
- Solapamiento residual en el test: tras excluir 2.095 IDs con solapamiento conocido, la model card advierte de que puede quedar solapamiento adicional, lo que podria inflar ligeramente las metricas.
- Restricciones de licencia: el repositorio declara AGPL-3.0, con implicaciones copyleft para uso en red y distribucion; ademas, las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen, que deben respetarse por separado.
- Umbral de confianza ilustrativo: el autor senala que el umbral 0,25 usado en los ejemplos no es una recomendacion de despliegue; cada aplicacion debe calibrar `conf`, `iou` y `max_det`.
- Idiomas y texto: al ser un modelo de vision, no procesa texto ni tiene capacidades multilingues; no debe esperarse ningun comportamiento linguistico.
- Sin datos de sesgos: no se documentan sesgos conocidos ni analisis de desempeno por tipo de vegetacion, hora del dia, condiciones meteorologicas o region geografica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11l-flame-smoke-human-annotate-928px
- Checkpoint evaluado (`best.pt`, revision `fba01dbc61b00519ccb9bc6ea949f180ddaae770`): https://huggingface.co/fireviewer/yolo11l-flame-smoke-human-annotate-928px/blob/fba01dbc61b00519ccb9bc6ea949f180ddaae770/best.pt
- Catalogo FireViewer (RESOURCE_INDEX): https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Pagina de comparacion de modelos FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Dataset FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Imagen de ejemplo Wedge Fire (U.S. National Park Service): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen de ejemplo KNP Complex (U.S. National Park Service): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
