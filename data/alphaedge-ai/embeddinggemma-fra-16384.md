# alphaedge-ai/embeddinggemma-fra-16384

## Resumen

`embeddinggemma-fra-16384` es un modelo de embeddings de frases en francés derivado de `google/embeddinggemma-300m` mediante la técnica de *trimming* de vocabulario. El autor, `alphaedge-ai`, reduce el vocabulario original de 262.144 tokens a 16.384 tokens (una reducción del 93,75 %), lo que rebaja el tamaño del modelo de 307,6 M a 118,8 M de parámetros (61,36 % menos) y reduce el repositorio a unos 0,5 GB. El modelo se publica con la librería `sentence-transformers`, licencia Gemma y etiqueta de idioma `fr`.

El problema que resuelve es el coste de almacenamiento y despliegue de un modelo de embeddings multilingüe de gran vocabulario cuando solo se necesita un idioma. Al recortar la matriz de embeddings de entrada y la capa de salida a los tokens realmente relevantes para francés, se obtiene un encoder mucho más pequeño manteniendo la arquitectura `gemma3_text` del modelo base. Es relevante para pipelines de búsqueda semántica, RAG y clustering en francés que se ejecutan en hardware modesto o en entornos con límites de memoria.

La información pública disponible es escasa: la model card documenta la reducción de vocabulario y el proceso de *mining* sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, pero no detalla hiperparámetros de entrenamiento, benchmarks ni configuración de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (encoder transformer, base `google/embeddinggemma-300m`) |
| Parámetros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene safetensors sin cuantizar; el tag `base_model:quantized` indica relación de cuantización respecto al base, no una cuantización publicada) |
| Idiomas soportados | francés (`fr`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (frente a 262.144 del modelo original) |
| Dimensión de embedding | no disponible |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del encoder `gemma3_text` de `google/embeddinggemma-300m`, pero con un vocabulario recortado de 262.144 a 16.384 tokens. El *trimming* elimina las filas de la matriz de embeddings de entrada y de la capa de proyección de salida asociadas a tokens poco relevantes para francés, lo que explica la reducción del 61,36 % en parámetros totales. El proceso de selección de tokens se realizó mediante *mining* sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si hubo fine-tuning posterior al recorte (RLHF, DPO u otro). Tampoco se describen innovaciones técnicas adicionales más allá del propio método de *trimming* descrito en el blog de Hugging Face referenciado. El modelo base `embeddinggemma-300m` está asociado al paper arXiv:2509.20354 (*EmbeddingGemma: Powerful and Lightweight Text Representations*), pero la ficha no aporta detalles sobre cómo se trasladan esas técnicas al modelo recortado.

## Capacidades

- Generación de embeddings de frases y documentos en francés para tareas de similitud semántica.
- API diferenciada `encode_query` / `encode_document` de `sentence-transformers`, pensada para recuperación asimétrica (query-document).
- Cálculo de similitudes y ranking mediante `model.similarity`.
- Compatible con `text-embeddings-inference` y con endpoints compatibles según los tags del Hub.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es un modelo exclusivamente de embeddings.
- Capacidad multilingüe limitada al francés según la etiqueta de idioma.

## Casos de uso

- Búsqueda semántica en francés: indexar un corpus documental francés con `encode_document` y consultar con `encode_query`; el vocabulario reducido a 16.384 tokens mantiene la cobertura del idioma con un modelo de 118,8 M de parámetros y 0,5 GB de repo.
- RAG sobre documentación francesa: generar embeddings de chunks y preguntas para recuperar contexto antes de pasarlo a un LLM; el tamaño reducido facilita desplegarlo junto al generador en la misma máquina.
- Deduplicación y clustering de textos: agrupar noticias, tickets o reseñas en francés por similitud coseno usando `model.similarity`, con coste de memoria muy inferior al del modelo base de 307,6 M.
- Clasificación zero-shot por similitud: comparar embeddings de textos contra descripciones de categorías en francés para etiquetar sin entrenamiento supervisado.
- Sistemas de recomendación de contenido: calcular similitud entre descripciones de artículos o perfiles de usuario en francés para generar candidatos.
- Moderación y filtrado semántico: detectar duplicados o contenido cercano a patrones conocidos mediante umbrales de similitud sobre embeddings.
- Despliegue en entornos con recursos limitados: al caber en 0,5 GB, puede servirse con `text-embeddings-inference` en CPU o en GPU consumer para cargas de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los 118,8 M de parámetros; en fp16/bf16 alrededor de 0,25 GB. No se documentan pesos cuantizados publicados.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40) e incluso en CPU, dado el tamaño del modelo.
- Opciones de despliegue: `sentence-transformers` (librería declarada), `text-embeddings-inference` y endpoints compatibles según los tags del Hub. No se confirma soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idioma | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-fra-16384` | 118,8 M (114,1 M en Hub) | 16.384 | fr | Gemma | no disponible |
| `google/embeddinggemma-300m` | 307,6 M | 262.144 | multilingüe | Gemma | no disponible |
| Otros modelos de embeddings en francés | no disponible | no disponible | fr | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye otros modelos de embeddings en francés con los que contrastar. El modelo recortado reduce parámetros un 61,36 % y vocabulario un 93,75 % respecto a `google/embeddinggemma-300m`, a cambio de perder cobertura multilingüe.

## Limitaciones y advertencias

- El modelo está especializado en francés; su rendimiento en otros idiomas no está documentado y probablemente sea degradado tras el recorte de vocabulario.
- No se han publicado benchmarks que permitan verificar la pérdida de calidad respecto al modelo base.
- La longitud de contexto y la dimensión de embedding no están documentadas, lo que dificulta planificar pipelines de chunks largos.
- Riesgo de sesgos heredados del modelo base y de los datos de *mining* (`lbourdois/fineweb-2-trimming`), no evaluado en la ficha.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a los términos de Google; el modelo no está afiliado ni respaldado por Google según la propia model card.
- El modelo es de embeddings, no de generación: no debe usarse para tareas generativas.
- El repositorio tiene pocas descargas (28) y ningún like en el momento de la consulta, lo que indica escasa validación comunitaria.
- No se documentan versiones cuantizadas oficiales; el tag `base_model:quantized` describe la relación con el base, no una cuantización publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-fra-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mining: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
