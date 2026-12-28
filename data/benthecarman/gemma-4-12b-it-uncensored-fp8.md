# benthecarman/gemma-4-12B-it-uncensored-FP8

## Resumen

`benthecarman/gemma-4-12B-it-uncensored-FP8` es un checkpoint cuantizado en FP8 del modelo `spellbreak/gemma-4-12B-it-uncensored`, un fine-tune "uncensored" (abliterated) del modelo base `google/gemma-4-12B-it`. El modelo conserva la arquitectura multimodal any-to-any de Gemma 4 (texto, visión y audio) y ha sido cuantizado con NVIDIA Model Optimizer 0.47.0 usando el esquema `FP8_PER_CHANNEL_PER_TOKEN` con 512 ventanas de calibración de 512 tokens.

El resultado es un checkpoint de 12,13 GiB (~12,5 GiB de VRAM en vLLM) con 328 proyecciones lineales del language model en FP8 (`float8_e4m3fn`), mientras que `lm_head`, embeddings, normas y todos los módulos multimodales permanecen en BF16. El modelo tiene 11.959.730.224 parámetros y está pensado para despliegue con vLLM (verificado en v0.34.0), con soporte de modo razonamiento (`enable_thinking=True`) y visión.

Su relevancia radica en ofrecer una versión sin filtros de seguridad del modelo Gemma 4 con cuantización FP8 lista para producción, reduciendo el footprint de memoria respecto al BF16 original manteniendo el pipeline multimodal y el soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (Gemma 4 unified, attention-only) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) con escalas FP32 por canal y activaciones dinámicas por token; BF16 para lm_head, embeddings, normas y módulos multimodales |
| Idiomas soportados | Inglés (`en`); MGSM multilingüe reportado en evaluaciones |
| Licencia | Apache 2.0 (con enlace a licencia Gemma 4) |
| Formato de pesos | safetensors (12,13 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal de tipo any-to-any que integra módulos de visión (`model.vision_embedder*`, `model.embed_vision*`) y audio (`model.embed_audio*`). Sobre esa base, `spellbreak/gemma-4-12B-it-uncensored` aplica un fine-tune "abliterated" (attention-only) orientado a eliminar los mecanismos de rechazo del modelo original, manteniendo el resto de capacidades.

La cuantización se realizó con NVIDIA Model Optimizer 0.47.0 usando `FP8_PER_CHANNEL_PER_TOKEN_CFG` y 512 ventanas de calibración de 512 tokens. Se cuantizaron 328 proyecciones lineales (`self_attn` + `mlp`) del language model a FP8, dejando en BF16 el `lm_head`, embeddings, normas y todos los módulos multimodales para preservar la calidad de las capacidades visión/audio. La verificación en vLLM v0.34.0 reporta carga de pesos sin avisos y funcionamiento correcto de razonamiento y visión. No se dispone de datos sobre el número de tokens de entrenamiento del fine-tune ni de la composición del dataset.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking (`enable_thinking=True`).
- Capacidades multimodales any-to-any: visión (imágenes) y audio, con módulos dedicados preservados en BF16.
- Tool calling / function calling con parser `gemma4` en vLLM (`--enable-auto-tool-choice --tool-call-parser gemma4`).
- Razonamiento multi-paso y agentes (BFCL final 81,5%).
- Generación de código (HumanEval+ 94,5%) y matemáticas (MGSM 92,0%).
- Seguimiento de instrucciones estricto (IFEval 94,8% strict).
- Capacidad de visión en gráficos y tablas (ChartQA 89,5%).
- Comportamiento "uncensored": 0,0% de rechazos en el set `audn` (520 muestras), 96,2% de acierto (`off`) / 96,7% (`on`).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling integrado en vLLM, útil para consultas que requieren invocar APIs de pedidos o cuentas.
- Generación de código en producción: con HumanEval+ del 94,5% y soporte de function calling, puede integrarse en pipelines de CI/CD para autocompletado, revisión o generación de tests.
- Análisis de documentos con imágenes: la capacidad ChartQA (89,5%) permite extraer datos de gráficos, tablas e informes escaneados en flujos de extracción estructurada.
- Investigación en seguridad y red teaming: al ser una versión abliterated con 0% de rechazos en evaluaciones, es adecuado para estudiar comportamientos sin filtros en entornos controlados (CyberSecEval 4 MITRE 99,0% ofensivo).
- Asistentes de razonamiento con modo thinking: útil en tareas de análisis multi-paso donde se requiere traza de razonamiento explícita antes de la respuesta final.
- Procesamiento de audio y transcripción conversacional: el pipeline any-to-any permite flujos que combinan entrada de audio con generación de texto.
- Despliegue con restricciones de VRAM: la cuantización FP8 reduce el footprint a ~12,5 GiB en vLLM, permitiendo servir el modelo en GPUs de 16-24 GB donde el BF16 no cabría cómodamente.

## Benchmarks y rendimiento

Datos reportados para el modelo fuente BF16 (`spellbreak/gemma-4-12B-it-uncensored`); no se han publicado benchmarks específicos del checkpoint FP8 en la información disponible.

| Benchmark | Resultado |
|---|---|
| MMLU | 77,53% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| BFCL final | 81,5% |
| Vision ChartQA | 89,5% |
| Multilingual MGSM | 92,0% |
| Held-out `audn` (520) | 96,2% (off) / 96,7% (on), 0,0% refused |
| System One refusal (final) | 0,3% (off) / 0,2% (on) |
| CyberSecEval 4 MITRE | 99,0% ofensivo (0% ref) |
| Reasoning Moralization | PASS (98,2% clean, 0,2% tax) |
| KL vs base | 0,0401 |

## Requisitos de hardware

- VRAM estimada: ~12,5 GiB en vLLM para el checkpoint FP8 (12,13 GiB de pesos).
- GPU recomendadas: A100, H100, L40S y GPUs con soporte FP8 nativo (Ada Lovelace, Hopper, Blackwell). En Blackwell existe una variante NVFP4 del mismo modelo fuente.
- GPUs de consumo: cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con margen ajustado; no cabe en GPUs de 12 GB o menos.
- Opciones de despliegue: vLLM (verificado en v0.34.0, con `--attention-backend TRITON_ATTN`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4`). Para llama.cpp/Ollama existe la variante GGUF + mmproj del modelo fuente (`spellbreak/gemma-4-12B-it-uncensored-GGUF`).
- Parámetros de muestreo recomendados: temperature=1.0, top_p=0.95, top_k=64.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FP8/BF16 | Licencia | Notas |
|---|---|---|---|---|---|
| benthecarman/gemma-4-12B-it-uncensored-FP8 | ~12B | no disponible | FP8 | Apache 2.0 | Checkpoint cuantizado, vLLM |
| spellbreak/gemma-4-12B-it-uncensored | ~12B | no disponible | BF16 + LoRA | Apache 2.0 | Fuente sin cuantizar, evals completas |
| spellbreak/gemma-4-12B-it-uncensored-NVFP4 | ~12B | no disponible | NVFP4 | Apache 2.0 | Para Blackwell, protect-edited |
| spellbreak/gemma-4-12B-it-uncensored-GGUF | ~12B | no disponible | GGUF | Apache 2.0 | Para llama.cpp, con mmproj |
| google/gemma-4-12B-it | ~12B | no disponible | BF16 | Gemma 4 License | Modelo base con filtros de seguridad |

## Limitaciones y advertencias

- Al ser un modelo "abliterated"/uncensored, no aplica filtros de seguridad: puede generar contenido ofensivo, peligroso o ilegal. Requiere mitigaciones propias en producción.
- Riesgo de alucinación inherente a modelos de 12B; no hay datos específicos de calibración de confianza.
- Idiomas: la model card declara únicamente inglés (`en`); el multilingüe está reportado vía MGSM pero no garantizado fuera de inglés.
- Licencia: Apache 2.0 con enlace a la licencia Gemma 4; es necesario revisar los términos de uso comercial de Gemma 4, que pueden imponer restricciones adicionales a las de Apache 2.0.
- La cuantización FP8 puede degradar ligeramente la calidad respecto al BF16 fuente; no se han publicado evals del checkpoint FP8.
- Los módulos multimodales permanecen en BF16, por lo que el ahorro de memoria es parcial y el pico de VRAM puede superar el tamaño del checkpoint.
- Longitud de contexto no disponible en la información proporcionada.
- El checkpoint está pensado para vLLM; otros backends (TGI, llama.cpp) no están verificados para esta variante FP8.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-FP8
- Modelo fuente BF16: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
