# fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30

## Resumen

YOLO26S E30 es un detector de objetos especializado en la identificacion de llama y humo visibles en imagenes RGB. Lo desarrolla el usuario fireviewer y se distribuye a traves de Hugging Face bajo la libreria Ultralytics. El modelo parte del checkpoint YOLO26S V2 (tambien de fireviewer) y se afina sobre el dataset propietario fireviewer_fire_smoke_flame_v3_native, con una entrada nativa de 928 px. Su proposito es servir como herramienta de investigacion y revision offline de imagenes autorizadas en contextos de deteccion temprana de incendios forestales.

Se trata de un detector de la familia YOLO26 en variante "s" (small), con dos clases de salida: `0 = flame` y `1 = smoke`. Devuelve etiquetas, puntuaciones de confianza y cajas delimitadoras en coordenadas de pixel de la imagen original. El checkpoint evaluado corresponde a la continuacion del mejor modelo V2 a 928 px, con 14 de 15 epocas adicionales registradas y aumentos solo de entrenamiento (gamma, compresion JPEG, velo atmosferico, cambios de balance de blancos y rotaciones pequenas).

La relevancia actual del modelo reside en su evaluacion sobre el split de test filtrado de FASDD_CV, con 13.789 imagenes y 16.787 cajas de llama/humo, donde alcanza un mAP50-95 nativo del 49,63 %. No obstante, el propio autor advierte que no debe usarse como unico sistema para decisiones de emergencia y que el benchmark no establece la fiabilidad de alertas en vivo ni las tasas de falsos positivos en eventos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante small (S) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en FP32 para evaluacion; se desconoce si hay versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch, Ultralytics) |
| Tamano de entrada | 928 px (letterbox de Ultralytics) |
| Clases de salida | 2 (`0 = flame`, `1 = smoke`) |
| Dataset de entrenamiento | fireviewer/fireviewer_fire_smoke_flame_v3_native |
| Modelo base | fireviewer/yolo26s-flame-smoke-V3-928px-v2 |
| Revision fijada | `8a98debd4d4ed6c19fce045f7e545f9d7df2688a` |
| SHA-256 de pesos | `f3fcb00b6db761c901ba78241332d98bf4dfc5a2d0d59e08efb403a7aaf7e7d1` |
| Tamano del repositorio | 1,4 GB |
| Runtime de evaluacion | Ultralytics 8.4.226, NVIDIA L4, FP32, batch 16 |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia YOLO26 en su variante small, implementado sobre la libreria Ultralytics. La arquitectura concreta de YOLO26 no se detalla en la informacion proporcionada; se trata de un detector de una sola etapa que produce directamente cajas y clases, sin etapa de propuesta de regiones. La entrada se procesa con letterbox a 928 px y la salida se post-procesa con NMS class-aware a IoU 0,70.

El entrenamiento parte del checkpoint V2 de fireviewer a 928 px y continua con 14 de 15 epocas adicionales registradas. Los aumentos documentados son solo de entrenamiento e incluyen gamma, compresion JPEG, velo atmosferico, cambios de balance de blancos y rotaciones pequenas. El dataset es fireviewer_fire_smoke_flame_v3_native, de origen propietario. No se especifica el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un detector de vision). El nombre "E30" denota el calendario acumulado previsto para las dos campanas de continuacion.

## Capacidades

- Deteccion de llama y humo visibles en imagenes RGB, con dos clases de salida (`flame`, `smoke`).
- Devolucion de etiquetas de clase, puntuaciones de confianza y cajas delimitadoras en coordenadas de pixel de la imagen original.
- Entrada nativa a 928 px, adecuada para objetos de tamano pequeno o medio en escenas amplias.
- Post-procesado con NMS class-aware configurable (IoU 0,70 en la evaluacion) y limite de detecciones (`max_det=300` en validacion, 100 en el cross-check COCOeval).
- Capacidad de ejecutarse en modo `end2end=False` y sin augmentacion en inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente perceptivo.
- No dispone de capacidades multilingues ni de generacion de texto.

## Casos de uso

