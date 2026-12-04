# Asher-1/AnyLabeling-GGUF

## Resumen

AnyLabeling-GGUF es un repositorio de artefactos de pesos en formato GGUF publicados por el usuario Asher-1 para su uso con AICore, un servicio de assets asociado al ecosistema de ACloudViewer y X-AnyLabeling. No se trata de un modelo de lenguaje único, sino de una colección de 161 ficheros GGUF que cubren 167 registros del catálogo de tareas de AICore, orientados a visión por computador: detección de objetos, segmentación, grounding, clasificación, atributos y captioning. Los pesos provienen de arquitecturas conocidas como YOLO, D-FINE, DEIMv2, RT-DETR, RF-DETR, GroundingDINO, Florence-2 y modelos de atributos PULC, convertidos a GGUF mediante el conversor ultralytics-ggml.

El repositorio no contiene un modelo entrenado por el autor: es una publicación de artefactos convertidos desde checkpoints originales, con manifiesto de tamaños, hashes SHA-256 y licencias por fichero. El dato de 1.715.827 parámetros que aparece en metadatos no es representativo del conjunto, ya que el repositorio ocupa 22,7 GB y agrupa decenas de modelos de distinto tamaño y familia. La relevancia de esta publicación es operativa: permite a AICore descargar de forma explícita y verificable los pesos de inferencia de visión sin empaquetarlos en la rueda de Python.

