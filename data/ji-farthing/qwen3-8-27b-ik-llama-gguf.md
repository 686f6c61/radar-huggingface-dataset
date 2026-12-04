# ji-farthing/Qwen3.8-27B-ik-llama-GGUF

## Resumen

Qwen3.8-27B-ik-llama-GGUF es una colección de cuantizaciones GGUF del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario ji-farthing y orientada específicamente al runtime ik_llama.cpp. El modelo base es un vision-language model de aproximadamente 27.320 millones de parámetros, pero estas conversiones conservan únicamente la torre de texto y el bloque MTP (multi-token prediction), por lo que no procesan imágenes ni vídeo. La relevancia de esta ficha radica en que ofrece pesos cuantizados con una importance matrix calibrada deliberadamente para cargas de trabajo de código agéntico, en lugar de texto general.

El autor publica cuatro variantes (IQ4_KS, IQ3_KT, IQ3_XXS y NVFP4-FP8) más la matriz de importancia utilizada. Las tres primeras se generan con imatrix propia sobre un corpus de 151.552 tokens con predominio de inglés técnico y código (75% combinado), mientras que la variante NVFP4-FP8 es una conversión directa del checkpoint cuantizado de NVIDIA, sin recuantizar. Todas las variantes incluyen el bloque NextN MTP, lo que permite decodificación especulativa sin modelo draft separado.

