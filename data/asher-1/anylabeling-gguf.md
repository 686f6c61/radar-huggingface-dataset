# Asher-1/AnyLabeling-GGUF

## Resumen

AnyLabeling-GGUF es un repositorio de artefactos publicado por Asher-1 que contiene 161 archivos GGUF destinados a cubrir 167 registros del catálogo de tareas de AICore (el motor de inferencia de ACloudViewer). No es un modelo de lenguaje ni un modelo único: es un paquete de pesos convertidos a formato GGUF para tareas de visión por computador (detección de objetos, segmentación, grounding, atributos, clasificación y ReID), empaquetados con un manifiesto que registra tamaños, hashes SHA-256, checkpoints de origen y licencias por archivo.

El repositorio resuelve un problema de distribución: consolidar en un único punto de descarga los pesos convertidos que el servicio de assets de AICore descarga explícitamente en tiempo de ejecución, en lugar de incrustarlos en la rueda de Python. La conversión se realizó desde configuraciones de X-AnyLabeling (revisión `52017c623014d5c8f23bce90761d9f1df9a8a9e1`) usando el escritor de grafos YOLO de ultralytics-ggml (commit `7c3e610a2a1f05c2be533e63a6f91e547bd17398`). Las familias incluidas abarcan DFINE, RT-DETR/RT-DETRv2, RF-DETR, GroundingDINO, Florence-2, PULC y variantes DEIMv2 con DINOv3.

Es relevante para quien despliegue ACloudViewer o AICore y necesite los pesos en formato GGUF con trazabilidad de procedencia y licencia. El dato de "parámetros totales" de 1.715.827 corresponde a un único tensor safetensors detectado, no al conjunto del repositorio, que ocupa 24,6 GB y contiene decenas de modelos independientes con arquitecturas y tamaños muy distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo de modelos de vision: detectores DETR-like (DFINE, RT-DETR, RT-DETRv2, RF-DETR), detector abierto GroundingDINO, modelo vision-lenguaje Florence-2, clasificadores de atributos PULC y encoders YOLO para ReID |
| Parametros totales | no disponible por archivo; el unico tensor safetensors detectado suma 1.715.827 parametros (no representativo del conjunto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, sin ventana de texto) |
| Tipos de cuantizacion | f32 y f16 en los nombres de archivo; algunos checkpoints de origen cuantizados a q8 antes de la conversion (groundingdino-swinb-source-q8, groundingdino-swint-source-q8) |
| Idiomas soportados | no disponible |
| Licencia | mixta (mixed-model-licenses); ver LICENSES.md y cada entrada del manifiesto: Apache-2.0, MIT, AGPL-3.0, GPL, DEIMv2 (no comercial) y DINOv3 (terminos adicionales) |
| Formato de pesos | GGUF (161 archivos) mas manifest.json y SHA256SUMS |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: agrega y convierte checkpoints preexistentes a GGUF. Las familias representadas incluyen detectores DETR-like con decodificador de consultas (DFINE en escalas n/s/m/l/x, RT-DETR y RT-DETRv2 en escalas l/m/s/x y variantes 7x, RF-DETR en nano/small/base/medium/large y una variante de segmentación preview), el detector de objetos abierto GroundingDINO en variantes Swin-T y Swin-B (con checkpoints de origen cuantizados a q8), Florence-2 large fine-tuned en f16 y f32, clasificadores de atributos PULC para persona y vehículo, y tres variantes DEIMv2 (con backbone HGNetv2 y con DINOv3 en escalas s y m).

La innovación técnica del paquete es de ingeniería de distribución, no de modelado: un manifiesto `manifest.json` que registra tamaños exactos, SHA-256, checkpoints y configuraciones de origen, identidades de conversión y licencia por archivo, más un `SHA256SUMS` para verificar la integridad de todos los payloads. La model card advierte explícitamente que la publicación establece disponibilidad e identidad, pero que la precisión numérica completa, la estabilidad y la cualificación del backend quedan como puertas de aceptación separadas. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, porque cada modelo subyacente tiene su propio origen.

## Capacidades

- Detección de objetos en imágenes con múltiples familias de detectores (DFINE, RT-DETR, RT-DETRv2, RF-DETR) en distintas escalas de precisión y coste.
- Segmentación de instancias con las variantes `dfine_seg_*` y `rfdetr-seg-preview`.
- Detección de objetos abiertos mediante texto (open-vocabulary) con GroundingDINO, incluida una variante de conteo (`openvision-countgd`).
- Descripción y comprensión de imagen mediante Florence-2 large fine-tuned (tareas vision-lenguaje).
- Clasificación de atributos de persona y vehículo con los modelos PULC.
- Reutilización de encoders de clasificación YOLO para tareas de ReID (re-identificación), almacenados una sola vez.
- Conversión de checkpoints a GGUF con trazabilidad de origen y licencia por archivo.
- No soporta tool calling, agentes, razonamiento multi-step ni generación de texto libre; no es un modelo de lenguaje.

