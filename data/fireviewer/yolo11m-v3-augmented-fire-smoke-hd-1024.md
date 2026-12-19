# fireviewer/yolo11m-v3-augmented-fire-smoke-hd-1024

## Resumen

YOLO11M HD es un modelo de deteccion de objetos especializado en la identificacion de llama y humo en imagenes, desarrollado por el usuario fireviewer y basado en la arquitectura YOLO11 de Ultralytics. El modelo opera con una resolucion de entrada de 1024 px, lo que le permite detectar focos de incendio y columnas de humo en escenas de mayor resolucion que los detectores estandar de 640 px, mejorando la localizacion de objetos pequenos o lejanos en imagenes de incendios forestales.

Se trata de un fine-tuning del checkpoint `fireviewer/yolo11m-v3-fire-smoke-augmented-640px`, entrenado sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. El modelo distingue dos clases: `0 = flame` (llama) y `1 = smoke` (humo). Su relevancia radica en su aplicacion a la vigilancia temprana de incendios forestales, un caso de uso critico donde la deteccion precoz de humo o llama a distancia puede marcar la diferencia en la respuesta de emergencia.

El modelo se distribuye como un checkpoint `best.pt` de Ultralytics (formato PyTorch), con un tamano de repositorio de 2.8 GB y 502 descargas registradas. No se especifica licencia ni idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11M (Ultralytics, CNN de deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint FP32 evaluado; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible (el autor indica que no se afirma licencia para los pesos; consultar terminos del repositorio) |
| Formato de pesos | PyTorch (`best.pt`, Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11M de Ultralytics, un detector de objetos en una etapa basado en redes convolucionales con un backbone de extraccion de caracteristicas y cabezas de prediccion de cajas delimitadoras y clases. La variante "M" (medium) corresponde a un tamano intermedio dentro de la familia YOLO11. El modelo opera a una resolucion de entrada de 1024 px (`imgsz=1024`), lo que incrementa la capacidad de deteccion de objetos pequenos respecto a la resolucion estandar de 640 px.

El entrenamiento parte del checkpoint `fireviewer/yolo11m-v3-fire-smoke-augmented-640px` (fine-tuning), utilizando el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. El nombre del modelo indica que se aplicaron tecnicas de aumento de datos ("augmented"). No se dispone de informacion detallada sobre el numero de tokens, composicion exacta del dataset, ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a un modelo de deteccion). La evaluacion publicada se realizo con Ultralytics `8.4.226` sobre una NVIDIA L4 en FP32, con NMS class-aware (IoU 0.70), sin aumento de datos, confianza minima de 0.001 y hasta 300 detecciones por imagen.

## Capacidades

- Deteccion de objetos en imagenes RGB con dos clases: llama (`0`) y humo (`1`).
- Localizacion de focos de incendio y columnas de humo en escenas de alta resolucion (entrada de 1024 px).
- Deteccion de objetos pequenos o lejanos gracias a la resolucion de entrada elevada.
- Salida de cajas delimitadoras con puntuaciones de confianza por clase.
- Inferencia mediante la libreria Ultralytics (`YOLO(weights).predict(...)`).
- Soporte de NMS configurable (IoU, confianza, max_det) para ajustar el comportamiento en produccion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).
- No dispone de modo "thinking", vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion de objetos.

## Casos de uso

