# ExhibitGrader/mark-detector-models

## Resumen

`ExhibitGrader/mark-detector-models` es un repositorio de conversiones a ONNX de modelos de vision por computador que utiliza la aplicacion de escritorio mark-detector. No se trata de un modelo entrenado desde cero, sino de un paquete de artefactos derivados de pesos publicos de Meta: los segmentadores SAM 2.1 (variantes hiera-tiny, hiera-small y hiera-base-plus) y el codificador de imagenes DINOv2 ViT-S/14 (derivado de `facebook/dinov2-small`).

El repositorio resuelve un problema de despliegue en local: permite ejecutar segmentacion de imagenes y extraccion de embeddings visuales en un entorno de escritorio sin depender de PyTorch ni de servicios en la nube. Todos los ficheros se distribuyen en precision fp32 y la aplicacion cliente descarga los modelos en el primer arranque, verificando el SHA-256 de cada archivo contra un catalogo interno.

Es relevante por su enfoque de empaquetado reproducible (manifest con tamanos y hashes) y por su licencia Apache 2.0, aunque el repositorio no documenta metricas de rendimiento ni detalles de entrenamiento propios, al ser una redistribucion de modelos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (SAM 2.1 con backbone Hiera y DINOv2 ViT-S/14) |
| Parametros totales | No disponible (variantes tiny, small y base-plus de SAM 2.1; DINOv2 ViT-S/14) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, sin contexto de texto) |
| Tipos de cuantizacion | fp32 (sin cuantizacion) |
| Idiomas soportados | No disponible (modelos de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias de modelos de vision. Por un lado, SAM 2.1 (Segment Anything Model 2.1) en sus variantes hiera-tiny, hiera-small y hiera-base-plus, con backbone Hiera, orientado a segmentacion de imagenes y video mediante prompts (puntos, cajas o mascaras). Por otro, DINOv2 ViT-S/14, un vision transformer auto-supervisado que produce embeddings de imagen de 384 dimensiones, util para similitud visual y recuperacion.

Los ficheros se distribuyen como conversiones a ONNX en fp32, separando en el caso de SAM 2.1 el encoder, el decoder y un decoder_batch. No se documenta en la model card ningun entrenamiento adicional, ajuste fino ni proceso de RLHF/DPO por parte de ExhibitGrader: el autor indica explicitamente que los archivos son modificados (convertidos a ONNX) y no estan avalados por Meta. El repositorio incluye un `manifest.json` con el tamano y el SHA-256 de cada fichero, y la aplicacion rechaza cualquier archivo cuyo hash no coincida con el catalogo integrado.

## Capacidades

- Segmentacion de imagenes con SAM 2.1 en tres escalas de backbone (tiny, small, base-plus).
- Segmentacion por prompts (puntos, cajas, mascaras) mediante el decoder de SAM 2.1.
- Procesamiento por lotes de segmentacion gracias al decoder_batch.
- Extraccion de embeddings de imagen con DINOv2 ViT-S/14 para similitud y recuperacion visual.
- Ejecucion en local via ONNX Runtime, sin dependencia de PyTorch.
- Verificacion de integridad de ficheros mediante SHA-256 en `manifest.json`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni multilingues.

## Casos de uso

- Segmentacion interactiva en escritorio: la aplicacion mark-detector usa los decoders de SAM 2.1 para segmentar objetos a partir de clics o cajas del usuario, con inferencia local en ONNX Runtime y sin conexion a red.
- Procesamiento por lotes de mascaras: el decoder_batch permite segmentar varias regiones o imagenes en una sola pasada, adecuado para flujos de anotacion masiva en herramientas de etiquetado.
- Recuperacion visual de imagenes: DINOv2 ViT-S/14 genera embeddings de 384 dimensiones que permiten indexar y buscar imagenes por similitud semantica en una base local.
- Deteccion de duplicados y near-duplicates: los embeddings de DINOv2 permiten agrupar imagenes casi identicas en pipelines de curaduria de datasets.
- Preprocesado para modelos posteriores: las mascaras de SAM 2.1 pueden alimentar etapas de recorte, inpainting o clasificacion en un pipeline de vision compuesto.
- Despliegue offline en entornos restringidos: al ser ONNX fp32 y sin dependencias de framework, el paquete es adecuado para equipos sin GPU o con acceso a red limitado, aunque el tamano del repo (0,8 GB) condiciona el almacenamiento local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al distribuirse en fp32 y con un repo de 0,8 GB, la inferencia cabe en CPU y en GPU consumer de gama media, aunque no se documentan cifras concretas.
- GPU recomendadas: no disponible. Los modelos SAM 2.1 tiny/small/base-plus y DINOv2 ViT-S/14 son ligeros y pueden ejecutarse en GPUs consumer (por ejemplo, RTX 3060 o superiores) o en CPU via ONNX Runtime.
- Cabe en GPU consumer: si, previsiblemente, al tratarse de variantes pequenas en fp32; sin cifras oficiales de VRAM.
- Opciones de despliegue: ONNX Runtime (integrado en la aplicacion mark-detector); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExhibitGrader/mark-detector-models | No disponible (SAM 2.1 tiny/small/base-plus + DINOv2 ViT-S/14) | No aplica | No disponible | Apache 2.0 | Hugging Face (ONNX) |
| facebook/sam2.1-hiera-* | No disponible en la informacion | No aplica | No disponible | Apache 2.0 | Hugging Face (PyTorch) |
| facebook/dinov2-small | No disponible en la informacion | No aplica | No disponible | Apache 2.0 | Hugging Face (PyTorch) |

La comparativa se limita a los modelos base declarados por el autor; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Los archivos son conversiones a ONNX modificadas y no estan avalados por Meta; el autor lo indica en el NOTICE.
- La aplicacion rechaza ficheros cuyo SHA-256 no coincida con el catalogo integrado, por lo que actualizar los pesos requiere una nueva version de la aplicacion.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad; al ser modelos de vision, no aplican riesgos de generacion de texto.
- No hay soporte linguistico ni de texto; cualquier uso que requiera comprension de lenguaje queda fuera del alcance del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los modelos base de Meta deben respetarse igualmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento fuera del contexto de la aplicacion mark-detector.
- No se proporcionan datos de latencia, throughput ni requisitos de VRAM, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ExhibitGrader/mark-detector-models
- Modelo base SAM 2.1 tiny: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Modelo base SAM 2.1 small: https://huggingface.co/facebook/sam2.1-hiera-small
- Modelo base SAM 2.1 base-plus: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Modelo base DINOv2 small: https://huggingface.co/facebook/dinov2-small
