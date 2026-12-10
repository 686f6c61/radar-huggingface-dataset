# fireviewer/yolo26s-flame-smoke-V3-928px

## Resumen

YOLO26S V3 es un detector de objetos basado en la arquitectura YOLO26 en su variante "s" (small), desarrollado por el usuario fireviewer y publicado en Hugging Face. Su tarea es la deteccion de llama y humo visibles en imagenes, devolviendo etiquetas de clase, puntuaciones de confianza y cajas delimitadoras en coordenadas de pixel de la imagen original. El modelo se distribuye como un checkpoint `best.pt` compatible con la libreria Ultralytics y forma parte de la campana FireViewer V3, orientada a la deteccion temprana de incendios forestales.

El checkpoint se entreno sobre 89.832 imagenes y se valido sobre 11.266, y se evalua a una resolucion de entrada de 928 px con post-procesamiento nativo end-to-end (sin NMS). Su relevancia actual radica en el creciente interes por sistemas de vision artificial para vigilancia de incendios, aunque su rendimiento en el test filtrado de FASDD_CV queda por debajo de otras variantes de la misma campana (V2 y E30).

El modelo tiene un tamano de repositorio de 1,2 GB, licencia AGPL-3.0 y pipeline de object-detection. No se dispone de informacion sobre el numero exacto de parametros ni sobre los idiomas soportados, ya que se trata de un modelo puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante small), deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (checkpoint FP32; compatible con exportacion Ultralytics) |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 en variante small, una arquitectura de deteccion de objetos de una sola etapa. El checkpoint evaluado emplea post-procesamiento nativo end-to-end, a diferencia de las variantes V2 y E30 de la misma campana, que usan la ruta NMS. La entrada es una imagen RGB con letterbox de Ultralytics a `imgsz=928`, y la salida son dos clases: `0 = flame` y `1 = smoke`.

El entrenamiento se realizo sobre 89.832 imagenes y se valido sobre 11.266, segun el "training receipt" publico. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens (no aplica) ni si hubo etapas de refinamiento tipo RLHF. El dataset asociado es `fireviewer/fireviewer_fire_smoke_flame_v3_native`. La evaluacion se ejecuto con Ultralytics 8.4.70 sobre una NVIDIA L4 en FP32 con batch 16.

## Capacidades

- Deteccion de llama y humo visibles en imagenes RGB, con etiquetas de clase, confianza y cajas delimitadoras en coordenadas de pixel.
- Post-procesamiento nativo end-to-end (sin NMS), lo que simplifica el pipeline de inferencia.
- Salida con dos clases: `flame` y `smoke`.
- Integracion con la libreria Ultralytics (`YOLO(...).predict(...)`).
- Capacidad de fijar umbrales de confianza, IoU y numero maximo de detecciones (`max_det`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente visual.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Vigilancia forestal con camaras fijas: el modelo puede procesar fotogramas de camaras de torre y emitir detecciones de humo o llama con cajas y confianza, adecuado por su resolucion de entrada de 928 px para objetos pequenos o distantes.
- Revision offline de imagenes historicas: util para auditar grandes lotes de imagenes ya capturadas, dado que el modelo esta pensado para "research, offline review and comparative evaluation of authorized imagery".
- Evaluacion comparativa de detectores: sirve como referencia dentro de la campana FireViewer V3 para comparar V2, E30 y V3 en el mismo test filtrado.
- Filtrado de falsos positivos en pipelines de alerta: al producir el menor numero de imagenes negativas activadas a confianza 0.25 (211 de 4.863, 4,34%), puede usarse como etapa de cribado conservadora.
- Analisis de imagenes de satelite o dron en entornos controlados: la deteccion de humo y llama en coordenadas de pixel permite georreferenciar detecciones si se dispone de metadatos de la camara.
- Prototipado en investigacion academica: al ser AGPL-3.0 y estar disponible en Hugging Face, facilita la reproducibilidad de experimentos de deteccion de incendios.

## Benchmarks y rendimiento

Resultados de validacion original del checkpoint (no son resultados del test FASDD_CV):

| Metrica | Valor |
|---|---:|
| Precision | 63,45 % |
| Recall | 56,02 % |
| mAP50 | 60,15 % |
| mAP50-95 | 35,87 % |

Resultados en el test FASDD_CV V9 filtrado (9 de diciembre de 2026; 13.789 imagenes, 16.787 cajas de llama/humo, 4.863 imagenes negativas, 2.095 IDs solapados excluidos):

| Metrica | Valor |
|---|---:|
| mAP50-95, evaluacion nativa Ultralytics | 43,58 % |
| mAP50-95, verificacion cruzada COCOeval (maxDets=100) | 43,69 % |
| Recall nativo en el mejor F1 medio del test | 61,69 % |
| Recall nativo menos recall de validacion del checkpoint | +5,68 pp |
| Recall de cajas a confianza 0,25, IoU 0,50 | 64,14 % |
| Imagenes negativas con al menos una deteccion a confianza 0,25 | 211 / 4.863 (4,34 %) |

El autor indica que V3 produjo el menor numero de imagenes negativas activadas a confianza 0,25, pero tambien menor recall y menor AP que V2 y E30. No se han publicado en la informacion disponible los valores numericos concretos de V2 y E30 para una comparacion directa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint se evaluo en FP32 sobre una NVIDIA L4 (24 GB), con batch 16 a `imgsz=928`.
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion oficial), asi como GPUs de gama profesional con al menos 8-16 GB de VRAM para inferencia en FP32; no se especifican requisitos minimos.
- Cabe en GPU de consumo: probablemente si en modelos como RTX 3060/4060/4090 por el tamano reducido de la variante "s", aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Ultralytics (requiere `ultralytics==8.4.70` y `huggingface_hub`), con posibilidad de exportacion a otros formatos segun la libreria Ultralytics (no detallado).
- Latencia y throughput: no disponibles; solo se indica que la evaluacion se hizo con batch 16 en L4 FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP50-95 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26S V3 (este) | no disponible | no aplica | 43,58 % (FASDD_CV filtrado) | AGPL-3.0 | Hugging Face |
| FireViewer V2 | no disponible | no aplica | superior a V3 segun autor | no disponible | misma campana |
| FireViewer E30 | no disponible | no aplica | superior a V3 segun autor | no disponible | misma campana |

No se dispone de datos numericos concretos de V2 y E30 en la informacion proporcionada, solo la afirmacion cualitativa del autor de que V3 tiene menor recall y menor AP que ambas. No se identifican otros modelos comparables con datos suficientes.

## Limitaciones y advertencias

- Humo tenue o distante, fuegos pequenos, reflejos, nubes, niebla, vapor y camaras no familiares pueden provocar fallos de deteccion o falsas alarmas.
- El benchmark no establece la fiabilidad de alertas en vivo, las tasas reales de falsa alarma ni el origen geografico de los datos.
- No debe usarse como unico sistema para decisiones de emergencia.
- El test filtrado excluye 2.095 IDs solapados conocidos, pero pueden persistir escenas de linaje desconocido o casi duplicadas; no garantiza independencia total.
- La diferencia entre recall de test y validacion (+5,68 pp) se calcula sobre poblaciones de imagenes distintas y no representa una ganancia de entrenamiento.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; revisar compatibilidad para uso comercial.
- Las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- El resultado a umbral fijo no aisla el efecto de la ruta de post-procesamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px
- Dataset asociado: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
