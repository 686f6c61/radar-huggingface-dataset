# luxfi/zen-reranker-0.6B

## Resumen

Zen Reranker 0.6B es un modelo de reranking tipo cross-encoder desarrollado por Zen LM (co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation) y distribuido en esta variante concreta por luxfi como edición orientada a la red Lux Network para nodos L0/L1 con atestación post-cuántica e inferencia verificable on-chain. Su función es puntuar la relevancia de pares consulta-documento con alta precisión, integrándose en pipelines de recuperación (RAG) y búsqueda.

El modelo se deriva mediante fine-tuning del checkpoint canónico `zenlm/zen-reranker-0.6B` y cuenta con 595.776.512 parámetros totales, una ventana de contexto no especificada en la documentación disponible y soporte para inglés y chino. Se publica bajo licencia Apache-2.0 con pesos en safetensors y es compatible con transformers y text-embeddings-inference.

Su relevancia actual radica en que el reranking de segunda fase es un componente crítico para reducir alucinaciones en sistemas RAG, y esta edición añade requisitos de verificación criptográfica orientados a despliegues descentralizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (base Qwen3, según tag `qwen3`) |
| Parametros totales | 595.776.512 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo cross-encoder orientada a clasificación de texto (`text-classification`), derivada de la familia Qwen3 según los metadatos del repositorio. Al ser un cross-encoder, procesa conjuntamente la consulta y el documento candidato en una sola pasada, a diferencia de los bi-encoders que codifican cada texto por separado. Ello permite capturar interacciones token a token entre consulta y pasaje, lo que se traduce en mayor precisión de ranking a costa de mayor coste de cómputo.

Es un fine-tune del checkpoint `zenlm/zen-reranker-0.6B`, aunque no se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO u otras. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención lineal. La edición Lux Network añade capas de atestación post-cuántica y verificación de inferencia on-chain para sus nodos, según indica la model card.

## Capacidades

- Reranking de pares consulta-documento mediante puntuación de relevancia (cross-encoder).
- Clasificación de texto de grano fino (pipeline `text-classification`).
- Integración en pipelines de recuperación de dos fases (retrieval + reranking).
- Soporte multilingüe limitado a inglés (`en`) y chino (`zh`).
- Compatibilidad con text-embeddings-inference y endpoints.
- Verificación de inferencia on-chain y atestación post-cuántica en el contexto de la red Lux (edición específica).
- No se documentan capacidades de tool calling, agentes o generación autónoma.

## Casos de uso

- **RAG empresarial con reranking de segunda fase**: recuperar un top-K amplio con un bi-encoder y aplicar este cross-encoder para reordenar los k resultados por relevancia antes de pasar el contexto al LLM generador, reduciendo citas irrelevantes y alucinaciones.
- **Búsqueda semántica en corpus bilingües (en/zh)**: útil en organizaciones con documentación mixta en inglés y chino donde se necesita un reranker ligero (0,6B) desplegable en hardware modesto.
- **Motores de búsqueda corporativa**: uso como componente de reordenación sobre resultados iniciales (BM25 o búsqueda vectorial) para mejorar la precisión del top-3/5 en intranets y bases de conocimiento.
- **Despliegue en nodos descentralizados (Lux Network)**: aprovechando la verificación on-chain y la atestación post-cuántica, orientado a inferencia verificable en nodos L0/L1 con requisitos de trazabilidad criptográfica.
- **Sistemas de QA extractivo**: filtrar pasajes candidatos en pipelines de question answering sobre documentación técnica, manteniendo solo los pasajes más relevantes antes de la fase de generación.
- **Filtrado y deduplicación de resultados**: scoring de relevancia para descartar documentos ruidosos en feeds o catálogos antes de exponerlos al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~1,2 GB en FP16/BF16 (pesos) más overhead de activaciones. En int8 o int4 el consumo bajaría sustancialmente, aunque no se documentan cuantizaciones publicadas.
- **GPU recomendadas**: cualquier GPU con ≥4 GB de VRAM funcional para FP16; RTX 3060/4060 (8-12 GB), RTX 4090 (24 GB) sobrada; A100/H100 solo justificables por volumen de throughput, no por el tamaño del modelo.
- **Consumer GPU**: sí, cabe holgadamente en GPUs de consumo de gama media y alta, incluidas RTX 3050/3060, RTX 40xx y Apple Silicon con memoria unificada.
- **Opciones de despliegue**: transformers (referencia), text-embeddings-inference (anunciado como compatible), endpoints. No se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible; vLLM sería aplicable solo si el formato y la arquitectura Qwen3 lo permiten, sin garantía documentada.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| luxfi/zen-reranker-0.6B | ~0,6B | no disponible | en, zh | Apache-2.0 | Cross-encoder Qwen3, fine-tune de zenlm/zen-reranker-0.6B |
| zenlm/zen-reranker-0.6B | ~0,6B | no disponible | en, zh | Apache-2.0 | Checkpoint canónico del que deriva esta edición |
| Alternativas cross-encoder de ~0,5B | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparables en la información disponible |

## Limitaciones y advertencias

- Solo cubre inglés y chino; otros idiomas no están soportados oficialmente.
- La longitud de contexto no está documentada, lo que impide conocer el límite de longitud de pares consulta-documento procesables.
- Al ser un cross-encoder, el coste de inferencia escala con el número de pares a puntuar: no apto para first-stage retrieval sobre millones de documentos.
- Riesgo de sesgos inherentes a los datos de entrenamiento no documentados; la model card no detalla la composición del dataset.
- No se han publicado benchmarks que permitan validar su calidad frente a alternativas.
- La edición Lux Network añade dependencias de verificación on-chain; su uso fuera de ese contexto debe evaluarse con el checkpoint canónico.
- Licencia Apache-2.0 permisiva para uso comercial, sujeta a los términos de `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-reranker-0.6B
- Checkpoint canónico: https://huggingface.co/zenlm/zen-reranker-0.6B
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
- Colección Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
