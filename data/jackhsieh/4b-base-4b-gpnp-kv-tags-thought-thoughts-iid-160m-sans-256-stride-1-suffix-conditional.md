# JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-160M-sans-256.stride-1.suffix-conditional

## Resumen

El modelo `4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-160M-sans-256.stride-1.suffix-conditional` es un checkpoint experimental de investigación desarrollado por el usuario JackHsieh, consistente en un ajuste por preentrenamiento continuado (continued pretraining) del modelo base Qwen3-4B-Base. Su propósito no es la conversación general, sino estudiar la inserción de "pensamientos" (notes) pregenerados al inicio de cada fragmento de documento durante el entrenamiento, una técnica que el autor etiqueta como "prestar" y que se enmarca en la línea de trabajo sobre chain-of-thought y representaciones latentes.

El modelo parte de Qwen3-4B-Base, un transformer denso de aproximadamente 4.022 millones de parámetros, y se entrena sobre un corpus de LaTeX de arXiv de la categoría stat.ML. La particularidad técnica es que, antes de cada fragmento de 8 tokens del documento, se antepone una nota estructurada con las etiquetas `<|note|>` y `<|/note|>` que contiene una predicción sobre los siguientes tokens, generada por un modelo auxiliar. El objetivo es que el modelo aprenda a condicionar su predicción en esa nota, explorando si el razonamiento explícito pregenerado mejora la modelización del lenguaje.

Se trata de un artefacto de investigación con 49 descargas y sin likes, no un modelo listo para producción. La ventana de contexto efectiva del entrenamiento es de 4096 tokens por documento, y la licencia es Apache 2.0. Su interés es fundamentalmente metodológico: sirve para reproducir y evaluar el paradigma de "thoughts" pregenerados en preentrenamiento continuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (ventana de entrenamiento por documento) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32, sin casting) |
| Idiomas soportados | no disponible (corpus de entrenamiento en LaTeX/inglés científico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (copia maestra fp32) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Base, un transformer denso de tipo decoder-only con atención estándar. Sobre esta base, el autor aplica preentrenamiento continuado con FSDP2 full-shard, pesos maestros en fp32 y cómputo en bf16, usando flash-attention-2 y 8 GPUs H100. Se añaden dos tokens especiales: `<|note|>` (id 151669) y `<|/note|>` (id 151670), inicializados con una distribución gaussiana diagonal e incluidos en el tokenizer del repositorio en ese orden.

El entrenamiento usa el dataset `JackHsieh/statML-arxiv-iid-160M-20M`, concretamente `train[:38656]` (38.656 documentos de 4096 tokens), con un 10% de replay de `JackHsieh/dclm-replay.seq-4096.tokens-32B` y reordenación del orden principal en cada época. Cada documento se divide en fragmentos de 8 tokens con stride 1, y a cada fragmento no inicial se le antepone una nota con el formato `<|note|>\nKEY:{los 8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>`, donde la nota es una predicción sobre los siguientes 8 tokens generada por un Qwen3-4B en modo thinking off con prompt `general-paragraph-nothink-prefill`. La longitud máxima de pensamiento es 576 tokens. La optimización emplea AdamW con lr 1e-5, betas 0.9/0.95, epsilon 1e-8, weight decay 0.01, schedule coseno con 5% de warmup hasta 0, grad clip 1.0, batch de 32 documentos, 2 épocas (2.686 pasos) y semilla 0. La evaluación se realiza sobre una rejilla de test iid con stride 32 (r_val = 15/512).

## Capacidades

- Modelización de lenguaje sobre texto científico en LaTeX (stat.ML de arXiv), su dominio de entrenamiento.
- Condicionamiento de la predicción en notas pregeneradas insertadas con las etiquetas note.
- Generación de texto autoregresiva estándar, heredada de Qwen3-4B-Base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso nativo.
- Capacidades multilingües no documentadas; el corpus es fundamentalmente inglés científico.
- No se documenta modo thinking, visión ni audio en este checkpoint.
- Tokenizer ampliado con los tokens `<|note|>` y `<|/note|>`.

## Casos de uso

- Investigación sobre chain-of-thought en preentrenamiento: permite reproducir el experimento de insertar notas pregeneradas antes de cada fragmento y medir su efecto en la perplejidad sobre stat.ML.
- Evaluación de representaciones latentes: sirve como sujeto de prueba para estudiar si el modelo internaliza las notas o las ignora, comparando con el Qwen3-4B-Base original.
- Generación asistida de LaTeX científico: puede completar fragmentos de artículos de estadística y machine learning, aunque su calidad fuera de dominio no está validada.
- Base para RL posterior: el autor reserva `train[38656:38912]` como conjunto retenido, pensado explícitamente para hacer RL contra este modelo.
- Estudio de tokenizers ampliados: útil para analizar cómo afecta la adición de tokens especiales con inicialización gaussiana al comportamiento del modelo.
- Reproducibilidad de pipelines de continued pretraining: el repositorio incluye `checkpoint_meta.json` y el script de conversión `prestar/cpt/tools/convert_cpt_checkpoint.py to-hf`, lo que facilita replicar el flujo FSDP2 a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en bf16: alrededor de 8-9 GB para pesos, más memoria de contexto.
- GPU recomendadas para entrenamiento: 8×H100 (configuración usada por el autor con FSDP2).
- GPU consumer: cabe en tarjetas con 16 GB o más en bf16 (RTX 4090, RTX 4080, A6000); en fp32 requiere al menos 24 GB.
- Opciones de despliegue: transformers estándar; vLLM, llama.cpp u Ollama no están documentados para este checkpoint y requerirían conversión y validación del tokenizer ampliado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (JackHsieh) | 4.022 M | 4096 | Continued pretraining con notas pregeneradas sobre stat.ML | apache-2.0 | Hugging Face, 49 descargas |
| Qwen/Qwen3-4B-Base | ~4.000 M | no disponible en la informacion | Preentrenamiento general de Qwen3 | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B | ~4.000 M | no disponible en la informacion | Post-entrenamiento con thinking mode | apache-2.0 | Hugging Face, ampliamente usado |

La comparación con otros modelos de la misma categoría (por ejemplo, Llama-3.2-3B o Gemma-2-2B) no está disponible en la información proporcionada; además, este checkpoint no es directamente comparable en rendimiento general porque su entrenamiento se limita a un dominio científico concreto.

## Limitaciones y advertencias

- Modelo de investigación sin evaluación de benchmarks publicada; no se recomienda para producción.
- Entrenado únicamente sobre stat.ML de arXiv; el rendimiento fuera de ese dominio es incierto y probablemente degradado respecto al Qwen3-4B-Base original.
- Riesgo elevado de alucinación en usos conversacionales, ya que no ha recibido alineación ni RLHF.
- Sesgos no evaluados: el corpus científico puede arrastrar sesgos de estilo y terminología académica.
- El tokenizer incluye tokens especiales nuevos; herramientas que no los reconozcan pueden fallar al cargar el modelo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación hace desaconsejable ese uso sin validación previa.
- Ventana de contexto de 4096 tokens, inferior a la de muchos modelos actuales; no apta para documentos largos sin truncado.
- Idiomas soportados no documentados; el uso en castellano no está validado.
- El checkpoint se exportó como copia maestra fp32 sin casting, lo que aumenta el tamaño del repositorio (16,1 GB) y los requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-160M-sans-256.stride-1.suffix-conditional
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/241vaokz
