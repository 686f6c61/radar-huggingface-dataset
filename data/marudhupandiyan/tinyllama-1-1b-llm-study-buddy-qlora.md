# marudhupandiyan/TinyLlama-1.1B-LLM-Study-Buddy-qlora

## Resumen

TinyLlama-1.1B LLM Study Buddy es un adaptador QLoRA de 25,3 MB publicado por el usuario marudhupandiyan sobre el modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0. No se trata de un modelo completo, sino de un conjunto de pesos LoRA (r=16, alpha=32) entrenados mediante SFT con la librería TRL sobre un dataset propio de 742 pares pregunta-respuesta centrados en fundamentos de LLM. Su objetivo es reestilizar las respuestas del modelo base para que explique conceptos de IA con un tono cercano, estructurado y didáctico ("study buddy"), con negritas, viñetas y resúmenes de una línea.

El experimento es deliberadamente modesto: se entrenó en una GPU T4 gratuita de Google Colab durante unos 21 minutos (3 épocas, 126 pasos, 933K tokens). La model card es transparente sobre sus límites: el adaptador aprende bien el estilo, pero no corrige las lagunas factuales del modelo base de 1.1B, que llega a confundir RAG con "Recurrent Attention Graph". Es relevante ahora como ejemplo reproducible de pipeline QLoRA de bajo coste y como caso de estudio de la diferencia entre estilo y conocimiento en SFT con pocos datos.

Por su tamaño y naturaleza (adaptador sobre TinyLlama), su utilidad práctica es limitada fuera de entornos educativos, demos y experimentación. La licencia del adaptador es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama-1.1B) con adaptador LoRA/QLoRA |
| Parametros totales | 1,11B (modelo base) + 12,6M entrenables en el adaptador (1,13%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia usada en entrenamiento; el modelo base soporta 2048) |
| Tipos de cuantizacion | Entrenado en 4-bit nf4 con doble cuantizacion; el adaptador se publica en safetensors y se aplica sobre el base en fp16/fp32 o cuantizado |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base aparte |

## Arquitectura y entrenamiento

El adaptador se entrena sobre TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1,1B parámetros. La técnica empleada es QLoRA en 4 bits (nf4, doble cuantización, cómputo en float16), con configuración LoRA de r=16, lora_alpha=32, lora_dropout=0,05 y target_modules="all-linear". Se usó paged_adamw_8bit con learning rate 2e-4 y schedule coseno, batch efectivo de 16 (batch_size=2 × grad_accum=8), longitud máxima de 1024 tokens y 3 épocas sobre el dataset marudhupandiyan/llm-fundamentals-sft (742 pares Q&A, split 90/10).

El entrenamiento completo requirió aproximadamente 21 minutos en una T4 de 15 GB. La pérdida de validación bajó de 2,197 (época 1) a 2,076 (época 3), con una brecha final respecto al train de 0,026, sin señales claras de sobreajuste. La precisión media de token alcanzó el 56,7%. No se documenta uso de RLHF ni DPO; es SFT puro. La innovación destacable no es arquitectónica, sino metodológica: un pipeline completo y reproducible de ajuste instructivo con recursos gratuitos.

## Capacidades

- Generación de texto en inglés con estilo didáctico: explicaciones con negritas, viñetas y "stickies" de una línea.
- Explicación de conceptos fundamentales de LLM (tokens, embeddings, atención, etc.) dentro del alcance del dataset de entrenamiento.
- Formato conversacional mediante chat template del modelo base (apply_chat_template).
- No soporta tool calling ni function calling de forma nativa.
- No está orientado a razonamiento multi-paso ni a uso como agente.
- Capacidades multilingües muy limitadas: entrenado y evaluado en inglés.
- No dispone de modo thinking, visión ni audio.
- Razonamiento y matemáticas: heredados del modelo base de 1.1B, con calidad baja.

## Casos de uso

- Demo educativa de QLoRA: sirve como ejemplo reproducible de ajuste fino con PEFT y TRL en una GPU gratuita, útil para talleres y tutoriales.
- Asistente de estudio de fundamentos de LLM: responde preguntas básicas sobre tokens, embeddings y atención con un formato claro y amigable, adecuado para principiantes.
- Generación de material didáctico estilizado: produce resúmenes con viñetas y negritas a partir de apuntes, gracias al estilo aprendido.
- Prototipado rápido de chatbots con tono personalizado: permite validar ideas de UX conversacional antes de invertir en modelos mayores.
- Comparativa estilo vs. hechos en SFT: caso de estudio para investigar cómo el ajuste con pocos datos modifica la forma pero no el conocimiento.
- Base para experimentos de RAG: la propia model card sugiere emparejarlo con recuperación para mitigar alucinaciones en dominios técnicos.
- Entorno de pruebas de bajo coste: útil para validar pipelines de despliegue (transformers + PEFT) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de entrenamiento:

| Epoca | Training loss | Validation loss | Precision media de token |
|---|---|---|---|
| 1 | 2,327 | 2,197 | 54,9% |
| 2 | 2,082 | 2,090 | 56,5% |
| 3 | 2,050 | 2,076 | 56,7% |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, el modelo base de 1,1B ocupa aproximadamente 2,2 GB de pesos, más overhead de activaciones y KV cache; en la práctica cabe en GPUs de 4-6 GB.
- En cuantización 4-bit (por ejemplo, GGUF Q4), el modelo base ronda 0,7-0,9 GB y puede ejecutarse en CPU o GPUs integradas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en T4 (la usada para entrenar).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada con 6 GB o más; incluso en 4 GB con cuantización.
- Opciones de despliegue: transformers + PEFT (como muestra la model card), llama.cpp/Ollama (fusionando el adaptador con el base y convirtiendo a GGUF), vLLM y TGI (previo merge del adaptador).
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo, se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TinyLlama-1.1B-LLM-Study-Buddy-qlora (este) | 1,1B + adaptador 12,6M | 1024 (entrenamiento) | Apache 2.0 | Adaptador QLoRA educativo, inglés, estilo didáctico |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 (base) | 1,1B | 2048 | Apache 2.0 | Modelo base sin el estilo aprendido; más conocimiento general |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | Alternativa sugerida por el propio autor; mejor conocimiento factual |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache 2.0 | Modelo pequeño instructivo con mejor rendimiento general |

No se dispone de comparaciones cuantitativas de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Alucinaciones factuales: el autor documenta explícitamente que el adaptador no corrige las lagunas del modelo base (ejemplo: confunde RAG con "Recurrent Attention Graph").
- Alcance estrecho: solo cubre los temas del dataset de 742 pares Q&A; fuera de ese dominio, el comportamiento es el del TinyLlama base.
- Idioma: únicamente inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Contexto limitado: entrenado con secuencias de 1024 tokens; conversaciones largas pueden degradar la calidad.
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base y del dataset, sin evaluación específica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset deben verificarse por separado; el dataset no tiene licencia indicada en la información disponible.
- Escaso soporte comunitario: 53 descargas y 1 like en el momento de la consulta; no hay garantías de mantenimiento.
- No apto para producción crítica sin RAG o verificación factual: el propio autor recomienda emparejarlo con recuperación o migrar a un modelo base mayor.
- Sin benchmarks publicados: no es posible comparar su rendimiento de forma objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marudhupandiyan/TinyLlama-1.1B-LLM-Study-Buddy-qlora
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/marudhupandiyan/llm-fundamentals-sft
- Alternativa sugerida por el autor: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
