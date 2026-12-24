# lansing/MegaDetector-V6-apa-rtdetr-e-ONNX

## Resumen

MegaDetector V6 (variante `mdv6-apa-rtdetr-e`) es un modelo de detección de objetos especializado en fauna salvaje, personas y vehículos, diseñado para el ecosistema MegaDetector de monitorización ecológica con cámaras trampa. El repositorio, publicado por el usuario `lansing` bajo licencia Apache 2.0, contiene exportaciones en formato ONNX en precisión FP32 del checkpoint RT-DETR de la familia Apache, un detector transformer en tiempo real desarrollado originalmente en el proyecto RT-DETR (`lyuwenyu/RT-DETR`).

El modelo resuelve la tarea clásica de MegaDetector: clasificar y localizar en imágenes de cámaras trampa tres clases (`0=animal`, `1=person`, `2=vehicle`), lo que permite filtrar y priorizar grandes volúmenes de capturas antes de análisis manuales o de modelos de identificación de especies. Su relevancia reside en que ofrece el modelo ya exportado a ONNX con 18 variantes de entrada y salida (resoluciones 320, 448 y 640; entradas `uint8` NHWC o `float32` NCHW; salidas `native`, `det` y `v9`), lo que simplifica el despliegue en pipelines de inferencia sin necesidad de exportar manualmente.

La información disponible no detalla el número de parámetros, la longitud de contexto (no aplica, es un detector de imágenes) ni los idiomas soportados (no aplica). El repositorio ocupa 5,4 GB y las descargas y likes registrados son 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (detector transformer en tiempo real de la familia Apache) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por imagen) |
| Tipos de cuantizacion | FP32 (exportaciones ONNX en precisión completa) |
| Idiomas soportados | no disponible (no aplica a un detector de objetos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32) |

## Arquitectura y entrenamiento

El modelo se basa en RT-DETR, un detector de objetos de tipo transformer (DETR) optimizado para inferencia en tiempo real, procedente del proyecto Apache RT-DETR. La exportación se realizó con la herramienta `megadetector-v6-engine` (revisión `8497646`), que genera 18 ficheros ONNX combinando dos formatos de entrada (`uint8` NHWC con píxeles 0-255 y `float32` NCHW normalizado a [0, 1]), tres resoluciones (320, 448 y 640 píxeles) y tres contratos de salida (`native` con `pred_logits [1, 300, 3]` y `pred_boxes [1, 300, 4]`; `det` con `[1, 300, 6]`; y `v9` con layout estilo YOLOv9 `[1, 7, 300]`).

No se dispone en la información proporcionada de datos sobre el dataset de entrenamiento, número de tokens o imágenes, composición del corpus ni si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables a un detector). Tampoco se especifica el backbone concreto ni el número de parámetros del checkpoint Apache RT-DETR subyacente.

## Capacidades

- Detección de objetos en imágenes con tres clases: animal (0), persona (1) y vehículo (2).
- Localización de hasta 300 cajas por imagen con coordenadas en píxeles del espacio de entrada.
- Tres resoluciones de entrada predefinidas (320, 448 y 640 píxeles) para equilibrar precisión y coste computacional.
- Dos formatos de entrada: `uint8` NHWC sin normalizar y `float32` NCHW normalizado a [0, 1].
- Tres contratos de salida compatibles con distintos pipelines (`native` RT-DETR, `det` unificado y `v9` estilo YOLOv9).
- Ejecución en ONNX Runtime y otros runtimes compatibles con ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Monitorización de fauna con cámaras trampa: el modelo filtra automáticamente imágenes con animales, personas o vehículos para priorizar las capturas relevantes en estudios ecológicos, reduciendo el trabajo manual de revisión.
- Detección de intrusión humana en zonas naturales: la clase `person` permite identificar presencia humana en áreas protegidas o fincas, integrándose en alertas automatizadas.
- Conteo de vehículos en accesos a reservas: la clase `vehicle` facilita estadísticas de tráfico rodado a partir de cámaras fijas en caminos rurales.
- Filtrado previo a modelos de identificación de especie: al localizar las cajas de animales, se puede recortar cada detección y pasarla a un clasificador específico de especie o a un modelo de reidentificación individual.
- Procesamiento en borde sin GPU: las exportaciones ONNX en FP32 con entrada `uint8` NHWC permiten ejecutar inferencia en dispositivos con ONNX Runtime o TensorRT tras conversión, sin depender de frameworks de entrenamiento.
- Integración en pipelines de investigación reproducible: el repositorio incluye `manifest.json` con tamaños y SHA-256 por fichero y resultados de validación, lo que facilita la verificación de integridad en flujos de análisis científicos.
- Compatibilidad con herramientas existentes de MegaDetector: las salidas en formato `v9` y `det` simplifican la sustitución de versiones anteriores en scripts que ya consumen esos layouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 5,4 GB y contiene 18 ficheros ONNX, por lo que cada variante individual es considerablemente menor, pero no se detalla el tamaño por fichero (se remite a `manifest.json`).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; los modelos RT-DETR de tamaño estándar suelen caber en GPU de consumo, pero no hay datos específicos para esta variante `e`.
- Opciones de despliegue: ONNX Runtime (y runtimes compatibles con ONNX, como TensorRT tras conversión); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otras variantes de MegaDetector (como MegaDetector V5 basado en YOLOv5) ni con otros detectores RT-DETR. Se indica "no disponible".

## Limitaciones y advertencias

- Solo detecta tres clases genéricas (animal, persona, vehículo); no identifica especies ni individuos.
- Es un export ONNX en FP32 sin cuantizaciones alternativas publicadas en este repositorio; el despliegue en dispositivos muy limitados requerirá cuantización manual.
- No se publican métricas de precisión, recall ni mAP en la información disponible, por lo que no se puede validar su rendimiento frente a versiones anteriores de MegaDetector sin ejecutar validaciones propias.
- El modelo depende de la resolución de entrada seleccionada (320, 448 o 640); objetos pequeños en imágenes de 320 píxeles pueden detectarse peor.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día, lo que indica una publicación muy reciente sin validación comunitaria.
- Al ser un export de un checkpoint de terceros (Apache RT-DETR), la trazabilidad del entrenamiento original de MegaDetector V6 no se detalla en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-apa-rtdetr-e-ONNX
- Upstream RT-DETR: https://github.com/lyuwenyu/RT-DETR
- Exportador megadetector-v6-engine: https://github.com/lansing/megadetector-v6-engine (revisión `8497646`)
