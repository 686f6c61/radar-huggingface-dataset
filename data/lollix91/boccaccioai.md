# lollix91/boccaccioAI

## Resumen

BoccaccioAI es un modelo de lenguaje decoder-only de aproximadamente 700 millones de parámetros, entrenado desde cero íntegramente en italiano por Lorenzo De Lauretis (usuario lollix91). El modelo se ha entrenado sobre texto italiano extraído de CulturaX, Wikipedia IT y mC4 Italian, y está orientado a generación de texto y Question & Answering en lengua italiana. Su interés radica en ser un esfuerzo "from scratch" para un idioma con poca representación en modelos abiertos de gran escala, con un tokenizer BPE específico para italiano de 32.000 tokens.

La arquitectura sigue un transformer decoder-only convencional con Grouped Query Attention (GQA) en ratio 3:1 (12 cabezas de atención, 4 KV heads), activación SwiGLU, RoPE con theta 10000 y RMSNorm. El contexto es de 2048 tokens, el hidden size de 1536 y consta de 26 capas, con embeddings de entrada compartidos con la LM head. El entrenamiento sigue las Chinchilla Scaling Laws con un ratio tokens/parámetros de ~15:1 sobre un schedule de 10,7B tokens (~18:1 contando el warm start, 12,8B tokens procesados en total).

La versión en producción no es el fine-tuning directo sino una destilación desde el teacher Qwen3-235B sobre 65.855 ejemplos (SQuAD-IT con contexto más instrucciones generales), partiendo del modelo pre-entrenado. El proyecto incluye además una pipeline RAG con índice FAISS exacto sobre 5,67 millones de pasajes de Wikipedia IT, retrieval híbrido bi-encoder + reranker cross-encoder, y despliegue serverless en Modal.com sobre GPU L4 con scale-to-zero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA 3:1, SwiGLU, RoPE, RMSNorm |
| Parámetros totales | ~700M |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | Italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

Especificaciones adicionales de arquitectura: hidden size 1536, 26 capas, 12 cabezas de atención con 4 KV heads (GQA 3:1), FFN SwiGLU con intermediate size 4096, RoPE theta 10000, RMSNorm con epsilon 1e-5, vocabulario de 32.000 tokens (BPE italiano), embeddings de entrada compartidos con la LM head, dropout 0.0.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de ~700M parámetros con las innovaciones estándar de la familia Llama: GQA para reducir la memoria de la KV cache en inferencia, SwiGLU en la FFN, RoPE para codificación posicional relativa y RMSNorm. La compatibilidad con Flash Attention 2 está indicada en la model card. El tokenizer es un BPE custom de 32.000 tokens entrenado específicamente sobre texto italiano.

El pre-entrenamiento se realizó desde cero sobre CulturaX, Wikipedia IT y mC4 Italian, con un schedule de 10,7B tokens y un total de 12,8B tokens procesados contando el warm start, siguiendo las Chinchilla Scaling Laws. Posteriormente se aplicó un fine-tuning de instruction following con refusal training (honesty) sobre 270.000 ejemplos italianos, con ramas experimentales V1, V2 y V3 no destinadas a producción. La versión en producción es una destilación desde el teacher Qwen3-235B sobre 65.855 ejemplos (SQuAD-IT con contexto más instrucciones generales), generados vía API de OpenAI y filtrados por calidad. El proyecto incluye además una pipeline RAG completa con índice FAISS exacto (IndexFlatIP) sobre 5.674.447 pasajes de Wikipedia IT, con retrieval híbrido bi-encoder (e5-small) más reranker cross-encoder.

## Capacidades

- Generación de texto en italiano con foco en fluidez y coherencia dentro de la ventana de 2048 tokens.
- Question & Answering en italiano, especialmente con contexto (SQuAD-IT) gracias a la fase de destilación.
- Instruction following tras el fine-tuning sobre 270.000 ejemplos italianos.
- Refusal training (honesty): el modelo está entrenado para rechazar peticiones inapropiadas o fuera de alcance.
- Integración con pipeline RAG propia: retrieval sobre Wikipedia IT con FAISS y reranking cross-encoder para desambiguar entidades similares.
- Capacidad de responder con contexto recuperado (grounded QA) al combinarse con la pipeline RAG incluida en el repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-step ni modo thinking.
- No se documenta capacidad de visión ni audio.

## Casos de uso

