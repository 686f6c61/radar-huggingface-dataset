# adrianrob/qwen3-1b-muon

## Resumen

`adrianrob/qwen3-1b-muon` es un modelo de lenguaje de 1.208 millones de parametros (1,21B) con arquitectura Qwen3, entrenado desde cero por el usuario adrianrob mediante Megatron-LM y el optimizador Muon (variante Polar Express). Se trata de un experimento de preentrenamiento a escala de 80 tokens por parametro (aproximadamente 96,65B tokens) sobre el corpus FineWeb-Edu 350BT, con el objetivo de evaluar el comportamiento de Muon frente a optimizadores clasicos como AdamW en modelos de ~1B.

El modelo sigue la arquitectura Qwen3 estandar (32 capas, hidden size 1536, atencion con QK-RMSNorm y RoPE) y emplea el tokenizador `cosmo2-tokenizer` de HuggingFaceTB con un vocabulario de 49.152 tokens y embeddings atados. El checkpoint publicado corresponde al estado post-decay a 80 TPP, con una perdida de validacion de 2,3677 (perplejidad 10,67) sobre 10,48M de tokens retenidos.

Es relevante como referencia reproducible de receta de entrenamiento con Muon: la model card documenta hiperparametros completos (learning rates, momentum, weight decay, pasos de Newton-Schulz, modo de escalado espectral) y la curva de validacion a 10, 20, 40 y 80 TPP. Su licencia Apache 2.0 permite uso comercial, pero no se han publicado evaluaciones downstream ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (RoPE, QK-RMSNorm, SwiGLU) |
| Parametros totales | 1.208.067.584 (1,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con sequence_length=512) |
| Tipos de cuantizacion | no disponible (solo safetensors en fp32/bf16 sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Megatron-LM / llama-train), tokenizer en carpeta `tokenizer/` |

## Arquitectura y entrenamiento

El modelo replica la arquitectura Qwen3 de 1B: 32 capas, hidden size 1536, intermediate size 4608 con activacion SwiGLU, 24 cabezas de atencion y 12 cabezas KV (GQA, head_dim 128), QK-RMSNorm y RoPE con theta 10000. El vocabulario es de 49.152 tokens con embeddings atados, usando el tokenizador `cosmo2-tokenizer`.

El entrenamiento se realizo con Megatron-LM y el optimizador Muon en su variante Polar Express (`muon_polar`), con `total_batch_size=4096`, `lr=0.005084`, `momentum=0.9422`, `weight_decay=0.075`, `muon_num_ns_steps=8`, `muon_scale_mode=spectral` y `muon_extra_scale_factor=0.2`; los parametros no cubiertos por Muon usan Adam con `adam_lr=0.003509`, `beta1=0.9213`, `beta2=0.9587` y `adam_weight_decay=0.00239`. Se consumieron 96,65B tokens (80 tokens por parametro) en 46.085 pasos de optimizador sobre FineWeb-Edu 350BT con `sequence_length=512`, empleando un schedule WSD con 2 TPP de warmup y fraccion de decay del 30%. El checkpoint publicado es el estado post-decay a 80 TPP.

## Capacidades

- Generacion de texto autoregresiva en ingles (dominio de FineWeb-Edu, texto educativo y web filtrado).
- Razonamiento basico y continuacion de texto; no se han publicado evaluaciones especificas de razonamiento, codigo o matematicas.
- No hay evidencia publicada de soporte de tool calling, function calling ni modo agente.
- No se ha documentado soporte multilingue; el corpus de entrenamiento es FineWeb-Edu, mayoritariamente en ingles.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think).
- El checkpoint incluye `optimizer.pt`, `training_state.json` y `rng_state_rank*.json`, lo que permite reanudar el entrenamiento.

## Casos de uso

