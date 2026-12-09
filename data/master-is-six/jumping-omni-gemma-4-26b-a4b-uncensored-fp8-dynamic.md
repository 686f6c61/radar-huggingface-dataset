# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic es una cuantizacion FP8 dinamica, en formato compressed-tensors, del checkpoint uncensored (abliterated) de la familia Gemma 4 de Google, publicada por el usuario master-is-six. El modelo parte de una arquitectura Mixture-of-Experts (MoE) con 25.805.936.206 parametros totales y aproximadamente 4B parametros activos por token, e incorpora vision (pipeline image-text-to-text), lo que lo situa en la categoria de modelos multimodales eficientes en inferencia.

El objetivo declarado del autor es ofrecer una variante "zero-refusal" (sin rechazos) manteniendo al mismo tiempo el rendimiento del modelo original: segun la model card, conserva HumanEval en 96,3 %, Tool-Call JSON en 8/10, Refusal 0/12 y AI-Slop 0, con un minimo de similitud coseno de 0,99965 respecto al checkpoint padre. Esta version FP8 esta pensada para servir con vLLM o SGLang en GPUs de 32 GB o mas (H100, L40S), con un peso total de 25,30 GiB.

Es relevante ahora porque combina tres tendencias: cuantizacion FP8 dinamica compatible con el esquema de compressed-tensors, arquitectura MoE con solo 4B activos (coste de inferencia bajo) y un ajuste de alineacion orientado a eliminar rechazos, un nicho con demanda creciente entre desarrolladores que necesitan modelos sin filtros para tareas creativas, de rol o de investigacion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), multimodal image-text-to-text |
| Parametros totales | 25.805.936.206 |
| Parametros activos | ~4B (segun nombre del modelo y model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (float-quantized, compressed-tensors); router, vision tower, embed_vision, embed_tokens y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 24.198 tensores, 25,30 GiB) |
| Modelo base | master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored |
| Compatibilidad de esquema | RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic (bit-exact) |
| Verificacion | min_cos = 0,99965, SHA256SUMS.txt |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Gemma 4 con 26B parametros totales y unos 4B activos por token, lo que reduce el coste computacional de inferencia a pesar del tamano del checkpoint. Mantiene la torre de vision (vision_tower, embed_vision) en BF16, lo que preserva las capacidades multimodales tras la cuantizacion. La cuantizacion FP8 dinamica se aplica con el esquema compressed-tensors (float-quantized), y el autor declara compatibilidad bit-exacta con el esquema de RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic.

Sobre el entrenamiento del checkpoint padre: la model card indica "Low-Distortion Abliteration + Multi-Stage Post-Training", es decir, una ablacion de la direccion de rechazo seguida de un post-entrenamiento multietapa. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. El repo padre incluye 164 trazas crudas de HumanEval+ en eval_artifacts/full_benchmarks, lo que sugiere un proceso de evaluacion documentado.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo: HumanEval 96,3 % y HumanEval+ 92,1 % medidos en el checkpoint padre en Q8_0.
- Tool calling / function calling: parser gemma4 en vLLM, Tool-Call JSON 8/10.
- Capacidades de vision (image-text-to-text): la torre de vision se conserva integra en BF16 tras la cuantizacion.
- Modo de razonamiento con etiquetas think (reasoning-parser gemma4 en vLLM).
- Comportamiento "zero-refusal": Refusal 0/12 en la evaluacion del autor.
- Capacidades multilingues: no disponible (la model card no detalla idiomas).

## Casos de uso

