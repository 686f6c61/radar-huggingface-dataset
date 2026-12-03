# ch2oma/qwen3-coder-next-reap128-uncensored

## Resumen

Qwen3-Coder-Next REAP-128 Uncensored es una variante podada y modificada del modelo Qwen3-Coder-Next (80B-A3B) de Alibaba Qwen, publicada por el usuario ch2oma en Hugging Face. El autor aplica tres transformaciones secuenciales sobre el checkpoint original: poda de expertos mediante REAP (reduciendo de 512 a 128 expertos enrutados por capa, un 75% menos), abliteración de la dirección de rechazo y un proceso de "curado" mediante destilación de logits desde el modelo profesor de 80B. El resultado es un modelo de aproximadamente 21.700 millones de parámetros totales con unos 3.000 millones activos por token, manteniendo la arquitectura híbrida del original.

La relevancia de esta ficha radica en que demuestra una técnica de compresión agresiva sobre un MoE de gran tamaño: se pasa de ~80B a ~21,7B de parámetros totales conservando los parámetros activos (~3B), lo que permite ejecutar el modelo en hardware de consumo (GPU de 16-24 GB e incluso iGPU Intel Iris Xe con cuantización IQ2_XXS). El modelo conserva la ventana de contexto de 256K tokens del original (probada hasta 32K según la model card) y está orientado a generación de código.

Se distribuye en safetensors bf16 (~41 GB) y en cuantizaciones GGUF (IQ2_XXS de 6,0 GB e IQ4_XS de 11,7 GB) generadas con importance matrix calculada sobre el modelo padre. La licencia es Apache 2.0. Es un modelo no-thinking (sin bloque de razonamiento explícito) e incluye parsers de tool calling para vLLM y SGLang.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + atención cada 4 capas; 48 capas, hidden 2048 |
| Parámetros totales | 21.654.584.064 (~21,7B) |
| Parámetros activos | ~3B por token (top-10 + experto compartido) |
| Longitud de contexto | 256K (probado hasta 32K según la model card) |
| Tipos de cuantización | bf16 (safetensors), GGUF IQ2_XXS, GGUF IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Coder-Next, un MoE con 48 capas, dimensión oculta 2048 y una arquitectura híbrida que combina capas Gated DeltaNet con capas de atención cada cuatro capas. El proceso de construcción consta de tres fases documentadas por el autor. Primero, la poda REAP: se calcula la saliencia de cada experto como la media, sobre los tokens enrutados, del peso de router top-k renormalizado multiplicado por la norma L2 de la salida del experto, medida sobre el checkpoint FP8 oficial con 1× H200. La calibración usa 1.024 ventanas de 2.048 tokens (2,1M tokens) de código escrito por el profesor, decontaminado contra HumanEval y MBPP. Se conservan los 128 expertos más salientes por capa, se remapean los índices y se recortan las filas del router; atención, Gated DeltaNet, expertos compartidos, embeddings y lm_head quedan intactos. Los pesos Block-FP8 se deconvierten a bf16.

Segundo, la abliteración direccional: se calcula una dirección de rechazo por capa como la normalización de la diferencia de medias de residuales del último token entre 100 prompts dañinos (mlabonne/harmful_behaviors) y 100 inofensivos (mlabonne/harmless_alpaca), y se proyecta fuera de 6.240 matrices que escriben al stream residual (o_proj de atención, out_proj de atención lineal, down_proj del experto compartido y de los 128 expertos por capa en las 48 capas), con peso 1.0.

Tercero, el curado por destilación de logits desde el profesor de 80B: se entrena con QLoRA sobre el estudiante cuantizado en NF4 (r=32, α=64) en todas las proyecciones de atención, atención lineal y experto compartido, congelando expertos enrutados y router. La pérdida combina 0,7 × cross-entropy suave frente al top-20 renormalizado del profesor más 0,3 × cross-entropy dura del siguiente token. Se realizaron dos rondas (1,5M y 4,5M tokens nuevos, 6M en total), cada una fusionada en bf16 antes de la siguiente. La model card reporta que la abliteración costó ~0,05 nats de acuerdo con el profesor y que el curado recuperó más que esa pérdida.

## Capacidades

- Generación de código en Python y otros lenguajes, evaluada con EvalPlus (HumanEval, HumanEval+, MBPP, MBPP+).
- Generación de texto conversacional y finalización de código.
- Soporte de tool calling / function calling, con parsers incluidos para vLLM (`qwen3coder_tool_parser_vllm.py`) y SGLang (`qwen3_coder_detector_sgl.py`).
- Modelo no-thinking: no genera bloque de razonamiento explícito (sin etiquetas think).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin capacidades de visión ni audio documentadas.
- Modelo "uncensored": la dirección de rechazo ha sido ablacionada, por lo que no aplica rechazos aprendidos por alineamiento.

## Casos de uso

