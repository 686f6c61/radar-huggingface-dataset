# flintglass/PrismVerify-Clean-35B-A3B

## Resumen
PrismVerify-Clean-35B-A3B es un modelo multimodal de tipo image-text-to-text publicado por el usuario flintglass en Hugging Face. Por los metadatos y la model card, se trata de una redistribución del modelo Qwen3.6-35B-A3B de Alibaba Qwen, un modelo de lenguaje causal con codificador de visión y arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token. La licencia declarada es Apache 2.0, heredada del modelo original de Qwen.

El modelo resuelve tareas de generación de texto, razonamiento, código y comprensión de imágenes dentro de una única arquitectura, con un contexto nativo de 262.144 tokens ampliable hasta aproximadamente 1.010.000. Su relevancia radica en que combina una ventana de contexto muy grande con un coste de inferencia bajo gracias al enrutamiento MoE (solo 3B parámetros activos), lo que lo hace atractivo para agentes de código, análisis de repositorios y flujos de trabajo multimodales.

La model card destaca mejoras en "agentic coding" y una opción de "thinking preservation" que retiene el contexto de razonamiento de mensajes anteriores. El repositorio ocupa 37,8 GB en formato safetensors y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision y Mixture of Experts; capas hibridas Gated DeltaNet (atencion lineal) y Gated Attention |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento
El modelo es un transformer causal con un codificador de vision acoplado. La parte de lenguaje tiene 40 capas con una disposicion hibrida de 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguidos de 1 x (Gated Attention -> MoE). Las capas Gated DeltaNet usan atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128. Las capas Gated Attention usan 16 cabezas para Q y 2 para KV, dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 2048 y el embedding de tokens 248.320 (con padding).

La capa MoE contiene 256 expertos con 8 enrutados mas 1 compartido activos por token, y dimension intermedia de experto 512. El modelo se entreno con multi-token prediction (MTP) en varios pasos. La model card indica que ha pasado por pre-entrenamiento y post-entrenamiento, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO. Tampoco se especifican innovaciones como decodificacion especulativa mas alla del MTP mencionado.

## Capacidades
- Generacion de texto y razonamiento general en un modelo causal de gran contexto.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con codificador de vision dedicado.
- Codigo y razonamiento a nivel de repositorio, con enfasis declarado en flujos de frontend y "agentic coding".
- Soporte de tool calling y function calling: la model card menciona compatibilidad con vLLM, SGLang y KTransformers, habituales en despliegues con herramientas, aunque no se detalla el formato exacto.
- Razonamiento multi-paso y uso como agente, reforzado por la opcion de "thinking preservation" que conserva el contexto de razonamiento entre mensajes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think) segun la referencia a "thinking preservation" de la model card.

## Casos de uso
- Agente de codigo sobre repositorios: el modelo puede razonar a nivel de repositorio y mantener contexto de mensajes anteriores gracias a los 262.144 tokens nativos, lo que permite iterar sobre parches sin perder el hilo.
- Revision de pull requests con imagenes: al aceptar image-text-to-text, puede analizar capturas de interfaz junto al codigo para detectar regresiones visuales en flujos de frontend.
- Asistente de terminal y automatizacion: con contexto largo y soporte de tool calling, encaja en agentes que ejecutan comandos y razonan sobre la salida de Terminal-Bench.
- Analisis de documentacion tecnica extensa: la ventana ampliable a ~1M tokens permite procesar manuales, especificaciones y bases de codigo completas en una sola pasada.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) manteniendo el contexto de la sesion.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante vLLM o SGLang para autocompletar, explicar y corregir codigo con un coste de inferencia bajo (3B activos).
- Prototipado de agentes de investigacion: la opcion de conservar el razonamiento historico reduce la repeticion de pasos en tareas de busqueda y sintesis de varios pasos.

## Benchmarks y rendimiento
La model card incluye resultados de benchmarks del modelo original Qwen3.6-35B-A3B frente a Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B y Gemma4-26BA4B. La tabla proporcionada esta truncada, por lo que solo se recogen las filas completas disponibles.

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |
| SWE-bench Pro | 51,2 | 35,7 | 44,6 | 13,8 | 49,5 |
| Terminal-Bench 2.0 | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio pesa 37,8 GB en safetensors, por lo que en BF16 se necesitan aproximadamente 70-80 GB de VRAM contando pesos y cache KV; con cuantizacion a 8 bits se reduce a unos 38-40 GB y a 4 bits a unos 20-22 GB, aunque los tipos de cuantizacion no estan confirmados en la informacion proporcionada.
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto largo; A100 40 GB o L40S para cuantizacion 8 bits; RTX 4090 (24 GB) viable solo con cuantizacion 4 bits y contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion 4 bits, a costa de menor contexto efectivo.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers segun la model card; llama.cpp u Ollama no se mencionan y requeririan conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el enrutamiento MoE con 3B activos sugiere un coste por token bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | SWE-bench Verified | Licencia |
|---|---|---|---|---|---|
| PrismVerify-Clean-35B-A3B (Qwen3.6-35B-A3B) | 35B | 3B | 262.144 (ext. ~1M) | 73,4 | Apache 2.0 |
| Qwen3.5-35BA3B | 35B | 3B | no disponible | 70,0 | no disponible |
| Qwen3.5-27B | 27B | denso | no disponible | 75,0 | no disponible |
| Gemma4-31B | 31B | denso | no disponible | 52,0 | no disponible |
| Gemma4-26BA4B | 26B | 4B | no disponible | 17,4 | no disponible |

Los datos de contexto y licencia de los modelos comparados no se detallan en la informacion proporcionada.

## Limitaciones y advertencias
- La model card del repositorio es la del modelo original Qwen3.6-35B-A3B; no hay documentacion propia de flintglass sobre posibles modificaciones o el proceso de "limpieza" sugerido por el nombre.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion por parte de la comunidad.
- No se especifican los idiomas soportados; el rendimiento en castellano no esta documentado.
- No se detallan los datos de entrenamiento ni si hubo RLHF o DPO, lo que limita la evaluacion de sesgos y alineacion.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo y con contextos muy largos.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo original de Qwen y conviene verificar el enlace de licencia incluido en la model card.
- La extension de contexto hasta ~1M tokens puede degradar la calidad y aumentar el consumo de memoria; no hay datos publicados sobre su comportamiento en esa configuracion.
- La tabla de benchmarks esta truncada en la informacion disponible, por lo que faltan resultados de Terminal-Bench 2.0 y de capacidades multimodales.

## Enlaces
- Hugging Face: https://huggingface.co/flintglass/PrismVerify-Clean-35B-A3B
- Modelo original Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