- Generacion de codigo en produccion: con HumanEval 96,3 % y soporte de tool calling en vLLM, puede integrarse en pipelines de CI/CD para autocompletado, generacion de tests y refactorizacion automatizada.
- Agentes con function calling: el parser gemma4 de vLLM permite construir agentes que invocan APIs externas con salida JSON estructurada (8/10 en la evaluacion del autor).
- Asistencia multimodal: al conservar la torre de vision en BF16, sirve para describir imagenes, extraer texto de capturas o responder preguntas sobre documentos escaneados.
- Escritura creativa sin filtros: el ajuste abliterated elimina rechazos, lo que lo hace util para ficcion, guiones y contenido de rol donde los modelos alineados bloquean la generacion.
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin capa de rechazo y comparar con la version original de Gemma 4.
- Servicio de inferencia en servidor: con 25,30 GiB en FP8 y ~4B activos, encaja en una sola H100 o L40S con vLLM o SGLang, ofreciendo throughput alto por el bajo numero de parametros activos.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto y capacidad de invocar herramientas de backoffice mediante tool calling.

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos sobre el checkpoint padre en Q8_0 de 8 bits (reasoning off, greedy). No son mediciones directas de esta version FP8, aunque el autor verifica paridad tensorial (min_cos 0,99965).

| Benchmark | Resultado |
|---|---|
| HumanEval | 96,3 % |
| HumanEval+ | 92,1 % |
| Tool-Call JSON | 8/10 |
| Refusal | 0/12 |
| AI-Slop | 0 |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otros benchmarks de conocimiento general.

## Requisitos de hardware

- VRAM estimada para esta version FP8: 25,30 GiB de pesos, mas overhead de KV cache y activaciones; se recomienda 32 GB o mas.
- GPUs recomendadas para FP8: H100, L40S, A100 80GB; en consumer, RTX 4090 o 3090 con 24 GB quedan justos y pueden requerir offload.
- Alternativas para consumer GPU: el autor publica GGUF (IQ4_XS 13,6 GiB a Q8_0 26,1 GiB), W4A16 INT4 (16,01 GiB), NVFP4 Basalt (16,77 GiB para Blackwell) y MLX 4/6 bits (14,12 / 20,16 GiB) para Apple Silicon.
- Despliegue: vLLM y SGLang (soporte nativo de compressed-tensors FP8); GGUF para llama.cpp, LM Studio y Ollama; MLX para Mac.
- Comando de servicio vLLM indicado: `vllm serve ... --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic | 25,8B totales / ~4B activos | no disponible | Apache 2.0 | FP8 dinamico, uncensored, vision |
| RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic | 26B / ~4B activos | no disponible | Gemma (uso condicionado) | Version oficial alineada, mismo esquema FP8 |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (BF16) | 25,8B / ~4B activos | no disponible | Apache 2.0 | Checkpoint padre sin cuantizar, 48,07 GiB |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16 | 25,8B / ~4B activos | no disponible | Apache 2.0 | Cuantizacion INT4 para GPU de 24 GB |

## Limitaciones y advertencias

- El ajuste abliterated elimina los rechazos, lo que implica ausencia de barreras de seguridad: puede generar contenido danino, ilegal o sesgado sin filtro.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados no incluyen tareas de factualidad.
- Los benchmarks proceden del checkpoint padre en Q8_0, no de esta version FP8; la equivalencia se argumenta por similitud coseno, no por reevaluacion directa.
- No se detallan los idiomas soportados ni la longitud de contexto; conviene verificar ambos antes de desplegar en produccion.
- La licencia Apache 2.0 se declara en el repo, pero al derivar de Gemma 4 conviene revisar los terminos de uso del modelo original de Google antes de un uso comercial.
- El modelo es una publicacion de un tercero (master-is-six) sin afiliacion a Google; no hay garantias de mantenimiento ni soporte.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Version GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Version NVFP4 Basalt: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt
- Version W4A16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Version MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Version MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Manifiesto del modelo: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic/blob/main/MODEL_MANIFEST.json
- Sumas SHA256: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic/blob/main/SHA256SUMS.txt
- Artefactos de evaluacion del padre: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/tree/main/eval_artifacts/full_benchmarks
- Coleccion del autor: https://huggingface.co/collections/master-is-six/gguf-ss-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
