# fireviewer/yolo26s-flame-smoke-V3-928px-v2

## Resumen

YOLO26s-flame-smoke-V3-928px-v2 es un detector de objetos especializado en llama y humo, desarrollado por el usuario fireviewer. Se trata de un ajuste fino (fine-tuning) del checkpoint original V3 de la misma familia, entrenado durante 15 epocas adicionales sobre una GPU NVIDIA L4. El modelo parte de la arquitectura YOLO26 en su variante "s" (small) y opera con un tamano de entrada de 928 pixeles, resultado de alinear el tamano solicitado de 920 px a la rejilla del modelo.

El modelo resuelve una tarea concreta: detectar llama y humo visibles en imagenes RGB, devolviendo etiquetas de clase (0 = flame, 1 = smoke), puntuaciones de confianza y cajas delimitadoras en coordenadas de pixel de la imagen original. Es relevante para investigacion y evaluacion comparativa de sistemas de deteccion temprana de incendios forestales, aunque el propio autor advierte que no debe usarse como unico sistema para decisiones de emergencia.

El checkpoint evaluado se publica con revision fijada y hash SHA-256 verificable, lo que facilita la reproducibilidad. El repositorio ocupa 1,5 GB y la licencia declarada es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante small), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye `best.pt` en FP32 para evaluacion) |
| Idiomas soportados | no disponible (modelo de vision; etiquetas en ingles: flame, smoke) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch, libreria Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 en variante small, ajustado a partir del checkpoint fireviewer/yolo26s-flame-smoke-V3-928px. Se entreno durante 15 epocas adicionales sobre NVIDIA L4, con un tamano de entrada solicitado de 920 px que se alineo a 928 px. El corpus mixto de entrenamiento y validacion contenia 125.763 imagenes de entrenamiento y 16.023 de validacion, procedentes de FireViewer V3 y FireAndSmoke v1. El dataset declarado es fireviewer/fireviewer_fire_smoke_flame_v3_native.

La inferencia se realiza con Ultralytics 8.4.226, letterbox de Ultralytics, `imgsz=928`, NMS consciente de clase con IoU 0.70 y un maximo de 300 detecciones. La evaluacion se hizo en FP32, batch de 16, sin augmentacion y con `end2end=False`. No se especifican en la informacion disponible detalles sobre composicion exacta del dataset, uso de RLHF/DPO (no aplica a deteccion) ni innovaciones de decodificacion especulativa.

## Capacidades

- Deteccion de llama y humo visibles en imagenes RGB, con dos clases: `0 = flame`, `1 = smoke`.
- Salida de cajas delimitadoras en coordenadas de pixel de la imagen original, junto con confianza por deteccion.
- Procesamiento de imagenes a 928 px de entrada con letterbox de Ultralytics.
- NMS consciente de clase configurable (IoU 0.70 en la evaluacion).
- Integracion directa con la libreria Ultralytics (`YOLO`), lo que permite pipelines de inferencia por lotes.
- Capacidad de trabajar sobre imagenes con multiples instancias (hasta 300 detecciones por imagen en la configuracion evaluada).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por deteccion.

## Casos de uso

