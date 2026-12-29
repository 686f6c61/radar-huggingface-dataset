# epikid/pplx-embed-v2-late-0.6b-mlx

## Resumen

pplx-embed-v2-late-0.6b-mlx es un port a MLX del modelo de recuperación de texto pplx-embed-v2-late-0.6b de Perplexity, orientado a la interacción tardía (*late interaction*) con puntuación MaxSim sobre Apple Silicon. El modelo original emplea una arquitectura híbrida con recurrencia de delta con compuerta (*gated-delta recurrence*) y atención lineal, y devuelve un vector normalizado de 128 dimensiones por cada token retenido, en lugar de un único embedding por documento.

El port mantiene los pesos en FP16 (988 MB) y ejecuta la recurrencia y la normalización final en FP32. La evaluación frente a referencias en PyTorch (FP32 y FP16, con Sentence Transformers) sobre los conjuntos de test de BEIR muestra una calidad prácticamente idéntica: nDCG@10 medio de 0,59348 en MLX frente a 0,59350 en PyTorch FP32, y coincidencia en el documento top-1 para el 99,7 % de 2.677 consultas.

Es relevante porque permite ejecutar búsqueda de texto con calidad de referencia en portátiles Apple con 16 GB de RAM: en un M1 MacBook Air, la indexación de 256 documentos SciFact tarda 51 s frente a 814,5 s en MPS FP32, con un consumo máximo de 2,54 GiB frente a 15,62 GiB. La licencia es MIT y el modelo base pertenece a Perplexity.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: atención completa + atención lineal con recurrencia de delta con compuerta (gated-delta); codificador de texto (encoder de visión omitido en el port) |
| Parámetros totales | 493.859.776 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Consultas: 1.024 tokens; documentos: 4.096 tokens (truncado) |
| Tipos de cuantización | FP16 (pesos); FP32 en recurrencia gated-delta y normalización final |
| Idiomas soportados | Multilingüe (etiqueta declarada; lista de idiomas no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, librería `mlx`) |
| Dimensión de salida | 128 por token retenido |
| Tamaño del repositorio | 1,0 GB |
| Pipeline | feature-extraction |
| Modelo base | perplexity-ai/pplx-embed-v2-late-0.6b |

## Arquitectura y entrenamiento

El modelo es un codificador de texto con arquitectura híbrida: combina capas de atención completa con capas de atención lineal basadas en una recurrencia de delta con compuerta. En lugar de producir un embedding único por documento, genera una matriz de vectores por documento (un vector normalizado de 128 dimensiones por token retenido), que se compara con la consulta mediante MaxSim, el esquema de puntuación de la interacción tardía.

