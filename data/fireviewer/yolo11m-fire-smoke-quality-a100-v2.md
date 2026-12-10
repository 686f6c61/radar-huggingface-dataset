# fireviewer/yolo11m-fire-smoke-quality-a100-v2

## Resumen

YOLO11m Fire & Smoke es un detector de objetos basado en la arquitectura YOLO11 en su variante "m" (medium) de Ultralytics, especializado en la deteccion de llama visible y humo en imagenes RGB. Lo publica el usuario `fireviewer` en Hugging Face como parte de una familia de checkpoints orientados a la deteccion temprana de incendios forestales. El modelo devuelve etiquetas de clase (`0 = fire`, `1 = smoke`), puntuaciones de confianza y cajas delimitadoras en coordenadas de pixel de la imagen de origen.

Este repositorio concreto (`yolo11m-fire-smoke-quality-a100-v2`) se presenta en la model card como un checkpoint historico YOLO11m E42, conservado por motivos de reproducibilidad y como origen de una conversion documentada a formato Cadryl. Es relevante porque aporta una evaluacion externa sobre el subconjunto filtrado del test FASDD_CV (13.789 imagenes, 16.787 cajas de llama/humo y 4.863 imagenes negativas), con un mAP50-95 de 46,79 % medido con la evaluacion nativa de Ultralytics y verificado de forma cruzada con COCOeval (46,84 %).

El modelo no es un LLM ni un modelo multimodal generativo: es un detector visual puro, pensado para pipelines de vision por computador en vigilancia de incendios. Su tamano de repositorio es de 0,2 GB y se distribuye bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye `best.pt` en FP32 para evaluacion) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics), con conversion documentada a Cadryl |

## Arquitectura y entrenamiento

La arquitectura es YOLO11 en variante medium, un detector de objetos de una sola etapa con backbone y cabeza de deteccion propios de la familia Ultralytics. El checkpoint evaluado corresponde al entrenamiento E42 y se distribuye como `best.pt`. La entrada es una imagen RGB procesada con el letterbox de Ultralytics a `imgsz=928`. Las clases de salida son `0 = fire` y `1 = smoke`. La evaluacion se realizo con Ultralytics 8.4.210 sobre una NVIDIA L4 en FP32, con batch 16 y NMS consciente de clase con IoU 0,70.

El dataset declarado en los metadatos es `fireviewer/fireviewer_fire_smoke_flame_v3_native`. La model card no detalla el numero de tokens ni la composicion exacta del conjunto de entrenamiento, pero si reporta la validacion original almacenada con el checkpoint: precision 67,51 %, recall 61,98 %, mAP50 65,07 % y mAP50-95 38,63 %. Estos valores corresponden a la validacion del entrenamiento, no al test FASDD_CV. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no aplican a un detector visual.

La innovacion destacable es la evaluacion externa sobre FASDD_CV V9 filtrado, con exclusion de 2.095 IDs de test con solapamiento conocido, y la verificacion cruzada entre la metrica nativa de Ultralytics y COCOeval (maxDets=100), que arrojan resultados coherentes (46,79 % frente a 46,84 %).

## Capacidades

- Deteccion de llama visible (`fire`) y humo (`smoke`) en imagenes RGB, con etiqueta de clase, confianza y cajas en coordenadas de pixel.
- Salida compatible con el ecosistema Ultralytics (`result.boxes`, `result.names`).
- Procesamiento de imagen a resolucion de inferencia configurable (evaluado a `imgsz=928`).
- NMS consciente de clase con IoU configurable (0,70 en la evaluacion).
- Capacidad de operar sobre imagenes negativas (sin fuego) con una tasa de falsos positivos medida del 5,98 % a confianza 0,25.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vision generativa: es exclusivamente un detector.

## Casos de uso

