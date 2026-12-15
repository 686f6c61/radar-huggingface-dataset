# adrianrob/qwen3-1b-evon

## Resumen

adrianrob/qwen3-1b-evon es un modelo de lenguaje de 1.208 millones de parámetros (1,21B) basado en la arquitectura Qwen3, preentrenado desde cero por el usuario adrianrob con el optimizador experimental EVON en su variante de prior sin blanqueo (unwhitened prior). El entrenamiento se realizó sobre FineWeb-Edu 350BT durante 80 tokens por parámetro (96,65B tokens en total, 23.043 pasos de optimizador), con una longitud de secuencia de 512 y un schedule WSD con 2 TPP de warmup y un 30% de fracción de decaimiento.

El aspecto más relevante del modelo no es su rendimiento bruto, sino que publica el estado completo del posterior de EVON en el archivo `optimizer.pt`, lo que permite realizar muestreo del posterior para Bayesian Model Averaging (BMA). Esto lo convierte en un artefacto de investigación sobre optimización bayesiana de redes neuronales a escala de 1B de parámetros, más que en un modelo listo para producción. Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 56,3 GB, principalmente por el estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (32 capas, hidden size 1536, SwiGLU, 24 cabezas de atención y 12 KV, head_dim 128, QK-RMSNorm, RoPE theta 10000) |
| Parametros totales | 1.208.067.584 (1,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenado con sequence_length=512; el contexto máximo de inferencia no se especifica) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (entrenado únicamente sobre FineWeb-Edu, corpus predominantemente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `optimizer.pt` con el estado del posterior de EVON |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 de 1B: 32 capas transformer con atención de 24 cabezas y 12 cabezas KV (GQA), dimensión de cabeza 128, QK-RMSNorm, RoPE con theta 10000, FFN SwiGLU con tamaño intermedio 4608, vocabulario de 49152 con embeddings atados usando el tokenizador `cosmo2-tokenizer` de HuggingFaceTB.

El entrenamiento se realizó con Megatron-LM y el optimizador EVON en la variante `--evon_split_prior_whiten`, que aplica el tirón del prior BLR fuera del blanqueo de Newton-Schulz. Los hiperparámetros publicados incluyen `total_batch_size=8192`, `lr=0.03`, `evon_adam`, `samebatch4+declrcov`, `wd=1.297e-8`, `evon_1d_weight_decay=3e-7`, `ess=4.0e10`, `lr_cov=7.2e-4`, `hess_init=2.5e-6`, `momentum=0.9`, `shampoo_beta=0.995`, `adam_lr=8.0e-3`, `adam_beta1=0.92`, `adam_beta2=0.95` y `adam_weight_decay=0.024`. El presupuesto de cómputo fue de 80 tokens por parámetro (96,65B tokens, 23.043 pasos) sobre FineWeb-Edu 350BT con secuencia de 512 y schedule WSD (2 TPP de warmup, 30% de decaimiento). No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés (dominio de FineWeb-Edu), con capacidad limitada de razonamiento y conocimiento factual propio de un modelo de 1,2B entrenado solo con 96,65B tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el corpus de entrenamiento es FineWeb-Edu, mayoritariamente inglés.
- Capacidad diferencial: muestreo del posterior mediante Bayesian Model Averaging (BMA) a partir del estado guardado en `optimizer.pt`.
- No se documenta modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Investigación en optimización bayesiana: el modelo permite reproducir experimentos de EVON con prior sin blanqueo y realizar BMA muestreando del posterior guardado en `optimizer.pt`, algo poco habitual en checkpoints públicos de 1B.
- Estudio de escalado de optimizadores: los checkpoints intermedios a 10, 20, 40 y 80 TPP con sus pérdidas de validación permiten analizar curvas de escalado y comparar EVON frente a AdamW u otros optimizadores en el mismo presupuesto de tokens.
- Línea base de preentrenamiento desde cero: sirve como referencia reproducible de un Qwen3-1B entrenado con 96,65B tokens sobre FineWeb-Edu para comparar recetas de entrenamiento.
- Experimentos de incertidumbre y calibración: al disponer del posterior, se pueden generar múltiples muestras de pesos y medir la varianza predictiva del modelo, útil para estudiar calibración en modelos pequeños.
- Evaluación de tokenizadores: al usar `cosmo2-tokenizer` con vocabulario de 49152 y embeddings atados, permite comparar el impacto del tokenizador en la pérdida de validación frente a otros Qwen3-1B.
- Fine-tuning experimental: con 1,21B parámetros y licencia Apache 2.0, es viable ajustarlo en una sola GPU de 24 GB para tareas concretas de investigación (clasificación, generación de texto corto) partiendo de un checkpoint de dominio educativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta pérdida de validación y perplejidad sobre FineWeb-Edu (10.485.760 tokens retenidos):

| Presupuesto | Paso | Tokens vistos | Pérdida de validación | Perplejidad |
|---|---:|---:|---:|---:|
| T10 (10 TPP) | 2.881 | 12,08B | 2,5705 | 13,07 |
| T20 (20 TPP) | 5.761 | 24,16B | 2,4853 | 12,00 |
| T40 (40 TPP) | 11.522 | 48,33B | 2,4237 | 11,29 |
| T80 (80 TPP) | 23.043 | 96,65B | 2,3763 | 10,77 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: unos 2,4-2,6 GB solo para pesos; en cuantización de 8 bits, alrededor de 1,3 GB; en 4 bits, alrededor de 0,7-0,9 GB (estimación a partir de 1,21B parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) e incluso en GPUs integradas con cuantización agresiva.
- Opciones de despliegue: el checkpoint está en formato Megatron-LM/EVON crudo, por lo que para usar vLLM, llama.cpp, Ollama o TGI sería necesario primero convertir los pesos a un formato estándar de Hugging Face (no se documenta el proceso de conversión ni si el `config.json` es directamente compatible con `transformers`).
- Latencia y throughput: no disponibles.
- Nota importante: el repositorio ocupa 56,3 GB por el estado del optimizador (`optimizer.pt`); para solo inferencia basta con descargar `model.safetensors`, `config.json` y el tokenizador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| adrianrob/qwen3-1b-evon | 1,21B | no disponible (entrenado a 512) | Apache 2.0 | Preentrenado con EVON, incluye posterior para BMA, sin benchmarks estándar |
| Qwen3-1.7B (oficial) | 1,7B | 32.768 | Apache 2.0 | Modelo oficial con post-entrenamiento (instrucciones y razonamiento), benchmarks publicados |
| Qwen2.5-1.5B | 1,54B | 32.768 | Apache 2.0 | Preentrenado y ajustado por instrucciones, ampliamente evaluado |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | Preentrenado sobre corpus propio, con versión instruct |

La comparación directa con los modelos oficiales no es equivalente: qwen3-1b-evon es un checkpoint de investigación sin post-entrenamiento y con contexto de entrenamiento corto (512), mientras que los modelos oficiales incluyen ajuste por instrucciones, contextos largos y evaluaciones públicas. Su valor diferencial es la publicación del estado bayesiano del optimizador, no el rendimiento.

## Limitaciones y advertencias

- Modelo de investigación: no ha pasado por RLHF, DPO ni ajuste por instrucciones, por lo que no es adecuado como asistente conversacional sin fine-tuning previo.
- Contexto de entrenamiento corto (512 tokens); el contexto máximo de inferencia no está documentado y la calidad más allá de 512 tokens no está garantizada.
- Entrenado solo con FineWeb-Edu (inglés, dominio educativo), por lo que el rendimiento en otros idiomas y dominios será limitado.
- Riesgo elevado de alucinación y de conocimiento factual escaso, propio de un modelo de 1,2B con 96,65B tokens de entrenamiento.
- Sesgos heredados de FineWeb-Edu y del tokenizador `cosmo2-tokenizer`; no se documentan análisis de sesgo.
- El checkpoint está en formato Megatron-LM/EVON crudo; la compatibilidad directa con `transformers`, vLLM o llama.cpp no está verificada en la información disponible.
- El tamaño del repositorio (56,3 GB) se debe al estado del optimizador; descargarlo completo puede ser innecesario para inferencia.
- Sin resultados de benchmarks públicos, no hay evidencia de rendimiento comparable a modelos oficiales del mismo tamaño.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-1b-evon
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
