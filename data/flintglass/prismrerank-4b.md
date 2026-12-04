# flintglass/PrismRerank-4B

## Resumen

PrismRerank-4B es un modelo de reranking (segunda fase de recuperación de información) desarrollado por flintglass, un autor independiente que publica bajo el paraguas de su "Flintglass Prism Open-Source Agent & RAG Stack". Se trata de un fine-tuning mediante LoRA del modelo Qwen3-Reranker-4B de Alibaba, que a su vez es un modelo causal de 4.021 millones de parámetros derivado de la familia Qwen3. El objetivo del modelo es puntuar pares consulta-documento y decidir si un documento es relevante para una consulta, devolviendo una probabilidad calibrada a partir de la diferencia de log-odds entre los tokens "yes" y "no".

La propuesta de valor principal es triple: contexto largo de 32.000 tokens, cobertura multilingüe declarada de más de 100 idiomas y un entrenamiento construido exclusivamente con fuentes permisibles (sin MS MARCO ni datos con licencias no comerciales), lo que lo hace apto para uso comercial bajo Apache-2.0. El autor reporta una mejora de +1,27 puntos de NDCG@10 en una media de siete benchmarks zero-shot respecto al modelo base, y de +5,95 puntos en el benchmark de documentos largos LongDoc-8K.

