# KanlorekDUH/KanonLLM

## Resumen
KanonLLM-44M es un modelo de lenguaje conversacional de 43,8 millones de parámetros desarrollado por KanlorekDUH y entrenado completamente desde cero. Sigue una arquitectura estilo Llama (`LlamaForCausalLM`) con decodificación autorregresiva, tokenizador BPE a nivel de bytes propio de 16.384 tokens y una ventana de contexto de 4.096 tokens.

El modelo se ha preentrenado con 2.000 millones de tokens en una mezcla de conversaciones, historias, Wikipedia, matemáticas y código Python, y posteriormente se ha ajustado mediante SFT supervisado durante 3 épocas sobre el conjunto `KanonLLM-44-SFT-v1` (212.245 conversaciones de entrenamiento). Su interés radica en ser un pequeño modelo totalmente abierto (licencia CC0-1.0), reproducible y desplegable en hardware muy modesto, distribuido tanto en safetensors (BF16) como en GGUF F16 y Q8_0.

Es relevante como caso de estudio de entrenamiento from-scratch a escala reducida y para aplicaciones de chat de baja latencia en CPU o GPU consumer, no como sustituto de modelos de mayor tamaño en tareas complejas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (RoPE, RMSNorm, SwiGLU, GQA, sin biases) |
| Parametros totales | 43.786.752 (35,40 M no-embedding; embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 |
| Tipos de cuantizacion | BF16 (safetensors), GGUF F16 y Q8_0 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors, GGUF |

Otros detalles técnicos: 12 capas, `hidden_size` de 512, `intermediate_size` de 1.408, 8 cabezas de consulta y 4 cabezas KV (`head_dim` 64), `rope_theta` 10000,0 y epsilon de RMSNorm 1e-5. El tokenizador es un byte-level BPE propio de 16.384 tokens con IDs especiales 0 (`<|endoftext|>`), 1 (`<|user|>`), 2 (`<|assistant|>`), 3 (`<|system|>`) y 4 (`<|end|>`, EOS).

## Arquitectura y entrenamiento
La arquitectura es un transformer causal tipo Llama con normalización RMSNorm, atención con RoPE, GQA (8 cabezas de consulta por 4 KV) y FFN SwiGLU sin sesgos. Los embeddings de entrada y salida están atados (`tie_word_embeddings=true`), lo que explica la diferencia entre los 43,79 M de parámetros totales y los 35,40 M no-embedding. El contexto máximo es de 4.096 tokens y la serialización de conversaciones se realiza sin token BOS y sin saltos de línea entre roles.

El preentrenamiento (`run_b`) cubrió 2.000 millones de tokens durante 30.517 pasos, con una mezcla de 75 % chat y 25 % historias, Wikipedia, matemáticas y código Python, alcanzando una pérdida de validación ponderada de mezcla de 1,8578 (perplejidad 6,41). Después se aplicó SFT con pérdida de entropía cruzada solo sobre el turno del asistente, 3 épocas y 6.633 pasos por época, sobre 212.245 conversaciones de entrenamiento y 5.451 de validación. La pérdida de validación en la época 3 fue 0,2012 (perplejidad 1,22 sobre 47.845 objetivos supervisados). No se documentan fases de RLHF, DPO ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional de un solo turno en inglés, con plantilla de chat Jinja incluida para roles sistema, usuario y asistente.
- Seguimiento básico de identidad y de instrucciones de sistema.
- Aritmética simple y razonamiento elemental.
- Generación de historias cortas y Q&A directo.
- Cumplimiento de instrucciones breves; evaluación interna de 256 sondas con 230/256 aciertos en la época 3.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe muy limitada: entrenado exclusivamente con datos en inglés.

## Casos de uso
- Chat conversacional ligero en local: el modelo cabe en menos de 50 MB en Q8_0 y puede servir respuestas breves de identidad y preguntas generales mediante `llama-server` o LM Studio, con baja latencia en CPU.
- Asistente de sistema en aplicaciones de escritorio: por su tamaño reducido y la plantilla de chat integrada, puede embeberse como asistente de ayuda para respuestas cortas en inglés.
- Evaluación educativa de entrenamientos from-scratch: sirve como referencia reproducible de pipeline completo (tokenizador BPE propio, pretraining de 2.000 millones de tokens y SFT de 3 épocas) para investigar el efecto de cada etapa.
- Prototipado de interfaces conversacionales multicanal: la serialización con tokens `<|system|>`, `<|user|>` y `<|assistant|>` facilita integrar el modelo en prototipos web o de consola sin infraestructura pesada.
- Generación de micro-historias y prompts creativos cortos en inglés, donde el modelo fue entrenado con un 25 % de datos de historias.
- Docencia y talleres de IA: el tamaño de 43,8 M parámetros y los ficheros GGUF de 47,1 MB permiten demostrar cuantización, plantillas de chat y despliegue en portátiles sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye únicamente una evaluación interna de 256 sondas (`auto_ok`) y las pérdidas de validación del entrenamiento:

| Checkpoint | Total (de 256) | Assigned Name (de 64) | Exact Match (de 100) | Meaning (de 92) |
|---|---:|---:|---:|---:|
| Pretrained baseline (`run_b`) | 56 | 4 | 22 | 30 |
| SFT epoch 1 | 202 | 59 | 73 | 70 |
| SFT epoch 2 | 222 | 64 | 86 | 72 |
| SFT epoch 3 (esta release) | 230 | 64 | 89 | 77 |

Pérdidas de validación: pretraining 1,8578 (ppl 6,41); SFT época 3 0,2012 (ppl 1,22).

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 90 MB en BF16/F16 y alrededor de 50 MB en Q8_0, más la memoria de las cachés KV para 4.096 tokens.
- Cabe sobradamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090), así como en CPU y en dispositivos de borde con más de 100 MB de memoria disponible.
- Despliegue recomendado con `llama.cpp` (comando `llama-server -hf KanlorekDUH/KanonLLM:Q8_0 --jinja --ctx-size 4096`), LM Studio, Ollama si admite el fichero GGUF, y `transformers` con `text-generation-inference` para servir el checkpoint safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos de rendimiento público de modelos comparables de ~44 M de parámetros en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| KanonLLM-44M | 43,79 M | 4096 | CC0-1.0 | safetensors, GGUF |
| Alternativas de ~40-50 M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Entrenado exclusivamente con datos en inglés; no es fiable en otros idiomas.
- No está recomendado para razonamiento complejo, escritura factual extensa ni tareas de código o matemáticas más allá de lo básico.
- Riesgo de alucinación elevado por su tamaño reducido y la mezcla de datos de entrenamiento.
- La evaluación se limita a 256 sondas internas; no hay benchmarks externos que validen el rendimiento frente a otros modelos.
- Sesgos: no se documentan sesgos específicos, pero al entrenar sobre Wikipedia, historias y chat en inglés pueden heredarse sesgos de esos corpus.
- Licencia CC0-1.0, por lo que no impone restricciones de uso comercial; conviene aun así revisar la procedencia de los datos de entrenamiento.
- El formato de chat es estricto (sin BOS, sin saltos entre roles y con el token `<|end|>` como EOS); cualquier cliente que no respete esta plantilla obtendrá respuestas degradadas.
- Es un modelo experimental; no se recomienda su uso en producción sin validación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/KanlorekDUH/KanonLLM
- Ficheros GGUF: `KanonLLM-44M-SFT-v1-F16.gguf` y `KanonLLM-44M-SFT-v1-Q8_0.gguf` (disponibles en el repositorio del modelo)
- Tokenizador y plantilla: `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja` (en el repositorio del modelo)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