## Casos de uso

- Anotación asistida en X-AnyLabeling: los pesos GGUF alimentan el etiquetado automático de imágenes dentro de la herramienta, de modo que el usuario preanota bounding boxes y máscaras antes de la revisión manual.
- Detección de objetos en pipelines de ACloudViewer: AICore descarga los assets explícitamente desde este repositorio y los sirve como motor de inferencia para tareas de detección en producción.
- Segmentación de instancias en flujos de visión industrial: las variantes `dfine_seg_*` y `rfdetr-seg-preview` permiten obtener máscaras por objeto para conteo, medición o control de calidad.
- Detección guiada por texto: GroundingDINO permite localizar objetos descritos en lenguaje natural sin reentrenar, útil en catálogos cambiantes o inspección visual ad hoc.
- Descripción de imágenes y extracción de información visual: Florence-2 large cubre tareas de captioning y comprensión de imagen dentro del mismo ecosistema de assets.
- Analítica de personas y vehículos: los clasificadores PULC aportan atributos (por ejemplo, categoría de persona o vehículo) que se combinan con detección y ReID para análisis de aforo o tráfico.
- Re-identificación en videovigilancia: los encoders YOLO reutilizados para ReID permiten comparar apariencias entre cámaras sin duplicar pesos en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la precisión numérica completa, la estabilidad y la cualificación del backend quedan como puertas de aceptación separadas y no se afirman en la publicación.

## Requisitos de hardware

- VRAM estimada: no disponible por archivo; el repositorio completo ocupa 24,6 GB, pero cada GGUF se carga de forma independiente y los detectores pequeños (nano, small, tiny) son mucho más ligeros que los grandes (large, x).
- GPU recomendadas: no disponible en la información proporcionada; los modelos f32 requieren más memoria que sus equivalentes f16, y los checkpoints GroundingDINO con origen q8 reducen el coste del backbone Swin.
- Cabe en GPU de consumo: probable para las variantes nano/small/tiny en f16, pero no hay datos publicados que lo confirmen; las variantes large/x en f32 pueden superar la VRAM de GPUs de consumo.
- Opciones de despliegue: el runtime previsto es AICore/ACloudViewer, que descarga los assets mediante su servicio de assets; el formato GGUF es compatible con el ecosistema ggml/llama.cpp a nivel de contenedor, pero la model card no documenta un backend de inferencia alternativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnyLabeling-GGUF (este repo) | Heterogeneo, por archivo | No aplica | No publicado | Mixta (Apache-2.0, MIT, AGPL-3.0, no comercial) | Hugging Face, 3751 descargas |
| Repositorios GGUF de un solo detector (p. ej. conversiones YOLO/RT-DETR) | Por archivo | No aplica | Depende del checkpoint original | Segun el modelo origen | Multiples en Hugging Face |
| Checkpoints originales de X-AnyLabeling | Por archivo | No aplica | Los del modelo origen | Las del modelo origen | Repositorios upstream |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo único ni un modelo de lenguaje: es un paquete de assets de visión; no genera texto, no razona y no soporta tool calling.
- La licencia es mixta y no se afirma permiso comercial global: los tres archivos DEIMv2 tienen términos no comerciales y las variantes DINOv3 añaden términos upstream adicionales; es obligatorio leer LICENSES.md y cada entrada del manifiesto antes de usar.
- Varios archivos heredan licencias AGPL-3.0 (rtdetr_l, rtdetr_x) o GPL, con las obligaciones que ello implica en despliegues de red.
- La publicación no garantiza precisión numérica, estabilidad ni cualificación del backend; esos controles quedan como puertas de aceptación separadas.
- El dato de parámetros totales de 1.715.827 corresponde a un único tensor safetensors y no debe interpretarse como el tamaño de un modelo del repositorio.
- No hay información sobre sesgos, idiomas soportados ni tasas de error por tarea.
- Posible riesgo de alucinación en el componente vision-lenguaje (Florence-2) al describir imágenes fuera de su distribución de entrenamiento.
- El repositorio tiene 0 likes y fue creado y actualizado en diciembre de 2026, por lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Asher-1/AnyLabeling-GGUF
- Licencias del repositorio: https://huggingface.co/Asher-1/AnyLabeling-GGUF/blob/main/LICENSES.md
- ultralytics-ggml (escritor de grafos YOLO): https://github.com/Asher-1/ultralytics-ggml/tree/7c3e610a2a1f05c2be533e63a6f91e547bd17398
