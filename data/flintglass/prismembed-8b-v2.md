# flintglass/PrismEmbed-8B-v2

## Resumen

PrismEmbed-8B-v2 es un modelo de embeddings densos de tipo bi-encoder desarrollado por flintglass, afinado a partir de Qwen/Qwen3-Embedding-8B (Apache-2.0). Su propósito es la recuperación de pasajes en pipelines de RAG y búsqueda semántica, con especial énfasis en distinguir documentos de la misma entidad que difieren en matices (trimestre fiscal, jurisdicción, versión o negación sutil), un escenario habitual en dominios empresariales donde los distractores léxicamente próximos degradan la precisión del retrieval.

El modelo mantiene la arquitectura transformer de Qwen3 con 7.567 millones de parámetros, contexto de hasta 32K tokens y embeddings de 4096 dimensiones con soporte Matryoshka (MRL), lo que permite truncar el vector hasta 128 dimensiones reduciendo el índice hasta 32 veces con pérdidas acotadas. Se distribuye bajo licencia Apache-2.0 con la garantía explícita de no haber usado MS MARCO ni datasets no comerciales en el entrenamiento, lo que simplifica su adopción en producción.

Su relevancia actual reside en dos frentes: por un lado, el ajuste con hard negatives sintéticos orientados a entidades y la destilación listwise desde Qwen3-Reranker-4B; por otro, el rendimiento reportado en recuperación de documentos largos (LongDoc-8K), donde el autor declara un récord de 90,26% NDCG@10, muy por encima del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (bi-encoder) derivado de Qwen3-Embedding-8B |
| Parametros totales | 7.567.295.488 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (entrenamiento); evaluaciones con max_length=4096 |
| Tipos de cuantizacion | GGUF F16, Q8_0, Q4_K_M (repo separado PrismEmbed-8B-v2-GGUF); bfloat16 en safetensors |
| Idiomas soportados | en y multilingüe (más de 100 idiomas según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal, 15,1 GB); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-8B, un transformer decoder-only adaptado a embeddings con pooling de último token y normalización L2. Sobre esa base, flintglass aplica un afinado con InfoNCE All-Gathered entre GPUs, combinando un pool propio de recuperación multilingüe y de contexto largo con el corpus PrismRetrieve-Hard-Corpus, compuesto por 3.890 grupos de hard negatives de misma entidad en finanzas, legal, API/cloud, medicina y cadena de suministro.

El entrenamiento incorpora destilación KL listwise suave desde Qwen/Qwen3-Reranker-4B y model souping WiSE-FT con alpha=0.55, técnica que interpola los pesos afinados con los del modelo base para preservar capacidades generales mientras se especializa en el dominio objetivo. La combinación de hard negatives sintéticos y destilación desde un reranker busca alinear el espacio de embeddings con la señal de relevancia fina que un cross-encoder captura, sin el coste de inferencia de este último.

## Capacidades

- Generación de embeddings densos para recuperación de pasajes y documentos, con pooling de último token y normalización L2.
- Soporte de instrucciones de consulta mediante prefijo textual ("Instruct: ... Query: ..."), heredado de Qwen3-Embedding.
- Embeddings Matryoshka (MRL) truncables a 2048, 1024, 512, 256 y 128 dimensiones con degradación gradual y controlada.
- Recuperación multilingüe (más de 100 idiomas según la model card; evaluado en Mr.TyDi con 11 idiomas).
- Recuperación de contexto largo, con evaluación específica en LongDoc-8K y ventana de hasta 32K tokens.
- Discriminación de hard negatives de misma entidad (trimestre, jurisdicción, versión, negación).
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de representación, no generativo.

## Casos de uso

- RAG empresarial sobre documentación financiera: indexar informes trimestrales y recuperar el pasaje exacto del trimestre solicitado, aprovechando los hard negatives de misma entidad del entrenamiento para no confundir Q2 con Q3.
- Búsqueda semántica en corpus legales y regulatorios: distinguir versiones de contratos o jurisdicciones con cambios mínimos de redacción, donde un bi-encoder genérico devuelve el distractor léxicamente más próximo.
- Asistencia técnica sobre documentación de API y cloud: recuperar la versión correcta de un endpoint o parámetro entre releases sucesivas, un caso cubierto explícitamente por el corpus de entrenamiento.
- Recuperación multilingüe en bases de conocimiento: consultas en un idioma contra documentos en otro, con evaluación reportada en Mr.TyDi (97,45% NDCG@10) sobre 11 idiomas.
- Indexación a gran escala con presupuesto de almacenamiento ajustado: truncar a 512 o 256 dimensiones reduce el índice entre 8 y 16 veces manteniendo, según el autor, Top-1 superior al modelo base completo en el benchmark OOD.
- Búsqueda en documentos largos (informes anuales, expedientes): el rendimiento declarado en LongDoc-8K (90,26% NDCG@10) lo hace adecuado para chunking agresivo o pasajes de varios miles de tokens.
- Reordenación ligera en pipelines de dos etapas: usar el modelo como primera fase de recuperación y un cross-encoder como reranker, con la ventaja de que el embedding ya está alineado por destilación con Qwen3-Reranker-4B.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card. Recuperación OOD sobre PrismRetrieve-Hard (800 grupos, 1 positivo y 3 distractores de misma entidad), Top-1:

