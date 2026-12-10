# fireviewer/yolo26s-flame-smoke-l4

## Resumen

YOLO26S Flame Smoke L4 es un detector de objetos especializado en llama visible y humo, desarrollado por fireviewer y publicado en Hugging Face bajo el identificador `fireviewer/yolo26s-flame-smoke-l4`. Se basa en la arquitectura YOLO26s de Ultralytics y está entrenado sobre el dataset propietario `fireviewer/fireviewer_fire_smoke_flame_v3_native`, con 89.832 imágenes de entrenamiento y 11.266 de validación. Devuelve etiquetas de clase (0 = flame, 1 = smoke), puntuaciones de confianza y cajas delimitadoras en coordenadas de píxel de la imagen original.

El modelo está pensado para investigación, revisión offline y evaluación comparativa de imágenes autorizadas, no para sistemas de alerta en tiempo real. Su relevancia actual radica en que forma parte de la campaña FireViewer V3 y emplea el post-procesado nativo end-to-end de YOLO26 (sin NMS), una ruta distinta a la usada en las versiones V2 y E30 del mismo autor. El checkpoint evaluado se publica en el repositorio `fireviewer/yolo26s-flame-smoke-V3-928px`, fijado a la revisión `0a34e74ba453952b253b8858d6e145884b674250`, con entrada RGB a `imgsz=928`.

La información disponible no detalla el número de parámetros ni la longitud de contexto (no aplica a un detector), pero sí las métricas de evaluación sobre el split de test FASDD_CV filtrado: mAP50–95 del 43,58 % con evaluación nativa de Ultralytics y 43,69 % con COCOeval, junto a una recall nativa del 61,69 % en el punto de mejor F1 medio. El modelo se distribuye con licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), detector de objetos de una etapa con post-procesado nativo end-to-end |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (evaluado en FP32; el formato `.pt` admite exportación a otros formatos vía Ultralytics) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics); exportable a otros formatos mediante Ultralytics |
| Tarea | Detección de objetos (object-detection) |
| Clases | 0 = flame, 1 = smoke |
| Resolución de entrada | 928 px (`imgsz=928`), letterbox de Ultralytics |
| Entorno de evaluación | Ultralytics 8.4.70, NVIDIA L4, FP32, batch 16 |
| Revisión fijada | `0a34e74ba453952b253b8858d6e145884b674250` |
| SHA-256 de `best.pt` | `c8d369709eca946658e72ec9212aefa84550faa668fcdf45920fb44a5d475adf` |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26s de Ultralytics, es decir, una red de detección de una etapa con backbone y cabeza propios de la familia YOLO26. La innovación destacable de esta variante es el uso de post-procesado nativo end-to-end (`end2end=True`), que sustituye la ruta clásica de NMS empleada en las versiones V2 y E30 del mismo autor. La evaluación se realizó a 928 px con letterbox de Ultralytics, batch 16, en una NVIDIA L4 y en FP32.

El entrenamiento se describe en la model card como "training receipt" público: 89.832 imágenes de entrenamiento y 11.266 de validación, sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. No se detalla la composición del dataset, el número de tokens (no aplica), ni si hubo etapas de RLHF/DPO (no aplica a un detector). La validación original del checkpoint reporta Precision 63,45 %, Recall 56,02 %, mAP50 60,15 % y mAP50–95 35,87 %, valores que la propia model card advierte que no son resultados del test FASDD_CV. La evaluación de test se hizo sobre un subconjunto filtrado de FASDD_CV con 13.789 imágenes, 16.787 cajas de llama/humo y 4.863 imágenes negativas, excluyendo previamente 2.095 IDs de test con solapamiento conocido.

## Capacidades

- Detección de llama visible y humo en imágenes RGB, con etiqueta de clase, confianza y caja delimitadora en coordenadas de píxel de la imagen original.
- Detección end-to-end sin NMS (`end2end=True`), lo que simplifica el pipeline de post-procesado.
- Funcionamiento a resolución de 928 px, adecuado para escenas con humo o llama de tamaño moderado.
- Salida compatible con el ecosistema Ultralytics (`result.boxes`, `result.names`), lo que facilita su integración en pipelines existentes.
- Capacidad de procesar lotes (batch) en GPU; en la evaluación se usó batch 16.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, por no ser un modelo de lenguaje.
- No dispone de modo thinking, visión multimodal, audio ni otras capacidades generativas.

## Casos de uso

