# algorithms-learning/Alcyon-1

## Resumen

Alcyon-1 es un modelo de lenguaje base de 111,9 millones de parámetros desarrollado por algorithms-learning, entrenado desde cero sobre una arquitectura híbrida personalizada que combina bloques Mamba (SSM) con bloques Transformer con atención GQA y SwiGLU. Está orientado principalmente al ruso, con inglés como idioma auxiliar, y emplea un tokenizador propio Byte-Level BPE de 32.768 tokens denominado A/L-fast-light-0.1.

La relevancia del modelo radica en su enfoque experimental: ha sido entrenado íntegramente en una única GPU de consumo (NVIDIA GTX 1070, FP32, gradient checkpointing) durante 5 días y 5 horas, lo que lo convierte en una referencia reproducible para investigación en modelos compactos de baja huella de cómputo. Su ventana de contexto es de 1024 tokens y el modelo se distribuye con licencia Apache-2.0.

No es un modelo instruido ni alineado: es un base model orientado a generación y continuación de texto, sin capacidades de tool calling, agentes ni modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba + Attention (14 capas: 9 MambaBlock, 2 TransformerBlock, 2 ParallelMergeAttnBlock, 1 TransformerBlockBig), decoder-only causal |
| Parametros totales | 111.905.280 (111,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ruso (principal), inglés (auxiliar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,3 GB) |

## Arquitectura y entrenamiento

La red tiene 14 capas con un diseño híbrido: 9 bloques Mamba de complejidad lineal, 2 bloques Transformer con GQA (16 cabezas query, 4 cabezas KV, `head_dim=64`) y SwiGLU con `mult=4`, 2 bloques `ParallelMergeAttnBlock` (capas 5 y 11) que ejecutan en paralelo una rama GQA y una rama Mamba y las fusionan mediante Cross-GQA con máscara causal y SwiGLU `mult=6`, y 1 bloque `TransformerBlockBig` (capa 8) con MLP expandido SwiGLU `mult=6`. Aplica weight tying entre `lm_head` y el embedding de tokens, lo que ahorra aproximadamente 25 M de parámetros. El tokenizador es Byte-Level BPE sin token `[UNK]`, con normalización desactivada y tokens especiales `[PAD]`, `[SEP]`, `[CLS]`, `[UNK]`, `[MASK]`.

El entrenamiento se realizó desde cero en una GTX 1070 en FP32 con gradient checkpointing durante 5 días y 5 horas en tres fases: una etapa inicial con 400 MB de texto de `danasone/taiga_proza`, y posteriormente una época completa sobre `MarkProMaster229/OpenData` (construido a partir de FineWeb e `IlyaGusev/ficbook`). El train loss final se sitúa entre 2,8 y 3,0. No se documenta uso de RLHF, DPO ni instrucción supervisada.

## Capacidades

- Generación y continuación de texto causal en ruso e inglés.
- Modelado de lenguaje base (completado de prompts), sin formato conversacional ni plantilla de chat.
- Código: el tokenizador preserva estructura y puntuación, y los tags del modelo incluyen la categoría `code`.
- Manejo de texto Unicode sin token `[UNK]` gracias al tokenizador Byte-Level BPE.
- Eficiencia de tokenización en ruso: fertilidad ~2,06–2,08 en textos IT frente a 2,91 de Mistral-7B con el mismo tamaño de vocabulario.
- No dispone de tool calling, function calling, soporte de agentes, multi-step reasoning, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación reproducible sobre arquitecturas híbridas SSM + Attention: el modelo permite estudiar el comportamiento de bloques Mamba intercalados con Cross-GQA en un presupuesto de cómputo de una sola GPU de consumo.
- Experimentos de fine-tuning con LoRA en entornos con recursos limitados: con 111,9 M de parámetros y pesos safetensors de 1,3 GB, es viable adaptarlo en GPUs de gama media para tareas específicas de dominio.
- Evaluación comparativa de tokenizadores: al publicar métricas BPB independientes del vocabulario, sirve como referencia para medir decisiones de diseño del tokenizador en ruso.
- Completado de texto en aplicaciones de dominio ruso con presupuesto de latencia bajo, como autocompletado de párrafos o generación de continuaciones cortas en herramientas editoriales.
- Generación de texto en pipelines de investigación sobre modelos pequeños de bajo consumo, donde 1024 tokens de contexto sean suficientes.
- Base para estudios de weight tying y asignación de presupuesto de parámetros en modelos compactos de ~100 M.

## Benchmarks y rendimiento

Métrica: Bits Per Byte (BPB, menor es mejor), evaluada con ventana deslizante 1024/512 tokens. Datasets: `Salesforce/wikitext` (Wiki EN), `atBuba/ruwiki-dataset` (Wiki RU) e `IlyaGusev/gazeta` (Gazeta RU, held-out).

| Modelo | Params (M) | BPB EN | BPB Wiki RU | BPB Gazeta RU |
|---|---:|---:|---:|---:|
| Alcyon-1 | 111,9 | 1,7427 | 0,6603 | 0,5497 |
| Mossez-100M-Base | 100,1 | 1,2032 | 0,5694 | 0,5187 |
| RuGPT3-small (125M) | 125,2 | 1,1457 | 0,5383 | 0,4665 |
| goldfish-rus-124M | 124,8 | 2,7438 | 0,8389 | 0,7172 |
| Clornet-150m | 151,0 | 1,8376 | 0,6578 | 0,5249 |
| RuGPT3-medium (356M) | 355,9 | 1,0138 | 0,4819 | 0,4217 |
| RuGPT3-large (760M) | 760,3 | 0,9608 | 0,4626 | 0,4063 |
| Pythia-70M | 70,4 | 1,1385 | 1,1503 | 1,0243 |
| Pythia-160M | 162,3 | 0,9938 | 1,0500 | 0,9204 |
| GPT-2 (124M) | 124,4 | 0,9857 | 1,6888 | 1,7097 |
| SmolLM-135M | 134,5 | 0,9320 | 1,1208 | 1,1006 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Train loss final: ~2,8–3,0.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: los pesos ocupan ~450 MB (111,9 M × 4 bytes); en BF16/FP16 se reduce a ~224 MB. Con estado de Mamba y KV cache para 1024 tokens, el requisito real es de menos de 1 GB adicional.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA compatible con `mamba_ssm`; el propio autor entrenó en una GTX 1070 (usando una build específica de Mamba-ssm).
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA moderna (RTX 3060 en adelante y modelos anteriores con CUDA).
- Opciones de despliegue: PyTorch + `transformers` + `mamba_ssm` + `huggingface_hub`; el repo incluye `run_inference.py` para descarga e inferencia automática. No se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni formato GGUF.
- Latencia y throughput: no disponibles. El autor indica que la ejecución en CPU requiere editar `mambaMain.py`.

## Comparativa con modelos similares

| Modelo | Params (M) | Contexto | BPB Wiki RU | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Alcyon-1 | 111,9 | 1024 | 0,6603 | Apache-2.0 | Hugging Face |
| Mossez-100M-Base | 100,1 | no disponible | 0,5694 | no disponible | Hugging Face |
| RuGPT3-small | 125,2 | 2048 (según tag de modelo GPT-2; no verificado en esta ficha) | 0,5383 | no disponible | Hugging Face |
| SmolLM-135M | 134,5 | no disponible | 1,1208 | no disponible | Hugging Face |

Frente a los modelos rusos comparables de tamaño similar (Mossez-100M-Base, RuGPT3-small), Alcyon-1 obtiene peores BPB en Wiki RU y Gazeta RU, y también peor BPB EN que SmolLM-135M y GPT-2; no obstante, supera con holgura a goldfish-rus-124M y a Pythia-70M/160M en ruso.

## Limitaciones y advertencias

- Es un modelo base: no está alineado, no sigue instrucciones y no debe usarse directamente como asistente conversacional.
- Ventana de contexto muy corta (1024 tokens), insuficiente para tareas que requieran documentos largos o memoria conversacional extensa.
- BPB medido peor que modelos rusos de tamaño comparable (Mossez-100M-Base, RuGPT3-small, RuGPT3-medium), por lo que la calidad lingüística general no es competitiva.
- Riesgo de alucinación y de generar texto incoherente en dominios fuera del corpus de entrenamiento (FineWeb, ficbook, taiga_proza).
- Idioma principal ruso; el inglés es auxiliar y el soporte multilingüe no está documentado.
- Requiere compilar `mamba_ssm` con CUDA; no hay conversión documentada a GGUF para llama.cpp ni soporte en vLLM/Ollama/TGI.
- El código de arquitectura es personalizado (`mambaMain.py`) y los pesos dependen de código propio en el repo; compatible con la práctica del hub.
- Licencia Apache-2.0 permite uso comercial, pero no hay evaluación de seguridad, sesgos ni evaluación de moderación documentada.
- Modelo experimental y de investigación; el repo registra 0 descargas y 1 like en la fecha de consulta.
- No hay datos publicados sobre cuantización, sesgos o rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithms-learning/Alcyon-1
- Dataset MarkProMaster229/OpenData: https://huggingface.co/datasets/MarkProMaster229/OpenData
- Dataset IlyaGusev/ficbook: https://huggingface.co/datasets/IlyaGusev/ficbook
- Dataset danasone/taiga_proza: https://huggingface.co/datasets/danasone/taiga_proza
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Build de Mamba-ssm mencionada por el autor: https://github.com/hhhhpaaa/Mamba-ssm
- Mossez-100M-Base: https://huggingface.co/mossez-systems/Mossez-100M-Base
- RuGPT3-small: https://huggingface.co/ai-forever/rugpt3small_based_on_gpt2
- RuGPT3-medium: https://huggingface.co/ai-forever/rugpt3medium_based_on_gpt2
- RuGPT3-large: https://huggingface.co/ai-forever/rugpt3large_based_on_gpt2
- goldfish-rus-124M: https://huggingface.co/goldfish-models/rus_cyrl_100mb
- Clornet-150m: https://huggingface.co/Toondra/Clornet-150m
- Pythia-70M: https://huggingface.co/EleutherAI/pythia-70m
- Pythia-160M: https://huggingface.co/EleutherAI/pythia-160m
- GPT-2: https://huggingface.co/gpt2
- SmolLM-135M: https://huggingface.co/HuggingFaceTB/SmolLM-135M