| Modelo | 4096d | 1024d | 512d | 256d |
|---|---:|---:|---:|---:|
| Qwen/Qwen3-Embedding-8B (base) | 91,25% | 91,25% | 89,75% | 90,00% |
| PrismEmbed-8B (v1) | 95,63% | 95,25% | 94,63% | 93,37% |
| PrismEmbed-8B-v2 | 100,00% | 100,00% | 100,00% | 99,87% |

Zero-shot, NDCG@10 (%) con max_length=4096:

| Modelo | Dim | SciFact | NFCorpus | FiQA | ArguAna | TREC-COVID | BEIR-5 | Mr.TyDi | LongDoc-8K | All-7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BAAI/bge-m3 | 1024 | 63,36 | 31,34 | 40,31 | 48,03 | 55,28 | 47,66 | 93,78 | 66,22 | 56,90 |
| Qwen3-Embedding-8B (base) | 4096 | 74,01 | 37,04 | 40,73 | 49,30 | 75,25 | 55,27 | 97,32 | 65,97 | 62,80 |
| PrismEmbed-8B (v1) | 4096 | 74,05 | 37,33 | 40,65 | 48,90 | 75,16 | 55,22 | 97,59 | 89,21 | 66,13 |
| PrismEmbed-8B-v2 | 4096 | 74,22 | 36,79 | 40,29 | 49,11 | 73,88 | 54,86 | 97,45 | 90,26 | 66,00 |

Curva de truncación Matryoshka (All-7 medio, NDCG@10 %): 66,00 en 4096d; 65,81 en 2048d; 65,18 en 1024d; 64,32 en 512d; 62,88 en 256d; 59,43 en 128d.

Advertencia: todos los resultados provienen de la model card del autor, sin verificación independiente. El benchmark PrismRetrieve-Hard es propiedad del mismo autor, por lo que el 100% debe interpretarse con cautela.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más activaciones y memoria del tokenizador; en la práctica, 20-24 GB para lotes pequeños con contexto moderado.
- Cuantización GGUF Q8_0: en torno a 8 GB de pesos; Q4_K_M: en torno a 4,5-5 GB, apto para GPU de consumo con 8 GB si se limita el tamaño de lote.
- GPU recomendadas: A100 40/80 GB o H100 para indexación de alto throughput en bfloat16; RTX 4090 (24 GB) para inferencia en bfloat16 con lotes moderados; RTX 3090/4080 para GGUF cuantizado.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB) usando GGUF Q4_K_M o Q8_0, con contexto reducido.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (soporte declarado en los tags), llama.cpp/Ollama vía el repo GGUF, vLLM para serving de embeddings.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dim. salida | All-7 NDCG@10 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| PrismEmbed-8B-v2 | 7,57B | 32K | 4096 (MRL a 128) | 66,00 | Apache-2.0 | HF (safetensors + GGUF) |
| Qwen3-Embedding-8B | 7,57B | 32K | 4096 (MRL) | 62,80 | Apache-2.0 | HF |
| BAAI/bge-m3 | ~0,57B | 8192 | 1024 | 56,90 | MIT | HF |
| PrismEmbed-4B-v2 | ~4B | no disponible | no disponible | no disponible | Apache-2.0 | HF |

Frente al modelo base, PrismEmbed-8B-v2 mejora de forma notable en recuperación de documentos largos (90,26 frente a 65,97 NDCG@10) y en el benchmark OOD propio, con diferencias mínimas o ligeramente negativas en BEIR-5 (54,86 frente a 55,27). Frente a bge-m3, la ventaja es amplia en todos los conjuntos, a costa de un modelo 13 veces mayor.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor; no hay evaluación independiente publicada. El benchmark estrella (PrismRetrieve-Hard) está construido por el mismo equipo, lo que introduce riesgo de sobreajuste al conjunto de evaluación.
- En BEIR-5 el modelo queda ligeramente por debajo del base (54,86 frente a 55,27) y de v1 (55,22); la mejora no es uniforme en todos los dominios.
- El 100% Top-1 en OOD con 800 grupos sugiere un conjunto de evaluación relativamente pequeño y potencialmente saturado; no debe extrapolarse a retrieval abierto en producción.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí de recuperación de pasajes plausibles pero incorrectos en dominios no cubiertos por el corpus de entrenamiento.
- El sesgo del corpus (finanzas, legal, API/cloud, medicina, cadena de suministro, mayoritariamente en inglés) puede trasladarse al espacio de embeddings y penalizar dominios o idiomas no representados.
- El prefijo de instrucción es obligatorio para consultas; omitirlo degrada el rendimiento de forma no cuantificada en la información disponible.
- Requiere 16 GB de VRAM en bfloat16, lo que excluye GPU de consumo sin cuantización; el uso de GGUF implica pasar por llama.cpp, con soporte de MRL no garantizado en todos los backends.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar la procedencia del corpus de entrenamiento más allá de la declaración del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-8B-v2
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismEmbed-8B-v2-GGUF
- Variante 0.6B v2: https://huggingface.co/flintglass/PrismEmbed-0.6B-v2
- Variante 4B v2: https://huggingface.co/flintglass/PrismEmbed-4B-v2
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Reranker usado para destilación: https://huggingface.co/Qwen/Qwen3-Reranker-4B
