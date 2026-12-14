# davolu/mamba-116m-english-pilot

## Resumen

Mamba 116M English Pilot es un modelo de lenguaje experimental desarrollado por el usuario davolu, diseñado como un piloto de bajo coste (6,89 USD en Modal) para comparar dos arquitecturas: una Mamba pura de 24 capas y una arquitectura híbrida de 22 capas Mamba-1 más 3 capas de atención causal. El modelo se entrenó sobre 250 millones de tokens (aproximadamente 2 tokens por parámetro) con un vocabulario de 32.768 tokens BPE propio.

No es un modelo de producción ni un chatbot generalista: su propósito es servir como base para fine-tuning especializado en tareas concretas, como un router u orquestador que gestione 3 o 4 tareas específicas. El resultado del piloto mostró que la variante híbrida 22+3 superó a la Mamba pura en casi todas las métricas de perplejidad y evaluación, con un 3% más de velocidad de entrenamiento.

El modelo se distribuye en formato PyTorch (.pt) con pesos en fp32, licencia Apache 2.0, y está orientado exclusivamente al idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-1 (state-space) pura o híbrida 22 Mamba-1 + 3 atención causal (capas 4, 12, 20) |
| Parametros totales | 115.223.040 (híbrido) / 115.686.144 (puro) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con secuencias de 1.024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, fp32 state dict con claves model, cfg, variant) |

## Arquitectura y entrenamiento

La arquitectura se basa en Mamba-1 (state-space model) implementada con la librería oficial mamba_ssm 2.2.2 (MambaLMHeadModel). La variante pura tiene 24 capas Mamba-1 con d_model=768, RMSNorm y embeddings de entrada y salida compartidos (tied). La variante híbrida tiene 25 capas: 22 Mamba-1 más 3 capas de self-attention causal en las capas 4, 12 y 20, con 12 cabezas de atención y sin codificación posicional. Ambas usan un vocabulario de 32.768 tokens con un tokenizer BPE byte-level propio (dígitos separados, normalización NFC).

El entrenamiento se realizó en una NVIDIA H200 por variante (en paralelo), con bf16 autocast, AdamW, schedule WSD, y 64 x 1.024 tokens por paso durante 3.814 pasos (249.954.304 tokens por variante). El fine-tuning de chat se hizo durante 2 épocas sobre 19.799 filas empaquetadas de 1.024 tokens, con pérdida solo en tokens del asistente y su token de fin. Los datos de preentrenamiento (250M tokens) provienen exclusivamente de fuentes con licencias abiertas: FineWeb plano (150M), StackExchange (40M), Wikipedia (37M), Project Gutenberg (13M) y Ubuntu IRC (10M). Se evitó FineWeb-Edu deliberadamente por su filtro entrenado con anotaciones de Llama-3-70B. Se aplicó un filtro de contaminación con índice de 13-gramas contra LAMBADA, HellaSwag, ARC-Easy, PIQA y Banking77, y un filtro de firmas para eliminar texto con frases como "as an AI language model" o nombres de modelos comerciales.

## Capacidades

- Generación de texto en inglés con calidad de modelo piloto (perplejidad de validación entre 13,7 y 49,3 según corpus).
- Razonamiento básico y respuesta a preguntas de sentido común (HellaSwag acc_norm ~27,5; ARC-Easy ~37,5; PIQA ~58,5).
- Fine-tuning de chat mediante plantilla con tokens especiales: `<|endoftext|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`.
- Capacidad de mantener conversaciones multi-turno (evaluado con test de recall multi-turno sobre 20 conversaciones).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso complejo.
- No tiene capacidades de visión, audio ni thinking mode.
- Capacidad multilingüe limitada al inglés (entrenado solo con datos en inglés).

## Casos de uso

- Base para fine-tuning de un router u orquestador especializado: el modelo híbrido base puede ajustarse para clasificar o enrutar 3 o 4 tareas concretas, aprovechando su tamaño reducido (115M parámetros) y su licencia Apache 2.0 para uso comercial.
- Experimentación académica con arquitecturas state-space: permite comparar Mamba pura frente a híbrida Mamba+atención en un entorno reproducible y de bajo coste (6,89 USD de entrenamiento).
- Prototipado de asistentes conversacionales de dominio restringido: la variante chat-SFT puede usarse como punto de partida para conversaciones multi-turno en inglés sobre dominios acotados, aunque con expectativas moderadas de calidad.
- Generación de texto en entornos con recursos muy limitados: con 115M parámetros, el modelo puede ejecutarse en GPU consumer de gama baja o incluso CPU, útil para demos locales.
- Investigación sobre tokenizers BPE byte-level: el tokenizer propio (32.768 tokens, dígitos separados, NFC) puede reutilizarse en experimentos de tokenización.
- Evaluación de mezclas de datos con licencias estrictamente abiertas: el modelo sirve como referencia para estudiar el impacto de datasets como FineWeb plano, StackExchange o Gutenberg en modelos pequeños.
- Estudio de contaminación y filtrado de datos: los manifiestos y logs incluidos permiten reproducir el pipeline de filtrado por 13-gramas y firmas.

