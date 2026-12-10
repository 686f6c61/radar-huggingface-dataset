# fireviewer/yolo11m-v3-fire-smoke-augmented-640px

## Resumen

YOLO11m-v3-fire-smoke-augmented-640px es un modelo de deteccion de objetos basado en la arquitectura YOLO11 en su variante mediana (m), publicado por el usuario fireviewer en Hugging Face. Su tarea especifica es la deteccion de llama y humo visibles en imagenes, devolviendo cajas delimitadoras y puntuaciones de confianza en coordenadas de pixel de la imagen de origen. El modelo emplea dos clases: `0 = flame` y `1 = smoke`.

Se trata de un fine-tuning del checkpoint fireviewer/yolo11m-flame-smoke-resume-a100, entrenado durante 10 epocas a 640 px sobre una GPU NVIDIA L4, utilizando los conjuntos FireViewer V3 y FireAndSmoke v1 con 125.763 imagenes de entrenamiento y 16.023 de validacion. El modelo forma parte de una linea de trabajo orientada a la deteccion temprana de incendios forestales y se presenta como la linea base de 640 px para una continuacion en alta definicion evaluada por separado.

Su relevancia actual reside en la publicacion de una evaluacion sobre el conjunto de test FASDD_CV filtrado (13.789 imagenes, 16.787 cajas de llama/humo y 4.863 imagenes negativas), con un mAP50-95 del 49,12 % en evaluacion nativa de Ultralytics y del 49,14 % en la comprobacion cruzada con COCOeval. El autor lo describe como el checkpoint YOLO11 con mayor mAP en esa prueba. La licencia no esta declarada, lo que limita su uso comercial sin consulta previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante mediana, m) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt` de Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | no disponible (el autor indica que no se afirma ninguna licencia para los pesos) |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |
| Clases de salida | `0 = flame`, `1 = smoke` |
| Resolucion de entrada | 640 px (`imgsz=640`, letterbox de Ultralytics) |
| Revision fijada | `2798616195b406e80aee9318506339e09d83d2e3` |
| SHA-256 de pesos | `dca48e3fa6ef0aa6b7eda0ea52bbf1db67ab846ba650249d07aa9a728a13e1ea` |
| Entorno de evaluacion | Ultralytics 8.4.226, NVIDIA L4, FP32, batch 32, NMS por clase con IoU 0.70 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO11 de Ultralytics en su variante mediana, una red de deteccion de objetos de una sola etapa con backbone y cuello convolucionales y cabecera de prediccion anclada libre. La entrada es una imagen RGB redimensionada con letterbox a 640 px. La salida son cajas delimitadoras con etiqueta de clase y confianza, tras aplicar supresion no maxima (NMS) consciente de clase con IoU 0.70.

El entrenamiento consistio en un fine-tuning de 10 epocas a 640 px sobre NVIDIA L4, partiendo del checkpoint fireviewer/yolo11m-flame-smoke-resume-a100. Se usaron los conjuntos FireViewer V3 y FireAndSmoke v1, con 125.763 imagenes de entrenamiento y 16.023 de validacion. El autor no detalla en la model card la composicion exacta del dataset, el numero de tokens (no aplica) ni si se emplearon tecnicas de aumento mas alla del pipeline estandar de Ultralytics. La validacion original del checkpoint reporta precision 74,44 %, recall 67,16 %, mAP50 73,41 % y mAP50-95 45,24 %, valores que el autor aclara explicitamente que no son resultados del test FASDD_CV.

## Capacidades

- Deteccion de llama y humo visibles en imagenes RGB, con dos clases de salida.
- Devolucion de cajas delimitadoras en coordenadas de pixel de la imagen de origen, junto con puntuacion de confianza por caja.
- Inferencia a 640 px con letterbox de Ultralytics, configurable en `conf`, `iou`, `max_det` y `augment`.
- Compatible con el ecosistema Ultralytics (`YOLO(weights).predict(...)`), lo que facilita su integracion en pipelines existentes.
- Capacidad de procesar imagenes negativas (sin llama ni humo) y de reportar detecciones espurias, metrica que el autor cuantifica en el test.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo de pensamiento (thinking mode), vision adicional, audio ni otras modalidades.

## Casos de uso

- Revision offline de imagenes de vigilancia forestal: el modelo puede procesar lotes de imagenes capturadas por camaras fijas y devolver cajas de llama y humo para su inspeccion humana posterior, aprovechando su evaluacion sobre el conjunto FASDD_CV filtrado.
- Evaluacion comparativa de detectores de incendios: sirve como linea base de 640 px frente a otros checkpoints YOLO11 de la misma familia, gracias a la publicacion de metricas nativas y de COCOeval con revision fijada.
- Filtrado previo en pipelines de alerta temprana: integrado como primera etapa de cribado sobre imagenes autorizadas, reduce el volumen de imagenes que llegan a un revisor humano, aunque el autor advierte que no debe usarse como unico sistema de decision de emergencia.
- Investigacion academica sobre deteccion de humo y llama: el checkpoint y su SHA-256 permiten reproducir la inferencia y comparar resultados con otros trabajos que usen FASDD_CV.
- Analisis de imagenes historicas de incendios: permite etiquetar automaticamente conjuntos de imagenes ya capturadas para construir datasets de entrenamiento o validacion adicionales.
- Despliegue en entornos con GPU de gama media: al ser un YOLO11m a 640 px, puede ejecutarse en GPUs consumer y en servidores con aceleracion moderada, lo que facilita pruebas piloto en estaciones de campo con hardware limitado.
- Monitorizacion de camaras con deteccion de negativos: la metrica de imagenes negativas con al menos una deteccion a confianza 0.25 (8,76 %) permite calibrar el umbral de confianza segun la tolerancia a falsas alarmas de cada despliegue.

## Benchmarks y rendimiento

Resultados sobre el test FASDD_CV V9 filtrado (13.789 imagenes, 16.787 cajas de llama/humo, 4.863 imagenes negativas, tras excluir 2.095 IDs con solapamiento conocido). Evaluacion con Ultralytics 8.4.226, NVIDIA L4, FP32, batch 32, NMS por clase con IoU 0.70.

| Metrica | Valor |
|---|---:|
| mAP50-95, evaluacion nativa de Ultralytics | 49,12 % |
| mAP50-95, comprobacion cruzada COCOeval (maxDets=100) | 49,14 % |
| Recall nativo en el mejor F1 medio del test | 69,36 % |
| Recall nativo menos recall de validacion del checkpoint | +2,20 pp |
| Recall de cajas a confianza 0.25, IoU 0.50 | 71,93 % |
| Imagenes negativas con al menos una deteccion a confianza 0.25 | 426 / 4.863 (8,76 %) |

Validacion original del checkpoint (no son resultados del test FASDD_CV):

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 74,44 % | 67,16 % | 73,41 % | 45,24 % |

El autor aclara que la inferencia de validacion conservo detecciones desde confianza 0.001 con un limite de 300 detecciones, que la comprobacion COCOeval aplica su propio limite de 100 y que el recall nativo se promedia por clase en la confianza que maximiza el F1 medio del test, por lo que es descriptivo y no un umbral de despliegue. La diferencia entre test y validacion usa poblaciones de imagenes distintas y no constituye evidencia de mejora de los pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un YOLO11m a 640 px en FP32, se requiere tipicamente un rango de pocos GB, pero el autor no publica cifras concretas.
- GPU de evaluacion: NVIDIA L4, FP32, batch 32, segun la model card.
- GPU recomendadas: no especificadas por el autor. La evaluacion se realizo en NVIDIA L4; el entrenamiento tambien se ejecuto en L4.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible; el modelo es un YOLO11m a 640 px, categoria que habitualmente cabe en GPUs consumer, pero no hay dato oficial.
- Opciones de despliegue: Ultralytics 8.4.226 (requerido para reproducir la evaluacion) y `huggingface_hub` para descargar los pesos con revision fijada. El autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card indica que este checkpoint es el de mayor mAP entre los YOLO11 evaluados en el test FASDD_CV filtrado, pero no proporciona la tabla comparativa con los demas checkpoints ni con modelos de otras familias. No se dispone de datos numericos de alternativas en la informacion proporcionada.

| Modelo | Parametros | Contexto / entrada | mAP50-95 (FASDD_CV filtrado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11m-v3-fire-smoke-augmented-640px | no disponible (YOLO11m) | 640 px | 49,12 % | no disponible | Hugging Face |
| Otros checkpoints YOLO11 de la familia | no disponible | no disponible | inferiores segun el autor, sin cifras | no disponible | no disponible |
| Alternativas de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte que el humo tenue o lejano, los incendios pequenos, los reflejos, las nubes, la niebla, el vapor y las camaras no familiares pueden provocar fallos de deteccion o falsas alarmas.
- El benchmark no establece la fiabilidad de alertas en vivo, las tasas de falsa alarma en eventos reales ni el origen geografico de las detecciones.
- No debe usarse como unico sistema para decisiones de emergencia.
- La licencia no esta declarada: el autor indica que no se afirma ninguna licencia para los pesos y que deben consultarse los terminos aplicables del repositorio antes de redistribuirlos. Las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- El test filtrado excluye 2.095 IDs con solapamiento conocido, pero pueden permanecer escenas de linaje desconocido o casi duplicadas; no se garantiza independencia total.
- La diferencia positiva entre test y validacion (+2,20 pp de recall) es descriptiva y no evidencia una mejora de los pesos.
- El umbral de confianza 0.25 es un ejemplo, no un valor recomendado para todas las camaras.
- El modelo no procesa lenguaje, audio ni otras modalidades, y no dispone de capacidades de agente o tool calling.
- No se han publicado datos de sesgos, latencia, throughput ni requisitos de VRAM en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-v3-fire-smoke-augmented-640px
- Checkpoint base (segun la model card): https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-a100
- Dataset FireViewer V3: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial de FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
- Revision fijada de los pesos: `2798616195b406e80aee9318506339e09d83d2e3`