- Asistente de QA sobre Wikipedia en italiano: usando la pipeline RAG incluida (FAISS IndexFlatIP sobre 5,67M pasajes + reranker cross-encoder), el modelo responde preguntas factuales con contexto recuperado, reduciendo alucinaciones al anclar la respuesta en pasajes verificables.
- Chatbot de atención al cliente en italiano: el modelo puede mantener conversaciones multi-turno dentro de los 2048 tokens de contexto y ha sido entrenado con refusal training para evitar respuestas inapropiadas, lo que encaja en despliegues de soporte con requisitos de honestidad.
- Generación de texto asistida en italiano: redacción de borradores, resúmenes y paráfrasis en dominios donde un modelo nativo italiano de 700M es suficiente y se prefiere no depender de APIs externas.
- Despliegue serverless de bajo coste: la model card documenta despliegue en Modal.com sobre GPU L4 con memory snapshot y scale-to-zero, adecuado para cargas intermitentes donde el coste por inactividad debe ser cero.
- Fine-tuning específico de dominio: al ser un modelo de 700M con licencia Apache 2.0 y pesos en safetensors BF16, es viable reentrenar o adaptar (LoRA, SFT) sobre corpus italianos especializados (legal, médico, administrativo) en hardware modesto.
- Investigación en modelos "from scratch" para lenguas minorizadas: el repositorio incluye scripts de tokenizer, preprocesado, pre-entrenamiento, fine-tuning, evaluación y destilación, lo que lo convierte en una base reproducible para estudiar el entrenamiento de LLMs en italiano.
- Evaluación comparativa de checkpoints: el script `benchmark_v3.py` permite comparar checkpoints (pre-entrenado, V1/V2/V3, destilado) en tareas italianas, útil para investigación sobre destilación y fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un script `benchmark_v3.py` para comparación entre checkpoints, pero no se aportan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones italianas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,4 GB en BF16 (700M parámetros × 2 bytes) para los pesos; en FP16 idéntico. En cuantización de 8 bits ~0,7 GB y en 4 bits ~0,35 GB (estimaciones teóricas; no se documentan cuantizaciones oficiales).
- GPU recomendadas: la model card documenta despliegue en GPU L4 (24 GB) en Modal.com. Cualquier GPU con al menos 4-6 GB de VRAM libre puede alojar el modelo en BF16 con overhead de activaciones y KV cache.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, e incluso en GPUs de 8 GB en BF16 con contexto reducido.
- Opciones de despliegue: el repositorio proporciona scripts de inferencia propios (`src/inference/`), chat interactivo (`chat_distill.py`) y despliegue serverless en Modal.com con memory snapshot y scale-to-zero. No se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoccaccioAI | ~700M | 2048 | Italiano | Apache 2.0 | Hugging Face (repo 83,1 GB) |
| Qwen3-235B (teacher) | 235B (MoE) | no disponible | Multilingüe | no disponible | no disponible |
| Modelos italianos "from scratch" de ~700M | no disponible | no disponible | Italiano | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría. El único punto de referencia documentado es Qwen3-235B, usado como teacher en la fase de destilación, pero no se aportan métricas comparativas.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (2048 tokens), insuficiente para documentos largos o conversaciones extensas sin truncado o chunking.
- Modelo monolingüe italiano: no se documenta capacidad en otros idiomas, por lo que no debe usarse en entornos multilingües.
- Tamaño de 700M: capacidad de razonamiento, matemáticas y código limitada en comparación con modelos de varios miles de millones de parámetros; no se documentan capacidades de código ni matemáticas.
- Riesgo de alucinación inherente a un modelo de este tamaño; el uso de la pipeline RAG incluida mitiga pero no elimina el problema.
- Sesgos: al entrenarse sobre CulturaX, Wikipedia IT y mC4 Italian, puede heredar sesgos de esos corpus; no se documenta ninguna evaluación de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica como proyecto de investigación personal.
- La versión en producción es la destilada desde Qwen3-235B; las ramas V1, V2 y V3 son experimentales y no deben usarse en producción según la model card.
- Repositorio de 83,1 GB: incluye checkpoints, índices y artefactos auxiliares; la descarga completa puede ser costosa en almacenamiento.
- No se documentan cuantizaciones oficiales (GGUF, GPTQ, AWQ) ni integración con runtimes estándar de inferencia, lo que puede complicar el despliegue fuera de los scripts propios.
- El modelo se creó en 2026-07-09 y se actualizó en 2026-12-10; con 0 descargas y 1 like, no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/lollix91/boccaccioAI
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
