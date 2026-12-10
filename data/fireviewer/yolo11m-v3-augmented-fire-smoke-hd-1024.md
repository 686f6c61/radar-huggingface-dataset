# fireviewer/yolo11m-v3-augmented-fire-smoke-hd-1024

## Resumen

YOLO11M HD es un detector de objetos especializado en la identificación de llama visible y humo en imágenes RGB, desarrollado por el usuario fireviewer y publicado en Hugging Face bajo la librería Ultralytics. Se trata de un fine-tuning del modelo base fireviewer/yolo11m-v3-fire-smoke-augmented-640px, continuado a una resolución de entrada de 1024 píxeles para mejorar la detección en condiciones de visualización difíciles, como bajo contraste, desenfoque, ruido, encuadre descentrado y cambios de punto de vista.

El modelo devuelve etiquetas de clase (0 = flame, 1 = smoke), puntuaciones de confianza y cajas delimitadoras en coordenadas de píxel de la imagen original. Está pensado para investigación, revisión offline y evaluación comparativa de imágenes autorizadas, no como sistema de alerta en tiempo real. Su relevancia actual radica en que aborda la detección de incendios y humo con un backbone YOLO11 de tamaño medio (M) a resolución HD, un compromiso entre precisión y coste computacional que lo hace desplegable en GPUs de gama media como la NVIDIA L4 empleada en su evaluación.

El checkpoint evaluado (best.pt, revisión fijada 9b2d510a70747c1f31e77c3b15efe5c0fd354d7a) reporta un mAP50-95 del 48,83 % sobre un subconjunto filtrado del test FASDD_CV V9 de 13.789 imágenes, con una recall de cajas del 72,71 % a confianza 0,25 e IoU 0,50. El repositorio ocupa 2,8 GB y acumula 36 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), detector de objetos de una etapa; backbone y cabeza propios de la familia YOLO11M |
| Parametros totales | no disponible (tamano M de la familia YOLO11; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); resolucion de entrada 1024 px con letterbox de Ultralytics |
| Tipos de cuantizacion | no disponible (solo se documenta FP32 para la evaluacion) |
| Idiomas soportados | no disponible (no procesa texto; etiquetas de clase en ingles: flame, smoke) |
| Licencia | no disponible (el autor no afirma licencia para los pesos; indica consultar los terminos del repositorio antes de redistribuir) |
| Formato de pesos | best.pt (PyTorch, cargable con Ultralytics) |
| Libreria | ultralytics (version de evaluacion 8.4.226) |
| Pipeline | object-detection |
| Clases | 0 = flame, 1 = smoke |
| Resolucion de entrada | 1024 px (imgsz=1024) |
| Dataset de entrenamiento | fireviewer/fireviewer_fire_smoke_flame_v3_native |
| Modelo base | fireviewer/yolo11m-v3-fire-smoke-augmented-640px |
| Tamano del repositorio | 2,8 GB |
| SHA-256 de best.pt | 5f9a67ced6468da01769783cd26e4c94096723202edbd7ed349b93f7c5c54401 |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11 de escala M, la arquitectura de una etapa de Ultralytics que combina un backbone convolucional con cuello de agregacion de caracteristicas y cabeza de deteccion anclada, optimizada para inferencia rapida. Se trata de una continuacion del checkpoint fireviewer/yolo11m-v3-fire-smoke-augmented-640px, reentrenado a 1024 píxeles de resolucion de entrada. El autor documenta 14 de las 15 epocas planificadas en la model card original; las metricas de validacion corresponden a los mejores pesos probados, no a la ultima epoca registrada.

El entrenamiento utiliza el dataset fireviewer_fire_smoke_flame_v3_native con aumentos dirigidos a condiciones de vision dificiles: bajo contraste, desenfoque, ruido, encuadre descentrado y cambios de punto de vista. No se documenta el numero total de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un detector de objetos). La evaluacion se realizo con runtime Ultralytics 8.4.226 sobre NVIDIA L4 en FP32, con batch 16 y NMS consciente de clase con IoU 0,70.

## Capacidades

