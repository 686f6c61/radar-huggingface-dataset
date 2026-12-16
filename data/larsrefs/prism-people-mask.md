# larsrefs/prism-people-mask

## Resumen

`larsrefs/prism-people-mask` es un modelo de segmentación de instancias de personas en imágenes, exportado en formato ONNX a partir del modelo base `tue-mps/coco_panoptic_eomt_base_640_2x` (EoMT, Encoder-only Mask Transformer). Lo publica el usuario `larsrefs` como componente del flujo de trabajo de la función "People" de la aplicación de fotografía Prism, donde se utiliza para generar una máscara de personas con un solo clic.

El modelo devuelve las salidas crudas de las consultas del transformer (200 consultas con logits de clase sobre 134 categorías COCO panópticas y logits de máscara de 160x160), de modo que la aplicación llamante se encarga de seleccionar las instancias de la clase `person` (id 0) y fusionarlas en una máscara final. No es un modelo de propósito general con API de alto nivel, sino un artefacto de inferencia pensado para integrarse en un pipeline concreto.

Su relevancia es acotada pero clara: demuestra cómo un modelo de segmentación panóptica basado en ViT puede exportarse a ONNX (opset 17) y ejecutarse en aplicaciones de edición fotográfica sin depender de PyTorch en producción. El repositorio ocupa 0,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EoMT (Encoder-only Mask Transformer sobre ViT); exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 640x640) |
| Tipos de cuantizacion | no disponible (el tag de modelo base indica versión cuantizada del original, sin detalle del esquema) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, exportado con TorchScript exporter) |

## Arquitectura y entrenamiento

El modelo es un export ONNX de EoMT (Encoder-only Mask Transformer), presentado en el paper "Your ViT is Secretly an Image Segmentation Model" (CVPR 2025) por Kerssies, Cavagnero, Hermans, Norouzi, Averta, Leibe, Dubbelman y de Geus, del Mobile Perception Systems Lab de la TU/e. EoMT aprovecha un ViT estándar como encoder y añade un conjunto de consultas aprendidas que producen directamente logits de clase y de máscara, eliminando la necesidad de un decoder separado tipo Mask2Former.

La entrada es un tensor `pixel_values` de forma [1, 3, 640, 640] en float32, normalizado con estadísticas de ImageNet, con el lado largo escalado a 640 y relleno con ceros. Las salidas son `class_logits` de forma [1, 200, 134] (133 clases panópticas COCO más la clase "no object") y `mask_logits` de forma [1, 200, 160, 160]. El export mantiene el mismo forward que el export de "Sky" del mismo autor, pero sin la cabeza de cielo. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el dataset completo más allá de COCO panóptico, ni sobre si se aplicó RLHF/DPO (no aplica en un modelo de segmentación).

## Capacidades

- Segmentación de instancias de personas en imágenes, mediante la selección de las consultas cuya clase argmax es `person` (id 0).
- Segmentación panóptica completa: las 133 clases COCO panópticas están disponibles en `class_logits`, aunque el uso previsto es la clase persona.
- Salida de máscaras a resolución 160x160 (logits) que el llamante debe reescalar y fusionar.
- Inferencia en ONNX Runtime, sin dependencia de PyTorch en producción.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa, audio ni generación de texto.

## Casos de uso

- Edición fotográfica con selección de personas en un clic: la app Prism usa el modelo para obtener las consultas de persona y fusionarlas en una máscara que permite aplicar ajustes (exposición, color, desenfoque) solo a las personas de la foto.
- Reemplazo de fondo en retratos: combinando la máscara de personas con una máscara de cielo o de fondo, se puede recortar al sujeto y sustituir el fondo en aplicaciones de escritorio o móvil.
- Borrado de objetos no deseados (personas): en herramientas de retoque, la máscara de personas permite eliminar sujetos concretos e inpaintar la zona.
- Moderación de contenido basada en presencia de personas: detección y conteo de instancias de persona en imágenes subidas a una plataforma, usando `class_logits` para filtrar por umbral.
- Automatización de flujos de catalogación de imágenes: etiquetado automático de fotos que contienen personas para organizar bibliotecas y galerías.
- Prototipado de pipelines de segmentación panóptica: al devolver las salidas crudas de las 200 consultas, sirve como base para experimentar con fusión de máscaras, umbrales y selección de clases distintas de persona.
- Integración en aplicaciones de bajo consumo: al ser un ONNX de 0,4 GB, puede ejecutarse en dispositivos sin GPU dedicada mediante ONNX Runtime CPU, útil para apps de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,4 GB, lo que da una cota superior aproximada del peso en memoria del modelo en float32.
- GPU recomendadas: no disponible; al ser un modelo de 640x640 con ViT base, es razonable esperar que quepa en GPUs consumer, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible (sin datos de VRAM ni de latencia).
- Opciones de despliegue: ONNX Runtime (CPU y GPU), con soporte para ejecución en aplicaciones de escritorio y móviles; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión ONNX).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| larsrefs/prism-people-mask | no disponible | 640x640 fijo | Segmentación de personas (ONNX) | MIT | Hugging Face (0 descargas) |
| tue-mps/coco_panoptic_eomt_base_640_2x | no disponible | 640x640 | Segmentación panóptica COCO | MIT | Hugging Face |
| Mask2Former (variantes COCO panóptico) | no disponible | variable | Segmentación panóptica | depende de la variante | Hugging Face / repos oficiales |

La comparativa se limita a señalar que `prism-people-mask` es un export especializado del modelo base EoMT; no se dispone de datos de rendimiento para comparar numéricamente con Mask2Former ni con otras alternativas.

## Limitaciones y advertencias

- El modelo devuelve salidas crudas de consultas; el llamante debe implementar la selección de la clase `person`, el umbral y la fusión de máscaras. No es un modelo listo para usar con una API de alto nivel.
- La resolución de las máscaras de salida es 160x160, por lo que se pierde detalle en objetos pequeños o personas lejanas.
- Entrada fija de 640x640 con relleno en ceros: imágenes con relaciones de aspecto extremas pueden sufrir distorsión o pérdida de detalle.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, multitudes o personas parcialmente visibles; no hay métricas publicadas para cuantificarlo.
- Sesgos heredados del dataset COCO panóptico (composición demográfica y de escenas sesgada hacia contextos urbanos occidentales).
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright de los pesos originales (Mobile Perception Systems Lab at TU/e).
- No apto para tareas fuera de la segmentación de imágenes; no tiene capacidades de texto ni de razonamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción más allá de la app Prism.

## Enlaces

- Hugging Face: https://huggingface.co/larsrefs/prism-people-mask
- Modelo base: https://huggingface.co/tue-mps/coco_panoptic_eomt_base_640_2x
- Paper EoMT (CVPR 2025): "Your ViT is Secretly an Image Segmentation Model" (no se proporciona URL en la información disponible)
- Repositorio del modelo base: no disponible en la información proporcionada
