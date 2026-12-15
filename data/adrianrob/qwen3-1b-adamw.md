# adrianrob/qwen3-1b-adamw

## Resumen

Qwen3-1B (AdamW, 80 TPP, FineWeb-Edu 350BT) es un modelo de lenguaje de 1.208 millones de parametros (1,21B) desarrollado por el usuario adrianrob, consistente en un checkpoint de preentrenamiento de la arquitectura Qwen3 entrenado desde cero con el optimizador AdamW sobre el corpus FineWeb-Edu 350BT. El modelo se publica como checkpoint post-decay tras 80 tokens por parametro (96,65B tokens vistos, 46.085 pasos de optimizador), lo que lo convierte en una referencia reproducible para estudiar dinamicas de entrenamiento con AdamW en lugar de optimizadores tipo Muon o Lion.

La relevancia de esta publicacion es fundamentalmente experimental: incluye no solo los pesos finales en safetensors, sino tambien el estado del optimizador, el estado de entrenamiento y los ficheros de estado RNG por rango, ademas de los checkpoints intermedios de 10, 20 y 40 TPP con sus perdidas de validacion. Esto permite reproducir el entrenamiento completo y analizar la curva de escalado a distintos presupuestos de computo sobre un dataset abierto y bien documentado.

El modelo usa una arquitectura transformer decoder-only densa con 32 capas, hidden size de 1536, atencion con 24 cabezas de consulta y 12 cabezas KV (GQA), SwiGLU con dimension intermedia de 4608, RoPE con theta 10000 y embeddings atados de vocabulario 49152 (tokenizer cosmo2). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3), 32 capas, GQA 24/12, SwiGLU, RoPE theta 10000, QK-RMSNorm |
| Parametros totales | 1.208.067.584 (1,21B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el entrenamiento uso `sequence_length=512`; la longitud maxima de inferencia no se especifica) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible (el corpus de entrenamiento es FineWeb-Edu, mayoritariamente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `optimizer.pt`, `training_state.json`, `rng_state_rank*.json`; tokenizer en `tokenizer/` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion densa de 1,21B: 32 capas transformer, hidden size 1536, dimension intermedia SwiGLU de 4608, 24 cabezas de atencion con 12 cabezas KV (GQA, `head_dim=128`), QK-RMSNorm y RoPE con theta 10000. Los embeddings de entrada y salida estan atados y usan un vocabulario de 49152 tokens del tokenizer `cosmo2-tokenizer` de HuggingFaceTB.

El entrenamiento se realizo con Megatron-LM (`mcore_adam`) y el framework `llama-train`, usando AdamW con `total_batch_size=4096`, `lr=2.8284e-3`, `beta1=0.92`, `beta2=0.9795`, `weight_decay=0.024` y `eps=1.423e-13`. Se entrenaron 80 tokens por parametro (96,65B tokens, 46.085 pasos de optimizador) sobre FineWeb-Edu 350BT con `sequence_length=512` y un schedule WSD (warmup-stable-decay) con 2 TPP de warmup y una fraccion de decay del 30%. El checkpoint publicado es el post-decay a 80 TPP, y el repositorio incluye tambien los estados intermedios evaluados a 10, 20 y 40 TPP.

## Capacidades

- Generacion de texto autoregresiva en ingles (corpus FineWeb-Edu), con calidad de modelo base de 1,2B tras 96,65B tokens.
- Modelo base de preentrenamiento: no se ha aplicado instruction tuning, RLHF ni DPO, por lo que no esta optimizado para seguir instrucciones ni para chat.
- Razonamiento y matematicas basicas emergentes propias de un modelo de 1,2B; sin datos especificos de evaluacion.
- Generacion de codigo limitada, sin entrenamiento especifico en codigo (el dataset es FineWeb-Edu).
- No dispone de tool calling, function calling ni capacidades de agente por defecto.
- Sin capacidades multimodales (texto unicamente).
- Multilingue no documentado; el corpus de entrenamiento es predominantemente ingles.
- Modo thinking: no disponible (no es un modelo Qwen3 con razonamiento hibrido activado).

## Casos de uso

- Investigacion de optimizadores: el repositorio incluye pesos, estado del optimizador y estado RNG, lo que permite reproducir el entrenamiento con AdamW y comparar curvas de perdida frente a otros optimizadores (Muon, Lion, SGD) en el mismo presupuesto de 96,65B tokens.
- Estudio de leyes de escalado: los checkpoints a 10, 20, 40 y 80 TPP con sus perdidas de validacion (2,5822 / 2,4965 / 2,4316 / 2,3813) permiten ajustar curvas de scaling y analizar el efecto del schedule WSD.
- Fine-tuning downstream en tareas de dominio: al ser un modelo base de 1,2B con licencia Apache 2.0, es adecuado como punto de partida para SFT o LoRA en tareas de clasificacion, resumen o generacion en ingles con presupuesto de GPU modesto.
- Generacion de texto offline en entornos con recursos limitados: 1,21B parametros caben en GPU consumer de 8-16 GB en fp16/bf16 y en menos de 4 GB con cuantizacion de 4 bits, lo que permite desplegarlo en portatiles o estaciones sin GPU dedicada.
- Base para destilacion: el modelo puede servir como profesor o alumno en experimentos de destilacion de conocimiento hacia modelos mas pequenos o para destilar capacidades de modelos mayores.
- Evaluacion de tecnicas de inferencia: con 32 capas y contexto de entrenamiento de 512 tokens, es un banco de pruebas manejable para medir latencia, throughput y efectos de cuantizacion en vLLM, llama.cpp u Ollama.
- Reproducibilidad de pipelines Megatron-LM: los ficheros `training_state.json` y `rng_state_rank*.json` permiten reanudar el entrenamiento exactamente desde el checkpoint y validar pipelines de entrenamiento distribuido.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la model card son las perdidas de validacion sobre FineWeb-Edu (10.485.760 tokens retenidos) en cada checkpoint post-decay:

| Presupuesto | Paso | Tokens vistos | Validation loss | Perplejidad |
|---|---:|---:|---:|---:|
| T10 (10 TPP) | 5.761 | 12,08B | 2,5822 | 13,23 |
| T20 (20 TPP) | 11.522 | 24,16B | 2,4965 | 12,14 |
| T40 (40 TPP) | 23.043 | 48,32B | 2,4316 | 11,38 |
| T80 (80 TPP) | 46.085 | 96,65B | 2,3813 | 10,82 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, HellaSwag, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 2,4 GB para pesos (1,21B x 2 bytes) mas overhead de activaciones y cache KV; en la practica, unos 3-4 GB para contextos cortos.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 1,2-1,5 GB de pesos; con 4 bits, unos 0,6-0,8 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en bf16; tambien cabe en GPUs de datacenter (A100, H100, L40S) con un uso de memoria muy bajo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas en cuantizacion de 4 bits, y en 8 GB o mas en bf16.
- Opciones de despliegue: vLLM, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), TGI y transformers con PyTorch. El checkpoint original esta en formato Megatron-LM y requiere conversion a formato Hugging Face antes de usar la mayoria de estos motores.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,21B con contexto de entrenamiento de 512 tokens, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| adrianrob/qwen3-1b-adamw | 1,21B | No disponible (entrenado a 512) | Apache 2.0 | Hugging Face (0 descargas) | Checkpoint de investigacion con estado de optimizador y RNG |
| Qwen3-1.7B (oficial) | 1,7B | 32.768 tokens (segun documentacion oficial de Qwen3) | Apache 2.0 | Hugging Face | Modelo oficial con instruction tuning y modo thinking |
| Llama 3.2 1B | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Modelo oficial con instruction tuning, contexto largo |
| SmolLM2-1.7B | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face | Modelo base y instruct de HuggingFace, entrenado en datos abiertos |

