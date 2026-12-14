# adrianrob/qwen3-500m-adamw

## Resumen

Qwen3-500M (AdamW, 80 TPP) es un modelo de lenguaje de 522,3 millones de parámetros desarrollado por el usuario adrianrob a partir de la arquitectura Qwen3. Se trata de un checkpoint de preentrenamiento puro (no instruido ni alineado) entrenado con el optimizador AdamW durante 80 tokens por parámetro sobre el corpus FineWeb-Edu 350BT. El modelo se publica como checkpoint nativo de Megatron-LM, no como un modelo listo para inferencia directa con transformers.

El interés del modelo es fundamentalmente experimental y de investigación: sirve como referencia reproducible de un pipeline de entrenamiento con Megatron-LM y el framework evon-megatron, con hiperparámetros documentados (learning rate 2.0e-3, beta2 0.9795, weight decay 0.024, batch total de 2048 secuencias de 512 tokens). No es un modelo pensado para producción ni para uso conversacional, sino para estudiar dinámicas de preentrenamiento a pequeña escala y comparar configuraciones de optimizador.

La relevancia actual es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia Apache 2.0. Su utilidad principal es como base para fine-tuning posterior o como punto de comparación frente a otros checkpoints de la misma familia y tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (según tags del Hub; detalles de capas no disponibles) |
| Parametros totales | 522.260.992 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 512 tokens durante el entrenamiento (sequence_length=512); contexto máximo de inferencia no disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión de entrenamiento; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (entrenado sobre FineWeb-Edu, mayoritariamente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint Megatron-LM; incluye optimizer.pt, training_state.json y rng_state_rank*.json) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atención causal. No se dispone en la información proporcionada del número de capas, dimensión oculta, número de cabezas ni configuración exacta de atención (por ejemplo, si emplea grouped-query attention). El checkpoint está guardado en formato nativo de Megatron-LM mediante el repositorio evon-megatron, lo que implica que los nombres de tensores y el layout no son directamente compatibles con transformers sin una conversión previa.

El entrenamiento se realizó con AdamW (variante mcore_adam) durante 80 tokens por parámetro sobre FineWeb-Edu 350BT, con secuencias de 512 tokens, batch total de 2048, learning rate 2.0e-3, beta2 0.9795 y weight decay 0.024. Se empleó un schedule WSD (warmup-stable-decay) con una fracción de decaimiento del 30%. No consta en la información disponible que se haya aplicado RLHF, DPO ni ninguna fase de alineación posterior; es un modelo exclusivamente preentrenado. El tokenizador utilizado es el de HuggingFaceTB/cosmo2-tokenizer.

## Capacidades

- Generación de texto autoregresiva a partir de un prompt, en modo completado (modelo base, sin instrucciones).
- Modelado de lenguaje y cálculo de perplejidad sobre texto en inglés, dado el corpus de entrenamiento.
- Capacidad limitada de razonamiento y conocimiento factual, condicionada por el tamaño (522M) y por los 80 TPP de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no garantizadas: FineWeb-Edu es predominantemente inglés y no se declaran idiomas soportados.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre dinámicas de preentrenamiento: sirve para reproducir y comparar curvas de pérdida con distintas configuraciones de optimizador (AdamW frente a otras variantes) a escala de 500M de parámetros.
- Punto de partida para fine-tuning supervisado: al ser un checkpoint base con licencia Apache 2.0, puede adaptarse a tareas concretas (clasificación, extracción, generación de dominio) con datasets pequeños.
- Evaluación de frameworks de entrenamiento: útil para validar pipelines basados en Megatron-LM y evon-megatron, incluyendo la conversión de checkpoints a formatos compatibles con transformers.
- Experimentos de destilación: puede actuar como estudiante en procesos de destilación desde modelos mayores, dado su reducido tamaño y su licencia permisiva.
- Benchmarking de infraestructura: con 522M de parámetros cabe en GPUs de consumo, lo que permite medir throughput y latencia de stacks como vLLM o llama.cpp tras la conversión de pesos.
- Estudio de sesgos y calidad de corpus: al estar entrenado exclusivamente sobre FineWeb-Edu, permite analizar qué sesgos y limitaciones introduce ese corpus filtrado en un modelo pequeño.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---:|
| FineWeb-Edu Validation Loss (T80) | 2,5565 |
| MARS-M 8-Task Two-Shot Macro Accuracy | 51,94% |
| MARS-M 6-Task Normalized Accuracy | 59,55% |
| MARS-M 8-Task Mean Choice NLL | 4,1366 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,1 GB solo para pesos (522M × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp32: aproximadamente 2,1 GB para pesos.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon y CPU.
- GPU recomendadas para entrenamiento o fine-tuning: A100, H100 o RTX 4090; para inferencia basta una GPU consumer de gama media.
- Opciones de despliegue: requiere conversión previa del checkpoint Megatron-LM a formato Hugging Face (safetensors compatibles con transformers). Una vez convertido, puede servirse con vLLM, TGI, llama.cpp (tras conversión a GGUF) u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-500M (AdamW, 80 TPP) | 522M | 512 (entrenamiento) | Apache 2.0 | Checkpoint Megatron-LM, requiere conversión |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Pesos HF listos para transformers, versiones instruct |
| SmolLM2-360M | 362M | 8.192 | Apache 2.0 | Pesos HF listos, versiones instruct |
| TinyLlama-1.1B | 1.1B | 2.048 | Apache 2.0 | Pesos HF listos, versiones chat |

Los datos de rendimiento comparado no están disponibles en la información proporcionada; la comparación se limita a parámetros, contexto y formato de distribución.

## Limitaciones y advertencias

- Modelo exclusivamente preentrenado: no sigue instrucciones ni mantiene formato conversacional sin fine-tuning adicional.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, agravado por el tamaño reducido y los 80 TPP de entrenamiento.
- Contexto de entrenamiento de solo 512 tokens; no se documenta extensión de contexto ni técnicas de RoPE scaling.
- Entrenado sobre FineWeb-Edu, corpus predominantemente en inglés: el rendimiento en castellano y otros idiomas será previsiblemente bajo.
- Sesgos heredados del corpus FineWeb-Edu (sesgo de selección educativa, infrarrepresentación de ciertos dominios y registros).
- El checkpoint está en formato Megatron-LM; su uso con transformers requiere conversión manual y validación de la equivalencia de pesos.
- El repositorio incluye optimizer.pt y estados de entrenamiento, lo que eleva el tamaño del repo a 7,3 GB frente a los ~1 GB de los pesos.
- No hay evidencia de uso en producción, descargas ni validación por la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-500m-adamw
- Repositorio de entrenamiento: https://github.com/team-approx-bayes/evon-megatron
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset: FineWeb-Edu 350BT (HuggingFaceFW/fineweb-edu, referencia no verificada en la información disponible)
