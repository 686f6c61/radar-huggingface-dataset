# meetmendapara/kernel-ssm-62m

## Resumen

KernelSSM 62M es un modelo de lenguaje de 62,73 millones de parámetros entrenado desde cero por el usuario de Hugging Face meetmendapara para generación de código de sistemas, específicamente código de kernel de Linux, LLVM y ClickHouse. A diferencia de los transformers habituales, sustituye la autoatención cuadrática por un mixer lineal de tipo SSM (State Space Model) con convolución causal y estado recurrente GRU, lo que reduce la complejidad de O(N²) a O(N) en la longitud de secuencia.

El modelo se entrenó con 2 GPU NVIDIA Tesla T4 en PyTorch DDP con precisión mixta float16, durante 4.000 pasos sobre el corpus `meetmendapara/kernel-ssm-corpus`, alcanzando una pérdida de validación de 2,4431 (perplejidad 11,51). Es un experimento de investigación reproducible más que un modelo listo para producción: no tiene licencia declarada, no publica benchmarks estándar y su ventana de contexto efectiva durante el entrenamiento fue de 1.024 tokens.

Su relevancia radica en demostrar que arquitecturas no-transformer (SSM híbridas) pueden entrenarse desde cero en hardware consumer/cloud modesto (T4) para dominios de código especializados, y en servir como base para explorar alternativas lineales a la atención en tareas de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gated Conv-Recurrent (SSM-style) híbrida no-transformer |
| Parámetros totales | 62,73 M (embedding y LM head con pesos atados) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (pesos en float16/checkpoint PyTorch) |
| Idiomas soportados | code (código fuente: C, C++, Linux kernel, LLVM, ClickHouse) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch `.pt` (`checkpoints/ckpt_best.pt`, `ckpt_latest.pt`) |
| Tokenizer | Byte-Level BPE propio (`code_bpe.json`), vocab 16.384 |
| Dimensiones | d_model=512, n_layers=12, d_ff=1408 (SwiGLU), conv_kernel=4, dropout=0,05 |
| Librería | PyTorch |

## Arquitectura y entrenamiento

La arquitectura, definida en `model.py`, reemplaza la autoatención por un bloque de mezcla lineal compuesto por: RMSNorm, convolución causal depthwise de kernel 4 (captura sintaxis local), estado recurrente GRU (captura dependencias de largo alcance), puerta multiplicativa SiLU y conexión residual. A continuación aplica un bloque feed-forward SwiGLU con RMSNorm. El modelo tiene 12 capas y dimensión 512, con embedding y cabeza LM atados.

El entrenamiento se realizó desde cero durante 4.000 pasos con batch efectivo de 64 (batch 8 × grad_accum 4 × 2 GPU), secuencia de 1.024 tokens, optimizador AdamW con learning rate 6e-4 → 6e-5 con decaimiento coseno y warmup de 200 pasos. Se procesaron aproximadamente 262 M tokens, alrededor del 39 % de una época del corpus. El throughput fue de ~25.000 tokens/s (pico 26.336) y el pico de VRAM por GPU de 6.420 MiB sobre 15.360 MiB. La pérdida de validación pasó de 4,4090 (perplejidad 82,19) en el paso 200 a 2,4431 (perplejidad 11,51) en el paso 3.800; la pérdida final de entrenamiento fue 1,8457 con norma de gradiente 0,42. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de código de sistemas: kernel de Linux, LLVM, ClickHouse, C y C++.
- Continuación de código a partir de prompts (por ejemplo, firmas de funciones o inicializadores de módulos del kernel).
- Modelado de sintaxis local mediante convolución causal y de dependencias de largo alcance mediante estado recurrente GRU.
- Generación autoregresiva con muestreo configurable (temperatura, top_k) según el script de ejemplo.
- Tokenización byte-level BPE entrenada específicamente sobre código fuente.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso explícito, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al dominio de código; no se documenta soporte de lenguaje natural.

## Casos de uso