- Vigilancia forestal con camaras fijas: el detector procesa fotogramas RGB y devuelve cajas de llama/humo para activar alertas tempranas; su evaluacion a 928 px y su recall de 69,05 % en el punto de mejor F1 medio lo hacen adecuado para triaje preliminar, no para decision automatica.
- Revision offline de imagenes autorizadas: la model card indica explicitamente su uso para investigacion y revision offline, por lo que encaja en flujos de auditoria de grabaciones o imagenes historicas.
- Evaluacion comparativa de detectores: sirve como checkpoint de referencia historico (E42) para comparar contra el reentrenamiento A100 y otras variantes de la familia fireviewer.
- Filtrado previo en pipelines de anotacion: puede preetiquetar candidatos de llama/humo para que anotadores humanos revisen, reduciendo el coste de etiquetado en datasets de incendios.
- Monitorizacion de infraestructuras criticas: aplicable a camaras de vigilancia de plantas industriales o tendidos electricos donde el humo es un indicador temprano, con la salvedad de que la model card advierte de falsos positivos por vapor, niebla o nubes.
- Integracion en sistemas de alerta con supervision humana: el modelo puede alimentar un panel de operador que valide las detecciones antes de escalar, dado que la model card prohibe depender de el en solitario para decisiones de emergencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test FASDD_CV V9 filtrado (13.789 imagenes, 16.787 cajas, 4.863 negativas, 2.095 IDs solapados excluidos):

| Metrica | Valor |
|---|---:|
| mAP50-95, evaluacion nativa Ultralytics | 46,79 % |
| mAP50-95, COCOeval (maxDets=100) | 46,84 % |
| Recall nativo en el mejor F1 medio del test | 69,05 % |
| Recall nativo menos recall de validacion del checkpoint | +7,07 pp |
| Recall de cajas a confianza 0,25, IoU 0,50 | 69,15 % |
| Imagenes negativas con al menos una deteccion a confianza 0,25 | 291 / 4.863 (5,98 %) |

Validacion original del entrenamiento (no es test FASDD_CV):

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 67,51 % | 61,98 % | 65,07 % | 38,63 % |

No se han publicado comparaciones directas con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,2 GB y la evaluacion se realizo en FP32 sobre una NVIDIA L4, lo que sugiere un consumo moderado propio de un YOLO11m.
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion oficial), A100 (variante de reentrenamiento del mismo autor) y GPUs consumer de gama media-alta.
- Cabe en GPU consumer: si, por el tamano del checkpoint (0,2 GB) y la naturaleza de YOLO11m; no se especifica el modelo concreto.
- Opciones de despliegue: Ultralytics 8.4.210 (requerido por la model card), con `huggingface_hub` para descarga; exportacion a otros formatos no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo11m-fire-smoke-quality-a100-v2 | no disponible | imagen RGB, imgsz=928 | 46,79 % (FASDD_CV filtrado) | AGPL-3.0 | Hugging Face |
| fireviewer/yolo11m-fire-smoke-histrical-first | no disponible | imagen RGB, imgsz=928 | no disponible | AGPL-3.0 | Hugging Face |
| Reentrenamiento A100 del mismo autor | no disponible | no disponible | no disponible | AGPL-3.0 | Hugging Face |

La model card menciona explicitamente que este checkpoint es distinto del reentrenamiento A100 y del repositorio `histrical-first`, pero no aporta metricas comparativas entre ellos en la informacion disponible.

## Limitaciones y advertencias

- Falsos negativos ante humo tenue o lejano, incendios pequenos, deslumbramientos, nubes, niebla y vapor, segun advierte la model card.
- Tasa de falsos positivos medida del 5,98 % sobre imagenes negativas a confianza 0,25; no se establece una tasa de falsa alarma en eventos reales.
- El benchmark no garantiza la fiabilidad de alertas en vivo ni el origen geografico de las imagenes; pueden persistir escenas duplicadas o de linaje desconocido.
- No debe usarse como unico sistema para decisiones de emergencia.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; revisar compatibilidad antes de uso comercial.
- Las imagenes de entrenamiento y evaluacion conservan sus propios terminos de uso.
- El modelo es un checkpoint historico E42, no una copia byte a byte del reentrenamiento A100; usar sus etiquetas originales en integraciones.
- No procesa texto, audio ni otros idiomas; no aplica a tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/fireviewer/yolo11m-fire-smoke-quality-a100-v2
- Checkpoint evaluado: https://huggingface.co/fireviewer/yolo11m-fire-smoke-histrical-first
- Dataset declarado: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
