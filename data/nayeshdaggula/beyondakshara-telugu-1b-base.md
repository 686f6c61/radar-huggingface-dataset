# nayeshdaggula/BeyondAkshara-Telugu-1B-Base

## Resumen

BeyondAkshara-Telugu-1B-Base es un modelo de lenguaje causal de tipo decoder-only con 1.261.529.088 parámetros (aproximadamente 1,26B), desarrollado por el autor independiente nayeshdaggula bajo la arquitectura `LlamaForCausalLM`. Se trata de un modelo base (no instruido) entrenado desde cero sobre el subconjunto `verified/tel` del corpus `ai4bharat/sangraha`, con el objetivo de dotar al telugu de un modelo fundacional ligero con tokenizador nativo adaptado a la escritura telugu.

El modelo es relevante por dos motivos. Primero, incorpora un tokenizador byte-level BPE propio de 32.000 entradas entrenado sobre 550 MB de texto telugu, que preserva las vocales y el virama unidos a su consonante y alcanza una compresión de 4,43 caracteres por token, frente a 1,38 del tokenizador anterior de estilo GPT-2. Segundo, es un proyecto abierto con licencia Apache-2.0 que documenta de forma transparente su curva de validación y sus limitaciones.

No obstante, el propio autor advierte que el repositorio contiene un checkpoint temprano de un reentrenamiento en curso con el tokenizador corregido, y que las métricas publicadas corresponden a una ejecución piloto previa con el tokenizador antiguo. El modelo está pensado para preentrenamiento continuado o ajuste supervisado, no para uso conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`) |
| Parametros totales | 1.261.529.088 (~1,26B, embeddings no atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; sin GGUF oficial) |
| Idiomas soportados | Telugu (te) |
| Licencia | Apache-2.0 (pesos y codigo); dataset CC-BY-4.0 de AI4Bharat |
| Formato de pesos | safetensors (bfloat16, ~2,52 GB) |

Otros datos de arquitectura: 22 capas, hidden size 2048, intermediate size 5632 con SwiGLU (`silu`), 16 cabezas de consulta y 16 de clave/valor (MHA) con `head_dim=128`, RoPE con `theta=10000.0`, Pre-RMSNorm con `eps=1e-6`. El repositorio ocupa 20,2 GB en total, aunque el fichero `model.safetensors` declarado pesa 2,52 GB.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only estándar de la familia Llama, con atención multi-cabeza completa (sin GQA), normalización Pre-RMSNorm, activación SwiGLU y codificación posicional rotatoria RoPE. Los embeddings de entrada y salida no están atados. El tokenizador es un byte-level BPE de 32.000 entradas con normalización Unicode NFC y un pre-tokenizador que divide por `[\p{L}\p{M}]+`, de modo que las matras y el virama permanecen adheridos a su letra; es lossless en UTF-8, no requiere `trust_remote_code` y no produce tokens `<unk>`.

Los datos de entrenamiento provienen del subconjunto `verified/tel` de `ai4bharat/sangraha`, empaquetado en secuencias de 2048 tokens. La ejecución piloto documentada entrenó 104.857.600 tokens (800 pasos × 131.072 tokens por paso) sobre una única NVIDIA GeForce RTX 4090 de 24 GB, en bfloat16 con SDPA, gradient checkpointing y AdamW8bit (lr de 3e-4 a 3e-5 con decaimiento coseno, 40 pasos de warmup lineal, weight decay 0,1, grad clip 1,0). La ejecución completa duró 223,2 minutos, con un pico de 11,26 GB de VRAM y un throughput de aproximadamente 7,8k tokens por segundo. No se menciona RLHF, DPO ni ninguna fase de alineación; es un preentrenamiento puro de predicción del siguiente token. El autor indica que la nueva ejecución con el tokenizador corregido apunta a 6.000 millones de tokens y se actualiza aproximadamente una vez al día.

## Capacidades

- Generación de texto en telugu mediante predicción del siguiente token, en modo modelo base (completado, no instrucciones).
- Modelado de lenguaje y continuación de texto sobre dominio telugu.
- Punto de partida para preentrenamiento continuado y para ajuste supervisado (SFT) posterior.
- Tokenización nativa y sin pérdidas de escritura telugu, con 4,43 caracteres por token y cero fallos de round-trip en la evaluación del tokenizador.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo telugu.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Preentrenamiento continuado en telugu: el modelo sirve como inicialización para escalar el entrenamiento de 105M a miles de millones de tokens, aprovechando que ya ha aprendido estadísticas del script telugu y un tokenizador eficiente.
- Ajuste supervisado para tareas downstream: partiendo del checkpoint base, se puede aplicar SFT sobre pares instrucción-respuesta en telugu para obtener un asistente conversacional específico del idioma.
- Investigación sobre tokenizadores para lenguas índicas: el repositorio incluye el script de entrenamiento del tokenizador y la comparación entre el esquema `\p{L}+` y `[\p{L}\p{M}]+`, útil para estudiar el impacto de la segmentación en la compresión y en la perplejidad.
- Generación y aumento de datos en telugu: el modelo puede completar fragmentos de texto para construir corpus sintéticos de dominio telugu que alimenten otros pipelines.
- Modelado de lenguaje para evaluación lingüística: sirve para medir perplejidad y pérdida en bits por carácter sobre corpus telugu de referencia, como métrica comparable entre tokenizadores.
- Reproducción de entrenamiento a pequeña escala: al estar documentados los hiperparámetros y el hardware (una RTX 4090), es un caso de estudio reproducible de preentrenamiento desde cero en una lengua de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye la curva de validación de la ejecución piloto sobre un shard reservado de `verified/tel`:

| Paso | Tokens vistos | Val loss | Perplejidad |
|---|---|---|---|
| 5 | 0,66M | 7,5700 | 1939,07 |
| 250 | 32,8M | 2,1126 | 8,27 |
| 500 | 65,5M | 1,8138 | 6,13 |
| 750 | 98,3M | 1,7343 | 5,66 |
| 800 | 104,9M | 1,7307 | 5,64 |

La pérdida final equivale a aproximadamente 1,80 bits por carácter, métrica independiente del tokenizador. Estas cifras corresponden al tokenizador antiguo y el autor advierte que se reemplazarán al terminar la nueva ejecución.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: unos 2,52 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica cabe holgadamente en GPUs de 8 GB o más.
- VRAM para entrenamiento: el piloto consumió un pico de 11,26 GB con gradient checkpointing y AdamW8bit sobre secuencias de 2048 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB para inferencia (RTX 3060/4060 en adelante); una RTX 4090 de 24 GB fue suficiente para el preentrenamiento documentado. Para entrenamiento a mayor escala se recomendarían A100 o H100.
- Cabe en GPU de consumo: sí, en todas las RTX con 8 GB o más; también en GPUs integradas o CPU con cuantización, aunque no se distribuyen pesos GGUF oficiales.
- Opciones de despliegue: transformers (con `device_map="auto"`), text-generation-inference (el modelo está etiquetado como `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama requerirían conversión propia, no disponible en el repo.
- Latencia y throughput: el entrenamiento reportó ~7,8k tokens/s en una RTX 4090; no se han publicado cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| BeyondAkshara-Telugu-1B-Base | ~1,26B | 2048 | Telugu | Apache-2.0 | Checkpoint temprano, entrenamiento en curso |
| Modelos fundacionales multilingues de ~1B (p. ej. familia Llama/TinyLlama) | ~1B | 2048-4096 | Multilingue | Licencias variables | Publicados y estables |
| Modelos especificos para lenguas indicas de ~1B | no disponible | no disponible | Indica | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas de la misma categoría; la comparación anterior es meramente estructural.

