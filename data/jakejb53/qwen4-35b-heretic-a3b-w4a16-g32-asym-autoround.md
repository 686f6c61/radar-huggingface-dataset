# jakejb53/Qwen4-35B-heretic-A3B-W4A16-G32-asym-AutoRound

## Resumen

Qwen4-35B-heretic-A3B-W4A16-G32-asym-AutoRound es una cuantizacion de 4 bits del modelo jakejb53/Qwen4-35B-A3B-heretic, que a su vez es una version "decensored" (abliterated) del Qwen/Qwen4-35B-A3B del equipo Qwen. El autor, jakejb53, aplico la herramienta Heretic v2.2.0.dev0 para eliminar el comportamiento de rechazo (refusals) del modelo original y despues genero una cuantizacion weight-only de 4 bits con AutoRound, manteniendo las activaciones en BF16. El objetivo declarado es conseguir la maxima precision posible con contexto completo de 500K+ tokens y 4 peticiones concurrentes sobre 2xRTX 3090 con vLLM.

El modelo es un MoE multimodal (image-text-to-text) con 28.911.376.275 parametros totales en safetensors, aunque la nomenclatura del tag indica A3B (aproximadamente 3.000 millones de parametros activos por token). Combina capas de atencion lineal (Gated DeltaNet) con capas de atencion dispersa, e incluye una tabla N-gram de 128 shards y 38 GiB en BF16, ademas de una torre de vision. Su relevancia actual reside en que demuestra un flujo reproducible de abliteracion + cuantizacion AutoRound sobre una arquitectura MoE hibrida, con un esquema de calibracion documentado y un despliegue vLLM listo para produccion.

La licencia es Apache 2.0 y el modelo esta etiquetado como not-for-all-anchors y NSFW, lo que implica que el contenido generado puede ser inapropiado sin las salvaguardas del modelo original. El repositorio ocupa 66,1 GB y se publico el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion lineal (Gated DeltaNet) y atencion dispersa; vision tower; MTP head |
| Parametros totales | 28.911.376.275 |
| Parametros activos | aproximadamente 3B (segun tag A3B; no confirmado en la model card) |
| Longitud de contexto | 1.048.576 tokens en la configuracion vLLM indicada (objetivo declarado 500K+ con 4 concurrentes) |
| Tipos de cuantizacion | W4A16 weight-only, 4-bit integer, grid asimetrica (zero point por grupo), group size 32, escalas fp16, ~4,6 bits por peso cuantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); metadata quant_method: auto-round, packing_format: auto_round:auto_awq |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de expertos enrutados (40 x 256 x 3 modulos de proyeccion = 30.720 modulos), de las cuales 30 capas usan atencion lineal Gated DeltaNet y 10 capas usan atencion dispersa con indexer. Incluye un experto compartido, router mlp.gate, shared_expert_gate, mezcladores hyper-connection, proyecciones PLE y normas. Ademas incorpora una torre de vision para la modalidad image-text-to-text, una tabla N-gram de 128 shards (38 GiB en BF16) y una MTP head de 797 tensores (1,6 GB) almacenada en model_extra_tensors.safetensors. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo original.

