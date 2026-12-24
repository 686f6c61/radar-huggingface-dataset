# frameleaf/ViT-gopt-16-SigLIP2-384__webli

## Resumen

ViT-gopt-16-SigLIP2-384__webli es una exportación a formato ONNX del modelo SigLIP 2 ViT-gopt/16-384 entrenado sobre el conjunto WebLI, desarrollado originalmente por Google y redistribuido aquí por el usuario frameleaf para su uso en la aplicación Frameleaf. SigLIP 2 es una familia de modelos de visión-lenguaje de tipo contrastivo (image-text matching) que mejora el SigLIP original incorporando objetivos de entrenamiento adicionales como predicción de máscaras y destilación de características, lo que mejora la calidad de los embeddings visuales y su alineación con texto.

El modelo emplea una arquitectura ViT (Vision Transformer) con parches de 16x16 y resolución de entrada de 384x384 píxeles, en su variante "gopt" (giant, optimizada). Su propósito principal es generar representaciones conjuntas de imagen y texto para tareas de recuperación, clasificación zero-shot y búsqueda semántica multimodal. Es relevante para desarrolladores que necesitan un encoder visual-textual de alta calidad ejecutable en ONNX Runtime sin depender de frameworks de entrenamiento completos.

El repositorio ocupa 23,5 GB y no incluye información sobre parámetros exactos, licencia declarada en metadatos ni idiomas soportados más allá de la atribución Apache-2.0 en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) contrastivo imagen-texto, familia SigLIP 2 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no gestiona contexto textual autoregresivo) |
| Tipos de cuantización | no disponible (exportación ONNX sin cuantizaciones declaradas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (según model card); no declarada en metadatos del repo |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SigLIP 2, que emplea un Vision Transformer con parches de 16x16 y resolución de entrada de 384x384. La variante "gopt" corresponde a un tamaño giant optimizado. SigLIP 2 introduce respecto a SigLIP original objetivos de entrenamiento adicionales: predicción de máscaras (masked prediction), destilación de características intermedias y un ajuste fino con datos de captioning, lo que mejora la alineación imagen-texto y el rendimiento en tareas densas como segmentación y detección.

El entrenamiento se realizó sobre el conjunto WebLI (Web Language Image), un dataset a gran escala de pares imagen-texto multilingües recopilado por Google. No se dispone en la información proporcionada del número exacto de tokens, composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo contrastivo de este tipo). La exportación a ONNX fue realizada por el proyecto Immich, según indica la model card.

## Capacidades

- Generación de embeddings visuales y textuales alineados en un espacio común para búsqueda y recuperación imagen-texto.
- Clasificación zero-shot de imágenes mediante comparación con descripciones textuales.
- Recuperación semántica de imágenes a partir de consultas en lenguaje natural.
- Similitud imagen-imagen mediante comparación de embeddings.
- Detección y segmentación densa (capacidad heredada de SigLIP 2, aunque no se detalla en la información disponible si la exportación ONNX conserva todas las cabezas).
- No soporta generación de texto autoregresiva ni tool calling.
- Soporte multilingüe: no disponible en la información proporcionada.
- Capacidades especiales: no disponibles.

## Casos de uso

- Búsqueda semántica de imágenes en aplicaciones de gestión de fotos: el modelo genera embeddings de las imágenes del usuario y de las consultas textuales, permitiendo recuperar fotos por descripción ("playa al atardecer", "perro corriendo") sin etiquetas manuales. Es adecuado por su alineación imagen-texto de alta calidad y su formato ONNX, que facilita el despliegue en aplicaciones de escritorio o móvil.
- Clasificación zero-shot en pipelines de moderación de contenido: se comparan los embeddings de imágenes entrantes con descripciones textuales de categorías prohibidas, sin necesidad de reentrenar un clasificador específico.
- Búsqueda visual en catálogos de comercio electrónico: indexar productos por imagen y permitir consultas en lenguaje natural o por imagen similar, usando la similitud coseno entre embeddings.
- Deduplicación y agrupación de imágenes: calcular embeddings de una colección y agrupar imágenes visualmente similares para detectar duplicados o near-duplicates en grandes repositorios.
- Sistemas de recomendación visual: generar representaciones de imágenes de productos o contenidos y usarlas como características en modelos de ranking o filtrado colaborativo.
- Etiquetado automático de datasets de visión: usar el modelo para pre-anotar imágenes con descripciones candidatas y acelerar la curación de datasets para otros modelos.
- Integración en aplicaciones tipo Immich o Frameleaf: el formato ONNX permite ejecutar inferencia con ONNX Runtime en entornos sin GPU dedicada, reduciendo la dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 23,5 GB, lo que sugiere pesos en precisión completa o mixta. En FP16 se estima que los pesos ocuparían aproximadamente la mitad, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, se requiere una GPU con al menos 16-24 GB de VRAM para cargar los pesos completos en FP16, aunque no se especifica.
- Compatibilidad con GPU de consumo: no confirmada; probablemente no cabe en GPUs de 8-12 GB sin cuantización, que no está disponible en el repo.
- Opciones de despliegue: ONNX Runtime (formato declarado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo contrastivo de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ViT-gopt-16-SigLIP2-384__webli | no disponible | no aplica | Apache-2.0 (model card) | ONNX | Hugging Face |
| SigLIP 2 ViT-gopt/16-384 (original, Google) | no disponible | no aplica | Apache-2.0 | safetensors / PyTorch | Hugging Face / OpenCLIP |
| OpenCLIP ViT-g/14 | no disponible | no aplica | MIT / Apache-2.0 según variante | PyTorch | Hugging Face / OpenCLIP |
| CLIP ViT-L/14 (OpenAI) | ~428M | 77 tokens de texto | MIT | PyTorch | Hugging Face |

La comparativa se basa en conocimiento general de la familia; los datos exactos de parámetros del modelo original no están en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; los modelos entrenados sobre WebLI heredan sesgos de datos web a gran escala.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación zero-shot puede producir etiquetas incorrectas cuando las descripciones textuales son ambiguas o el dominio de imagen difiere del entrenamiento.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el rendimiento multilingüe de SigLIP 2 depende de la composición de WebLI y no está documentado aquí.
- Restricciones de licencia: la model card declara Apache-2.0, pero los metadatos del repositorio no incluyen licencia; conviene verificar antes de uso comercial.
- Caveats para producción: el repositorio ocupa 23,5 GB, lo que implica requisitos de almacenamiento y VRAM considerables; no se documentan cuantizaciones ni versiones reducidas. La exportación ONNX puede no incluir todas las cabezas del modelo original (por ejemplo, cabezas de segmentación), por lo que su uso queda limitado a tareas de embedding.
- No se proporciona información sobre el pipeline de inferencia, preprocesado de imágenes ni normalización esperada, lo que puede causar resultados incorrectos si no se replica exactamente el preprocesado de SigLIP 2.

## Enlaces

- Hugging Face: https://huggingface.co/frameleaf/ViT-gopt-16-SigLIP2-384__webli
- Frameleaf: https://frameleaf.app
- SigLIP 2 (Google, paper y modelo original): no disponible en la información proporcionada
- OpenCLIP: no disponible en la información proporcionada
- Proyecto Immich: no disponible en la información proporcionada
