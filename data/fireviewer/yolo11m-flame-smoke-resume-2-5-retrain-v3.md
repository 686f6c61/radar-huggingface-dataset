# fireviewer/yolo11m-flame-smoke-resume-2.5-retrain-v3

## Resumen

YOLO11m-flame-smoke-resume-2.5-retrain-v3 es un modelo de detección de objetos basado en la arquitectura YOLO11 en su variante mediana (M), desarrollado por el usuario fireviewer y publicado en Hugging Face bajo licencia AGPL-3.0. El modelo está especializado en la detección de llama visible y humo en imágenes RGB, devolviendo etiquetas de clase, puntuaciones de confianza y cajas delimitadoras en coordenadas de píxel de la imagen de origen. Se distribuye como un checkpoint de pesos `best.pt` compatible con la librería Ultralytics.

El modelo deriva de un checkpoint histórico de FireViewer y ha sido reentrenado sobre el conjunto de datos `fireviewer/fireviewer_fire_smoke_flame_v3_native`. Su relevancia radica en que aborda una tarea crítica de vigilancia medioambiental (detección temprana de incendios forestales) y publica una evaluación detallada sobre el conjunto de test FASDD_CV filtrado, con métricas de mAP, recall y tasa de falsos positivos sobre imágenes negativas, lo que facilita una comparación rigurosa frente a alternativas.

La evaluación reportada se realizó a una resolución de entrada de 928 píxeles con `imgsz=928`, un tamaño superior al estándar de 640 de YOLO, lo que favorece la detección de objetos pequeños como conatos de llama o columnas de humo distantes. El checkpoint evaluado está fijado a una revisión concreta con hash SHA-256 verificable, lo que permite reproducibilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante mediana, M) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (se distribuye `best.pt` en FP32; compatible con exportación Ultralytics a otros formatos) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase son `flame` y `smoke`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch, Ultralytics) |
| Resolución de entrada evaluada | 928 px (`imgsz=928`) |
| Clases de salida | 0 = flame, 1 = smoke |
| Tamaño del repositorio | 3,2 GB |
| Versión de Ultralytics evaluada | 8.4.210 |
| Revisión fijada | `62a7114bd6db0438801c222821abe723cf1d434f` |
| SHA-256 de pesos | `5a05cac7469e56673962ba43296c51dad7a27322afb23579bc8bf70c1cd31a5c` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante mediana, una red neuronal convolucional de detección de objetos de una sola etapa con extracción de características multi-escala, típica de la familia YOLO de Ultralytics. La salida es un conjunto de cajas delimitadoras con etiqueta de clase (llama o humo) y confianza, tras aplicar supresión no máxima consciente de clase con un umbral de IoU de 0,70. El preprocesado usa el letterbox de Ultralytics sobre imágenes RGB.

