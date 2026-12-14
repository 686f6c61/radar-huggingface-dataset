# etuka/dumbai-135M-Base

## Resumen

dumbai-135M-Base es un modelo de lenguaje causal de 134,5 millones de parametros entrenado desde cero por el autor independiente etuka. Adopta la arquitectura Qwen3 (transformer decoder-only con GQA y QK-norm), lo que permite cargarlo con las mismas herramientas que cualquier modelo Qwen3 (transformers, llama.cpp, Ollama, MLX, vLLM), y utiliza el tokenizador de SmolLM2 con un vocabulario de 49.152 tokens. Es un modelo base: continua texto, no esta afinado para instrucciones ni para chat.

El modelo se entreno en dos fases sobre GPUs gratuitas de Kaggle y Google Colab T4. La primera fase consistio en un preentrenamiento desde cero sobre un corpus privado en ingles de unos 220 millones de tokens durante 4 epocas (6,3 horas en una T4). La segunda fase fue un preentrenamiento continuado sobre 32.402 textos cortos (tuits y frases de test) procedentes de tres conjuntos de datos publicos sobre discurso de odio, mezclados con una cantidad equivalente de tokens del corpus original (12 minutos en una T4).

Su relevancia es fundamentalmente metodologica y de investigacion: demuestra que es posible entrenar un modelo de este tamano desde cero con recursos muy limitados y publicarlo con pesos en safetensors fp32 y GGUF Q8_0 bajo licencia Apache-2.0. No obstante, sus resultados en benchmarks estan proximos al azar en la mayoria de tareas, por lo que no es adecuado para uso en produccion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (arquitectura Qwen3) |
| Parametros totales | 134.518.848 (embeddings de entrada y salida atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 posiciones (entrenado con filas de 1.024 tokens) |
| Tipos de cuantizacion | fp32 (safetensors) y Q8_0 (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32) y GGUF (Q8_0) |

Detalles adicionales de la arquitectura: 30 capas, hidden size de 576, FFN de 1.536 con SwiGLU, atencion con 9 cabezas de query y 3 de key-value (GQA), dimension de cabeza 64, QK-norm, codificacion posicional RoPE con theta 100.000 y vocabulario de 49.152 tokens (tokenizador SmolLM2).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal que replica la arquitectura Qwen3, con atencion de grupo (GQA) para reducir el coste de la cache KV y normalizacion QK para estabilizar el entrenamiento. Los pesos se exportaron desde un entrenador propio en PyTorch que mapea uno a uno sobre la implementacion Qwen3 de Hugging Face; el autor verifico que el export reproduce los logits del entrenador con una diferencia maxima de 2,7e-05.

La fase 1 (preentrenamiento desde cero) uso precision mixta fp16 con pesos maestros fp32, AdamW (beta1 0,9, beta2 0,9747, weight decay 0,1 en matrices), gradient clipping de 1,0, z-loss de 1e-4, batch de 131.072 tokens (128 x 1.024), un schedule warmup-stable-decay con cooldown (1 - sqrt) en el ultimo 20 %, learning rate pico de 2e-3 y 1.680 pasos sobre 220 millones de tokens. La fase 2 (preentrenamiento continuado) partio de los pesos de la fase 1 con un AdamW nuevo (beta2 0,9936), batch de 32.768 tokens, 10 pasos de warmup, learning rate pico de 0,0002 y 4 epocas sobre una mezcla de 1,44 millones de tokens: 0,72 millones de textos nuevos mas 0,72 millones de documentos completos replicados del corpus de preentrenamiento. Se conservo el checkpoint con menor perdida de validacion (paso 130 de 172). No se menciona RLHF, DPO ni ninguna fase de alineacion; el modelo es explicitamente "uncensored".

## Capacidades

- Generacion de texto por continuacion (modelo base, sin formato instruccional).
- Razonamiento y conocimiento factual muy limitados: los resultados en benchmarks apenas superan el nivel del azar.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue practicamente nula: solo ingles.
- No dispone de modo thinking, vision ni audio.
- No tiene ajuste de seguridad ni filtrado de contenido (uncensored).
- Soporta inferencia via transformers, llama.cpp, Ollama, MLX y vLLM gracias a la compatibilidad con Qwen3.

## Casos de uso

- Investigacion sobre entrenamiento desde cero: sirve como referencia reproducible para estudiar el efecto del preentrenamiento en dos fases con recursos de GPU muy limitados (una sola T4), comparando perdidas de validacion entre fases.
- Experimentos academicos de arquitectura: al mapear uno a uno sobre Qwen3, permite probar variantes de entrenamiento o de tokenizador sin necesidad de infraestructura grande.
- Docencia y aprendizaje: util para ilustrar el pipeline completo (tokenizacion, schedule de learning rate, exportacion a safetensors y GGUF, evaluacion con lm-evaluation-harness) con un coste de computo minimo.
- Pruebas de infraestructura de despliegue: su tamano (145 MB en Q8_0) permite validar pipelines de llama.cpp, Ollama o vLLM en entornos sin GPU.
- Estudio de sesgos y contenido toxico: al haberse entrenado en parte sobre corpus de discurso de odio y no tener filtrado, puede emplearse en entornos controlados para analizar como un modelo pequeno reproduce patrones toxicos.
- Generacion de texto creativo de baja exigencia en entornos de prueba: continuaciones de frases en ingles para demos o tests de integracion, asumiendo baja coherencia.
- Base para experimentos de preentrenamiento continuado: punto de partida barato para investigar tecnicas de mezcla de datos o de replay de corpus.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13, `add_bos_token=True`, fp32, en una Colab T4. Puntuaciones en porcentaje.

| Benchmark | Metrica | dumbai-135M-Base | Solo fase 1 | Azar |
|---|---|---|---|---|
| ARC-Easy | acc_norm | 29,6 | 29,8 | 25 |
| ARC-Challenge | acc_norm | 20,3 | 20,6 | 25 |
| HellaSwag | acc_norm | 26,4 | 26,0 | 25 |
| PIQA | acc_norm | 52,6 | 54,0 | 50 |
| Winogrande | acc | 50,1 | 48,5 | 50 |
| OpenBookQA | acc_norm | 23,2 | 23,2 | 25 |
| LAMBADA (OpenAI) | acc | 4,4 | 3,9 | 0 |
| LAMBADA (OpenAI) | perplejidad (menor es mejor) | 8831,9 | 6138,8 | - |

Perdida de entropia cruzada en conjuntos no vistos durante el entrenamiento (menor es mejor):

| Conjunto retenido | dumbai-135M-Base | Solo fase 1 |
|---|---|---|
| Corpus de fase 2 (validacion, 1.693 textos) | 3,450 | 4,237 |
| Corpus de preentrenamiento (primeras 256 de 539 filas) | 4,111 | 3,966 |

La fase 1 termino con una perdida de 3,8857 sobre las 539 filas de validacion del corpus de preentrenamiento. Los resultados muestran que la fase 2 mejoro la perdida en el dominio de los textos cortos pero la empeoro ligeramente en el corpus general, y que el rendimiento en tareas de razonamiento esta en la practica al nivel del azar.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (unos 540 MB de pesos) y aproximadamente 150-200 MB en Q8_0, mas la cache KV para 2.048 posiciones.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo se entreno en una NVIDIA T4 y cabe sobradamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer e incluso en CPU: el GGUF Q8_0 ocupa 145 MB.
- Opciones de despliegue: transformers (4.51 o superior), llama.cpp, Ollama (`ollama run hf.co/etuka/dumbai-135M-Base:Q8_0`), MLX y vLLM. Tambien es compatible con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| dumbai-135M-Base | 134,5M | 2.048 | Apache-2.0 | Entrenado desde cero con 220M tokens; resultados cercanos al azar |
| SmolLM2-135M | 135M | 8.192 | Apache-2.0 | Entrenado con billones de tokens; dispone de version instruct; tokenizador compartido |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | Mayor tamano y contexto; rendimiento muy superior en benchmarks |
| Pythia-160M | 160M | 2.048 | Apache-2.0 | Modelo de investigacion de EleutherAI con datos publicos |

La comparacion con SmolLM2-135M es la mas directa por tamano y tokenizador, pero la diferencia en volumen de entrenamiento (220 millones de tokens frente a billones) explica la brecha de rendimiento. No se dispone de comparaciones publicadas por el autor con estos modelos.

## Limitaciones y advertencias

- Modelo uncensored sin ajuste de seguridad ni filtrado: puede generar texto ofensivo, toxico o inexacto.
- Entrenado con muy pocos tokens (220 millones), por lo que el texto generado suele ser incoherente o incorrecto; el propio autor lo advierte.
- Rendimiento en benchmarks proximo al azar en ARC, HellaSwag, OpenBookQA y LAMBADA; no es fiable para tareas de razonamiento o conocimiento.
- Solo soporta ingles; no hay capacidades multilingues.
- Contexto limitado a 2.048 posiciones y entrenado con filas de 1.024 tokens.
- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; requiere prompts de continuacion que empiecen por `<|endoftext|>`.
- El corpus de preentrenamiento es privado y no se ha publicado, lo que limita la reproducibilidad completa.
- La fase 2 uso textos de conjuntos de datos sobre discurso de odio, lo que puede introducir sesgos y toxicidad en las generaciones.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones tecnicas hacen desaconsejable su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/etuka/dumbai-135M-Base
- Dataset tdavidson/hate_speech_offensive: https://huggingface.co/datasets/tdavidson/hate_speech_offensive
- Dataset HateCheck (Paul/hatecheck): https://huggingface.co/datasets/Paul/hatecheck
- Dataset MLMA hate speech (nedjmaou/MLMA_hate_speech): https://huggingface.co/datasets/nedjmaou/MLMA_hate_speech
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
