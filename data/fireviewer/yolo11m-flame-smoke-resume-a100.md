# fireviewer/yolo11m-flame-smoke-resume-a100

## Resumen

YOLO11m-flame-smoke-resume-a100 es un detector de objetos basado en la arquitectura YOLO11 en su variante media (m), ajustado para la deteccion de llama y humo en imagenes RGB. Lo desarrolla el proyecto FireViewer, un repositorio orientado a la deteccion temprana de incendios forestales, y se distribuye a traves de Hugging Face con la libreria Ultralytics. El modelo parte de un checkpoint historico de FireViewer y se ha reentrenado sobre el dataset `fireviewer_fire_smoke_flame_v3_native`, con el sufijo A100 indicando la GPU empleada en el entrenamiento (aunque la evaluacion publicada se ejecuto sobre una NVIDIA L4).

El modelo resuelve un problema acotado pero critico: localizar visualmente llamas y columnas de humo en fotografias y devolver etiquetas de clase (`0 = flame`, `1 = smoke`), puntuaciones de confianza y cajas delimitadoras en coordenadas de pixel de la imagen original. No es un modelo de lenguaje ni un sistema multimodal general; es un detector puro de vision por computador pensado para revision offline, investigacion y evaluacion comparativa de imagenes autorizadas.

Su relevancia actual radica en la publicacion de una evaluacion rigurosa sobre el conjunto de test FASDD_CV filtrado (13.789 imagenes, 16.787 cajas de llama/humo y 4.863 imagenes negativas), con metricas de mAP50-95 del 47,03 % y un analisis explicito de falsos positivos sobre imagenes negativas (7,38 %). Esa transparencia metodologica, poco habitual en detectores de incendios, lo convierte en una referencia util para comparar sistemas de deteccion temprana de fuego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 variante media (deteccion de objetos, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, FP32 en evaluacion) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |
| Entrada | Imagen RGB, letterbox Ultralytics, `imgsz=928` |
| Clases de salida | `0 = flame`, `1 = smoke` |
| Tamano del repositorio | 3,2 GB |
| Version de Ultralytics evaluada | 8.4.210 |
| Revision fijada del checkpoint | `62a7114bd6db0438801c222821abe723cf1d434f` |
| SHA-256 de los pesos | `5a05cac7469e56673962ba43296c51dad7a27322afb23579bc8bf70c1cd31a5c` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante media, una red neuronal convolucional de deteccion de objetos en una sola etapa. La entrada se procesa con el preprocesado letterbox estandar de Ultralytics a una resolucion de 928 px, superior a la resolucion por defecto de YOLO11 (640 px), lo que favorece la deteccion de objetos pequenos como llamas distantes o penachos de humo tenues. La salida se postprocesa con NMS consciente de clase con IoU de 0,70 y un maximo de 300 detecciones.

El entrenamiento parte de un checkpoint historico de FireViewer y se reentrena sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. El autor indica que el checkpoint retenido se comparte byte a byte con la continuacion aumentada archivada en la model card original. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector de vision). La validacion original del checkpoint reporta precision 67,93 %, recall 63,36 %, mAP50 66,10 % y mAP50-95 39,18 %, valores que el autor advierte que no son resultados del test FASDD_CV.

## Capacidades

- Deteccion de llama y humo en imagenes RGB con etiquetas de clase, confianza y cajas delimitadoras en coordenadas de pixel.
- Deteccion de multiples instancias por imagen (hasta 300 detecciones con `max_det=300`).
- Funcionamiento a resolucion de entrada de 928 px, adecuado para objetos pequenos o distantes.
- Postprocesado con NMS consciente de clase (IoU 0,70) para separar solapamientos entre llama y humo.
- Inferencia sin aumento (`augment=False`) reproducible con la version fijada de Ultralytics 8.4.210.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de vision puro.

## Casos de uso

