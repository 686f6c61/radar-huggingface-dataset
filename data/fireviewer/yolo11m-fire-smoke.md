# fireviewer/yolo11m-fire-smoke

## Resumen

YOLO11M Fire & Smoke es un detector de objetos basado en la arquitectura YOLO11 en su variante media (M), publicado por el usuario fireviewer en Hugging Face. El modelo detecta llama visible y humo en imagenes RGB, devolviendo etiquetas de clase, puntuaciones de confianza y cajas delimitadoras en coordenadas de pixel de la imagen de origen. Esta pensado para deteccion temprana de incendios forestales y vigilancia visual de fuego.

Se trata de un checkpoint historico (denominado E42) del entrenamiento YOLO11m, conservado por el autor para reproducibilidad y como origen de una conversion documentada a formato Cadryl. El modelo se entrena sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native` y se evalua sobre un subconjunto filtrado del conjunto de test FASDD_CV.

La relevancia practica del modelo radica en su tamano contenido (variante M de YOLO11, apta para GPUs de consumo) y en que el autor publica una evaluacion detallada sobre un benchmark externo (FASDD_CV), con metricas de mAP, recall y tasa de falsos positivos sobre imagenes negativas, lo que permite valorar su comportamiento mas alla de la validacion interna de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 variante M (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en FP32 para evaluacion; soporte de exportacion propio de Ultralytics) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clase en ingles: `fire`, `smoke`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`), libreria Ultralytics |
| Tamano del repositorio | 0.2 GB |
| Entrada | Imagen RGB, letterbox de Ultralytics, `imgsz=928` |
| Clases de salida | `0 = fire`, `1 = smoke` |
| Version de runtime evaluada | Ultralytics 8.4.210 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante media (M), un detector de objetos de una sola etapa de la familia Ultralytics. La inferencia se realiza con redimensionamiento letterbox a `imgsz=928` y posprocesamiento mediante NMS consciente de clase con IoU 0.70 y un maximo de 300 detecciones. La evaluacion documentada se ejecuto en una NVIDIA L4 en FP32 con lote de 16.

El checkpoint se entrena sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. La validacion original de entrenamiento reporta precision 67.51%, recall 61.98%, mAP50 65.07% y mAP50-95 38.63%. El autor aclara que estos valores corresponden a la validacion del checkpoint y no a resultados del test FASDD_CV. El modelo conserva la etiqueta de clase original `fire`, que en el benchmark se mapea a la categoria de llama de FASDD_CV sin modificar los nombres de salida del modelo. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Deteccion de llama visible y humo en imagenes RGB, con etiquetas de clase, confianza y cajas delimitadoras en coordenadas de pixel.
- Deteccion de objetos de dos clases (`fire`, `smoke`) mediante NMS consciente de clase.
- Inferencia sobre imagenes individuales a resolucion de entrada de 928 px.
- Integracion con la libreria Ultralytics (`YOLO`), lo que habilita exportacion a otros formatos y despliegue en distintos runtimes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision multimodal generativa, audio ni otras capacidades especiales.

## Casos de uso

- Vigilancia forestal con camaras fijas: el detector procesa fotogramas RGB y devuelve cajas de llama y humo, lo que permite generar alertas tempranas en torres de observacion o camaras de wildfire. Es adecuado por su tamano M y su resolucion de entrada de 928 px.
- Revision offline de imagenes autorizadas: el autor lo destina explicitamente a investigacion y revision offline, por lo que encaja en flujos de analisis posterior de capturas para auditoria o etiquetado asistido.
- Evaluacion comparativa de detectores de fuego: sirve como referencia historica reproducible (revision fijada y SHA-256 publicado) para comparar con otros checkpoints o conversiones.
- Filtrado previo en pipelines de imagenes: puede emplearse como primera etapa para descartar imagenes sin llama ni humo antes de un analisis mas costoso, usando umbrales de confianza ajustables.
- Monitorizacion de entornos industriales o rurales con camaras conocidas: util para detectar columnas de humo o llamas en escenas controladas, siempre con supervision humana.
- Generacion de candidatos para anotacion: las detecciones con confianza baja pueden servir para preetiquetar imagenes y acelerar la creacion de datasets de incendios.

## Benchmarks y rendimiento

Validacion original del checkpoint (no es resultado del test FASDD_CV):

| Metrica | Valor |
|---|---:|
| Precision | 67.51% |
| Recall | 61.98% |
| mAP50 | 65.07% |
| mAP50-95 | 38.63% |

Test FASDD_CV V9 filtrado (9 de diciembre de 2026; 13.789 imagenes, 16.787 cajas de llama/humo, 4.863 imagenes negativas; 2.095 IDs solapados excluidos):

| Metrica | Valor |
|---|---:|
| mAP50-95, evaluacion nativa Ultralytics | 46.79% |
| mAP50-95, cross-check COCOeval (maxDets=100) | 46.84% |
| Recall nativo en el mejor F1 medio del test | 69.05% |
| Recall nativo menos recall de validacion del checkpoint | +7.07 pp |
| Recall de cajas a confianza 0.25, IoU 0.50 | 69.15% |
| Imagenes negativas con al menos una deteccion a confianza 0.25 | 291 / 4.863 (5.98%) |

El autor advierte que el recall nativo es descriptivo y no un umbral de despliegue, y que la diferencia test/validacion usa poblaciones de imagenes distintas, por lo que no constituye una ganancia de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0.2 GB y la evaluacion se ejecuto en una NVIDIA L4 en FP32 con lote de 16.
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion documentada); por el tamano de la variante M, es probable que quepa en GPUs de consumo, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: libreria Ultralytics (`ultralytics==8.4.210`) con `huggingface_hub` para descargar los pesos; exportacion a otros formatos segun capacidades de Ultralytics (no detallado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros detectores de fuego y humo comparables (parametros, contexto, rendimiento, licencia) para establecer una comparativa rigurosa. No disponible.

## Limitaciones y advertencias

- Humo tenue o lejano, incendios pequenos, reflejos, nubes, niebla, vapor y camaras no familiares pueden provocar fallos de deteccion o falsas alertas.
- El benchmark no establece la fiabilidad de alertas en vivo, las tasas de falsos positivos en eventos reales ni el origen geografico de las escenas.
- No debe usarse como unico sistema para decisiones de emergencia.
- El subconjunto de test filtrado puede contener escenas de linaje desconocido o casi duplicadas; no garantiza independencia total.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y comercial; las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- Es un checkpoint historico distinto del reentrenamiento en A100; no es una copia byte a byte. Deben usarse sus etiquetas originales en las integraciones.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si en forma de detecciones espurias sobre imagenes negativas (5.98% a confianza 0.25 en el test filtrado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-fire-smoke
- Checkpoint evaluado: https://huggingface.co/fireviewer/yolo11m-fire-smoke-histrical-first
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