- Vigilancia temprana de incendios forestales: el modelo puede procesar imagenes de camaras fijas o drones y detectar columnas de humo o llama a distancia gracias a su entrada de 1024 px, lo que permite alertar antes de que el fuego se propague.
- Monitorizacion de torres de vigilancia: integrado en un pipeline de vision por computador que analiza frames periodicamente, el modelo localiza humo y llama en imagenes de alta resolucion capturadas desde torres de observacion.
- Analisis de imagenes de satelite o aeronaves no tripuladas: la resolucion de 1024 px facilita la deteccion de focos pequenos en imagenes aereas, adecuado para misiones de reconocimiento.
- Revision post-incendio y evaluacion de danos: el modelo puede localizar zonas con llama o humo residual en imagenes de reconocimiento, apoyando la evaluacion de la situacion.
- Investigacion en deteccion de incendios: el checkpoint y las metricas publicadas (mAP50-95 de 48.83% en FASDD_CV V9) sirven como linea base reproducible para comparar nuevos modelos en el dominio de incendios forestales.
- Filtrado de imagenes en bases de datos: el modelo puede clasificar y localizar imagenes que contienen llama o humo en conjuntos de datos de gran volumen, facilitando la curacion de datasets.
- Sistemas de alerta en entornos controlados (investigacion offline): el autor indica explicitamente que el modelo es para investigacion offline y no para decisiones de emergencia, por lo que su uso en produccion critica requiere validacion adicional.

## Benchmarks y rendimiento

Evaluacion publicada en el subconjunto FASDD_CV V9 (13.789 imagenes tras excluir 2.095 IDs con solapamiento conocido), con Ultralytics 8.4.226, NVIDIA L4, FP32, NMS class-aware (IoU 0.70), sin aumento de datos:

| Metrica | Valor |
|---|---|
| mAP50-95 | 48.83% |
| Box recall (conf. 0.25 / IoU 0.50) | 72.71% |
| Imagenes negativas con deteccion (conf. 0.25) | 362 / 4.863 (7.44%) |

El autor advierte que los disparos en imagenes negativas no equivalen a tasas de falsa alarma en emergencias reales. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo de deteccion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint evaluado es FP32 y el repositorio ocupa 2.8 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, mas el overhead de inferencia a 1024 px.
- GPU recomendadas: NVIDIA L4 (utilizada en la evaluacion publicada). No se documentan otras GPU recomendadas.
- Cabe en GPU consumer: no disponible (no se especifica; el tamano del checkpoint de 2.8 GB sugiere que podria caber en GPU consumer con suficiente VRAM, pero no hay datos confirmados).
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.226`) con `huggingface_hub` para descarga del checkpoint `best.pt`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector YOLO).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El autor menciona una pagina de comparacion de modelos en su espacio de Hugging Face (`https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison`), pero no se incluyen los valores en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11M HD (este modelo) | no disponible | no aplica | mAP50-95 48.83% (FASDD_CV V9) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es para investigacion offline y no para decisiones de emergencia.
- Los disparos en imagenes negativas (7.44%) no equivalen a tasas de falsa alarma en emergencias reales; el rendimiento en produccion critica requiere validacion adicional.
- No se afirma licencia para los pesos; es necesario consultar los terminos aplicables del repositorio antes de redistribuir.
- Las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- El subconjunto de evaluacion FASDD_CV V9 excluyo 2.095 IDs con solapamiento conocido, pero el autor advierte que puede permanecer solapamiento adicional.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existen falsos positivos en imagenes negativas (7.44% con confianza 0.25).
- Limitaciones de contexto o idioma: no aplica (modelo de vision).
- El umbral de confianza 0.25 usado en los ejemplos es ilustrativo y no una recomendacion de despliegue.
- No se documentan sesgos conocidos ni limitaciones especificas de dominio mas alla de las advertencias del autor.

## Enlaces

- Hugging Face: https://huggingface.co/fireviewer/yolo11m-v3-augmented-fire-smoke-hd-1024
- Checkpoint evaluado (best.pt): https://huggingface.co/fireviewer/yolo11m-v3-augmented-fire-smoke-hd-1024/blob/9b2d510a70747c1f31e77c3b15efe5c0fd354d7a/best.pt
- Catalogo FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Comparacion de modelos: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Dataset FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Imagen Wedge Fire (NPS): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen KNP Complex (NPS): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
- Modelo base: https://huggingface.co/fireviewer/yolo11m-v3-fire-smoke-augmented-640px
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