La comparativa se basa en datos publicos de los modelos citados; no se dispone de benchmarks cruzados con el modelo de adrianrob en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning, RLHF ni DPO: no responde de forma fiable a instrucciones ni a formatos de chat.
- Entrenado exclusivamente sobre FineWeb-Edu (ingles, contenido educativo web): el rendimiento en otros idiomas, en codigo o en dominios especializados sera limitado.
- Contexto de entrenamiento de 512 tokens: aunque la arquitectura podria soportar contextos mayores, no hay evidencia de que el modelo generalice bien mas alla de esa longitud.
- Riesgo de alucinacion y de generar contenido factualmente incorrecto, propio de un modelo de 1,2B entrenado con 96,65B tokens.
- Sesgos heredados del corpus FineWeb-Edu (sesgo de dominio web educativo, sesgos de genero, raza y geografia del contenido filtrado de Common Crawl).
- El repositorio incluye `optimizer.pt` y estados RNG, lo que aumenta el tamano a 16,9 GB; no son necesarios para inferencia y pueden eliminarse.
- Requiere conversion desde formato Megatron-LM a Hugging Face antes de usar con la mayoria de motores de inferencia.
- Sin datos publicados de benchmarks estandar ni de evaluacion de seguridad; no se recomienda su uso en produccion sin evaluacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no ha sido auditado para aplicaciones de alto riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-1b-adamw
- Tokenizer referenciado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