- Deteccion de llama visible y humo en imagenes RGB, devolviendo clase, confianza y cajas delimitadoras en coordenadas de pixel de la imagen original.
- Robustez declarada frente a condiciones dificiles: bajo contraste, desenfoque, ruido, encuadre descentrado y cambios de punto de vista, gracias a los aumentos de entrenamiento.
- Inferencia a resolucion HD (1024 px), lo que permite detectar objetos mas pequenos que a 640 px.
- Salida compatible con el ecosistema Ultralytics (objetos Result con boxes, names, conf).
- Capacidad de discriminacion de imagenes negativas: solo el 7,44 % de las 4.863 imagenes negativas del test filtrado generaron al menos una deteccion a confianza 0,25.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Revision offline de imagenes de vigilancia forestal: el modelo procesa lotes de imagenes autorizadas a 1024 px y devuelve cajas de llama y humo para inspeccion humana posterior, aprovechando su recall del 72,71 % a confianza 0,25.
- Evaluacion comparativa de detectores de incendio: sirve como referencia en estudios que comparan arquitecturas YOLO a distintas resoluciones, dado que el autor publica metricas detalladas sobre el test FASDD_CV filtrado.
- Filtrado previo en pipelines de anotacion: se puede usar para pre-etiquetar imagenes de humo y llama y reducir el trabajo manual de anotadores, con revision humana obligatoria.
- Investigacion academica sobre deteccion de incendios en condiciones adversas: su entrenamiento con aumentos de bajo contraste, desenfoque y ruido lo hace adecuado como baseline en experimentos de robustez.
- Monitorizacion de camaras fijas en entornos controlados: con umbral de confianza ajustado por camara, puede generar alertas de revision (no de emergencia) en imagenes de torres de vigilancia.
- Analisis de archivos historicos de imagenes de incendios: procesamiento por lotes de repositorios de imagenes para catalogar presencia de llama o humo y estudiar su evolucion.
- Despliegue en GPUs de gama media para prototipos: su evaluacion en NVIDIA L4 en FP32 sugiere que puede ejecutarse en hardware modesto para pruebas de concepto.

## Benchmarks y rendimiento

Validacion original del entrenamiento (almacenada con el checkpoint evaluado; no son resultados del test FASDD_CV):

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 73,82 % | 68,64 % | 73,54 % | 44,81 % |

Test FASDD_CV V9 filtrado (9 de diciembre de 2026; 13.789 imagenes, 16.787 cajas de llama/humo, 4.863 imagenes negativas, 2.095 IDs solapados excluidos):

| Metrica | Valor |
|---|---:|
| mAP50-95, evaluacion nativa Ultralytics | 48,83 % |
| mAP50-95, verificacion cruzada COCOeval (maxDets=100) | 48,84 % |
| Recall nativo en el mejor F1 medio del test | 70,39 % |
| Recall nativo menos recall de validacion del checkpoint | +1,74 pp |
| Recall de cajas a confianza 0,25, IoU 0,50 | 72,71 % |
| Imagenes negativas con al menos una deteccion a confianza 0,25 | 362 / 4.863 (7,44 %) |

El autor indica que este modelo obtuvo el mayor recall a umbral fijo de este test (72,71 %) y que, frente a E10 a 640 px, activo menos imagenes negativas (362 frente a 426) pero no mejoro el mAP50-95. Los runs no aislan los efectos de resolucion, continuacion y aumentos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la evaluacion se realizo en NVIDIA L4 (24 GB) en FP32, con batch 16.
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion); por tamano de la familia YOLO11M, cabe previsiblemente en GPUs consumer de gama media-alta, aunque el autor no publica requisitos minimos.
- Cabe en GPU consumer: no confirmado por el autor; la resolucion de 1024 px incrementa el consumo de memoria frente a 640 px.
- Opciones de despliegue: Ultralytics (version 8.4.226 recomendada por el autor), con posibilidad de exportacion a otros formatos propia de la libreria; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponibles; el autor no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo11m-v3-augmented-fire-smoke-hd-1024 | no disponible (escala M) | 1024 px | 48,83 % (test FASDD_CV filtrado) | no disponible | Hugging Face, 36 descargas |
| fireviewer/yolo11m-v3-fire-smoke-augmented-640px (modelo base) | no disponible (escala M) | 640 px | no disponible en esta ficha | no disponible | Hugging Face |
| E10 a 640 px (referencia citada por el autor) | no disponible | 640 px | no mejora el mAP50-95 de este modelo; 426 imagenes negativas activadas | no disponible | no disponible |

No se dispone de datos publicados de otros detectores de incendio comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Humo tenue o lejano, incendios pequenos, brillos, nubes, niebla y vapor pueden provocar omisiones o falsas alertas.
- El benchmark no establece la fiabilidad de alertas en vivo, las tasas de falsa alarma en el mundo real ni el origen geografico de las imagenes.
- No debe usarse como unico sistema para decisiones de emergencia.
- El test filtrado excluye 2.095 IDs solapados conocidos, pero pueden persistir escenas duplicadas o de linaje desconocido; no garantiza independencia total.
- El autor no afirma licencia para los pesos; hay que consultar los terminos aplicables del repositorio antes de redistribuir. Las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- Las metricas de validacion no son resultados del test y no deben presentarse como tales.
- El modelo solo procesa imagenes; no soporta texto, audio ni interaccion conversacional.
- No se documentan sesgos demograficos ni geograficos, pero la composicion del dataset de entrenamiento no se detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fireviewer/yolo11m-v3-augmented-fire-smoke-hd-1024
- Modelo base: https://huggingface.co/fireviewer/yolo11m-v3-fire-smoke-augmented-640px
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
