# luxfi/zen-reranker-8B

## Resumen

Zen Reranker 8B es un modelo cross-encoder de reordenación (reranking) para puntuación de relevancia en pipelines de recuperación y RAG. Lo publica Zen LM (zenlm.io), un proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (501(c)(3)). Esta ficha concreta corresponde a la edición Lux Network (luxfi/zen-reranker-8B), una distribución derivada por fine-tuning del máster canónico zenlm/zen-reranker-8B, orientada a nodos L0/L1 de Lux Network, atestación post-cuántica e inferencia verificable on-chain.

El modelo se etiqueta como `text-classification` en el Hub y se construye sobre la familia Qwen3 (tag `qwen3`), con 8.188.548.096 parámetros almacenados en pesos safetensors de 16,4 GB en bf16/fp16. Su función es puntuar pares consulta-documento para reordenar resultados de un retriever de primera fase, una pieza clave para mejorar la precisión de sistemas RAG en producción.

Es relevante ahora porque ofrece pesos abiertos bajo Apache-2.0, con soporte declarado para inglés y chino, integración con Transformers y text-embeddings-inference, y compatibilidad con endpoints, lo que facilita desplegarlo tanto en stacks locales como en servicios gestionados sin dependencias propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder basado en Qwen3 (no disponible el detalle exacto de capas/cabezas) |
| Parametros totales | 8.188.548.096 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (pesos safetensors en el repo, 16,4 GB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de reordenación: recibe un par (consulta, documento) y produce una puntuación de relevancia mediante clasificación de texto, en lugar de generar representaciones independientes como haría un bi-encoder. La model card lo describe explicitamente como "Cross-encoder reranking model for high-precision retrieval scoring and RAG pipelines" y lo etiqueta con `text-classification`, `text-generation` (en los tags del Hub) y `qwen3` como familia base. Los metadatos del Hub indican 8.188.548.096 parámetros totales y un tamaño de repositorio de 16,4 GB, coherente con pesos en bf16/fp16.

Esta edición `luxfi/zen-reranker-8B` es un fine-tuning del máster `zenlm/zen-reranker-8B` (los metadatos declaran `base_model: zenlm/zen-reranker-8B` y `base_model_relation: finetune`), orientado a los nodos de Lux Network, atestación post-cuántica e inferencia verificable on-chain. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Puntuación de relevancia de pares consulta-documento (cross-encoder) para reordenación de resultados.
- Integración en pipelines de recuperación y RAG como segunda fase tras un retriever (BM25, denso o híbrido).
- Clasificación de texto según el pipeline declarado (`text-classification`).
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- Compatibilidad con `transformers` y con `text-embeddings-inference`, además de endpoints compatibles.
- Edición Lux Network con atestación post-cuántica e inferencia verificable on-chain según la model card.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reordenación en pipelines RAG: tras recuperar los N mejores candidatos con un retriever de primera fase, el cross-encoder puntúa cada par (consulta, fragmento) y se reordena para entregar al LLM los K fragmentos más relevantes; mejora la precisión frente a depender solo de la similitud vectorial.
- Búsqueda empresarial interna: reordenar resultados de un índice documental corporativo (políticas, manuales, tickets) para que el usuario vea primero los pasajes con mayor probabilidad de responder a su consulta.
- Atención al cliente con base de conocimiento: puntuar artículos de ayuda frente a la pregunta del usuario antes de generar la respuesta, reduciendo respuestas basadas en documentación irrelevante.
- Sistemas de preguntas y respuestas sobre documentación técnica: filtrar y ordenar fragmentos de manuales o referencias de API para alimentar al generador con contexto de mayor calidad.
- Búsqueda bilingüe inglés-chino: al soportar ambos idiomas, puede reordenar resultados en escenarios de documentación o soporte con corpus mixtos en esos dos idiomas.
- Inferencia verificable en nodos Lux Network: la edición `lux-edition` está pensada para nodos L0/L1 con atestación post-cuántica e inferencia verificable on-chain, útil en escenarios que exigen trazabilidad criptográfica de la ejecución.
- Evaluación offline de recuperadores: usar el modelo como juez de relevancia para comparar configuraciones de chunking, embeddings o retrievers en un conjunto de validación interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16,4 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB de VRAM para bf16 con lotes pequeños.
- Cuantización: la model card no lista tipos de cuantización soportados; en caso de generar versiones GGUF o AWQ/GPTQ de forma externa, un 8B en 4 bits ocuparía alrededor de 4-5 GB de pesos, aunque estos formatos no están declarados oficialmente en la información disponible.
- GPU recomendadas: H100, A100 (40/80 GB) o L40S para producción con buena concurrencia; RTX 4090 (24 GB) es viable para bf16 con lotes reducidos.
- GPU de consumo: cabe en GPUs consumer de 24 GB en bf16 con gestión cuidadosa de la longitud de secuencia; en GPUs de 12-16 GB requeriría cuantización externa no documentada.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (declarado en los tags), endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen-reranker-8B | 8.188.548.096 | No disponible | Cross-encoder reranker (Qwen3) | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| zenlm/zen-reranker-8B | No disponible | No disponible | Cross-encoder reranker (maestro) | Apache-2.0 (segun la model card) | Hugging Face |
| BGE-reranker-v2-m3 | No disponible | No disponible | Cross-encoder reranker | No disponible en la informacion | No disponible en la informacion |
| Cohere Rerank (API) | No aplica (propietario) | No disponible | Reranker gestionado | Propietaria | Servicio gestionado |

Nota: solo el primero y el segundo están respaldados por la información proporcionada; las dos últimas filas se incluyen como referencias de categoría y sus datos no están verificados en la búsqueda actual.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado principalmente en inglés y chino, el comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: como cross-encoder de puntuación, no genera texto, pero puede asignar puntuaciones altas a pasajes engañosos o parcialmente relevantes; conviene calibrar umbrales con datos propios.
- Limitaciones de contexto e idioma: la longitud máxima de secuencia no está publicada, lo que impide planificar el tamaño de los pasajes; los idiomas declarados son solo en y zh.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse los ficheros LICENSE y NOTICE del repositorio; la edición Lux Network añade contexto de atestación e inferencia on-chain que conviene revisar antes de integrarla.
- Caveats para producción: el repositorio presenta 0 descargas y 0 likes en el momento de la consulta y fue creado el 2027-01-01, por lo que es un artefacto muy reciente sin validación comunitaria; no hay benchmarks publicados ni tipos de cuantización documentados.
- La model card declara el pipeline `text-classification` pero los tags del Hub incluyen `text-generation`; conviene verificar el uso previsto en el código de ejemplo antes de integrarlo.

## Enlaces

- Hugging Face (edición Lux): https://huggingface.co/luxfi/zen-reranker-8B
- Hugging Face (máster canónico): https://huggingface.co/zenlm/zen-reranker-8B
- Archivos del repositorio: https://huggingface.co/zenlm/zen-reranker-8B/tree/main
- Colección Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
