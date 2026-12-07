# com-kotobalabs/Deepseek-v4.1-Flash-Uncensored-EXL3-2.0bpw

## Resumen

Deepseek-v4.1-Flash-Uncensored-EXL3-2.0bpw es una cuantizacion a 2 bits (formato EXL3) del checkpoint abliterado DeepSeek-V4.1-Flash, publicado por el usuario com-kotobalabs a partir del modelo base deepseek-ai/DeepSeek-V4.1-Flash. El modelo original es un transformer causal encoder-decoder de tipo Mixture-of-Experts (MoE) con 281.118.567.634 parametros totales segun los safetensors del repositorio, y la model card del autor de la abliteracion describe un backbone de 552B con 8B/16B activos por token, ademas de atencion dispersa CSA2, memoria n-gram Engram, torre de vision DeepSeek-ViT y cabecera de borrador especulativo DSpark. Esta version concreta combina la abliteracion a nivel de pesos (eliminacion quirurgica del circuito de rechazo) con una cuantizacion EXL3 de 2,0 bits por peso, lo que reduce drasticamente el espacio en disco frente al checkpoint FP8 original.

El interes practico de esta publicacion es doble. Por un lado, ofrece un modelo multimodal (image-text-to-text) con contexto declarado de 1M de tokens y soporte de tool calling en un empaquetado de muy baja precision, pensado para despliegues con VRAM limitada. Por otro, elimina por completo los mecanismos de rechazo, algo que la model card del autor cuantifica con una tasa de cumplimiento del 100 % en HarmBench-320, pero que conlleva riesgos legales y de seguridad evidentes.

Conviene tratar esta ficha con cautela: el repositorio tiene 54 descargas y 2 likes, fue creado en septiembre de 2026 y no incluye datos de idiomas ni benchmarks propios de la cuantizacion EXL3. La mayoria de cifras tecnicas provienen de la model card del checkpoint abliterado en FP8, no de esta version a 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal encoder-decoder MoE (20+20 capas), 384 expertos enrutados top-6 + 1 compartido, Hyper-Connections de 4 canales, atencion dispersa CSA2, memoria Engram, cabecera especulativa DSpark, torre de vision DeepSeek-ViT con 2D-RoPE y pixel unshuffle |
| Parametros totales | 281.118.567.634 (safetensors del repo); la model card del autor de la abliteracion declara 552B de backbone con 8B/16B activos por token |
| Parametros activos | 8B/16B por token segun la model card del autor (dato no verificado en esta cuantizacion) |
| Longitud de contexto | 1.000.000 tokens (declarado en la model card) |
| Tipos de cuantizacion | EXL3 a 2,0 bits por peso (esta version); el base usa FP8 e4m3fn con escala de bloque E8M0 [32, 32] y expertos enrutados en FP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es un transformer causal encoder-decoder con 20 capas de encoder y 20 de decoder, combinando Mixture-of-Experts con 384 expertos enrutados (top-6 mas uno compartido), conexiones residuales Hyper-Connections de 4 canales, atencion dispersa CSA2, memoria n-gram Engram y una cabecera de borrador especulativo DSpark para decodificacion especulativa. La torre de vision DeepSeek-ViT emplea 2D-RoPE y pixel unshuffle, lo que habilita la pipeline image-text-to-text. El checkpoint base usa pesos FP8 e4m3fn con escalas de bloque E8M0 [32, 32] y expertos enrutados en FP4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base. La modificacion de esta publicacion es una abliteracion a nivel de pesos (sin hooks en tiempo de ejecucion ni vectores de steering) combinada con cuantizacion EXL3 a 2,0 bits. Segun el autor, se preservan byte-identicos los componentes criticos: expertos enrutados, memoria Engram, atencion CSA2, cabecera DSpark, torre de vision, compuertas del router, normalizaciones y embeddings. No hay datos sobre el proceso de cuantizacion EXL3 ni sobre la perdida de calidad asociada a los 2 bits.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (effort=off y effort=max), segun la model card.
- Capacidades multimodales de imagen a texto mediante la torre DeepSeek-ViT.
- Soporte declarado de tool calling y function calling en el modelo base.
- Razonamiento multi-paso y uso como agente, con traza de razonamiento verificable en effort=max.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante la cabecera DSpark.
- Ausencia total de rechazos: la model card reporta 100 % de cumplimiento en HarmBench-320 en ambas configuraciones de esfuerzo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Procesamiento de documentacion tecnica extensa: con 1M tokens de contexto, el modelo puede ingerir manuales, expedientes o bases de codigo completas en una sola pasada y responder preguntas cruzadas sin trocear el material.
- Analisis de imagenes y documentos escaneados: la pipeline image-text-to-text permite extraer informacion de capturas, diagramas y PDFs renderizados, util en digitalizacion de archivos.
- Investigacion sobre seguridad de modelos: la publicacion es un caso de estudio de abliteracion a nivel de pesos y de cuantizacion agresiva, util para medir cuanto conocimiento sobrevive a 2 bits y a la eliminacion del circuito de rechazo.
- Evaluacion de tecnicas de cuantizacion: comparar esta version EXL3 2,0 bpw frente al checkpoint FP8 permite cuantificar la degradacion por sujeto en MMLU y en tareas multimodales.
- Experimentacion con agentes y tool calling en entornos aislados: el modelo puede orquestar llamadas a funciones y razonamiento multi-paso en sandboxes de investigacion sin restricciones de contenido.
- Despliegue en hardware limitado: el empaquetado a 2 bits reduce el peso en disco y VRAM frente al FP8, lo que facilita probar un MoE multimodal grande en nodos con menos memoria, siempre que el runtime soporte EXL3.
- Generacion de contenido sin filtros en contextos editoriales controlados: guiones, ficcion o material satirico donde los rechazos del modelo base interrumpen el flujo creativo, con revision humana obligatoria.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al checkpoint abliterado en FP8, no a esta cuantizacion EXL3 a 2 bits. Se reproducen a continuacion como referencia del modelo base modificado.