- Revision offline de imagenes de camaras de vigilancia forestal: el modelo procesa lotes de capturas a 928 px y devuelve cajas de llama/humo para que un operador priorice la revision manual, sin depender de alertas en tiempo real.
- Evaluacion comparativa de detectores de incendios: sirve como referencia reproducible (revision fijada, SHA-256 y version de Ultralytics) para comparar mAP50-95 y tasas de falsos positivos frente a otros modelos sobre el test FASDD_CV filtrado.
- Investigacion academica sobre deteccion temprana de fuego: el analisis explicito de imagenes negativas (359 de 4.863 con al menos una deteccion a confianza 0,25) permite estudiar el equilibrio entre recall y falsas alarmas.
- Anotacion asistida y curado de datasets: las detecciones a confianza baja (0,001 en validacion) pueden usarse como propuestas para preetiquetar nuevas imagenes antes de la revision humana.
- Auditoria post-incendio: analisis de imagenes historicas de una zona para localizar visualmente presencia de llama o humo y documentar la evolucion del evento.
- Filtrado de imagenes en pipelines de datos: descartar o marcar imagenes con posible presencia de fuego antes de alimentar otros sistemas de analisis, usando umbrales de confianza ajustados por camara.
- Prototipado de sistemas de alerta con supervision humana: integrado como primer filtro en una cadena donde la decision final siempre la toma un operador, dado que el propio autor advierte que no debe usarse como unico sistema para decisiones de emergencia.

## Benchmarks y rendimiento

Resultados sobre el test FASDD_CV V9 filtrado (13.789 imagenes, 16.787 cajas, 4.863 negativas; 2.095 IDs solapados excluidos), evaluados a 928 px con Ultralytics 8.4.210, L4, FP32, batch 16:

| Metrica | Valor |
|---|---:|
| mAP50-95, evaluacion nativa Ultralytics | 47,03 % |
| mAP50-95, verificacion cruzada COCOeval (maxDets=100) | 47,08 % |
| Recall nativo en el mejor F1 medio del test | 69,89 % |
| Recall nativo menos recall de validacion del checkpoint | +6,53 pp |
| Recall de cajas a confianza 0,25, IoU 0,50 | 70,82 % |
| Imagenes negativas con al menos una deteccion a confianza 0,25 | 359 / 4.863 (7,38 %) |

Validacion original del checkpoint (no son resultados del test FASDD_CV):

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 67,93 % | 63,36 % | 66,10 % | 39,18 % |

El autor senala que, a confianza 0,25, este modelo genera menos disparos sobre negativas que la variante E10 (359 frente a 426), pero con menor recall y mAP50-95 en este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un YOLO11m a 928 px se situa tipicamente en el rango de 1-3 GB en FP32, pero el autor no publica cifras.
- GPU de evaluacion documentada: NVIDIA L4 en FP32, batch 16.
- GPU de entrenamiento documentada: A100 (segun el sufijo del nombre del modelo).
- Cabe en GPU de consumo: probablemente si, dado el tamano de la variante m de YOLO11, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Ultralytics 8.4.210 (requerido para reproducir la evaluacion), descarga via `huggingface_hub`; exportacion a otros formatos (ONNX, TensorRT, etc.) no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fireviewer/yolo11m-flame-smoke-resume-a100 | YOLO11m | no disponible | 928 px | 47,03 % (FASDD_CV filtrado) | AGPL-3.0 | Hugging Face |
| Variante FireViewer E10 (mencionada en la model card) | YOLO11 (variante no especificada) | no disponible | no disponible | menor que este modelo en el mismo benchmark | no disponible | Hugging Face |
| Otros detectores de llama/humo | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con la variante E10 del propio proyecto FireViewer, que segun el autor tiene mayor recall y mAP50-95 pero mas falsos positivos sobre negativas (426 frente a 359). No se dispone de datos de benchmarks de terceros para una comparativa mas amplia.

## Limitaciones y advertencias

- Humo tenue o distante, fuegos pequenos, reflejos, nubes, niebla y vapor de agua pueden provocar omisiones o falsas alertas.
- El benchmark no establece la fiabilidad de alertas en vivo, la tasa de falsos positivos por evento real ni el origen geografico de las imagenes.
- El test filtrado excluye 2.095 IDs solapados conocidos, pero pueden permanecer escenas de linaje desconocido o casi duplicadas; no hay garantia de independencia total.
- El recall nativo es descriptivo y se calcula en la confianza que maximiza el F1 medio del test; no es un umbral de despliegue recomendado.
- El umbral 0,25 es un ejemplo, no una recomendacion universal; debe ajustarse por camara y escenario.
- El modelo no debe usarse como unico sistema para decisiones de emergencia; requiere supervision humana.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso comercial y distribucion de obras derivadas; las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- No se documentan sesgos demograficos ni geograficos especificos, pero la composicion del dataset FASDD_CV puede no representar todas las regiones o condiciones climaticas.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si de falsos positivos por confusion con nubes, niebla o vapor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-a100
- Checkpoint evaluado: https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-2.5-retrain-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
- Libreria huggingface_hub: https://github.com/huggingface/huggingface_hub