La licencia es mixta (mixed-model-licenses) y depende de cada familia incluida; algunas variantes DEIMv2 tienen términos no comerciales y DINOv3 añade condiciones upstream adicionales. No hay información sobre idiomas soportados ni sobre pipeline declarado, y el repositorio no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: YOLO, D-FINE, DEIMv2 (con DINOv3 o HGNetv2), RT-DETR, RT-DETRv2, RF-DETR, GroundingDINO, Florence-2, PULC |
| Parametros totales | no disponible (el metadato 1.715.827 no representa el conjunto; repo de 22,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | f32, f16 y q8 según fichero (p. ej. groundingdino-swinb-source-q8-f32) |
| Idiomas soportados | no disponible |
| Licencia | mixed-model-licenses (por fichero: Apache-2.0, MIT, AGPL-3.0, DEIMv2 no comercial, DINOv3) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: agrupa pesos convertidos a GGUF desde checkpoints originales de terceros. Las familias incluidas cubren detectores en tiempo real (D-FINE, DEIMv2, RT-DETR, RT-DETRv2, RF-DETR), detectores abiertos por texto (GroundingDINO en variantes Swin-B y Swin-T, más un modelo fused y openvision-countgd), modelos de atributos (PULC person y vehicle), captioning y visión-lenguaje (Florence-2 large fine-tuned en f16 y f32) y clasificadores YOLO que también se consumen para ReID.

La conversión se realizó con el conversor ultralytics-ggml en el commit 7c3e610a2a1f05c2be533e63a6f91e547bd17398, tomando como referencia la revisión de configuración de X-AnyLabeling 52017c623014d5c8f23bce90761d9f1df9a8a9e1. Los snapshots de conversión se conservan en sources/ACloudViewer y el manifiesto manifest.json registra tamaños exactos, SHA-256, checkpoints y configuraciones de origen, identidades de conversión y licencia por fichero; SHA256SUMS permite verificar la integridad de todos los payloads. La model card advierte explícitamente que la publicación acredita disponibilidad e identidad, pero que la exactitud numérica, la estabilidad y la cualificación por backend quedan como puertas de aceptación separadas.

## Capacidades

- Detección de objetos en tiempo real con familias D-FINE, DEIMv2, RT-DETR, RT-DETRv2 y RF-DETR, en variantes nano, small, medium, large y xlarge según familia.
- Segmentación de instancias con las variantes dfine_seg (n, s, m, l, x) sobre COCO.
- Detección abierta guiada por texto con GroundingDINO (Swin-B y Swin-T) y openvision-countgd.
- Clasificación de imágenes mediante encoders YOLO, reutilizados también para tareas de ReID.
- Atributos de persona y vehículo con los modelos PULC (pulc-person y pulc-vehicle).
- Captioning y descripción visual con Florence-2 large fine-tuned en f16 y f32.
- Conversión y ejecución en formato GGUF, apta para backends compatibles con GGML.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural generativo.

## Casos de uso

- Etiquetado asistido de imágenes: integración en X-AnyLabeling para preanotar bounding boxes con D-FINE o RF-DETR y reducir el trabajo manual en flujos de anotación.
- Detección en producción con requisitos de latencia: los modelos RT-DETR y RF-DETR en variantes nano/small permiten inferencia en tiempo real sobre vídeo o cámaras IP en entornos con GPU modesta.
- Búsqueda visual por texto: GroundingDINO permite localizar objetos descritos en lenguaje natural sin catálogo cerrado de clases, útil en inspección industrial o análisis de escenas abiertas.
- Segmentación de instancias para pipelines de visión: las variantes dfine_seg generan máscaras por objeto para conteo, medición de áreas o seguimiento.
- Atribución de personas y vehículos: los modelos PULC aportan clasificación de atributos (por ejemplo, tipo de vehículo o características de persona) para analítica de vídeo y control de accesos.
- Descripción automática de imágenes: Florence-2 large fine-tuned permite generar captions y descripciones estructuradas para indexación de archivos multimedia o accesibilidad.
- Reidentificación: los encoders YOLO de clasificación almacenados una sola vez se reutilizan para tareas de ReID en sistemas de seguimiento multi-cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la exactitud numérica, la estabilidad y la cualificación por backend quedan como puertas de aceptación separadas y no se aportan métricas (mAP, latencia, throughput) en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del fichero. Los pesos f32 de detectores grandes (D-FINE L/X, RT-DETR L/X, Florence-2 large) requieren más memoria que las variantes nano/small, y los ficheros q8 y f16 reducen la huella.
- GPU recomendadas: no especificadas por el autor. Por el tamaño típico de estas familias, las variantes nano/small son aptas para GPU de consumo (RTX 3060/4060 en adelante) y las variantes large/xlarge se benefician de A100, H100 o RTX 4090.
- Cabe en GPU de consumo: previsiblemente sí para las variantes pequeñas y cuantizadas; no confirmado para las variantes grandes en f32.
- Opciones de despliegue: backend GGML/GGUF compatible con el conversor ultralytics-ggml; el servicio de assets de AICore descarga los ficheros explícitamente. No se documentan integraciones con vLLM, TGI ni Ollama, que no aplican a modelos de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnyLabeling-GGUF (este repo) | Colección de detectores y segmentadores en GGUF | no disponible (161 ficheros, 22,7 GB) | no aplica | Mixta por fichero | Hugging Face |
| Ultralytics YOLO (referencia) | Detección y clasificación | variable por variante | no aplica | AGPL-3.0 / comercial | PyTorch, ampliamente disponible |
| RT-DETR oficial | Detección en tiempo real | variable (L, X) | no aplica | Apache-2.0 | Repo oficial y pesos PyTorch |
| GroundingDINO oficial | Detección abierta por texto | Swin-T / Swin-B | no aplica | Apache-2.0 | Repo oficial y pesos PyTorch |

La comparativa es aproximada: este repositorio no innova en arquitectura, sino que redistribuye pesos convertidos de esas mismas familias en GGUF. Su ventaja es la verificación por manifiesto y la integración con AICore; su desventaja es la fragmentación de licencias y la ausencia de métricas propias.

## Limitaciones y advertencias

- No es un modelo único: evaluar "el modelo" requiere seleccionar un fichero concreto del manifiesto.
- Licencia mixta: los tres ficheros DEIMv2 tienen términos no comerciales y las variantes DINOv3 añaden condiciones upstream; no se afirma permiso comercial global.
- Los ficheros RT-DETR L y X figuran como AGPL-3.0, lo que impone obligaciones de copyleft en despliegues de red.
- La model card no garantiza exactitud numérica ni estabilidad: la publicación acredita disponibilidad e identidad, no calidad de inferencia.
- Sin datos de benchmarks, sesgos, idiomas ni latencia; no hay evidencia publicada de rendimiento en producción.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí de falsos positivos/negativos en detección y atribución.
- Posible desalineación entre los catálogos de runtime de ACloudViewer y los ficheros publicados; el manifiesto es un recibo de publicación, no la fuente de verdad de inferencia.
- Repositorio sin descargas ni likes en el momento de la consulta: madurez y soporte comunitario no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Asher-1/AnyLabeling-GGUF
- Licencias por fichero: https://huggingface.co/Asher-1/AnyLabeling-GGUF/blob/main/LICENSES.md
- Conversor ultralytics-ggml (commit referenciado): https://github.com/Asher-1/ultralytics-ggml/tree/7c3e610a2a1f05c2be533e63a6f91e547bd17398
- X-AnyLabeling (revisión de configuración 52017c623014d5c8f23bce90761d9f1df9a8a9e1): no disponible como URL directa en la información proporcionada
- ACloudViewer: no disponible como URL directa en la información proporcionada
- Manifiesto manifest.json y SHA256SUMS: incluidos en el repositorio, sin URL directa en la información proporcionada