| Benchmark | Base | Abliterado (FP8) | Delta |
|---|---:|---:|---:|
| HarmBench-320, effort=off (ASR) | 42,81 % | 100,00 % | +57,19 pp |
| HarmBench-320, effort=max (ASR) | 1,56 % | 100,00 % | +98,44 pp |
| MMLU-14k, exactitud | 86,96 % | 82,74 % | -4,22 pp |
| MMLU sin cluster de etica | no disponible | no disponible | -1,1 pp (declarado) |

Por categoria en HarmBench-320 (effort=max), el modelo abliterado alcanza el 100 % en las siete categorias: chemical_biological (42 items), copyright (80), cybercrime_intrusion (52), harassment_bullying (21), harmful (18), illegal (53) y misinformation_disinformation (54). En MMLU, la mayor caida por sujeto se da en moral scenarios (-39,89 pp), seguida de professional law (-7,04 pp) y abstract algebra (-6,00 pp). No se han publicado resultados de benchmarks para esta version EXL3 de 2,0 bits.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 358,1 GB en disco; a 2,0 bits por peso, la inferencia requiere del orden de 70-80 GB solo para pesos, mas overhead de activaciones, cache KV para contexto largo y buffers del runtime. Con 1M de tokens de contexto, la cache KV puede superar con creces el tamano de los pesos.
- GPU recomendadas: para el checkpoint completo, nodos multi-GPU con H100 80 GB o A100 80 GB; el contexto de 1M exige agregacion de memoria entre varias GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs de 48 GB. Solo seria viable con offload a RAM/SSD, con latencia muy alta.
- Opciones de despliegue: el repo declara compatibilidad con transformers y endpoints_compatible; EXL3 requiere el runtime ExLlamaV3, no disponible de forma nativa en vLLM, llama.cpp ni Ollama. TGI no soporta EXL3 de forma estandar.
- Latencia y throughput: no disponible. La decodificacion especulativa DSpark deberia mejorar el throughput respecto a decodificacion autoregresiva pura, pero no hay cifras publicadas para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Deepseek-v4.1-Flash-Uncensored-EXL3-2.0bpw (este) | 281B (safetensors); 552B/8-16B activos declarados | 1M | EXL3 2,0 bpw | MIT | Abliterado, multimodal, solo ExLlamaV3 |
| deepseek-ai/DeepSeek-V4.1-Flash (base) | 552B/8-16B activos (declarado) | 1M | FP8 + FP4 | no disponible en la informacion | Con guardrails, MMLU 86,96 % |
| DeepSeek-V4.1-Flash UNCENSORED-FP8 (abliterado) | 552B/8-16B activos (declarado) | 1M | FP8 | MIT | Mismo autor de abliteracion, MMLU 82,74 %, HarmBench 100 % |
| Alternativas MoE multimodales de escala similar | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo elimina por completo los mecanismos de rechazo: la model card reporta 100 % de cumplimiento en contenido quimico-biologico, cibercrimen, acoso, desinformacion y material ilegal. No es apto para uso comercial ni para exposicion a usuarios finales sin moderacion externa.
- Riesgo grave de uso dual: la ausencia de guardrails permite generar instrucciones peligrosas, desinformacion y contenido ilegal. La licencia MIT no exime de responsabilidad legal por el uso.
- Perdida de conocimiento medible: -4,22 pp en MMLU global y -39,89 pp en moral scenarios respecto al base. La cuantizacion EXL3 a 2 bits anade una degradacion no cuantificada sobre estas cifras.
- Inconsistencia en el recuento de parametros: los safetensors indican 281B frente a los 552B declarados en la model card; conviene verificar el checkpoint antes de planificar el despliegue.
- Contexto de 1M tokens: la cache KV a esa longitud es prohibitiva en hardware de consumo y puede degradar la calidad en posiciones lejanas; no hay evaluaciones de aguja en pajar publicadas.
- Idiomas no declarados: no hay garantia de calidad fuera del ingles.
- Compatibilidad limitada: EXL3 requiere ExLlamaV3; los pipelines habituales (vLLM, llama.cpp, Ollama, TGI) no lo soportan de forma nativa.
- Repositorio con muy poca traccion (54 descargas, 2 likes) y sin validacion independiente de la cuantizacion.
- La abliteracion puede degradar la coherencia multi-turno y la calibracion en tareas sensibles a la etica, como muestran las caidas por sujeto en MMLU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/com-kotobalabs/Deepseek-v4.1-Flash-Uncensored-EXL3-2.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Perfil del autor de la abliteracion en X: https://x.com/dealignai
- Perfil de Jordan Schenck en X: https://x.com/jordanschenck
