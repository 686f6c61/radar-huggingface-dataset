# ch2oma/qwen3-coder-next-reap128-uncensored

## Resumen

Qwen3-Coder-Next REAP-128 Uncensored es una variante podada, abliterada y destilada del modelo Qwen3-Coder-Next de Alibaba Qwen. El autor, ch2oma, parte del checkpoint original de aproximadamente 80B parametros totales con arquitectura MoE de 512 expertos por capa y aplica REAP (expert pruning) para retener solo 128 expertos por capa, reduciendo el total a unos 21.700 millones de parametros manteniendo los mismos ~3B parametros activos por token. Posteriormente elimina la direccion de rechazo (abliteration) y "cura" el dano con destilacion de logits desde el profesor de 80B.

El resultado es un modelo de generacion de codigo con contexto de 256K tokens, arquitectura hibrida Gated DeltaNet mas atencion cada cuarta capa, y licencia Apache 2.0. Es relevante porque demuestra que la poda agresiva de expertos (75% de reduccion) combinada con destilacion puede conservar buena parte de la capacidad de codigo del modelo original, permitiendo desplegarlo en hardware mucho mas modesto: desde GPUs de 8 GB con cuantizacion IQ2_XXS hasta 24 GB con IQ4_XS.

La ficha se basa exclusivamente en la model card y los metadatos publicados en Hugging Face. El modelo se distribuye en safetensors bf16 (41 GB) y dos cuantizaciones GGUF con matriz de importancia calculada sobre el profesor de 80B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet (linear attention) con atencion completa cada 4 capas; 48 capas, hidden 2048 |
| Parametros totales | 21.654.584.064 (~21,7B) |
| Parametros activos | ~3B por token (top-10 expertos + experto compartido) |
| Longitud de contexto | 256K tokens (probado hasta 32K) |
| Tipos de cuantizacion | bf16 (safetensors), GGUF IQ2_XXS (6,0 GB), GGUF IQ4_XS (11,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-Next emplea una arquitectura MoE con 48 capas, hidden size 2048 y 512 expertos enrutados por capa, combinando capas Gated DeltaNet (linear attention) con atencion completa cada cuatro capas. El proceso de creacion consta de tres fases. Primero, la poda REAP calcula la saliencia de cada experto como la media, sobre los tokens enrutados, del peso renormalizado del router multiplicado por la norma L2 de la salida del experto, medida sobre el checkpoint FP8 oficial con 1x H200. La calibracion usa 1.024 ventanas de 2.048 tokens (2,1M tokens) de codigo escrito por el profesor, decontaminado contra HumanEval y MBPP. Se conservan los 128 expertos mas salientes por capa, remapeando indices y recortando las filas del router; atencion, Gated DeltaNet, expertos compartidos, embeddings y lm_head quedan intactos. Los pesos Block-FP8 (128x128) se descomprimen a bf16.

Segundo, la abliteracion direccional calcula una direccion de rechazo por capa como la diferencia normalizada entre las medias de residuales del ultimo token en 100 prompts daninos (mlabonne/harmful_behaviors) y 100 inofensivos (mlabonne/harmless_alpaca), y la proyecta fuera de las 6.240 matrices que escriben al flujo residual (o_proj de atencion, out_proj de linear attention, down_proj del experto compartido y de los 128 expertos en cada capa). Tercero, la curacion por destilacion de logits desde el profesor de 80B usa perdida 0,7 x CE suave sobre el top-20 del profesor + 0,3 x CE dura, con QLoRA sobre el estudiante cuantizado en NF4 (r=32, alpha=64) en todas las proyecciones de atencion, DeltaNet y experto compartido, congelando expertos enrutados y router. Se hicieron dos rondas (1,5M y 4,5M tokens, 6M en total) en una RTX A5000. La abliteracion costo ~0,05 nats de acuerdo con el profesor y la curacion recupero mas de esa perdida.

## Capacidades

- Generacion de codigo en Python y otros lenguajes, con evaluacion especifica en HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento y resolucion de problemas de programacion autocontenidos.
- Soporte de tool calling: incluye parsers para vLLM (`qwen3coder_tool_parser_vllm.py`) y detector para SGLang (`qwen3_coder_detector_sgl.py`).
- Modelo no-thinking: no genera bloque de etiquetas think.
- Conversacional multi-turno con contexto largo (256K, probado hasta 32K).
- Capacidades multilingues: no disponible.
- Sin rechazos por abliteration (modelo uncensored).
- No incluye vision ni audio.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o proponer parches, con tool calling y parsers listos para vLLM y SGLang.
- Asistente de programacion en portatiles modestos: la cuantizacion IQ2_XXS (6 GB) corre en equipos de 16 GB de RAM con iGPU Intel Iris Xe a ~11,6 tok/s, permitiendo un copiloto local sin GPU dedicada.
- Despliegue en GPU de 24 GB: la cuantizacion IQ4_XS (11,7 GB) se descarga completamente en una RTX A5000 y alcanza ~98,5 tok/s, adecuada para servir a varios usuarios con Ollama o llama.cpp.
- Refactorizacion y explicacion de codigo con contexto largo: la ventana de 256K permite procesar repositorios o archivos extensos y responder sobre ellos en una sola pasada.
- Generacion de codigo sin restricciones de contenido: el modelo abliterado evita rechazos en tareas de seguridad, pentesting o analisis de malware donde un modelo alineado podria negarse.
- Fine-tuning posterior: los safetensors bf16 (41 GB) permiten ajuste fino adicional con transformers 4.57 o superior, por ejemplo para dominios especificos.
- Evaluacion e investigacion de poda MoE: el archivo `reap_keep.json` documenta los indices de expertos conservados, util para estudiar el impacto de REAP.

## Benchmarks y rendimiento

Evaluacion EvalPlus, greedy, maximo 1.536 tokens nuevos, prompt de script Python autocontenido en bloque markdown.

| Modelo | HumanEval | HumanEval+ | MBPP | MBPP+ |
|---|---|---|---|---|
| Qwen3-Coder-Next 80B FP8 (padre) | 92,7 | 87,2 | 91,8 | 76,7 |
| REAP-128 IQ2_XXS, antes de abliteration y curacion | 82,3 | 78,0 | 78,8 | 63,2 |
| v1 (1,5M tokens KD), IQ2_XXS, iGPU Iris Xe (Vulkan) | 84,1 | 78,0 | 79,6 | 64,6 |
| v1 (1,5M tokens KD), IQ4_XS | 93,3 | 89,0 | 87,3 | 71,4 |
| Este modelo (6M tokens KD), IQ2_XXS | 84,8 | 79,3 | 78,6 | 63,2 |
| Este modelo (6M tokens KD), IQ4_XS | 92,7 | 87,2 | 86,8 | 71,4 |

Velocidad de decodificacion en un solo flujo:

| Cuantizacion | Hardware | tok/s |
|---|---|---|
| IQ2_XXS | RTX A5000 24 GB (CUDA) | ~94 |
| IQ2_XXS | iGPU Intel Iris Xe, portatil 16 GB RAM (Vulkan) | ~11,6 |
| IQ4_XS | RTX A5000 24 GB (Ollama), descarga completa | ~98,5 |

## Requisitos de hardware

- VRAM estimada: IQ2_XXS ~6 GB, IQ4_XS ~11,7 GB, bf16 ~41 GB (mas overhead de activaciones y contexto).
- GPU recomendadas: RTX A5000 24 GB o superior para IQ4_XS con descarga completa; H200 para evaluacion del padre; cualquier GPU de 8 GB para IQ2_XXS.
- Cabe en GPU de consumo: si, IQ2_XXS en GPUs de 8 GB y IQ4_XS en GPUs de 16-24 GB; tambien en iGPU Intel Iris Xe con Vulkan.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -c 32768 --jinja`), Ollama (Modelfile incluido), transformers >= 4.57 con `flash-linear-attention` recomendado, vLLM y SGLang con los parsers incluidos.
- Latencia y throughput: ~94-98,5 tok/s en RTX A5000 con IQ2_XXS/IQ4_XS; ~11,6 tok/s en iGPU Intel Iris Xe con IQ2_XXS.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | HumanEval | Licencia |
|---|---|---|---|---|---|
| Este modelo (REAP-128) | ~21,7B | ~3B | 256K | 92,7 (IQ4_XS) | Apache 2.0 |
| Qwen3-Coder-Next 80B (padre) | ~80B | ~3B | 256K | 92,7 (FP8) | Apache 2.0 |
| REAP-128 sin abliteration ni curacion | ~21,7B | ~3B | 256K | 82,3 (IQ2_XXS) | Apache 2.0 |

La comparativa se limita a los datos publicados en la model card. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La poda REAP elimina el 75% de los expertos enrutados; la brecha frente al padre de 80B persiste en MBPP+ (71,4 frente a 76,7 con IQ4_XS).
- La abliteration elimina la direccion de rechazo, lo que puede aumentar la probabilidad de generar contenido danino o inapropiado; no es apto para aplicaciones que requieran moderacion integrada.
- Riesgo de alucinacion en codigo: como todo modelo generativo, puede producir APIs inexistentes o logica incorrecta; requiere validacion en produccion.
- Contexto probado solo hasta 32K pese a declarar 256K; el comportamiento mas alla de 32K no esta verificado en la model card.
- Idiomas soportados no disponibles; la evaluacion se centra en codigo, no en capacidades multilingues generales.
- La cabeza MTP no se incluye en los GGUF, lo que puede afectar a decodificacion especulativa en llama.cpp/Ollama.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado.
- El modelo es no-thinking; no genera cadenas de razonamiento explicitas.

## Enlaces

- Hugging Face: https://huggingface.co/ch2oma/qwen3-coder-next-reap128-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
