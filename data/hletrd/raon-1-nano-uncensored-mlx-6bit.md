# hletrd/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX de Raon-1-nano-Uncensored, a su vez un finetune "abliterated" (sin las capas de rechazo) del modelo base KRAFTON/Raon-1-nano, publicado por el usuario hletrd. El objetivo es ofrecer una version sin censura del modelo base ejecutable en Apple Silicon mediante `mlx-lm`, integrable en un flujo de trabajo local con Python moderno.

A diferencia del checkpoint BF16 completo, esta variante elimina el bloque MTP (multi-token prediction) y aplica cuantizacion de 6 bits con `mlx`, lo que reduce el peso del repositorio a unos 2,7 GB. El modelo es multilingue coreano-ingles y esta pensado para generacion de texto conversacional.

El modelo esta publicado bajo licencia Apache 2.0 y presenta una degradacion muy pequena frente a los pesos BF16 del autor, con una tasa de rechazo cercana a cero en benchmarks de seguridad (HarmBench-200: 0,5 %; Alpaca-100: 0,0 %) y una caida de apenas 0,04 puntos en MMLU frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (cuantizacion MLX 6-bit del modelo base Raon-1-nano; sin bloque MTP) |
| Parametros totales | No disponible (el conteo de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible en la model card (la evaluacion de lm-eval-harness usa `max_len=8192`, no confundir con contexto maximo) |
| Tipos de cuantizacion | 6 bits (MLX); existe version BF16 completa en otro repositorio del mismo autor |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (cuantizado en 6 bits) |

## Arquitectura y entrenamiento

El modelo deriva de KRAFTON/Raon-1-nano y ha sido modificado mediante una tecnica de "abliteration" para eliminar las capas que inducen rechazo en las respuestas. Posteriormente se cuantizo con `mlx` en 6 bits para su uso en Apple Silicon, eliminando el bloque MTP (multi-token prediction) del checkpoint original. El autor publica ademas los pesos BF16 sin cuantizar en `hletrd/Raon-1-nano-Uncensored`.

No se detallan en la model card los datos exactos de preentrenamiento del modelo base original (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni la metodologia exacta de abliteration aplicada por hletrd. Las evaluaciones del finetune se realizaron con `lm-evaluation-harness` (transformers, decodificacion greedy, modo pensamiento desactivado, `max_len=8192`) comparando los checkpoints BF16 base y sin censura.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y resolucion de problemas matematicos (evaluado en GSM8K).
- Comprension lectora y conocimiento factual (MMLU, ARC-Challenge, HellaSwag).
- Seguimiento de instrucciones (IFEval).
- Modo pensamiento ("thinking") configurable mediante `--chat-template-config '{"enable_thinking": false}'`.
- Generacion de respuestas sin filtro de rechazo en prompts que normalmente dispararian censura (tasa de rechazo 0,0 % en Alpaca-100 y 0,5 % en HarmBench-200).
- Integracion en agentes mediante prompt para agentes de programacion, usando `mlx-lm` como libreria.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo se ejecuta en `mlx-lm` con ~2,7 GB de pesos, lo que permite mantener conversaciones privadas en Mac con GPU integrada sin depender de la nube, en coreano o ingles.
- Investigacion sobre seguridad y alineamiento: la tasa de rechazo del 0,5 % en HarmBench-200 y 0,0 % en Alpaca-100 lo convierte en un punto de comparacion util para estudiar el efecto de la abliteration frente al modelo base.
- Evaluacion de cuantizacion: el autor publica curvas de KL y top-1, por lo que el modelo sirve como caso de estudio reproducible para medir el impacto de la cuantizacion MLX 6-bit frente al BF16 de referencia.
- Generacion de codigo y tareas tecnicas en local: al soportar GSM8K y seguimiento de instrucciones con calidad cercana al base (delta de -0,04 pp en MMLU), puede usarse en pipelines personales de automatizacion de tareas en Mac.
- Prototipado agente: con el prompt de arranque rapido para agentes descrito en la model card, puede incorporarse a flujos de programacion asistida usando `mlx-lm`.
- Aplicaciones conversacionales en coreano: el modelo cubre coreano e ingles, por lo que es adecuado para interfaces de chat en coreano que requieran desplegarse localmente sin servidores.

## Benchmarks y rendimiento

Resultados de capacidad frente al modelo base (evaluados sobre checkpoints BF16, `transformers`, greedy, modo pensamiento desactivado, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

Resultados de fidelidad de la cuantizacion MLX 6-bit frente al BF16 original (KL y top-1), junto con tasas de rechazo (pensamiento desactivado):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | HarmBench-200 / Alpaca-100 |
|---|---:|---|---|---|---:|
| MLX 6-bit | 2,69 GB | 0,009804 / 93,67 % | 0,021895 / 93,00 % | 0,010994 / 93,75 % | 0,5 % / 0,0 % |

## Requisitos de hardware

- Tamano de repositorio: 2,7 GB (pesos cuantizados en 6 bits); la model card indica un tamano de cuantizacion de 2,69 GB.
- La carga de 2,69 GB de pesos en 6 bits cabe en Apple Silicon con GPU unificada de 8 GB o superior, dejando margen para el contexto, segun el tamano real del modelo base (no publicado).
- Requiere Apple Silicon (MLX no soporta CUDA); no se especifican GPU NVIDIA compatibles porque el formato es MLX.
- Despliegue: `mlx-lm` version 0.32.2 sobre `mlx` 0.32.4 y `transformers` 5.20.2. No se ha indicado soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Formato / libreria |
|---|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored-MLX-6bit | No disponible | No disponible (evaluado a 8192) | MMLU 59,99 %, GSM8K strict 54,13 % | Apache 2.0 | MLX safetensors 6-bit |
| KRAFTON/Raon-1-nano (base) | No disponible | No disponible | MMLU 60,03 %, GSM8K strict 54,66 % | No disponible | No disponible |
| hletrd/Raon-1-nano-Uncensored (BF16) | No disponible | No disponible | Mismos resultados de capacidad del checkpont uncensored | Apache 2.0 | BF16 (repositorio del autor) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada (por ejemplo, otras versiones abliteradas de modelos coreano-ingles del mismo tamano).

## Limitaciones y advertencias

- Al ser un modelo "abliterated", el filtro de rechazo se ha suprimido; puede generar contenido sensible, ofensivo o inapropiado sin advertencia. No recomendado para produccion sin moderacion externa.
- Riesgo de alucinacion no medido en la model card; como cualquier modelo del tamano de un "nano", la precision factual en tareas abiertas es limitada.
- Idiomas limitados a coreano e ingles; el rendimiento en espanol u otros idiomas no esta documentado.
- La longitud de contexto real no se indica; solo se conoce que la evaluacion se hizo con `max_len=8192`.
- La cuantizacion MLX 6-bit y la eliminacion del bloque MTP implican una perdida de fidelidad frente al BF16 (KL de 0,0098-0,0219 según el conjunto de evaluacion), aceptable pero no nula.
- Solo ejecutable en Apple Silicon con `mlx-lm`; no hay port oficial a CUDA, GGUF ni servidores como vLLM.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre los pesos derivados; conviene revisar `NOTICE` y `LICENSES/` del repositorio.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Version BF16 sin censura: https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- Tabla de benchmarks completa: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Imagen KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-kl-dark.png
- Imagen top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-top1-dark.png