- Revision offline de imagenes de vigilancia forestal: el modelo permite filtrar lotes de imagenes autorizadas y priorizar aquellas con presencia de llama o humo, usando `conf=0.25` como punto de partida ajustable por camara.
- Evaluacion comparativa de detectores de incendios: al publicarse con revision fijada y hash, sirve como referencia reproducible frente a otros checkpoints de la misma familia (por ejemplo, E30) sobre el subconjunto filtrado de FASDD_CV.
- Investigacion academica sobre deteccion temprana de humo: la salida de cajas y confianzas permite analizar falsos positivos por glare, nubes, niebla o vapor, tal como advierte el autor.
- Preprocesado en pipelines de analitica de video: integrado con Ultralytics, puede ejecutarse por fotogramas para generar eventos candidatos que luego revise un operador humano.
- Auditoria de calidad de datasets de incendios: el modelo puede usarse para detectar imagenes negativas mal etiquetadas o escenas con solapamiento conocido, dado que el autor documenta 2.095 IDs solapados excluidos en la evaluacion.
- Prototipado de sistemas de alerta con supervision humana: util para validar umbrales de confianza y tasas de disparo en imagenes negativas (5,41% a confianza 0.25 en el test filtrado) antes de cualquier despliegue real.
- Docencia y demostraciones de vision por computador: el ejemplo de inferencia incluido en la model card facilita reproducir el flujo completo con `huggingface_hub` y `ultralytics`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test FASDD_CV V9 filtrado (13.789 imagenes, 16.787 cajas de llama/humo, 4.863 imagenes negativas, tras excluir 2.095 IDs solapados):

| Metrica | Valor |
|---|---:|
| mAP50-95, evaluacion nativa Ultralytics | 50,07% |
| mAP50-95, verificacion cruzada COCOeval (maxDets=100) | 50,09% |
| Recall nativo en el mejor F1 medio del test | 69,89% |
| Recall nativo menos recall de validacion del checkpoint | +1,18 pp |
| Recall de cajas a confianza 0.25, IoU 0.50 | 71,60% |
| Imagenes negativas con al menos una deteccion a confianza 0.25 | 263 / 4.863 (5,41%) |

Validacion original del entrenamiento (no son resultados del test FASDD_CV):

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 76,61% | 68,71% | 75,70% | 47,36% |

Segun el autor, el modelo quedo primero por mAP50-95 nativo en este test, 0,44 puntos porcentuales por delante de E30, y disparo 10 negativos menos a confianza 0.25, diferencia que el propio autor califica de descriptiva y no concluyente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la evaluacion se realizo en NVIDIA L4 en FP32 con batch 16 e `imgsz=928`.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento y evaluacion). Por tratarse de una variante small de YOLO26, es esperable que quepa en GPU de consumo, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: libreria Ultralytics (`ultralytics==8.4.226`) con pesos `best.pt` descargados via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP50-95 (test filtrado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-flame-smoke-V3-928px-v2 | no disponible (variante small) | 928 px | 50,07% | AGPL-3.0 | Hugging Face |
| E30 (mismo test) | no disponible | no disponible | 49,63% (0,44 pp por debajo) | no disponible | no disponible |
| yolo26s-flame-smoke-V3-928px (modelo base) | no disponible | 928 px | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otras familias de detectores de incendios en la informacion proporcionada.

## Limitaciones y advertencias

- Humo tenue o lejano, incendios pequenos, brillos, nubes, niebla y vapor pueden provocar fallos de deteccion o falsas alarmas, segun el propio autor.
- El benchmark no establece fiabilidad de alerta en vivo, tasas de falsa alarma en eventos reales ni origen geografico de los datos.
- No debe usarse como unico sistema para decisiones de emergencia.
- El test filtrado excluye 2.095 IDs solapados conocidos, pero pueden quedar escenas de linaje desconocido o casi duplicadas; no garantiza independencia total.
- La diferencia de 0,44 pp frente a E30 es descriptiva y no demuestra una ventaja general.
- El recall nativo se calcula en la confianza que maximiza el F1 medio del test y es descriptivo, no un umbral de despliegue.
- Licencia AGPL-3.0: impone obligaciones de distribucion del codigo fuente a quien despliegue el modelo en red; revisar implicaciones para uso comercial.
- Las imagenes de entrenamiento y evaluacion conservan sus propias condiciones de origen.
- No se documentan sesgos demograficos ni linguisticos por tratarse de un modelo de vision sin texto; los sesgos relevantes son los del dataset de incendios (geografia, condiciones de camara, iluminacion).
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y negativos documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px-v2
- Modelo base: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px
- Dataset: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