- Revision offline de imagenes de vigilancia forestal: el detector procesa lotes de imagenes autorizadas y devuelve cajas de llama y humo para que un operador humano las revise, aprovechando su entrada de 928 px para captar columnas de humo lejanas.
- Evaluacion comparativa de modelos de deteccion de incendios: sirve como referencia frente a otros checkpoints de la misma familia (V2, V3) sobre el split filtrado de FASDD_CV, con metricas reproducibles (mAP50-95, recall a confianza 0,25).
- Etiquetado asistido y pre-anotacion: las cajas devueltas a confianza baja pueden usarse como propuestas para acelerar el etiquetado manual de nuevos datasets de fuego y humo.
- Analisis de falsos positivos en condiciones adversas: el modelo permite estudiar el efecto de brillos, nubes, niebla y vapor sobre las detecciones (5,61 % de imagenes negativas con al menos una deteccion a confianza 0,25 en el test filtrado).
- Investigacion sobre aumento de datos: dado que el autor documenta aumentos especificos (gamma, JPEG, velo atmosferico, balance de blancos), el checkpoint sirve para estudiar su impacto en la deteccion, aunque la evaluacion publicada no aisla su contribucion.
- Integracion en pipelines de vision con Ultralytics: al cargarse con `ultralytics==8.4.226`, puede incorporarse a flujos de procesamiento batch o a servicios de inferencia sobre GPU (por ejemplo, NVIDIA L4) para revision periodica de imagenes.
- Prototipado de sistemas de alerta temprana con supervision humana: el modelo puede generar candidatos de deteccion que un operador valide antes de cualquier accion, nunca como unico sistema de decision.

## Benchmarks y rendimiento

Validacion original del checkpoint (no son resultados de test FASDD_CV):

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 76,65 % | 69,28 % | 75,78 % | 47,48 % |

Test FASDD_CV V9 filtrado (9 de diciembre de 2026; 13.789 imagenes, 16.787 cajas de llama/humo, 4.863 imagenes negativas, 2.095 IDs solapados excluidos):

| Metrica | Test filtrado |
|---|---:|
| mAP50-95, evaluacion nativa Ultralytics | 49,63 % |
| mAP50-95, cross-check COCOeval, maxDets=100 | 49,67 % |
| Recall nativo en el mejor F1 medio del test | 69,60 % |
| Recall nativo menos recall de validacion del checkpoint | +0,32 pp |
| Recall de cajas a confianza 0,25, IoU 0,50 | 71,49 % |
| Imagenes negativas con al menos una deteccion a confianza 0,25 | 273 / 4.863 (5,61 %) |

El modelo quedo segundo por mAP50-95 nativo, cerca de V2. La evaluacion no aisla la contribucion de los aumentos adicionales de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,4 GB y la evaluacion se realizo en FP32 sobre NVIDIA L4, por lo que se espera un consumo moderado, aunque no se publica una cifra concreta.
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion oficial); por el tamano del modelo (variante small de YOLO26), es probable que quepa en GPUs de consumo, pero no se confirma en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; no se proporcionan requisitos minimos.
- Opciones de despliegue: Ultralytics 8.4.226 (runtime oficial de evaluacion) con `huggingface_hub` para descargar los pesos; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision de este tipo).
- Latencia y throughput: no disponibles; solo se conoce el entorno de evaluacion (L4, FP32, batch 16) sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP50-95 (test filtrado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30 | no disponible (variante S) | 928 px | 49,63 % (nativo) | AGPL-3.0 | Hugging Face |
| fireviewer/yolo26s-flame-smoke-V3-928px-v2 | no disponible (variante S) | 928 px | ligeramente superior segun el autor (no se publica cifra exacta) | AGPL-3.0 | Hugging Face |
| Otros detectores de fuego/humo de la familia YOLO | no disponible | variable | no disponible | variable | no disponible |

No se dispone de datos suficientes para comparar con alternativas externas a la familia fireviewer; la informacion proporcionada solo menciona V2 como referencia cercana.

## Limitaciones y advertencias

- El propio autor indica que el modelo es para investigacion, revision offline y evaluacion comparativa de imagenes autorizadas; no debe usarse como unico sistema para decisiones de emergencia.
- Humo tenue o lejano, fuegos pequenos, brillos, nubes, niebla y vapor pueden provocar omisiones o falsas alertas.
- El benchmark no establece la fiabilidad de alertas en vivo, las tasas de falsos positivos en eventos reales ni el origen geografico de las escenas.
- En el test filtrado, el 5,61 % de las imagenes negativas generaron al menos una deteccion a confianza 0,25, lo que indica un riesgo de falsos positivos a umbrales bajos.
- La evaluacion excluyo 2.095 IDs de test solapados; pueden permanecer escenas de linaje desconocido o casi duplicadas, por lo que no se garantiza independencia total.
- La comparacion entre test y validacion usa poblaciones de imagenes distintas y no constituye una ganancia de entrenamiento.
- Licencia AGPL-3.0: el uso comercial implica obligaciones de copyleft sobre el software derivado; las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- No se documentan sesgos demograficos ni linguisticos (no aplicables), pero si sesgos de dominio: camaras no familiares y condiciones atmosfericas no representadas pueden degradar el rendimiento.
- No se publican requisitos minimos de hardware ni cifras de latencia, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v3-e30
- Modelo base V2: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial de FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
