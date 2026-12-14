# alphaedge-ai/embeddinggemma-mon-16384

## Resumen

`embeddinggemma-mon-16384` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m` mediante la técnica de *trimming* de vocabulario, especializado en el idioma mongol (`mn`). Lo publica el usuario `alphaedge-ai` y reduce el vocabulario original de 262.144 tokens a 16.384 tokens (un 93,75 % menos), lo que rebaja el tamaño del modelo de 307.581.696 a 118.838.016 parámetros (un 61,36 % menos) y el repositorio a unos 0,5 GB.

El objetivo es disponer de un encoder de frases compacto y ligero para búsqueda semántica, recuperación de información (RAG) y similitud de frases en mongol, con menor huella de memoria y latencia que el modelo base. Se distribuye en formato `safetensors` compatible con `sentence-transformers` y con `text-embeddings-inference`, lo que facilita su despliegue como endpoint de embeddings.

La relevancia actual radica en que el trimming permite adaptar un modelo multilingüe grande a un idioma concreto sin reentrenar desde cero, manteniendo la arquitectura del modelo original y reduciendo drásticamente el coste de almacenamiento e inferencia. El modelo se publicó el 4 de diciembre de 2025 y su última actualización registrada es del 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia Gemma 3 text, `gemma3_text`), derivado de EmbeddingGemma |
| Parametros totales | 118.838.016 (metadatos del Hub: 114.119.424) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base aparece como `base_model:quantized:google/embeddinggemma-300m`) |
| Idiomas soportados | Mongol (`mn`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de la familia Gemma 3 text orientado a generar representaciones vectoriales de texto, y le aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". Esta técnica reduce el vocabulario del tokenizador y recorta las filas correspondientes de la matriz de embeddings de entrada y de la capa de salida, conservando el resto de los pesos del modelo.

Para seleccionar qué tokens conservar se utilizó un proceso de *mining* sobre 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`, que determina qué piezas del vocabulario son relevantes para el mongol. El resultado es un vocabulario de 16.384 tokens frente a los 262.144 originales. No se dispone de información sobre reentrenamiento adicional, ajuste fino, RLHF o DPO posteriores al trimming, ni sobre el número total de tokens de entrenamiento del modelo base.

## Capacidades

- Generación de embeddings de frases y documentos para tareas de similitud semántica (`sentence-similarity`).
- Codificación diferenciada de consultas y documentos mediante `encode_query` y `encode_document`, pensada para recuperación asimétrica en RAG.
- Cálculo de similitudes y ranking de documentos frente a una consulta.
- Especialización en mongol: el vocabulario reducido está optimizado para ese idioma.
- Compatibilidad con `sentence-transformers` y con `text-embeddings-inference` (endpoints compatibles).
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento (*thinking*).

## Casos de uso

- Búsqueda semántica en mongol: indexar un corpus de documentos en mongol con `encode_document` y recuperar los más relevantes frente a una consulta con `encode_query`, usando la similitud coseno para el ranking. El tamaño reducido (0,5 GB) permite desplegarlo en servidores modestos.
- RAG sobre documentación interna en mongol: generar embeddings de fragmentos de texto para alimentar un sistema de recuperación aumentada que luego pase el contexto a un LLM generador, aprovechando la separación entre consulta y documento.
- Deduplicación y agrupación de textos: calcular embeddings de un conjunto de noticias o registros en mongol y agruparlos por similitud para detectar duplicados o temas recurrentes.
- Moderación y clasificación por similitud: comparar mensajes de usuarios con un conjunto de frases de referencia etiquetadas para asignar categorías por proximidad semántica.
- Sistemas de recomendación de contenido: representar ítems (artículos, vídeos, productos) y perfiles de usuario como vectores para sugerir contenido relacionado en mongol.
- Motor de búsqueda para aplicaciones móviles o edge: al ocupar unos 0,5 GB y contar con 118,8 M de parámetros, es viable ejecutarlo en dispositivos con recursos limitados o en contenedores pequeños con `text-embeddings-inference`.
- Clasificación zero-shot por prototipos: construir embeddings de etiquetas descriptivas y asignar cada texto a la etiqueta más cercana sin entrenamiento supervisado adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 118,8 M de parámetros; en `float32` ocupa aproximadamente 0,48 GB de pesos, en `float16`/`bfloat16` unos 0,24 GB y en cuantización de 8 bits alrededor de 0,12 GB. Sumando activaciones y overhead del runtime, el consumo real se sitúa en torno a 0,5-1 GB en precisión completa.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100. Funciona en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y también en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPUs y dispositivos edge.
- Opciones de despliegue: `sentence-transformers` (librería nativa), `text-embeddings-inference` (endpoints compatibles), y en general cualquier runtime que cargue `safetensors` con arquitectura `gemma3_text`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-mon-16384` | 118.838.016 | 16.384 | Mongol (`mn`) | Gemma Terms of Use | Versión trimmed del base, 61,36 % más pequeña |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | Multilingüe | Gemma Terms of Use | Modelo base original, mayor tamaño y vocabulario |
| Alternativas específicas para mongol | No disponible | No disponible | Mongol | No disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El trimming reduce el vocabulario a 16.384 tokens; los textos en mongol con caracteres, nombres propios o términos fuera de ese vocabulario pueden tokenizarse de forma menos eficiente o perder matices frente al modelo original.
- El modelo está especializado únicamente en mongol; su rendimiento en otros idiomas no está documentado y previsiblemente será inferior al del modelo base multilingüe.
- No se han publicado benchmarks que validen la calidad de los embeddings tras el trimming; conviene evaluar en el dominio concreto antes de usarlo en producción.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero sí existe riesgo de recuperaciones irrelevantes si los textos quedan mal representados por el vocabulario reducido.
- La licencia es Gemma Terms of Use, no una licencia abierta estándar; el uso comercial está sujeto a dichos términos y el modelo no está afiliado ni respaldado por Google.
- El autor del modelo es `alphaedge-ai`, no Google; la procedencia y el mantenimiento del repositorio deben verificarse antes de adoptarlo.
- No se dispone de información sobre la longitud de contexto soportada, lo que impide planificar el tamaño de los fragmentos (chunks) con seguridad.
- El número de descargas (25) y de likes (0) es muy bajo, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-mon-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