Es relevante ahora porque los pipelines RAG en producción necesitan rerankers que combinen ventana de contexto amplia, multilingüismo real y licencias limpias para uso comercial. PrismRerank-4B intenta cubrir esas tres necesidades con un único checkpoint compatible de forma directa con transformers, vLLM, TEI y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) derivado de Qwen3, con cabeza de lenguaje estándar y scoring por log-odds yes/no |
| Parametros totales | 4.021.784.576 (≈4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (entrenamiento y evaluación con max_length=4096 en los benchmarks del autor) |
| Tipos de cuantizacion | BF16 nativo; GGUF F16, Q8_0 y Q4_K_M publicados en el repo PrismRerank-4B-GGUF |
| Idiomas soportados | Inglés y multilingüe (más de 100 idiomas declarados; evaluación en 11 idiomas vía Mr.TyDi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Qwen3, heredado de Qwen3-Reranker-4B. No emplea una cabeza de clasificación dedicada: el reranking se obtiene aplicando sigmoid a la diferencia entre los logits de los tokens "yes" y "no" en la última posición, tras un prompt de chat con formato ChatML que incluye instrucción, consulta y documento. El prompt termina con etiquetas think vacías, de modo que el modelo no genera razonamiento explícito antes de emitir la decisión.

El entrenamiento consistió en un fine-tuning LoRA con r=32 sobre el modelo base, fusionado limpiamente a BF16 nativo, destilando desde Qwen3-Reranker-8B (el doble de grande, también Apache-2.0). El corpus consta de 18.000 grupos (108.000 pares consulta-documento) de contexto largo, construidos estrictamente a partir de fuentes permisibles: sin MS MARCO, sin datos CC-BY-NC y sin etiquetas de APIs propietarias. La función de pérdida combina tres objetivos: destilación KL listwise desde el profesor con temperatura 1,5, entropía cruzada listwise sobre el positivo oro y una soft-BCE pointwise calibrada. Es un esquema de destilación con regularización múltiple orientado a preservar la calibración de las puntuaciones, algo crítico en un reranker que se usa para ordenar y para fijar umbrales.

## Capacidades

- Reranking de pares consulta-documento con puntuación calibrada en [0,1] mediante log-odds yes/no.
- Manejo de documentos largos: evaluación específica en LongDoc-8K con documentos de 2.000 a 6.000 tokens y contexto de hasta 32.000 tokens.
- Multilingüismo: evaluación en 11 idiomas vía Mr.TyDi y declaración de soporte para más de 100 idiomas.
- Integración en pipelines RAG de dos fases (retrieval con embedder + reranking).
- Compatibilidad directa con transformers, vLLM, TEI y llama.cpp en modo reranking, con el mismo prompt yes/no.
- Emparejamiento con el embedder PrismEmbed-4B del mismo autor para un stack completo de recuperación.
- No se declaran capacidades de tool calling, agentes, visión ni audio; el modelo está especializado en ranking de texto.

## Casos de uso

- Reranking en pipelines RAG de documentación técnica: tras una recuperación densa o híbrida, el modelo reordena los candidatos con contexto de hasta 32.000 tokens, lo que permite pasar fragmentos largos sin truncar y mejorar la precisión del contexto entregado al generador.
- Búsqueda empresarial multilingüe: con soporte declarado de más de 100 idiomas y evaluación en 11 lenguas vía Mr.TyDi (99,06% NDCG@10), es adecuado para bases de conocimiento con documentos en varios idiomas donde se consulta en uno distinto al del corpus.
- Atención al cliente sobre base de conocimiento: el reranker filtra y ordena artículos de ayuda antes de que un LLM genere la respuesta, reduciendo el riesgo de respuestas basadas en pasajes irrelevantes.
- Búsqueda legal o científica con documentos largos: el rendimiento reportado en LongDoc-8K (99,17% NDCG@10) y en SciFact (76,75%) lo hace utilizable en recuperación sobre artículos y expedientes extensos donde el chunking agresivo degrada la señal.
- Filtrado de candidatos en sistemas de recomendación de contenido textual: la puntuación calibrada permite fijar umbrales de relevancia para descartar ítems antes de etapas más costosas.
- Evaluación y auditoría de recuperadores: al ser un reranker fuerte y de licencia limpia, sirve como juez de relevancia en la evaluación offline de sistemas de búsqueda, comparando el orden producido por distintos retrievers.
- Despliegue en infraestructura propia con llama.cpp u Ollama usando los GGUF Q4_K_M o Q8_0, para entornos con GPUs de consumo y requisitos de confidencialidad de datos.

## Benchmarks y rendimiento

Datos reportados por el autor, evaluados con el scoring oficial yes/no de Qwen3-Reranker y max_length=4096 sobre siete benchmarks zero-shot estrictamente reservados (NDCG@10 en %):

| Modelo | Parametros | Contexto | SciFact | NFCorpus | FiQA | ArguAna | TREC-COVID | BEIR-5 Avg | Mr.TyDi (11 idiomas) | LongDoc-8K | All-7 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BM25 Baseline | — | — | 67,89 | 32,51 | 23,61 | 39,70 | 65,59 | 45,86 | 42,10 | 45,20 | 45,23 |
| BAAI/bge-reranker-v2-m3 | 568M | 8K | 71,88 | 36,73 | 37,98 | 37,14 | 79,40 | 52,63 | 96,45 | 85,11 | 63,53 |
| Qwen/Qwen3-Reranker-0.6B | 600M | 32K | 75,05 | 41,12 | 35,49 | 49,07 | 82,88 | 56,72 | 97,99 | 91,72 | 67,62 |
| Qwen/Qwen3-Reranker-4B (base) | 4B | 32K | 76,13 | 41,91 | 38,45 | 51,22 | 84,12 | 58,36 | 99,04 | 93,22 | 69,15 |
| flintglass/PrismRerank-0.6B | 600M | 32K | 76,27 | 41,31 | 37,48 | 49,21 | 84,56 | 57,77 | 98,22 | 97,64 | 69,24 |
| flintglass/PrismRerank-4B | 4B | 32K | 76,75 | 42,14 | 39,76 | 52,01 | 84,05 | 58,94 | 99,06 | 99,17 | 70,42 |
| Delta vs base 4B | — | — | +0,62 | +0,23 | +1,31 | +0,79 | -0,07 | +0,58 | +0,02 | +5,95 | +1,27 |

El autor reporta además 99,00% de MRR@10 en LongDoc-8K. No hay resultados independientes verificados en la información disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 8 GB solo para pesos, más activaciones y caché KV; con contexto de 32.000 tokens la caché KV escala de forma notable, por lo que se recomienda reservar al menos 16-24 GB para lotes pequeños con contexto largo.
- GGUF Q8_0: en torno a 4,5 GB de pesos; Q4_K_M en torno a 2,5-3 GB, apto para GPUs de consumo de 8 GB o incluso menos con contexto moderado.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue en producción con lotes grandes y contexto largo; RTX 4090 (24 GB) para BF16 con lotes pequeños; RTX 3090, RTX 4070 Ti o superiores para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, especialmente con GGUF Q4_K_M o Q8_0 vía llama.cpp u Ollama.
- Opciones de despliegue: transformers (AutoModelForCausalLM), vLLM, Text Embeddings Inference (TEI), llama.cpp con --reranking y Ollama con los GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-7 Avg (NDCG@10) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| flintglass/PrismRerank-4B | 4B | 32K | 70,42 | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-Reranker-4B | 4B | 32K | 69,15 | Apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | 568M | 8K | 63,53 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B | 600M | 32K | 67,62 | Apache-2.0 | Hugging Face |

Frente al modelo base, PrismRerank-4B mejora la media en +1,27 puntos y de forma muy marcada en documentos largos (+5,95 en LongDoc-8K), a costa de una ligera caída en TREC-COVID (-0,07). Frente a bge-reranker-v2-m3, la ventaja es de +6,89 puntos en la media, con la salvedad de que el modelo de BAAI es siete veces más pequeño y mucho más barato de servir. Frente a Qwen3-Reranker-0.6B, la mejora es de +2,80 puntos a cambio de un coste de inferencia aproximadamente siete veces mayor.

## Limitaciones y advertencias

- Todos los benchmarks proceden del propio autor; no hay evaluaciones independientes publicadas en la información disponible.
- El modelo está especializado exclusivamente en reranking; no debe usarse para generación de texto, razonamiento general ni tareas de agente.
- El prompt de scoring es sensible al formato: debe respetarse exactamente el prefijo de sistema, la instrucción, las etiquetas de consulta y documento y el sufijo con etiquetas think vacías; cualquier desviación altera la calibración de las puntuaciones.
- La evaluación de benchmarks se realizó con max_length=4096 pese al contexto nativo de 32.000 tokens; el rendimiento más allá de esa longitud no está verificado en la información disponible.
- El soporte de "más de 100 idiomas" es una declaración del autor; la verificación empírica se limita a 11 idiomas vía Mr.TyDi y a los benchmarks BEIR en inglés.
- Riesgo de alucinación bajo en la tarea de ranking (la salida se reduce a una decisión binaria), pero las puntuaciones pueden estar mal calibradas fuera de la distribución de entrenamiento, lo que afecta a umbrales fijados a priori.
- El corpus de entrenamiento excluye MS MARCO deliberadamente; esto mejora la limpieza de licencia pero puede reducir el rendimiento en dominios sobrerrepresentados en MS MARCO frente a rerankers entrenados con él.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base Qwen3-Reranker-4B y de los datos de entrenamiento en despliegues regulados.
- El modelo tiene 24 descargas y 0 likes en el momento de la ficha; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRerank-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismRerank-4B-GGUF
- Embedder emparejado: https://huggingface.co/flintglass/PrismEmbed-4B
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-Reranker-8B