El port a MLX mantiene los pesos en FP16 y ejecuta la recurrencia gated-delta y la normalización final en FP32 para preservar la estabilidad numérica. El codificador de visión del modelo original de Perplexity ha sido omitido. El codificador implementa el prefijado para consultas y documentos, enmascara la puntuación aislada en los documentos y trunca a 1.024 tokens en consultas y 4.096 en documentos. El tokenizador y los pesos proceden de Perplexity; no se dispone de datos sobre el tamaño del corpus de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de embeddings de documentos y consultas para recuperación de texto (text retrieval).
- Puntuación con interacción tardía mediante MaxSim sobre matrices de vectores por token.
- Recuperación multilingüe (etiqueta declarada; cobertura concreta no disponible).
- Compatibilidad con bases vectoriales: el autor demuestra integración con Qdrant Edge para indexación y búsqueda.
- Ejecución nativa en Apple Silicon mediante MLX, con gestión explícita de la caché de memoria (`mx.set_cache_limit`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es un modelo exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica local en portátiles Apple: el modelo indexa y consulta corpus de documentos en un M1 con 16 GB, con 128 ms de mediana por búsqueda y un pico de 1,59 GiB, lo que lo hace adecuado para asistentes de conocimiento sin GPU dedicada.
- Recuperación para sistemas RAG: al devolver vectores por token y puntuar con MaxSim, ofrece mayor precisión en consultas con términos específicos que un embedding único por documento; se integraría como recuperador antes de un LLM generador.
- Búsqueda documental jurídica o científica: los resultados de BEIR (SciFact nDCG@10 de 0,78129, NFCorpus 0,40896, FiQA 0,52451) son directamente comparables con referencias en PyTorch, lo que permite sustituir estas por MLX sin recalibrar umbrales.
- Clasificación y filtrado de contenido por similitud: la extracción de características permite construir índices de deduplicación o recomendación de documentos en aplicaciones de escritorio.
- Prototipado e investigación en interacción tardía: el codificador (`native_mlx.py`) y el script de ejemplo permiten experimentar con MaxSim, el enmascarado de puntuación y los prefijos sin necesidad de CUDA.
- Despliegue en aplicaciones macOS con requisito de privacidad: toda la inferencia ocurre en local, sin enviar documentos a servicios externos, gracias a la licencia MIT y a la ejecución íntegra en el dispositivo.

## Benchmarks y rendimiento

Calidad de recuperación (nDCG@10, MaxSim exacto sobre los corpus de test de BEIR, GPU NVIDIA A100):

| Dataset | Consultas | PyTorch FP32 | PyTorch FP16 | MLX FP16 |
|---|---:|---:|---:|---:|
| SciFact | 300 | 0,78129 | 0,78246 | 0,78129 |
| NFCorpus | 323 | 0,40909 | 0,40867 | 0,40896 |
| ArguAna | 1.406 | 0,65915 | 0,65933 | 0,65915 |
| FiQA | 648 | 0,52449 | 0,52430 | 0,52451 |
| **Media** | **2.677** | **0,59350** | **0,59369** | **0,59348** |

A lo largo de 2.677 consultas, MLX coincidió con el documento top-1 de FP32 en 2.669 casos (99,7 %). Las referencias en PyTorch usaron Sentence Transformers con TF32 desactivado; en los documentos se concatenaron título y cuerpo con salto de línea.

Rendimiento y consumo en M1 MacBook Air con 16 GB (256 documentos SciFact, 100 consultas, semilla 42; la indexación incluye parseo de ficheros, embedding y escritura en Qdrant Edge; la búsqueda incluye codificación de consulta y recuperación top-5; una entrada a la vez):

| Backend | Carga | Indexación | Mediana búsqueda, primera / repetida | Pico de memoria, indexación / búsqueda | Top 1 / top 5 ordenado |
|---|---:|---:|---:|---:|---:|
| MLX FP16 | 1,52 s | 51,0 s | 128 / 126 ms | 2,54 / 1,59 GiB | 100 / 97 |
| MPS FP32 | 7,27 s | 814,5 s | 200 / 199 ms | 15,62 / 16,62 GiB | 100 / 100 |
| MPS FP32 + Metal personalizado | 7,33 s | 218,9 s | 151 / 144 ms | 8,96 / 9,45 GiB | 100 / 100 |
| MPS FP16 | 3,56 s | 858,1 s | 244 / 259 ms | 14,60 / 15,60 GiB | 97 / 61 |
| MPS FP16 + Metal personalizado | 3,48 s | 251,4 s | 211 / 203 ms | 7,97 / 8,48 GiB | 94 / 56 |

La última columna cuenta cuántas consultas reproducen el ranking de MPS FP32 de referencia sobre 100. Las variantes con Metal personalizado usan softmax online estilo FlashAttention para la atención completa y un kernel fusionado de gated-delta para la atención lineal.

## Requisitos de hardware

- VRAM/RAM: pesos FP16 de 988 MB; el pico medido es de 2,54 GiB durante la indexación y 1,59 GiB durante la búsqueda en MLX FP16 sobre M1 MacBook Air con 16 GB.
- GPU recomendadas: Apple Silicon (MLX nativo); el autor demuestra ejecución en M1. No se han publicado mediciones en GPU NVIDIA o AMD para este port; en la A100 solo se evaluó la calidad de recuperación.
- Cabe en hardware de consumo: sí, en cualquier Mac con chip Apple y 16 GB de RAM; el autor recomienda `mx.set_cache_limit(512 * 1024**2)` para acotar la caché.
- Opciones de despliegue: MLX (librería `mlx`, fichero `native_mlx.py`), con `pip install -r requirements.txt`; integración con Qdrant Edge como base vectorial. No se declaran formatos GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 128 ms (primera búsqueda) y 126 ms (repetida) por consulta con recuperación top-5 en M1; carga de 1,52 s; indexación de 256 documentos en 51,0 s. Para documentos largos se recomienda usar lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| epikid/pplx-embed-v2-late-0.6b-mlx (este modelo) | 493.859.776 | 1.024 consulta / 4.096 documento | 128 por token (late interaction / MaxSim) | MIT | Hugging Face, formato MLX safetensors |
| perplexity-ai/pplx-embed-v2-late-0.6b (modelo base) | No disponible en la información proporcionada | No disponible en la información proporcionada | 128 por token (late interaction / MaxSim) | No disponible en la información proporcionada | Hugging Face |
| Backends MPS del mismo modelo (PyTorch FP32/FP16) | 493.859.776 | Mismos límites de truncado | 128 por token | MIT | Pesos originales en safetensors; ejecución en Apple Silicon vía MPS (no es MLX) |

La única comparativa disponible en la información proporcionada es frente a las referencias del propio modelo en PyTorch (FP32 y FP16), tanto en calidad (nDCG@10) como en rendimiento (tabla de M1). No hay datos de modelos comparables de otros autores.

## Limitaciones y advertencias

- El codificador de visión del modelo original ha sido omitido: no se pueden generar embeddings de imágenes.
- Truncado fijo a 1.024 tokens en consultas y 4.096 en documentos; el contenido posterior se descarta.
- En documentos largos se recomienda usar lotes pequeños por el uso de memoria.
- Es un modelo de extracción de características: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplicable directamente por ser un modelo de embeddings, pero la precisión depende de la calidad del índice vectorial y de los umbrales de similitud; el 0,3 % de queries cuya selección top-1 difiere de FP32 indica pequeñas variaciones numéricas.
- Sesgos conocidos: no se han publicado análisis de sesgo en la información disponible.
- La lista de idiomas soportados no está disponible más allá de la etiqueta «multilingual».
- Licencia MIT, que permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright y la licencia; no se indican limitaciones adicionales.
- El autor no publicado mediciones de rendimiento en GPU dedicadas para la versión MLX; las cifras de rendimiento proceden de un M1 MacBook Air con 16 GB.
- El repositorio es muy reciente (creado el 2026-12-26) y no tiene descargas ni likes registrados; el mantenimiento contrato adicional no está declarado.

## Enlaces

- Hugging Face: https://huggingface.co/epikid/pplx-embed-v2-late-0.6b-mlx
- Modelo base en Hugging Face: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b/tree/7bba8e7cf2075dec747fa8557f41eb90e70361ed
- Ficha de acción y cita del modelo base: archivo `UPSTREAM_MODEL_CARD.md` dentro del repositorio de Hugging Face
- Codificador MLX: archivo `native_mlx.py` dentro del repositorio de Hugging Face
