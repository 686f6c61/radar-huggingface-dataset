# finvector/mistral_lora_finmodern50_finsent20_finder100_investo0.5_ccdb0.5_val3k_test3k_pair_merged

## Resumen

Este modelo es un encoder de frases (sentence transformer) derivado de Mistral-7B, publicado por el usuario finvector en Hugging Face. Se distribuye con el pipeline `feature-extraction` y la librería `sentence-transformers`, lo que lo sitúa en la categoría de modelos de embeddings de texto: no es un modelo generativo pensado para chat, sino un codificador que transforma textos en vectores densos utilizables para búsqueda semántica, clustering, clasificación y reranking. El nombre del repositorio sugiere un ajuste fino con LoRA sobre datos financieros (componentes "finmodern", "finsent", "finder", "investo") y un posterior merge de los adaptadores.

El modelo conserva la arquitectura transformer decoder-only de Mistral-7B (7.110.660.096 parámetros, aproximadamente 7,1 mil millones) pero se explota en modo encoder para producir representaciones. El repositorio ocupa 14,2 GB en safetensors, coherente con pesos en precisión de 16 bits. La model card incluye un `model-index` con evaluaciones MTEB, aunque el nombre interno declarado en ese índice es "e5-mistral-7b-instruct", lo que indica que el autor partió de esa base o reutilizó su plantilla de evaluación.

La relevancia de esta ficha es acotada: el modelo tiene cero descargas y cero likes en el momento de la consulta, y no hay documentación propia más allá de los resultados de benchmarks. Es, por tanto, un artefacto experimental de nicho orientado a embeddings en el dominio financiero, con licencia MIT, lo que permite uso comercial sin restricciones adicionales, pero sin garantías de calidad ni soporte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B), adaptado como sentence transformer para feature-extraction |
| Parámetros totales | 7.110.660.096 (aproximadamente 7,1 mil millones) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (el repo contiene safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés declarado en la model card); las evaluaciones incluyen configuraciones en de, es, fr, ja, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 14,2 GB) |

## Arquitectura y entrenamiento

La base es Mistral-7B, un transformer decoder-only con atención de tipo causal, activaciones SwiGLU, RMSNorm y RoPE, del que se conservan los 7,1 mil millones de parámetros. Sobre esa base, el autor aplicó un ajuste fino con LoRA (según el nombre del repositorio, con componentes de datos financieros: "finmodern50", "finsent20", "finder100", "investo0.5", "ccdb0.5") y posteriormente fusionó los adaptadores en los pesos base ("pair_merged"). El resultado se empaqueta como sentence transformer para generar embeddings de frase, presumiblemente mediante pooling sobre las representaciones del último token o de la media de tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El `model-index` declara evaluaciones sobre tareas MTEB (STS, Classification, Retrieval), pero no se documenta el proceso de entrenamiento ni los hiperparámetros. El nombre interno del índice ("e5-mistral-7b-instruct") sugiere que la receta de evaluación y posiblemente la inicialización parten del modelo E5-Mistral-7B-instruct, un encoder de embeddings basado en Mistral.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información (pipeline `feature-extraction`).
- Soporte de tareas MTEB evaluadas: STS (similitud semántica textual), Classification (clasificación de textos) y Retrieval (recuperación de pasajes).
- Capacidad multilingüe parcial según las evaluaciones: configuraciones en inglés, alemán, español, francés, japonés y chino en los conjuntos de clasificación de Amazon Reviews y Amazon Counterfactual.
- Integración con `sentence-transformers` y `text-embeddings-inference` (tags del repo), lo que permite despliegue como endpoint compatible.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking; es un modelo de embeddings, no un asistente generativo.

## Casos de uso