- Autocompletado de código de kernel en editores: el modelo puede continuar fragmentos como inicializadores de módulos (`static int __init ...`) gracias a su tokenizer BPE entrenado sobre `torvalds/linux` y su ventana de 1.024 tokens, adecuada para funciones individuales.
- Generación de esqueletos de drivers y módulos: útil para prototipar estructuras repetitivas de C del kernel (registro de dispositivos, callbacks de archivo) a partir de un prompt corto.
- Experimentación académica con arquitecturas SSM: sirve como referencia reproducible para comparar mezcladores lineales frente a atención en tareas de código, con código de entrenamiento DDP incluido (`train_ddp.py`).
- Fine-tuning sobre dominios de sistemas específicos: al ser un modelo pequeño (62,73 M) y con pesos atados, es viable reentrenarlo o adaptarlo en una sola GPU T4 o RTX consumer sobre corpus propios de C/C++.
- Estudio de eficiencia de inferencia: su complejidad O(N) en secuencia permite analizar escalado de latencia frente a transformers de tamaño comparable en longitudes crecientes.
- Generación de fragmentos de consultas o código de ClickHouse y LLVM para prototipos internos, siempre con revisión humana por la tasa de alucinación esperable en un modelo de este tamaño y entrenamiento parcial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni métricas estándar de código). Los únicos datos de rendimiento son de entrenamiento:

| Métrica | Valor |
|---|---|
| Pérdida de validación inicial (paso 200) | 4,4090 (perplejidad 82,19) |
| Mejor pérdida de validación (paso 3.800) | 2,4431 (perplejidad 11,51) |
| Pérdida final de entrenamiento (paso 3.999) | 1,8457 |
| Throughput de entrenamiento | ~25.000 tokens/s (pico 26.336) |
| VRAM pico por GPU | 6.420 MiB / 15.360 MiB |
| Tokens vistos | ~262 M (~39 % de una época) |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint completo ocupa del orden de 1 GB en el repositorio; en float16 los pesos de 62,73 M rondan los 125 MB, más overhead de activaciones y tokenizer. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente; el entrenamiento se hizo en 2× Tesla T4 (15.360 MiB cada una) con pico de 6.420 MiB por GPU.
- GPU consumer: sí, cabe en RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de gama baja; también puede ejecutarse en CPU (el script de ejemplo selecciona `cuda` si está disponible, si no `cpu`).
- Opciones de despliegue: inferencia directa con PyTorch cargando `model.py` y el checkpoint; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni conversión a GGUF.
- Latencia y throughput de inferencia: no disponibles en la información proporcionada. El throughput de ~25.000 tokens/s corresponde a entrenamiento en 2× T4, no a inferencia.

## Comparativa con modelos similares

No se dispone de benchmarks publicados del modelo, por lo que la comparación se limita a características estructurales frente a alternativas de tamaño similar orientadas a código:

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KernelSSM 62M | 62,73 M | 1.024 tokens | SSM híbrida (Conv + GRU) | no disponible | Hugging Face, pesos `.pt` |
| CodeGen-350M-mono | 350 M | 2.048 tokens | Transformer decoder | Apache 2.0 (según versión) | Hugging Face |
| StarCoder2-3B | 3 B | 16.384 tokens | Transformer (GQA) | BigCode OpenRAIL-M | Hugging Face |
| TinyStories-style code models (p. ej. 60M) | ~60 M | variable | Transformer | variable | variable |

La comparativa de rendimiento con estas alternativas no está disponible porque KernelSSM no publica evaluaciones en HumanEval, MBPP ni similares. Frente a transformers de tamaño comparable, su ventaja teórica es la complejidad lineal en secuencia; su desventaja es el entrenamiento parcial (39 % de una época) y la ausencia de benchmarks.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita de uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- Entrenamiento parcial: solo ~262 M tokens (~39 % de una época), lo que limita la calidad y cobertura del modelo.
- Ventana de contexto de 1.024 tokens: insuficiente para archivos grandes o razonamiento multi-archivo.
- Riesgo alto de alucinación en APIs, firmas de funciones y detalles de bajo nivel del kernel, dado el tamaño reducido y el entrenamiento incompleto.
- Sin ajuste por instrucciones (no RLHF/DPO): el modelo es un modelo base de continuación, no un asistente conversacional.
- Sesgos: no documentados, pero el corpus se limita a tres repositorios (Linux, LLVM, ClickHouse), lo que sesga el estilo y las convenciones hacia esos proyectos.
- Soporte exclusivo de código; no se ha entrenado para lenguaje natural ni otros idiomas.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni integración con motores de inferencia estándar; requiere cargar `model.py` y el checkpoint con PyTorch (en PyTorch 2.6+ es necesario `weights_only=False`).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meetmendapara/kernel-ssm-62m
- Dataset de entrenamiento: https://huggingface.co/datasets/meetmendapara/kernel-ssm-corpus
- Run de Weights & Biases: https://wandb.ai/envy-tinkling-muck-alone-/linux-kernel-ssm/runs/x3fowtok
- Repositorio de código fuente citado: `torvalds/linux`, `llvm/llvm-project`, `ClickHouse/ClickHouse` (referenciados en la model card; sin URL directa en la información proporcionada)
