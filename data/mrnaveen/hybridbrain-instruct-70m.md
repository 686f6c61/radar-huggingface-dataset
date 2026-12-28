# MrNaveen/HybridBrain-Instruct-70M

## Resumen

HybridBrain-Instruct-70M (publicado en el Hub como parte de la familia NeuroBrain-70M) es un modelo de lenguaje causal de 74,41 millones de parámetros desarrollado desde cero por el autor MrNaveen en PyTorch, bajo licencia Apache 2.0. Su rasgo diferencial es una arquitectura híbrida lineal $O(N)$ anunciada como HybridBrain-V2, que sustituye la atención cuadrática estándar por una combinación de atención de ventana deslizante local de 128 tokens con RoPE y una memoria asociativa de pesos rápidos hebbiánicos de bajo rango por chunks, con coste de caché KV constante.

El modelo está entrenado en tres fases: pretraining educativo y narrativo (1.000 millones de tokens), un cooldown de gramática y coherencia (300 millones de tokens) y un SFT con 67.631 pares de instrucción en inglés sin tokens `<unk>`. La meta de la variante Instruct es conversación e instrucciones en inglés con una ventana de contexto de 512 tokens (1.024 en pretraining).

Es relevante ahora porque ofrece una implementación completa y reproducible de una arquitectura híbrida de complejidad lineal en un tamaño muy pequeño (0,2 GB de repositorio, pesos bfloat16 de aproximadamente 149 MB), útil para experimentar en GPU de consumo, estudiar alternativas a la atención cuadrática y validar despliegues ligeros, aunque sus capacidades son propias de un modelo de 70M y no compiten con modelos de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridBrain-V2, transformer híbrido lineal $O(N)$: atención causal de ventana deslizante (128 tokens, RoPE, 10 cabezas, head_dim 64) + memoria de pesos rápidos hebbiánicos de bajo rango por chunks (rank 192, decay 0,98, alpha 0,1, chunk_size 128) con gating sigmoideo aprendido; FFN SwiGLU (mlp_ratio 2,8, hidden_dim 1792) + RMSNorm; 12 capas, embed_dim 640, res_scale = 1/sqrt(2·num_layers) |
| Parametros totales | 74.849.420 (74,41M; embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en pretraining; 512 tokens en SFT |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, ~149 MB); repo de 0,2 GB |

## Arquitectura y entrenamiento

El modelo implementa la clase `NeuroBrainForCausalLM` con 12 bloques híbridos. Cada bloque combina dos mecanismos: una atención causal de ventana deslizante de 128 tokens con RoPE para la sintaxis de corto alcance, y una memoria asociativa de largo alcance basada en pesos rápidos hebbiánicos de bajo rango (rank 192, chunk de 128 tokens, decay 0,98, alpha 0,1) con un gating sigmoideo aprendido. El vocabulario es de 16.384 tokens mediante un tokenizador SentencePiece BPE propio. Según el autor, esta combinación mantiene escalado de cómputo $O(N)$ y memoria de caché KV constante $O(1)$ en lugar del crecimiento lineal del KV cache de un transformer cuadrático.

