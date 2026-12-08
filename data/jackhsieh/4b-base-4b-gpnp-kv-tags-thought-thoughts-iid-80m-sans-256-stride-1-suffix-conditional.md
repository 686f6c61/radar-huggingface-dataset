# JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-80M-sans-256.stride-1.suffix-conditional

## Resumen

El modelo `4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-80M-sans-256.stride-1.suffix-conditional` es un checkpoint de investigación desarrollado por JackHsieh que parte de Qwen3-4B-Base y aplica un entrenamiento continuado (continued pretraining) sobre texto LaTeX de arXiv del área stat.ML. Su particularidad es que cada fragmento de documento se antepone con un "pensamiento" (thought) generado previamente por el propio modelo, delimitado por los tokens especiales `<|note|>` y `<|/note|>`, lo que lo convierte en un banco de pruebas para estudiar el razonamiento latente y el chain-of-thought durante el preentrenamiento.

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4B) en precisión fp32 como copia maestra, exportada sin casting, lo que explica un repositorio de 16,1 GB. Se entrenó sobre una ventana iid de 80M tokens del dataset statML-arxiv, reservando los últimos 256 documentos para evaluación o RL. La nomenclatura del repositorio codifica las decisiones de diseño: stride 1, condicionamiento por sufijo y prefijado de pensamientos.

Es relevante ahora porque explora una línea de investigación activa: si inyectar notas de razonamiento durante el preentrenamiento mejora la modelización del lenguaje. El resultado reportado es modesto pero medible: NLL de 1,2171 con pensamiento frente a 1,2201 sin él (52,5% de win rate). No es un modelo de producción, sino un artefacto experimental reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con chunks de 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3-4B-Base, un transformer decoder-only denso. Sobre ella se aplica continued pretraining con FSDP2 full-shard, pesos maestros en fp32 y cómputo en bf16, usando flash-attention-2 sobre 8 GPU H100. Se añadieron dos tokens especiales: `<|note|>` (id 151669) y `<|/note|>` (id 151670), inicializados con gaussian-diag e incluidos en el tokenizer del repositorio en ese orden.

El entrenamiento usa el dataset `JackHsieh/statML-arxiv-iid-160M-20M` con `train[:19200]` (19.200 documentos de 4.096 tokens cada uno), más un 25% de replay de `JackHsieh/dclm-replay.seq-4096.tokens-32B`. Cada documento se trocea en chunks de 8 tokens con stride 1, y a cada chunk no inicial se le antepone un pensamiento con formato `<|note|>\nKEY:{8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>`. Las notas provienen de `JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv`, generadas con Qwen3-4B en modo thinking off y el prompt `general-paragraph-nothink-prefill`, con longitud máxima de 576 tokens. La optimización usa AdamW con lr 7e-6, schedule coseno con 5% warmup, grad clip 1.0, batch de 32 documentos y 2 épocas (1.600 pasos), semilla 0.

## Capacidades

- Generación de texto autoregresiva, heredada de Qwen3-4B-Base.
- Modelización de lenguaje con condicionamiento por notas de pensamiento prefijadas.
- Procesamiento de chunks de 8 tokens con contexto de sufijo (suffix conditional).
- Manejo de los tokens especiales `<|note|>` y `<|/note|>` para delimitar razonamiento.
- Capacidad de evaluarse con y sin pensamiento (pass thoughtful vs thoughtless).
- Soporte de tool calling, agentes, visión o audio: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre chain-of-thought en preentrenamiento: sirve como checkpoint de referencia para medir si las notas prefijadas reducen la NLL en chunks condicionados frente a pasadas sin pensamiento.
- Reproducción de experimentos de razonamiento latente: el repositorio incluye `checkpoint_meta.json` con el paso y el run de wandb, lo que permite replicar la evaluación sobre la rejilla de test iid stride-32.
- Base para RL sobre la partición reservada: los documentos `train[19200:19456]` quedan fuera del entrenamiento y pueden usarse como conjunto de evaluación o para ajuste por refuerzo contra este modelo.
- Estudio de tokens especiales añadidos: permite analizar cómo afecta la inicialización gaussian-diag de `<|note|>` y `<|/note|>` al comportamiento del modelo.
- Benchmarking de continued pretraining sobre dominios científicos: el corpus stat.ML arXiv LaTeX ofrece un entorno controlado para comparar estrategias de prefijado de contexto.
- Análisis de eficiencia de stride y condicionamiento por sufijo: la configuración stride 1 con r_train 511/512 permite estudiar el trade-off entre cobertura de contexto y coste computacional.
- Docencia y divulgación: como ejemplo didáctico de pipeline completo (generación de pensamientos, troceado, entrenamiento distribuido y exportación a HF).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| NLL/token con pensamiento (thoughtful) | 1,2171 |
| NLL/token sin pensamiento (thoughtless) | 1,2201 |
| Win rate en chunks thoughtful | 52,5% |
| NLL híbrida all-chunk | 1,2405 |

Evaluación en el paso 1600 sobre la rejilla de test iid stride-32. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en bf16: alrededor de 8 GB para pesos, más memoria de inferencia.
- GPU recomendadas para entrenamiento: 8×H100 (configuración usada por el autor).
- GPU para inferencia: A100 40/80 GB, H100, o RTX 4090 (24 GB) en bf16 con margen ajustado.
- Cabe en GPU consumer de 24 GB en bf16; en fp32 requiere al menos 24 GB y puede quedar justo.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; el repositorio solo publica safetensors en fp32.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (TRIP Qwen3-4B) | 4,02B | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | ~4B | no disponible | apache-2.0 | Hugging Face |
| JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv | ~4B | no disponible | no disponible | Hugging Face |

La comparación directa con modelos de propósito general no es significativa: este checkpoint es un artefacto de investigación con un objetivo distinto (modelización condicionada por pensamientos) y sin evaluación en benchmarks estándar. Frente a Qwen3-4B-Base, la diferencia principal es el continued pretraining sobre stat.ML arXiv y la incorporación de tokens de nota.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado para instrucciones ni para uso conversacional.
- Sin evaluación en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que su rendimiento general es desconocido.
- Entrenado exclusivamente sobre texto LaTeX de arXiv stat.ML; el dominio y el registro son muy estrechos.
- Idiomas soportados no documentados; probablemente sesgado hacia inglés científico.
- Riesgo de alucinación no evaluado; el modelo puede generar LaTeX o notas plausibles pero incorrectas.
- Pesos exportados en fp32 sin casting: el repositorio ocupa 16,1 GB y no incluye cuantizaciones listas para usar.
- La ventana de contexto efectiva no está documentada; el entrenamiento usa chunks de 4.096 tokens.
- El formato de pensamiento `<|note|>...<|/note|>` es específico del experimento; no se garantiza su comportamiento fuera de ese esquema.
- Licencia apache-2.0 permite uso comercial, pero la falta de evaluación hace desaconsejable su despliegue en producción sin validación previa.
- El checkpoint corresponde al paso 1600 de un run concreto; no hay garantía de reproducibilidad exacta sin el entorno original (FSDP2, 8×H100, flash-attention-2).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-80M-sans-256.stride-1.suffix-conditional
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/og8u1dmm