La modificacion "heretic" se realizo con Heretic v2.2.0.dev0 aplicando Arbitrary-Rank Ablation (ARA) entre las capas 19 y 36, con preserve_good_behavior_weight 0,8823, steer_bad_behavior_weight 0,0003, overcorrect_relative_weight 0,7945 y neighbor_count 9. El autor selecciono el mejor merge entre mas de 2.000 pruebas, priorizando la conformidad manual sobre la divergencia KL minima. La cuantizacion AutoRound uso el algoritmo SignRoundV2 con NeUQI, 600 iteraciones por bloque, batch size 8 y learning rate 1/600 con decaimiento lineal. Solo se cuantizaron los expertos enrutados (gate_proj, up_proj, down_proj); atencion lineal, atencion dispersa, experto compartido, router, hyper-connection mixers, PLE, normas, tabla N-gram, embeddings, lm_head, vision tower y MTP head permanecen en BF16. La calibracion empleo 512 secuencias de 2.048 tokens (256 de ultrachat_200k, 192 de OpenCodeInstruct, 64 de pile-10k), renderizadas con el tokenizador nativo Qwen4 a reasoning effort high.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 1.048.576 tokens en la configuracion vLLM indicada).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision en BF16.
- Generacion de codigo, con calibracion especifica sobre OpenCodeInstruct.
- Razonamiento matematico y de varios pasos (multi-step reasoning) con modo thinking configurable via reasoning_effort.
- Tool calling y function calling: el despliegue vLLM habilita --enable-auto-tool-choice con parser qwen4.
- Soporte de agentes y razonamiento multi-paso con preservacion de pensamiento (preserve_thinking).
- Capacidades multilingues: no disponible (no se documentan idiomas).
- Comportamiento sin rechazos (0/100 refusals medidos por el autor) y contenido sin censura, incluyendo NSFW.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Generacion de codigo en produccion: la calibracion con OpenCodeInstruct y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests.
- Agentes autonomos multi-paso: con tool calling nativo y reasoning_effort configurable, es adecuado para orquestar tareas que requieren planificacion y llamadas a APIs externas.
- Analisis de documentos e imagenes: la torre de vision en BF16 permite extraer informacion de capturas, diagramas o formularios junto con texto largo en una sola peticion.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated reproducible con parametros ARA documentados y script en el directorio reproduce, sirve para estudiar el efecto de la ablacion sobre el comportamiento y la divergencia KL.
- Despliegue en hardware consumer de gama alta: con 63 GiB en disco y 4,6 bits por peso cuantizado, el autor lo disena para 2xRTX 3090 con vLLM y 4 peticiones concurrentes, lo que lo hace viable en estaciones de trabajo con 48 GB de VRAM agregada.
- Generacion creativa sin restricciones: el modelo esta pensado para escritura de ficcion o contenido NSFW donde el modelo original rechazaria la peticion.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Qwen/Qwen4-35B-A3B) |
|---|---|---|
| Refusals | 0/100 | 50/100 |
| Divergencia KL | 0,0440 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son los de la ablacion (refusals y KL) y el tamano en disco (63 GiB frente a 106 GiB en BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: el autor declara un objetivo de 2xRTX 3090 (48 GB agregados) con contexto completo de 500K+ tokens y 4 peticiones concurrentes en vLLM; los pesos cuantizados ocupan 63 GiB en disco, por lo que se requiere offload o sharding entre GPUs.
- GPU recomendadas: 2xRTX 3090 (configuracion objetivo del autor), A100 80 GB, H100 80 GB para contexto largo sin offload.
- Cabe en consumer GPU: si, en configuracion multi-GPU con 2xRTX 3090 segun el autor; una sola GPU consumer de 24 GB no es suficiente para los 63 GiB de pesos.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:qwen4, con --trust-remote-code, --enable-prefix-caching, --enable-auto-tool-choice, --tool-call-parser qwen4, --reasoning-parser qwen4, --attention-config.indexer_kv_dtype fp8); compatible con transformers. No se documentan opciones llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-heretic-A3B-W4A16-G32-asym-AutoRound) | 28,9B totales, ~3B activos | 1.048.576 tokens (config vLLM) | Apache 2.0 | safetensors 4-bit AutoRound | Abliterated, 0/100 refusals, KL 0,0440 |
| jakejb53/Qwen4-35B-A3B-heretic | no disponible | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar, abliterated |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | safetensors BF16 | Modelo original, 50/100 refusals |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y etiquetado NSFW y not-for-all-audiences: no aplica las salvaguardas del modelo original y puede generar contenido inapropiado, ofensivo o danino sin filtros.
- La abliteracion introduce una divergencia KL de 0,0440 respecto al original, lo que implica una degradacion medible en la distribucion de salidas y posible perdida de calidad en tareas sensibles.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; el modo thinking y el contexto largo pueden amplificar respuestas no verificadas.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue sin evaluacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir politicas de plataformas o normativa aplicable; el responsable del despliegue asume el riesgo legal.
- Requiere --trust-remote-code en vLLM, lo que implica ejecutar codigo del repositorio; auditar antes de desplegar en produccion.
- La configuracion de contexto de 1.048.576 tokens exige hardware especifico (2xRTX 3090 minimo segun el autor) y puede degradar la latencia; no se publican mediciones de throughput.
- El modelo se publico el 8 de diciembre de 2026 con 0 descargas y 1 like, por lo que carece de validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jakejb53/Qwen4-35B-heretic-A3B-W4A16-G32-asym-AutoRound
- Modelo base (heretic): https://huggingface.co/jakejb53/Qwen4-35B-A3B-heretic
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic: https://heretic-project.org
- Directorio de reproduccion: reproduce/README.md (dentro del repositorio)
- Blog de Qwen citado: https://qwen.ai/blog?id=qwen3.8