- Búsqueda semántica en documentación financiera: el modelo genera embeddings que permiten indexar informes, notas y artículos, y recuperar pasajes relevantes por similitud coseno; el ajuste con datos financieros del nombre del repo sugiere mejor alineación con vocabulario del dominio.
- Clasificación de reseñas y sentimiento: los resultados MTEB de clasificación (por ejemplo, 95,9 % de accuracy en AmazonPolarity, 55,8 % en AmazonReviews en inglés) lo hacen utilizable como extractor de features para clasificadores de opinión de producto.
- Deduplicación y clustering de noticias: agrupando embeddings de titulares o cuerpos de texto se pueden detectar duplicados y temas emergentes en flujos de noticias.
- Reranking en pipelines RAG: como encoder de frases puede puntuar pares consulta-documento para reordenar candidatos recuperados por un retriever léxico (BM25) antes de pasarlos a un LLM generador.
- Moderación de contenido y detección de similitud: comparar embeddings de mensajes contra una base de ejemplos etiquetados para señalar contenido próximo a casos conocidos.
- Análisis de carteras y research: agrupar informes de analistas o transcripciones de llamadas de resultados por similitud temática para resumir sectores o detectar cambios de tono.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| STS | MTEB AFQMC (validation) | cos_sim_spearman | 38,99 |
| STS | MTEB ATEC (test) | cos_sim_spearman | 42,84 |
| Classification | AmazonCounterfactual (en) | accuracy | 78,69 |
| Classification | AmazonCounterfactual (de) | accuracy | 74,05 |
| Classification | AmazonCounterfactual (ja) | accuracy | 77,22 |
| Classification | AmazonPolarity | accuracy | 95,91 |
| Classification | AmazonReviews (en) | accuracy | 55,79 |
| Classification | AmazonReviews (de) | accuracy | 53,26 |
| Classification | AmazonReviews (es) | accuracy | 50,33 |
| Classification | AmazonReviews (fr) | accuracy | 49,30 |
| Classification | AmazonReviews (ja) | accuracy | 48,69 |
| Classification | AmazonReviews (zh) | accuracy | 46,24 |
| Retrieval | ArguAna | ndcg_at_10 | 61,88 |
| Retrieval | ArguAna | map_at_10 | 53,08 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, lo cual es coherente con la naturaleza de encoder del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 14,2 GB solo para pesos, más overhead de activaciones y del tokenizador; en la práctica, se recomienda al menos 16-18 GB para lotes pequeños.
- En cuantización de 8 bits: alrededor de 7-8 GB de VRAM; en 4 bits: alrededor de 4-5 GB, aunque no se documentan variantes GGUF/AWQ/GPTQ en el repo.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o A10G para producción; en consumer, una RTX 4090 (24 GB) permite fp16 con lotes moderados, y una RTX 3090 (24 GB) también es viable.
- Cabe en GPU consumer de 24 GB en fp16; en 16 GB solo con cuantización.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tag del repo), vLLM en modo embedding, TGI con soporte de embeddings; llama.cpp/Ollama requerirían conversión a GGUF no documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finvector/mistral_lora_..._merged (este) | 7,1 B | no disponible | Embeddings (Mistral-7B) | MIT | Hugging Face, 0 descargas |
| E5-Mistral-7B-instruct | 7,1 B | 4.096 tokens (referencia pública) | Embeddings | MIT | Hugging Face, ampliamente usado |
| BGE-M3 | aproximadamente 0,57 B | 8.192 tokens | Embeddings multilingüe | MIT | Hugging Face, muy usado |
| GTE-Qwen2-7B-instruct | 7,6 B | 32.768 tokens | Embeddings | Apache 2.0 | Hugging Face |

La comparación con E5-Mistral-7B-instruct es la más directa porque el `model-index` del propio repo usa ese nombre; GTE-Qwen2-7B-instruct y BGE-M3 son alternativas de referencia en recuperación multilingüe. No se dispone de resultados MTEB agregados de este modelo para una comparación numérica justa frente a esas alternativas.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay evidencia de uso en producción ni validación independiente de los resultados declarados.
- Los benchmarks del `model-index` están marcados como `verified: false`; los valores deben tratarse como indicativos y no como garantía de rendimiento.
- El nombre interno del índice ("e5-mistral-7b-instruct") no coincide con el ID del repositorio, lo que puede generar confusión sobre la base real y la receta de entrenamiento.
- Idioma declarado: solo inglés; las evaluaciones multilingües no implican soporte oficial en otros idiomas.
- No se documenta la longitud de contexto efectiva ni la estrategia de pooling, lo que dificulta reproducir la inferencia.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de sesgos en los embeddings: al estar ajustado con datos financieros, puede sobrerrepresentar vocabulario y patrones de ese dominio y degradar en textos generales.
- Licencia MIT permite uso comercial, pero sin garantías; conviene auditar sesgos y calidad en el dominio objetivo antes de desplegar.
- No hay variantes cuantizadas publicadas ni soporte documentado en llama.cpp/Ollama, lo que limita el despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/finvector/mistral_lora_finmodern50_finsent20_finder100_investo0.5_ccdb0.5_val3k_test3k_pair_merged
- Paper E5-Mistral (referencia del índice): https://arxiv.org/abs/2401.00368
- Paper Sentence-BERT: https://arxiv.org/abs/2104.08663
- Paper MTEB: https://arxiv.org/abs/2210.07316
- Paper GTE: https://arxiv.org/abs/2212.03533
- Repositorio sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Repositorio text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