La licencia es Apache 2.0 y el pipeline declarado es text-generation. El repositorio ocupa 111,8 GB en total y acumula 4.490 descargas, lo que indica un uso real dentro de la comunidad de ik_llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque MTP (NextN); el modelo base es vision-language, estas conversiones solo incluyen la torre de texto |
| Parametros totales | 27.320.697.856 (27,32 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_KS, IQ3_KT, IQ3_XXS, NVFP4 + FP8 |
| Idiomas soportados | no disponible (la imatrix incluye inglés y chino, pero no se declara lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer con 64 capas y un bloque NextN de predicción multi-token, según se deduce de la descripción de la calibración ("64 transformer layers, 496 tensors"). La model card del conversor no detalla la composición del dataset de preentrenamiento ni si hubo RLHF o DPO; esa información correspondería a la model card original de Qwen, no incluida aquí. La innovación destacable de estas conversiones es el uso de una importance matrix específica para el dominio de destino: 296 chunks de 512 tokens (151.552 tokens) con 45% de inglés agéntico y técnico, 30% de código, 15% de prosa inglesa y 10% de prosa china. La calibración cubre las 496 matrices de las 64 capas, pero no el cabezal draft NextN, que por eso se mantiene en q5_K en los ficheros IQ3 para evitar degradación impredecible de la tasa de aceptación.

La variante NVFP4-FP8 no usa esa imatrix: es una conversión del checkpoint de NVIDIA en la revisión `482ca0f`, preservando sus escalas calibradas. Las proyecciones FFN gate, up y down y el output head van en NVFP4_KS (193 tensores); atención y proyecciones SSM en F8_E4M3_KS (208 tensores); embeddings, `ssm_alpha`, `ssm_beta` y bloque MTP en BF16. La presencia de tensores SSM sugiere componentes de estado en el modelo base, aunque la model card no lo detalla.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation, tag conversational).
- Razonamiento y código: la imatrix está calibrada para cargas agénticas y de programación, lo que favorece la calidad en esos dominios frente a texto general.
- Decodificación especulativa nativa mediante el bloque NextN MTP, sin necesidad de modelo draft separado.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: la imatrix incluye un 10% de chino para preservar activaciones del modelo, pero no se declara una lista oficial de idiomas.
- Sin visión: la torre visual no está convertida; estas variantes no procesan imágenes ni vídeo.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible, aunque la calibración "agentic" apunta a ese uso.

## Casos de uso

- Asistencia de código en local: las variantes IQ4_KS (13,91 GiB) e IQ3_KT (10,89 GiB) permiten ejecutar un modelo de 27B en GPUs de consumo con 16-24 GB de VRAM, adecuado para autocompletado y refactorización en entornos sin conexión.
- Pipelines agénticos de programación: el bloque MTP permite decodificación especulativa con un 88,9% de borradores aceptados (medido en NVFP4-FP8), lo que acelera bucles de agente con múltiples pasos.
- Despliegue en servidores con llama-server: la compatibilidad con endpoints permite exponer el modelo como API interna para herramientas de CI/CD que generen tests o revisen parches.
- Procesamiento de documentación técnica: la imatrix con 45% de inglés técnico mejora la fidelidad en resúmenes de documentación de proyectos y transcripciones de sesiones.
- Inferencia en hardware Blackwell (SM120/SM121): la variante NVFP4-FP8 aprovecha las multiplicaciones matriciales de 4 bits con activaciones de 4 bits, útil en estaciones GB10 con 17,23 GiB de pesos en GPU.
- Investigación sobre cuantización: la publicación conjunta de la imatrix y de cuatro esquemas permite reproducir y comparar el impacto de la calibración por dominio en perplejidad y tasa de aceptación MTP.

## Benchmarks y rendimiento

Mediciones publicadas para la variante NVFP4-FP8 en GB10 con ik_llama.cpp en `02bc41b`, todas las capas en GPU:

| Prueba | Resultado |
|---|---:|
| Perplejidad en inglés held-out (10 chunks de 2048 tokens) | 6,8660 |
| Perplejidad en código held-out (10 chunks de 2048 tokens) | 2,5866 |
| Decodificación, llama-server, 256 tokens, temperatura 0 | 13,7 t/s |
| Decodificación con `--spec-type mtp:n_max=1,p_min=0.0` | 15,4 a 17,4 t/s, 88,9% de borradores aceptados |

No se publican resultados de MMLU, HumanEval, GSM8K ni de las variantes IQ en la información disponible. Tampoco se midió divergencia KL frente al BF16 para el fichero NVFP4-FP8.

## Requisitos de hardware

- VRAM para pesos en GPU (según tabla del autor): IQ4_KS 13,27 GiB; IQ3_KT 9,62 GiB; IQ3_XXS 9,60 GiB; NVFP4-FP8 17,23 GiB.
- Embeddings en memoria de sistema (no van a VRAM con `-ngl 99`): 0,63 GiB en IQ4_KS, 1,26 GiB en IQ3_KT, 0,51 GiB en IQ3_XXS, 2,37 GiB en NVFP4-FP8.
- GPU recomendadas: NVFP4-FP8 requiere SM120/SM121 para multiplicaciones de 4 bits y se probó solo en GB10; no cabe en tarjetas de 12 GB. Las variantes IQ3 caben en GPUs de 12 GB; IQ4_KS requiere al menos 16 GB.
- Runtime: exclusivamente ik_llama.cpp; NVFP4-FP8 necesita la revisión `832cfca` (PR #2918) o posterior.
- Throughput medido: 13,7 t/s en decodificación simple y hasta 17,4 t/s con MTP en GB10; no hay datos para otras GPU.
- Opciones de despliegue: llama-server de ik_llama.cpp; no se confirma compatibilidad con vLLM, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-ik-llama-GGUF | 27,32 mil millones | no disponible | Apache 2.0 | GGUF (ik_llama) | Solo texto; MTP incluido; imatrix agéntica |
| Qwen/Qwen3.8-27B (base) | 27,32 mil millones | no disponible | Apache 2.0 | safetensors | Vision-language completo; requiere runtime con soporte visual |
| nvidia/Qwen3.8-27B-NVFP4 | 27,32 mil millones | no disponible | no disponible | NVFP4 (formato NVIDIA) | Checkpoint original del que deriva la variante NVFP4-FP8 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sin capacidades de visión: la torre visual no está convertida; para imágenes o vídeo hay que usar los pesos originales.
- Solo compatibles con ik_llama.cpp; el ecosistema estándar (llama.cpp upstream, Ollama, vLLM) no reconoce los tipos IQ4_KS e IQ3_KT.
- El widget de descarga de Hugging Face solo lista IQ3_XXS y fija los snippets a ese fichero; hay que usar los enlaces directos o la pestaña Files.
- La imatrix está sesgada hacia inglés técnico y código (75%); el rendimiento en otros dominios o idiomas puede degradarse respecto a una cuantización de propósito general.
- El bloque MTP no está calibrado y se mantiene en q5_K en los ficheros IQ3; una cuantización más agresiva reduciría la tasa de aceptación de la decodificación especulativa.
- No se midió divergencia KL frente al BF16 en la variante NVFP4-FP8, por lo que la fidelidad de esa conversión no está cuantificada.
- La perplejidad publicada usa chunks de 2048 tokens en GPU y no es comparable con la tabla de validación en CPU de 512 tokens.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse antes de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y del checkpoint de NVIDIA deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ji-farthing/Qwen3.8-27B-ik-llama-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Repositorio ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- PR #2918 (pesos FP8 nativos): https://github.com/ikawrakow/ik_llama.cpp/pull/2918
- PR #2868 (matmul NVFP4 en SM120/SM121): https://github.com/ikawrakow/ik_llama.cpp/pull/2868