- Revisión offline de imágenes de vigilancia forestal: el detector permite etiquetar grandes lotes de imágenes ya capturadas para revisión posterior por parte de analistas, con cajas y confianzas exportables a un sistema de anotación.
- Evaluación comparativa de detectores de fuego: al publicarse con revisión fijada y SHA-256, sirve como referencia reproducible frente a V2 y E30 en el mismo split FASDD_CV filtrado.
- Filtrado previo en archivos históricos de cámaras: procesar imágenes negativas con una tasa de disparo del 4,34 % a confianza 0,25 para reducir el volumen de imágenes que un revisor humano debe inspeccionar.
- Investigación académica sobre detección de humo y llama: el modelo y sus métricas permiten reproducir experimentos y comparar arquitecturas YOLO26 frente a otras familias.
- Integración en pipelines de anotación asistida: las cajas generadas pueden precargarse en herramientas de etiquetado para acelerar la creación de nuevos datasets.
- Despliegue en entornos con GPU NVIDIA L4 o similar para inferencia por lotes en FP32, dado que la evaluación se realizó en ese hardware y precisión.
- No se recomienda su uso como único sistema de alerta temprana en producción, según advierte la propia model card.

## Benchmarks y rendimiento

Resultados sobre el test FASDD_CV V9 filtrado (13.789 imágenes, 16.787 cajas, 4.863 negativas, 2.095 IDs solapados excluidos):

| Metrica | Valor |
|---|---:|
| mAP50–95, evaluación nativa Ultralytics | 43,58 % |
| mAP50–95, verificación cruzada COCOeval (maxDets=100) | 43,69 % |
| Recall nativa en el mejor F1 medio del test | 61,69 % |
| Recall nativa menos recall de validación del checkpoint | +5,68 pp |
| Recall de cajas a confianza 0,25 e IoU 0,50 | 64,14 % |
| Imágenes negativas con al menos una detección a confianza 0,25 | 211 / 4.863 (4,34 %) |

Validación original del checkpoint (no es test FASDD_CV):

| Precision | Recall | mAP50 | mAP50–95 |
|---:|---:|---:|---:|
| 63,45 % | 56,02 % | 60,15 % | 35,87 % |

La model card indica que este modelo produjo el menor número de imágenes negativas disparadas a confianza 0,25, pero también menor recall y menor AP que V2 y E30. No se publican en la información disponible resultados comparativos numéricos de V2 y E30 en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (1,2 GB) y el uso de FP32 en la evaluación, se requiere una GPU con al menos varios GB de VRAM, pero no se especifica una cifra concreta.
- GPU recomendadas: la evaluación se realizó en NVIDIA L4; no se documentan otras GPU recomendadas.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.70`) con `huggingface_hub` para descargar los pesos; exportación a otros formatos vía Ultralytics (no detallada).
- Latencia y throughput: no disponibles; solo se documenta batch 16, FP32 y resolución 928 px en L4.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Test | mAP50–95 | Licencia |
|---|---|---|---|---|---|
| YOLO26S Flame Smoke L4 (este) | YOLO26s, end-to-end | flame, smoke | FASDD_CV filtrado | 43,58 % (nativo) / 43,69 % (COCOeval) | AGPL-3.0 |
| FireViewer V2 | YOLO (post-procesado con NMS) | flame, smoke | FASDD_CV filtrado | no disponible numéricamente; la model card indica mayor recall y AP que este modelo | no disponible |
| FireViewer E30 | YOLO (post-procesado con NMS) | flame, smoke | FASDD_CV filtrado | no disponible numéricamente; la model card indica mayor recall y AP que este modelo | no disponible |
| Otros detectores genéricos (p. ej. YOLO26s base COCO) | YOLO26s | 80 clases COCO | COCO | no disponible en esta información | AGPL-3.0 (Ultralytics) |

La comparación cuantitativa con V2 y E30 no está publicada en la información disponible; solo se afirma cualitativamente que este modelo tiene menor recall y AP pero menos falsos positivos sobre imágenes negativas.

## Limitaciones y advertencias

- Humo tenue o lejano, fuegos pequeños, reflejos, nubes, niebla y vapor pueden provocar fallos de detección o falsas alertas.
- Cámaras no vistas durante el entrenamiento pueden degradar el rendimiento.
- El benchmark no establece la fiabilidad de alertas en vivo, las tasas de falsa alarma en el mundo real ni el origen geográfico de las imágenes.
- No debe usarse como único sistema para decisiones de emergencia.
- El split de test puede contener escenas de linaje desconocido o casi duplicadas; no se garantiza independencia total.
- La diferencia entre test y validación (+5,68 pp de recall) usa poblaciones de imágenes distintas y no debe interpretarse como una mejora de entrenamiento.
- El resultado a umbral fijo no aísla el efecto de la ruta de post-procesado.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; las imágenes de entrenamiento y evaluación conservan sus propios términos de origen.
- No se detallan sesgos conocidos ni limitaciones idiomáticas (no aplica).
- Riesgo de alucinación no aplica (no es un modelo generativo); el riesgo equivalente es la falsa detección.

## Enlaces

- Hugging Face: https://huggingface.co/fireviewer/yolo26s-flame-smoke-l4
- Checkpoint evaluado: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Ultralytics: https://github.com/ultralytics/ultralytics