## Limitaciones y advertencias

- El checkpoint publicado es temprano y corresponde a un reentrenamiento en curso; el autor advierte que produce texto débil y que se actualiza a diario hasta alcanzar los 6.000 millones de tokens.
- Las métricas de la model card pertenecen a la ejecución piloto con el tokenizador antiguo y no son representativas del checkpoint actual.
- Con ~0,08 tokens por parámetro, el modelo está muy por debajo del régimen compute-optimal (~20 tokens por parámetro, unos 25.000 millones de tokens); cabe esperar conocimiento factual escaso y generaciones repetitivas.
- Es un modelo base sin alineación: no sigue instrucciones ni mantiene conversaciones de forma fiable sin SFT previo.
- Riesgo elevado de alucinación y de texto incoherente, especialmente en el checkpoint actual.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos.
- Solo soporta telugu; no hay capacidades multilingües.
- Licencia Apache-2.0 para pesos y código, pero el dataset subyacente es CC-BY-4.0 de AI4Bharat, por lo que la atribución al dataset es obligatoria.
- No se distribuyen pesos cuantizados ni formatos GGUF, lo que limita el despliegue en entornos de bajos recursos sin conversión manual.
- No hay información sobre sesgos específicos del corpus más allá de los inherentes a `ai4bharat/sangraha`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nayeshdaggula/BeyondAkshara-Telugu-1B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/sangraha
- Repositorio del tokenizador (referenciado en la model card como `tokenizer_training/`): no disponible como enlace directo
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