El entrenamiento parte de inicialización aleatoria (entropía cruzada inicial de aproximadamente 9,86) en tres etapas. La etapa 1 (1.000 millones de tokens) usa una mezcla educativa y narrativa de FineWeb-Edu, SimpleStories, Wikipedia y PG-19, y lleva la pérdida de validación de 9,86 a 3,0167 (test: 3,0966). La etapa 2 (300 millones de tokens) es un cooldown con 50% Cosmopedia-v2, 30% FineWeb-Edu y 20% SimpleStories, que mejora la pérdida de validación a 2,6479 (test: 2,6284, perplejidad 13,85). La etapa 3 aplica SFT con 67.631 pares de instrucción y Q&A en inglés filtrados (alpaca-cleaned, dolly-15k, no_robots y queensland-ai-meetup-sft-v2) con enmascarado de tokens del prompt. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés, con variante base (continuación de texto) e instruct (conversación con system message).
- Seguimiento de instrucciones y Q&A básicos tras SFT sobre un corpus mixto filtrado.
- Razonamiento de sentido común físico y conocimiento escolar elemental en evaluación zero-shot (resultados modestos, ver benchmarks).
- Ventana de contexto reducida (512 tokens en SFT, 1.024 en pretraining): conversaciones cortas y prompts compactos.
- Complejidad lineal en longitud de secuencia y caché KV constante, lo que favorece secuencias largas en modelos de este tipo; no obstante, la ventana efectiva declarada es de 512/1.024 tokens.
- Generación controlable mediante parámetros de muestreo (temperatura, top_k, top_p, repetition_penalty) en la API `generate_reply` y `generate_text`.
- No se documentan tool calling, function calling, capacidades de agente, multimodalidad, visión ni audio.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Estudio y prototipado de arquitecturas híbridas lineales: es un caso reproducible en PyTorch de atención de ventana + memoria hebbiánica, adecuado para investigar alternativas a la atención cuadrática con coste de cómputo $O(N)$ y KV cache constante.
- Experimentos educativos en GPU de consumo: con ~149 MB en bfloat16 y 74,41M de parámetros, permite entrenar y ajustar en una RTX 4090 o incluso en GPUs con 8-12 GB de VRAM, algo inviable con modelos de miles de millones de parámetros.
- Asistentes de conversación muy acotados en inglés: la variante Instruct admite system message y puede gestionar intercambios breves con prompts de menos de 512 tokens, como FAQs o guiones de soporte simples, siempre con expectativas de calidad de un 70M.
- Generación de texto corto en narrativa y contenido educativo: entrenado sobre SimpleStories y FineWeb-Edu, es adecuado para continuaciones de cuentos o párrafos expositivos simples en inglés mediante la variante base.
- Evaluación de pipelines de inferencia ligeros: su tamaño permite integrarlo en tests de integración, demos locales y comparativas de latencia con el paquete `neurobrain-llm` sin infraestructura de servidor.
- Docencia y materiales de formación en IA: sirve para explicar desde el tokenizador BPE propio hasta el flujo pretraining → cooldown → SFT sobre un modelo pequeño y auditable.
- Prototipos de filtrado o clasificación de texto corto en inglés mediante perplejidad o puntuación de continuaciones, aprovechando la pérdida/perplejidad medida en validación (9,62 en SFT).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), split test | Test Cross-Entropy Loss | 2,6284 |
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), split test | Test Perplexity | 13,85 |
| Zero-Shot Physical Commonsense Reasoning | PIQA, split validation | Zero-Shot Accuracy | 63,5 |
| Zero-Shot Grade-School Science | ARC-Easy, split test | Zero-Shot Accuracy | 39,5 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, split validation | SFT Validation Loss | 2,2643 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, split validation | SFT Validation Perplexity | 9,62 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; pesos en bfloat16 de aproximadamente 149 MB, por lo que con overhead de activaciones y KV cache constante cabe holgadamente en GPUs de 2-4 GB.
- GPU recomendadas: cualquier GPU NVIDIA moderna con soporte bfloat16 (A100, H100, RTX 4090, RTX 3090, L4, T4). No requiere aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo reciente (RTX 3060 12 GB o superior, incluso modelos con 8 GB) y en CPU para pruebas.
- Opciones de despliegue: la librería propia `neurobrain-llm` (PyPI) con `NeuroBrainForCausalLM` y `NeuroBrainTokenizer`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni exportación a GGUF.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| HybridBrain-Instruct-70M (NeuroBrain-70M) | 74,41M | 512 (SFT) / 1.024 (pretraining) | Híbrida lineal $O(N)$: ventana deslizante + memoria hebbiánica | Apache 2.0 | Perplejidad SFT 9,62; PIQA 63,5; ARC-Easy 39,5 | Hugging Face + `neurobrain-llm` |
| Modelos instruct de ~70M de la familia Pythia o GPT-2 small (referencia) | ~70-124M | 1.024-2.048 | Transformer cuadrático estándar | Apache 2.0 / MIT según variante | No disponible en esta ficha | Hugging Face |
| TinyLlama-1.1B (referencia de escala superior) | 1,1B | 2.048 | Transformer Llama | Apache 2.0 | No disponible en esta ficha | Hugging Face |
| SmolLM-135M (referencia de escala cercana) | 135M | 2.048 | Transformer Llama | Apache 2.0 | No disponible en esta ficha | Hugging Face |

La comparativa cuantitativa frente a estos modelos no está disponible en la información proporcionada; solo se dispone de los benchmarks del propio HybridBrain-Instruct-70M.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Contexto efectivo reducido: 512 tokens en SFT y 1.024 en pretraining, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinación alto por escala (74,41M parámetros y 1,3 mil millones de tokens de entrenamiento totales); los resultados zero-shot son modestos (PIQA 63,5; ARC-Easy 39,5).
- Sesgos desconocidos: no se publica análisis de sesgos; el corpus (FineWeb-Edu, Cosmopedia-v2, instrucciones en inglés) puede introducir sesgos de dominio y de idioma.
- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tomarse como indicativos.
- La arquitectura es personalizada (`HybridBrain-V2`) y depende de la librería `neurobrain-llm`; no hay compatibilidad documentada con ecosistemas estándar (vLLM, llama.cpp, TGI, GGUF), lo que limita su integración en producción.
- No se documentan cuantizaciones ni optimizaciones de despliegue; el rendimiento en latencia/throughput no está medido.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; no obstante, el modelo no está pensado para aplicaciones críticas por su escala y calidad.
- El nombre del identificador en el Hub (MrNaveen/HybridBrain-Instruct-70M) difiere del usado en la model card (MrNaveen/NeuroBrain-Instruct-70M); conviene verificar qué identificador resuelve correctamente en cada momento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrNaveen/HybridBrain-Instruct-70M
- Modelo Instruct citado en la model card: https://huggingface.co/MrNaveen/NeuroBrain-Instruct-70M
- Modelo Base citado en la model card: https://huggingface.co/MrNaveen/NeuroBrain-Base-70M
- Paquete PyPI: `pip install neurobrain-llm`
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/SimpleStories/SimpleStories, https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2, https://huggingface.co/datasets/yahma/alpaca-cleaned, https://huggingface.co/datasets/databricks/databricks-dolly-15k, https://huggingface.co/datasets/HuggingFaceH4/no_robots, https://huggingface.co/datasets/mrdbourke/queensland-ai-meetup-sft-v2
- Benchmarks citados: https://huggingface.co/datasets/baber/piqa, https://huggingface.co/datasets/allenai/ai2_arc
- Paper, blog o repositorio adicionales: no disponible en la información proporcionada.