## Benchmarks y rendimiento

| Métrica | Pure base | Hybrid base | Pure chat-SFT | Hybrid chat-SFT |
|---|---|---|---|---|
| Perplejidad val, FineWeb | 40,63 | 37,72 | 53,21 | 49,26 |
| Perplejidad val, Wikipedia | 26,95 | 25,07 | 34,55 | 31,69 |
| Perplejidad val, StackExchange | 35,61 | 32,60 | 47,69 | 43,01 |
| Perplejidad val, Gutenberg | 33,90 | 32,76 | 48,57 | 47,04 |
| Perplejidad val, IRC | 14,53 | 13,71 | 19,37 | 17,97 |
| LAMBADA accuracy | 15,85% | 18,03% | 18,18% | 20,57% |
| LAMBADA perplexity | 205,46 | 208,73 | 248,58 | 246,57 |
| HellaSwag acc_norm | 27,21 | 27,17 | 27,46 | 27,54 |
| ARC-Easy acc_norm | 36,83 | 36,87 | 36,57 | 37,50 |
| PIQA acc_norm | 59,96 | 59,41 | 58,49 | 58,32 |
| Held-out chat val loss (236 conv. OASST2) | n/a | n/a | 2,603 | 2,405 |

Velocidad de entrenamiento en estado estacionario: Pure 190.887 tokens/s, Hybrid 196.661 tokens/s.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (115M parámetros x 4 bytes), o ~0,25 GB en fp16/bf16. Con cuantización a 8 bits o 4 bits (no disponible de forma nativa) podría reducirse aún más.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en NVIDIA H200 (usada para entrenamiento), A100, RTX 4090, RTX 3090 y GPUs consumer de gama media.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: al estar en formato PyTorch (.pt) con código de carga propio (load_model.py), no hay soporte directo en vLLM, llama.cpp u Ollama. Requiere cargar el state dict con PyTorch y la librería mamba_ssm 2.2.2. No se proporcionan pesos en GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles para inferencia; solo se reporta velocidad de entrenamiento (190-196K tokens/s en H200).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mamba 116M English Pilot (híbrido) | 115,2M | No disponible (entrenado a 1.024) | Apache 2.0 | PyTorch .pt | Hugging Face (davolu) |
| Mamba 116M English Pilot (puro) | 115,7M | No disponible (entrenado a 1.024) | Apache 2.0 | PyTorch .pt | Hugging Face (davolu) |
| Mamba-130M (state-spaces) | ~130M | 2.048 | Apache 2.0 | PyTorch | Hugging Face (state-spaces) |
| GPT-2 small | 124M | 1.024 | MIT | PyTorch, safetensors | Hugging Face (openai-community) |

No se dispone de datos de benchmarks comparativos directos con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un piloto, no un modelo de producción ni un chatbot generalista; la calidad es baja en tareas abiertas (HellaSwag ~27%, PIQA ~58%).
- Entrenado con solo 250M tokens (~2 tokens por parámetro), muy por debajo de lo habitual en modelos de su tamaño.
- Riesgo alto de alucinación y de repetir frases de asistente aprendidas de OASST2 (por ejemplo, "I am a large language model trained by LAION").
- Solo soporta inglés; no hay capacidades multilingües.
- Longitud de contexto no especificada; el entrenamiento usó secuencias de 1.024 tokens, por lo que el rendimiento más allá de esa longitud es incierto.
- El filtro de firmas aplicado a los datos no es una verificación completa de procedencia; pueden quedar restos de texto con estilo de asistente.
- No hay soporte nativo para tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción.
- Los pesos están en fp32 y en formato .pt con estructura de diccionario propia (claves model, cfg, variant), lo que dificulta su integración con herramientas estándar de despliegue.
- El tokenizer es propio y no es compatible con otros modelos; requiere usar el tokenizer.json incluido.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/mamba-116m-english-pilot
- Librería mamba_ssm 2.2.2 (referenciada en la model card): no se proporciona URL directa en la información disponible.
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