El entrenamiento se realizó sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`, derivado de un checkpoint histórico de FireViewer. La model card indica que el entrenamiento se ejecutó en una GPU A100 (de ahí el sufijo "A100" en el nombre), aunque la evaluación del benchmark se realizó en una NVIDIA L4 en FP32 con batch de 16. El checkpoint retenido es idéntico byte a byte al checkpoint de continuación aumentada archivado en la model card original. No se detalla en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento más allá de las estándar de Ultralytics.

## Capacidades

- Detección de llama visible en imágenes RGB con etiqueta de clase `flame` y caja delimitadora.
- Detección de humo en imágenes RGB con etiqueta de clase `smoke` y caja delimitadora.
- Salida de puntuaciones de confianza por detección, lo que permite ajustar umbrales según el caso de uso.
- Funcionamiento a resolución de entrada de 928 píxeles, adecuado para objetos pequeños o distantes.
- Inferencia por imagen (no se documenta procesamiento de vídeo en streaming, aunque el pipeline de Ultralytics lo permite).
- Compatible con el ecosistema Ultralytics para exportación a otros formatos (ONNX, TensorRT, etc., según las capacidades de la librería, no verificadas en la información disponible).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión por computador.

## Casos de uso

- Vigilancia forestal con torres de cámara: el modelo puede procesar imágenes periódicas de cámaras fijas en entornos forestales para generar alertas tempranas de conato de incendio, aprovechando su resolución de entrada de 928 px para detectar columnas de humo lejanas.
- Revisión offline de imágenes satelitales o aéreas: permite filtrar grandes volúmenes de imágenes autorizadas para identificar candidatos con presencia de humo o llama, reduciendo el trabajo manual de revisión.
- Evaluación comparativa de detectores de incendios: sirve como referencia reproducible (revisión y SHA-256 fijados) para comparar el rendimiento de otros modelos de detección de llama y humo sobre el mismo test FASDD_CV filtrado.
- Monitorización de infraestructuras críticas: cámaras en subestaciones eléctricas, plantas industriales o vertederos pueden usar el detector para alertar de humo o llama incipiente, con revisión humana posterior.
- Investigación en visión por computador aplicada a desastres: el modelo y su benchmark documentado facilitan estudios sobre detección de objetos pequeños, falsos positivos en imágenes negativas (7,38 % de disparos a confianza 0,25) y robustez ante condiciones adversas.
- Sistemas de apoyo a la decisión en emergencias: como componente de un pipeline más amplio, el detector puede priorizar imágenes para que operadores humanos las revisen, sin sustituir la decisión humana.
- Análisis de imágenes históricas o de archivo: permite etiquetar retroactivamente conjuntos de imágenes con presencia de humo o llama para construir datasets o auditorías.

## Benchmarks y rendimiento

Validación original del entrenamiento (almacenada con el checkpoint, no es resultado del test FASDD_CV):

| Métrica | Valor |
|---|---:|
| Precisión | 67,93 % |
| Recall | 63,36 % |
| mAP50 | 66,10 % |
| mAP50–95 | 39,18 % |

Test FASDD_CV V9 filtrado (9 de diciembre de 2026; 13.789 imágenes, 16.787 cajas de llama/humo, 4.863 imágenes negativas; 2.095 IDs solapados excluidos):

| Métrica | Test filtrado |
|---|---:|
| mAP50–95, evaluación nativa Ultralytics | 47,03 % |
| mAP50–95, verificación cruzada COCOeval, maxDets=100 | 47,08 % |
| Recall nativo en el mejor F1 medio del test | 69,89 % |
| Recall nativo menos recall de validación del checkpoint | +6,53 pp |
| Recall de cajas a confianza 0,25, IoU 0,50 | 70,82 % |
| Imágenes negativas con al menos una detección a confianza 0,25 | 359 / 4.863 (7,38 %) |

La model card indica que, a confianza 0,25, este modelo generó menos disparos en imágenes negativas que E10 (359 frente a 426), pero tuvo menor recall y mAP50–95 en este benchmark. No se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un YOLO11m a 928 px en FP32 se requiere típicamente entre 2 y 4 GB de VRAM, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: la evaluación se realizó en una NVIDIA L4 en FP32; el entrenamiento se realizó en una A100. Cualquier GPU con al menos 8 GB de VRAM debería poder ejecutar inferencia, si bien no se documenta.
- Cabe en GPU de consumo: probablemente sí en tarjetas como RTX 3060, 4060, 4070 o superiores, dado el tamaño mediano del modelo, aunque no se confirma en la información disponible.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.210`) es el runtime documentado; la exportación a ONNX, TensorRT u otros formatos es posible a través de Ultralytics pero no se verifica en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolución | mAP50–95 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo11m-flame-smoke-resume-2.5-retrain-v3 | YOLO11m | 928 px | 47,03 % (FASDD_CV filtrado) | AGPL-3.0 | Hugging Face, 833 descargas |
| E10 (referenciado en la model card) | no disponible | no disponible | menor que este modelo en el mismo test | no disponible | no disponible |
| YOLO11m base (Ultralytics) | YOLO11m | 640 px estándar | no evaluado en FASDD_CV en la información disponible | AGPL-3.0 | Ultralytics / Hugging Face |

La model card solo menciona explícitamente a E10 como comparación en el mismo benchmark (con 426 disparos en negativas frente a 359 de este modelo, pero mayor recall y mAP50–95). No se dispone de datos de otros detectores de llama/humo comparables en la información proporcionada.

## Limitaciones y advertencias

- Humo tenue o distante, incendios pequeños, deslumbramientos, nubes, niebla y vapor pueden provocar falsos negativos o falsas alertas, según advierte la model card.
- El benchmark no establece la fiabilidad de alertas en vivo, la tasa de falsos positivos a nivel de evento real ni el origen geográfico de las imágenes.
- No debe usarse como único sistema para decisiones de emergencia; se requiere revisión humana.
- El test filtrado excluyó 2.095 IDs solapados conocidos, pero pueden persistir escenas con linaje desconocido o casi duplicadas; no hay garantía de independencia total.
- La tasa de disparo en imágenes negativas a confianza 0,25 es del 7,38 % (359 de 4.863), lo que implica una carga de revisión no despreciable en producción.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red; las imágenes de entrenamiento y evaluación conservan sus propios términos de origen.
- No se documentan sesgos geográficos ni demográficos; el modelo se limita a detectar llama y humo visibles, sin capacidades de lenguaje, razonamiento ni tool calling.
- El modelo está pensado para investigación, revisión offline y evaluación comparativa de imágenes autorizadas, no para uso operativo sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-2.5-retrain-v3
- Dataset: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial del test FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics: https://docs.ultralytics.com
