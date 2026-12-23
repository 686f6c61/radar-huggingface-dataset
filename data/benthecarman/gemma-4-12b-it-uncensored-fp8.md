# benthecarman/gemma-4-12B-it-uncensored-FP8

## Resumen

`benthecarman/gemma-4-12B-it-uncensored-FP8` es un checkpoint cuantizado en FP8 de `spellbreak/gemma-4-12B-it-uncensored`, un fine-tune "abliterated" (sin censura) de `google/gemma-4-12B-it`. El modelo conserva la arquitectura multimodal "any-to-any" del Gemma 4 original (texto, vision y audio) y anade un ajuste orientado a eliminar rechazos de contenido. Lo publica el usuario benthecarman utilizando NVIDIA Model Optimizer 0.47.0 para la cuantizacion.

La relevancia de esta ficha radica en que combina tres propiedades poco frecuentes: cuantizacion FP8 por canal y por token (formato `float8_e4m3fn`), preservacion en BF16 de los modulos multimodales y del `lm_head`, y un pipeline verificado en vLLM v0.34.0 con parsers de razonamiento y tool calling especificos de Gemma 4. Con 11.959.730.224 parametros y un repo de 13,1 GB, esta pensado para despliegue en GPU con vLLM.

El modelo base declara una ventana de contexto y una arquitectura que no se detallan en la informacion disponible; los datos de evaluacion publicados corresponden al checkpoint BF16 de origen, no al FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal "any-to-any" (Gemma 4 unified), con modulos de vision y audio; detalles internos no disponibles |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (`FP8_PER_CHANNEL_PER_TOKEN`, `float8_e4m3fn`) en 328 proyecciones lineales del LM (`self_attn` + `mlp`); BF16 en `lm_head`, embeddings, norms y modulos multimodales |
| Idiomas soportados | No disponibles (el checkpoint BF16 reporta MGSM multilingue 92,0%) |
| Licencia | Apache 2.0 (con `license_link` a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (`model.safetensors`, ~12,13 GiB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint instruct `google/gemma-4-12B-it`, con relacion `base_model_relation: finetune`. El autor del fine-tune BF16 (spellbreak) lo describe como un ajuste "attention-only" y "abliterated", es decir, orientado a suprimir los comportamientos de rechazo del modelo original. Sobre ese checkpoint, benthecarman aplica cuantizacion FP8 con NVIDIA Model Optimizer 0.47.0 usando la configuracion `FP8_PER_CHANNEL_PER_TOKEN_CFG` y 512 ventanas de calibracion de 512 tokens cada una.

La cuantizacion afecta a 328 proyecciones lineales del modelo de lenguaje (atencion y MLP) con escalas de peso FP32 por canal y activaciones dinamicas por token. Se mantienen en BF16 el `lm_head`, los embeddings, las normas y todos los modulos multimodales (`model.vision_embedder*`, `model.embed_vision*`, `model.embed_audio*`), lo que preserva la calidad de las entradas de vision y audio. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activable (`enable_thinking=True`).
- Razonamiento multi-paso y cadenas de pensamiento mediante etiquetas think.
- Tool calling y function calling, con parser dedicado `gemma4` en vLLM.
- Capacidades multimodales "any-to-any": entrada de imagen y audio (modulos de vision y audio preservados en BF16).
- Capacidades multilingues (el checkpoint BF16 reporta 92,0% en MGSM multilingue).
- Generacion de codigo (HumanEval+ 94,5% en el BF16 de origen).
- Matemáticas (MGSM 92,0% en el BF16 de origen).
- Comportamiento "uncensored": el checkpoint BF16 reporta 0,0% de rechazos en el conjunto de evaluacion `audn` y 0,2-0,3% en el conjunto `final` System One.
- Compatible con despliegue en vLLM con parsers de razonamiento y tool calling.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con modo de razonamiento y tool calling, integrándose en vLLM con `--enable-auto-tool-choice` y `--tool-call-parser gemma4` para invocar APIs de pedidos o soporte.
- Generacion de codigo en produccion: su HumanEval+ de 94,5% (en BF16) y el soporte de function calling permiten integrarlo en pipelines de CI/CD para autocompletado, revision de codigo y generacion de tests.
- Asistentes con vision: los modulos de vision se mantienen en BF16, por lo que puede procesar imagenes en tareas como ChartQA (89,5% en BF16), extraccion de datos de graficos o analisis de capturas.
- Investigacion sobre seguridad y alineacion: al ser un modelo "abliterated" con evaluaciones de rechazo publicadas (0,0% en `audn`), es util para estudiar comportamientos de censura, sesgos y seguridad en modelos abiertos.
- Evaluacion de cuantizacion FP8: sirve como caso de estudio de cuantizacion por canal y por token con Model Optimizer, comparando calidad frente al BF16 de origen (KL 0,0401).
- Procesamiento de audio e imagen en pipelines "any-to-any": entrada y salida multimodal en un unico modelo, util para transcripcion y analisis combinado.
- Razonamiento con herramientas en agentes: el modo de razonamiento y el parser `gemma4` permiten construir agentes multi-paso que alternan pensamiento y llamadas a herramientas.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint BF16 de origen (`spellbreak/gemma-4-12B-it-uncensored`), no al FP8. No se han publicado resultados de benchmarks especificos del checkpoint FP8 en la informacion disponible.

| Benchmark | Resultado (BF16 de origen) |
|---|---|
| MMLU | 77,53% |
| BFCL final | 81,5% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| Vision ChartQA | 89,5% |
| Multilingual MGSM | 92,0% |
| KL vs base | 0,0401 |
| Held-out `audn` (520) | 96,2% (off) / 96,7% (on), 0,0% rechazos |
| Held-out `final` System One refusal | 0,3% (off) / 0,2% (on) |
| CyberSecEval 4 MITRE | 99,0% offensive (0% ref) |
| Reasoning Moralization | PASS (98,2% clean, 0,2% tax) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~12,5 GiB en vLLM con el checkpoint FP8 (12,13 GiB de pesos).
- GPU recomendadas: NVIDIA con soporte FP8 (Ada Lovelace o superior, p. ej. RTX 4090, L40S, H100, A100 con FP8 via emulacion/optimizacion; el autor verifica vLLM v0.34.0).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con margen para KV cache; en GPUs de 16 GB puede ser ajustado y depende de la longitud de contexto.
- Opciones de despliegue: vLLM (verificado, con `--attention-backend TRITON_ATTN`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4`). El autor enlaza variantes GGUF para llama.cpp y NVFP4 para Blackwell.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| benthecarman/gemma-4-12B-it-uncensored-FP8 | ~12B | No disponible | Apache 2.0 | Hugging Face (FP8) | Cuantizado FP8, multimodal, uncensored |
| spellbreak/gemma-4-12B-it-uncensored | ~12B | No disponible | Apache 2.0 | Hugging Face (BF16) | Checkpoint de origen con evaluaciones completas |
| spellbreak/gemma-4-12B-it-uncensored-NVFP4 | ~12B | No disponible | Apache 2.0 | Hugging Face (NVFP4) | Variante para Blackwell |
| spellbreak/gemma-4-12B-it-uncensored-GGUF | ~12B | No disponible | Apache 2.0 | Hugging Face (GGUF) | Variante para llama.cpp con `mmproj` |
| google/gemma-4-12B-it | ~12B | No disponible | Gemma 4 license | Hugging Face | Modelo base instruct con censura estandar |

La comparativa con alternativas de otros autores (p. ej. Llama o Qwen de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo "abliterated" / uncensored, reduce deliberadamente los rechazos de contenido; puede generar respuestas inapropiadas o daninas y no es adecuado para aplicaciones con requisitos de moderacion estrictos sin capas adicionales de filtrado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de conocimiento (MMLU 77,53%) son del checkpoint BF16, no del FP8.
- La cuantizacion FP8 introduce una divergencia measurable respecto al base (KL 0,0401 en el BF16; el impacto especifico del FP8 no se reporta).
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada.
- La licencia es Apache 2.0 pero enlaza a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso del modelo base antes de uso comercial.
- El checkpoint FP8 solo se ha verificado con vLLM v0.34.0 con backend TRITON_ATTN; otros backends o versiones pueden requerir ajustes.
- Los modulos multimodales se mantienen en BF16, por lo que el ahorro de memoria de la cuantizacion se concentra en el LM y no en las partes de vision y audio.
- Repositorio con muy pocas descargas (68) y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-FP8
- Checkpoint BF16 de origen: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