- Investigacion sobre optimizadores: reproducir o extender la receta Muon Polar Express comparando curvas de perdida frente a AdamW en modelos de ~1B; el checkpoint incluye estado del optimizador y del RNG para continuar el entrenamiento.
- Fine-tuning academico de bajo coste: ajustar un modelo de 1,21B en una unica GPU consumer (por ejemplo, RTX 4090) para tareas de dominio especifico en ingles, como clasificacion o generacion de texto educativo.
- Generacion de texto en ingles con restricciones de recursos: servir un modelo de ~1,2B en CPU o en GPU de gama media para tareas de completado y resumen de baja latencia.
- Base para destilacion o experimentos de scaling laws: usar los checkpoints intermedios (T10, T20, T40, T80) documentados en la model card para estudiar el efecto del presupuesto de tokens.
- Evaluacion comparativa de tokenizadores: al emplear `cosmo2-tokenizer`, sirve para analizar el impacto del vocabulario de 49.152 tokens en el rendimiento de modelos pequenos.
- Prototipado de pipelines de entrenamiento Megatron-LM: el repositorio contiene configuracion, estado de entrenamiento y scripts, util como plantilla para nuevas ejecuciones.
- Benchmark de inferencia y cuantizacion: al ser un modelo de 1,2B con pesos en safetensors, es adecuado para medir throughput de vLLM, llama.cpp u Ollama en distintos formatos.

## Benchmarks y rendimiento

La model card solo publica perdida de validacion y perplejidad sobre 10.485.760 tokens retenidos de FineWeb-Edu en cada checkpoint post-decay:

| Presupuesto | Paso | Tokens vistos | Perdida de validacion | Perplejidad |
|---|---:|---:|---:|---:|
| T10 (10 TPP) | 5.761 | 12,08B | 2,5407 | 12,69 |
| T20 (20 TPP) | 11.522 | 24,16B | 2,4692 | 11,81 |
| T40 (40 TPP) | 23.043 | 48,32B | 2,4124 | 11,16 |
| T80 (80 TPP) | 46.085 | 96,65B | 2,3677 | 10,67 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 2,4 GB solo de pesos, mas cache KV; con contexto de 512 tokens el consumo total ronda los 3-4 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,3-1,5 GB; en 4 bits: aproximadamente 0,8-1 GB (no se han publicado cuantizaciones oficiales, habria que generarlas).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, A10, L4, A100, H100). Cabe holgadamente en GPU consumer.
- Entrenamiento o fine-tuning completo: requiere al menos 24 GB de VRAM en bf16 con optimizador Adam; con Muon y estado completo del optimizador, el repo ocupa 12,4 GB, por lo que se recomienda A100 40GB/80GB o H100 para reanudar el entrenamiento.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), o directamente con transformers si se adapta el checkpoint de Megatron-LM al formato Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adrianrob/qwen3-1b-muon | 1,21B | no disponible (entrenado a 512) | 96,65B tokens FineWeb-Edu, Muon | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (oficial) | 1,7B | 32.768 tokens (segun documentacion oficial de Qwen3) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (oficial) | 0,6B | 32.768 tokens (segun documentacion oficial de Qwen3) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1,7B | 8.192 tokens (segun documentacion oficial) | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a datos publicos de los modelos oficiales; no se dispone de evaluaciones comunes entre `adrianrob/qwen3-1b-muon` y los modelos citados, por lo que no es posible establecer una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento sin fine-tuning de instrucciones ni RLHF; no responde de forma fiable a instrucciones ni sigue formatos de chat.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion; el corpus FineWeb-Edu puede contener sesgos de la web filtrada.
- El contexto de entrenamiento es de 512 tokens; no se ha validado el comportamiento con ventanas mas largas, por lo que la extension efectiva de contexto es incierta.
- El modelo esta entrenado fundamentalmente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera bajo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- El repositorio incluye archivos de entrenamiento (`optimizer.pt`, `training_state.json`, `rng_state_rank*.json`) que incrementan el tamano a 12,4 GB; para inferencia solo es necesario `model.safetensors`, `config.json` y el tokenizador.
- El checkpoint esta en formato Megatron-LM / `llama-train`, no en formato Hugging Face estandar; sera necesario convertirlo antes de usar transformers, vLLM o llama.cpp.
- No se han publicado cuantizaciones oficiales; cualquier GGUF o GPTQ disponible seria generado por terceros.
- El pipeline no esta declarado en el Hub (`Pipeline: no disponible`), lo que indica que el modelo no ha sido validado para tareas estandar de la plataforma.

## Enlaces

- [Hugging Face: adrianrob/qwen3-1b-muon](https://huggingface.co/adrianrob/qwen3-1b-muon)
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