- Asistente de código en local para desarrolladores: con la cuantización IQ4_XS (11,7 GB) cabe en GPU de 16-24 GB y ofrece HumanEval de 92,7, lo que permite autocompletado y generación de funciones en un portátil o estación de trabajo sin depender de la nube.
- Generación de código en producción con tool calling: los parsers para vLLM y SGLang permiten integrar el modelo en pipelines de agentes que invocan herramientas, ejecutan tests o consultan APIs.
- Despliegue en hardware de gama baja: la variante IQ2_XXS (6,0 GB) se ejecuta en portátiles de 16 GB de RAM con iGPU Intel Iris Xe vía Vulkan de llama.cpp, a ~11,6 tok/s, útil para entornos sin GPU dedicada.
- Procesamiento de repositorios con contexto largo: la ventana de 256K tokens (probada hasta 32K) permite analizar archivos o módulos extensos en una sola pasada para tareas de revisión o refactorización.
- Experimentación en investigación sobre poda de MoE: el repositorio incluye `reap_keep.json` con los índices de expertos conservados por capa, lo que facilita reproducir o estudiar el efecto de la poda.
- Fine-tuning posterior: los safetensors bf16 (41 GB) permiten continuar el entrenamiento o generar cuantizaciones propias partiendo del modelo podado y curado.
- Evaluación de técnicas de abliteración: sirve como caso de estudio de cómo la abliteración afecta al acuerdo con el profesor y cómo el curado por destilación lo recupera.

## Benchmarks y rendimiento

Evaluación con EvalPlus, decodificación greedy, máximo 1.536 tokens nuevos, prompt de script Python autocontenido en bloque markdown.

| Modelo | HumanEval | HumanEval+ | MBPP | MBPP+ |
|---|---|---|---|---|
| Qwen3-Coder-Next 80B FP8 (padre) | 92,7 | 87,2 | 91,8 | 76,7 |
| REAP-128 IQ2_XXS, antes de abliteración y curado | 82,3 | 78,0 | 78,8 | 63,2 |
| v1 (1,5M tokens KD), IQ2_XXS, iGPU Iris Xe (Vulkan) | 84,1 | 78,0 | 79,6 | 64,6 |
| v1 (1,5M tokens KD), IQ4_XS | 93,3 | 89,0 | 87,3 | 71,4 |
| Este modelo (6M tokens KD), IQ2_XXS | 84,8 | 79,3 | 78,6 | 63,2 |
| Este modelo (6M tokens KD), IQ4_XS | 92,7 | 87,2 | 86,8 | 71,4 |

Velocidad de decodificación en un solo stream:

| Cuantización | Hardware | tok/s |
|---|---|---|
| IQ2_XXS | RTX A5000 24 GB (CUDA) | ~94 |
| IQ2_XXS | iGPU Intel Iris Xe, portátil 16 GB RAM (Vulkan) | ~11,6 |
| IQ4_XS | RTX A5000 24 GB (Ollama), totalmente descargado en GPU | ~98,5 |

## Requisitos de hardware

- Safetensors bf16: ~41 GB de pesos; requiere GPU de 48 GB o más (A100 80 GB, H100, o varias GPU) para inferencia completa en bf16.
- GGUF IQ4_XS: 11,7 GB; cabe en GPU de 16-24 GB (RTX 4080/4090, A5000) con descarga total; ~98,5 tok/s en RTX A5000.
- GGUF IQ2_XXS: 6,0 GB; cabe en GPU de 8 GB, portátiles de 16 GB de RAM con iGPU Intel Iris Xe o AMD vía Vulkan; ~11,6 tok/s en Iris Xe y ~94 tok/s en RTX A5000.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -c 32768 --jinja`), Ollama (Modelfile incluido), transformers ≥ 4.57 (recomendado `flash-linear-attention`), y parsers para vLLM y SGLang.
- La cabeza MTP no está incluida en los GGUF.
- Latencia y throughput: los valores de tok/s anteriores corresponden a decodificación en un solo stream; no se documentan cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | HumanEval | Licencia |
|---|---|---|---|---|---|
| Este modelo (REAP-128) | ~21,7B | ~3B | 256K | 84,8 (IQ2_XXS) / 92,7 (IQ4_XS) | Apache 2.0 |
| Qwen3-Coder-Next (padre) | ~80B | ~3B | 256K | 92,7 | Apache 2.0 |
| REAP-128 sin abliterar ni curar | ~21,7B | ~3B | 256K | 82,3 (IQ2_XXS) | Apache 2.0 |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (MoE podados o modelos de código de ~20B) para ampliar la comparativa.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteración elimina la dirección de rechazo, por lo que puede generar contenido dañino o inapropiado sin las salvaguardas del modelo original; no es apto para aplicaciones orientadas al público sin moderación externa.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar APIs, funciones o resultados; la poda de expertos agrava la pérdida de capacidades frente al padre (HumanEval cae de 92,7 a 84,8 en IQ2_XXS).
- La cuantización IQ2_XXS degrada notablemente el rendimiento en MBPP (78,6 frente a 91,8 del padre); para uso en producción se recomienda IQ4_XS o bf16.
- Idiomas soportados no documentados; el entrenamiento y la calibración se centran en código, lo que puede limitar el rendimiento en otros dominios.
- Contexto: aunque se declaran 256K tokens, la model card indica que solo se ha probado hasta 32K; no hay garantías más allá de esa longitud.
- La cabeza MTP no está en los GGUF, lo que puede afectar a técnicas de decodificación especulativa.
- Licencia Apache 2.0 permite uso comercial, pero el carácter uncensored traslada al desplegador la responsabilidad legal y ética del contenido generado.
- El modelo es no-thinking; no dispone de modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/ch2oma/qwen3-coder-next-reap128-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- No se han encontrado en la búsqueda web otros enlaces relevantes (papers, blogs, repos o demos) asociados a este modelo.
