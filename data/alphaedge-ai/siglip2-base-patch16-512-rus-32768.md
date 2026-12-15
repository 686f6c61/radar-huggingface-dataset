# alphaedge-ai/siglip2-base-patch16-512-rus-32768

## Resumen

`siglip2-base-patch16-512-rus-32768` es una versión podada (trimmed) del codificador visión-lenguaje SigLIP 2 de Google (`google/siglip2-base-patch16-512`), publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768, seleccionados específicamente para ruso, lo que recorta el número de parámetros de 375,8 millones a 204,4 millones (un 45,62% menos) y el peso del repositorio a unos 0,8 GB. La poda se realizó con el método de trimming descrito en el blog de Hugging Face, minando los tokens más relevantes a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

El modelo conserva la arquitectura SigLIP 2 base con parches de 16x16 y resolución de 512 píxeles, y está pensado para clasificación de imágenes zero-shot y cálculo de similitud imagen-texto en ruso mediante `sentence-transformers`. Su relevancia radica en que permite desplegar un codificador multimodal competitivo en entornos con memoria limitada sin renunciar al rendimiento del modelo original en el idioma objetivo, a costa de degradar el comportamiento en otros idiomas.

La ficha se basa únicamente en los metadatos del Hub y la model card proporcionados; no hay información sobre datos de entrenamiento adicionales, benchmarks ni requisitos de despliegue más allá de lo indicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje tipo transformer, parches 16x16, resolución 512) |
| Parámetros totales | 204.381.698 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en los metadatos) |
| Idiomas soportados | ru (ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,8 GB |
| Vocabulario | 32.768 tokens (original: 256.000; reducción del 87,20%) |
| Biblioteca | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-base-patch16-512 |

## Arquitectura y entrenamiento

El modelo es un SigLIP 2 base con parches de 16x16 y entrada de 512 píxeles, derivado de `google/siglip2-base-patch16-512`. La innovación principal de esta variante no está en el entrenamiento sino en la poda del vocabulario: se seleccionaron 32.768 tokens representativos del ruso a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando el resto del vocabulario original de 256.000 tokens. Esto reduce los parámetros de 375.823.874 a 204.381.698 y el tamaño del modelo en un 45,62%.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO; la model card solo documenta el proceso de minería de tokens para la poda. El modelo base SigLIP 2 se describe en el paper arXiv:2502.14786, pero los detalles de su entrenamiento no se reproducen en la información disponible.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas candidatas en ruso.
- Cálculo de similitud imagen-texto mediante embeddings conjuntos (uso con `sentence-transformers`).
- Generación de embeddings de imagen y de texto para búsqueda y recuperación multimodal.
- Soporte multilingüe limitado al ruso; el vocabulario podado elimina tokens de otros idiomas.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes.
- No se documentan modos de pensamiento (etiquetas think), visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación automática de imágenes en ruso: el modelo permite etiquetar imágenes con categorías candidatas en ruso sin entrenamiento adicional, usando el pipeline `zero-shot-image-classification` de Transformers.
- Búsqueda multimodal en ruso: generando embeddings de imagen y texto con `sentence-transformers`, se puede construir un índice de recuperación imagen-texto para catálogos o bases de datos en ruso.
- Moderación de contenido visual: clasificación zero-shot de imágenes en categorías definidas en ruso, adecuada para pipelines de revisión con memoria limitada gracias a su tamaño reducido (0,8 GB).
- Etiquetado de datasets de imágenes: generación de etiquetas en ruso para conjuntos de datos no anotados, aprovechando la similitud imagen-texto para asignar categorías.
- Sistemas de recomendación visual: cálculo de similitud entre descripciones textuales en ruso y productos o imágenes para ranking y recuperación.
- Despliegue en entornos con recursos limitados: al ocupar menos de la mitad que el modelo original, es viable en GPUs de consumo y en servidores con VRAM reducida para tareas de clasificación e indexación.
- Filtrado y organización de archivos multimedia: agrupación de imágenes por similitud semántica con consultas en ruso en flujos de gestión documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card afirma que el modelo podado "debería comportarse de forma similar al original" en ruso, pero no incluye métricas concretas (MMLU, ImageNet zero-shot, retrieval, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 204,4 millones de parámetros en safetensors y un repositorio de 0,8 GB, la inferencia en precisión completa requiere aproximadamente 1-2 GB de VRAM, y menos con cuantización.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-rus-32768 | 204.381.698 | 32.768 | ru | Apache 2.0 | no disponible |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | multilingüe | Apache 2.0 (según modelo base) | no disponible |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, ya que no se dispone de información sobre otras alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens no comunes en ruso, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- La model card advierte explícitamente de que el modelo puede no funcionar bien para otros idiomas distintos del ruso.
- No hay benchmarks publicados que confirmen el rendimiento en ruso frente al modelo original; la afirmación de rendimiento similar es una expectativa del autor, no un dato verificado.
- Riesgo de sesgos y alucinación: no documentado en la información disponible; al ser un codificador de similitud, el riesgo se manifiesta como clasificaciones erróneas o similitudes mal calibradas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minería.
- La información sobre cuantización y despliegue es escasa; conviene validar el comportamiento en producción antes de adoptarlo.
- El modelo tiene 55 descargas y 0 likes en el Hub, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-rus-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
