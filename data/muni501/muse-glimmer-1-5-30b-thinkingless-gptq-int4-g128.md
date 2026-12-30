# muni501/Muse-Glimmer-1.5-30B-Thinkingless-GPTQ-Int4-G128

## Resumen

Muse-Glimmer-1.5-30B-Thinkingless es un modelo multimodal de 30.000 millones de parámetros que combina un transformer de lenguaje denso con una torre de visión de 50 bloques ViT-G/14, capaz de procesar entradas de imagen y texto y generar respuestas de texto. El modelo base original es `meta-models/Muse-Glimmer-1.5-30B`; sobre él, el autor Ash-Eriga publicó una variante "Thinkingless" que aplica una edición de pesos de rango 1 en espacio de pesos (con lazos cerrados y condicionada por el esfuerzo de razonamiento) en 11 sitios del modelo, sin pasos de gradiente. Esta ficha corresponde a la cuantización GPTQ int4 g128 simétrica de esa variante, publicada por el usuario muni501.

La relevancia de esta ficha reside en que reduce un modelo de 30B multimodal a int4 manteniendo la torre de visión, el proyector, los embeddings y las capas de normalización en bf16, lo que permite ejecutarlo en GPUs de consumo con suficiente VRAM. La cuantización se ha validado sobre un runtime propio denominado Xenithium (`muse_glimmer`), con decodificación especulativa DFlash 2 que alcanza 4,25 tokens aceptados por paso.

El modelo está pensado para despliegues conversacionales y agénticos con soporte de tool calling, decodificación especulativa y ventanas de contexto largas (hasta 32K tokens en los benchmarks publicados), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (LLM denso + torre de visión ViT-G/14 de 50 bloques) |
| Parametros totales | 30B (aproximado, según denominación del modelo; recuento de parámetros no verificado por el sistema de Hugging Face) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K tokens validados en benchmarks; arquitectura con capas sliding-2048 + capas full-NoPE |
| Tipos de cuantizacion | GPTQ int4 g128 simetrico (desc_act=false, centinela simétrico 0x77777777); vision tower, projector, embeddings y norms en bf16; lm_head también disponible en int4 (`lm_head-w4.safetensors`) y en bf16 |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (qweight / scales / qzeros para capas lineales cuantizadas) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30B con atención de tipo GQA (32 cabezas de consulta, 2 de clave-valor, group-16, head_dim 128) y una combinación de capas con atención sliding-window de 2048 tokens y capas full-NoPE, además de soft-capped head. La torre de visión es un ViT-G/14 de 50 bloques que se mantiene en bf16, junto con el proyector y el path de tokens de imagen.

La variante Thinkingless sobre la que se construye esta cuantización parte del BF16 original y aplica una edición de espacio de pesos de rango 1 en 11 sitios (10 capas `self_attn.o_proj` y `self_attn.gate_proj` de la capa 51, con alpha/r = 1), ajustada a partir de rollouts contrafactuales y sin pasos de gradiente. El MLP, los embeddings, el lm_head, la torre de visión y el tokenizer no se modifican respecto al base. La cuantización de este bake integra el adaptador PEFT del autor en el checkpoint BF16 base (verificado bit-exacto) y aplica GPTQ int4 g128 simétrico en las lineales del tronco, manteniendo los componentes multimodales en bf16. No se dispone de información sobre composición del dataset de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo conversacional y agéntico.
- Capacidades multimodales de entrada: imagen + texto (pipeline `image-text-to-text`), con torre de visión ViT-G/14 y path de tokens de imagen en bf16.
- Razonamiento matemático, generación de código, edición de código, generación de JSON y resúmenes (categorías evaluadas en los benchmarks de decodificación).
- Soporte de tool calling / function calling (validado en el conjunto "agentic mix" del benchmark).
- Operación en modo "thinkingless": la variante elimina la necesidad del modo de razonamiento extendido; se recomienda `high`/`xhigh` reasoning effort, ya que `low`/`medium` preservan GPQA pero degradan LCB difícil.
- Decodificación especulativa con el asistente DFlash 2 (checkpoint separado), que alcanza 4,25 tokens aceptados por paso.
- Ventana de contexto larga validada hasta 32K tokens con prefix-cache.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o imágenes adjuntas gracias a la torre de visión y a la ventana de 32K tokens, con TTFT de 0,54 s en hit de prefix-cache para turnos repetidos.
- Generación de código en producción: soporta tool calling y decodificación de 290 tok/s en la categoría de código; puede integrarse en pipelines de CI/CD o como copiloto de edición (`edit` 329 tok/s).
- Procesamiento de documentos largos con resumen: la categoría de resumen alcanza 507 tok/s y el prefill a 32K mantiene 4.975 tok/s, adecuado para pipelines batch de resumen de contratos, informes o expedientes.
- Agentes multi-paso: el benchmark "agentic mix" valida 284 tok/s con tool calling, lo que permite ciclos de razonamiento-acción con latencias de paso de ~18 ms por actualización.
- Extracción estructurada de datos: la generación de JSON alcanza 382 tok/s, útil para normalizar salidas de pipelines de ingesta o scraping con validación de esquema.
- Tutoría o asistencia sobre materiales visuales (diagramas, gráficos, tablas escaneadas): combinando el path de imagen en bf16 con el modo thinkingless se obtienen respuestas razonadas sin coste de "pensamiento" extendido.
- Despliegue en hardware no NVIDIA: la cuantización está validada sobre 2× Intel Arc Pro B70 (32 GB) con TP2, lo que abre casos de inferencia en entornos con GPUs Intel Arc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos publicados son de rendimiento de inferencia con `xenithium-bench --suite quick` sobre 2× Intel Arc Pro B70 32 GB, TP2, 8 slots, KV int8 y DFlash 2:

| Métrica | Resultado |
|---|---:|
| Decode single-stream (mix benchmark) | 310 tok/s |
| Decode agéntico (agentic mix) | 284 tok/s |
| Throughput a 1 / 4 / 8 streams | 197 / 472 / 625 tok/s (server decode 205 / 510 / 768) |
| Prefill a 2K / 8K / 32K | 5.280 / 5.384 / 4.975 tok/s |
| TTFT a 2K / 8K / 32K | 387 / 1.487 / 6.226 ms |
| Decode a contexto 32K | 144 tok/s |
| TTFT cold → prefix-cache hit a 32K | 6,22 s → 0,54 s (28.672 tokens cacheados) |
| Tokens aceptados por paso especulativo | 4,25 |

Decode single-stream por categoría (tok/s): chat 170, code 290, reasoning 290, math 362, prose 162, json 382, edit 329, summary 507.

## Requisitos de hardware

- El tamaño del repositorio es de 23,0 GB, pero el recuento de parámetros no está verificado por el sistema de Hugging Face; no se infiere VRAM exacta a partir del tamaño del repo.
- La cuantización está validada sobre 2× Intel Arc Pro B70 (32 GB cada una, 64 GB totales) con tensor parallelism 2, 8 slots, KV en int8 y pool KV de 2M tokens.
- Por el tamaño de pesos (≈23 GB en int4 con componentes multimodales en bf16), cabe en GPUs de 24 GB solo si se deja margen para KV cache y activaciones; en GPUs de 32 GB o más (A100 40/80 GB, H100, RTX 4090 24 GB con contexto corto, Arc Pro B70 32 GB) es viable.
- Opciones de despliegue: runtime Xenithium (`muse_glimmer`) con DFlash 2 como asistente externo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput medidos: 310 tok/s single-stream, 197 tok/s a 1 stream, 472 tok/s a 4 streams y 625 tok/s a 8 streams en el equipo de referencia; TTFT de 387 ms a 2K y 6.226 ms a 32K cold.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Thinkingless GPTQ Int4 G128 (esta ficha) | 30B (no verificado) | 32K validado | Sí (ViT-G/14) | Apache 2.0 | Cuantización int4 con visión en bf16, validada en Arc Pro B70 |
| `Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless` (base BF16) | 30B | 32K | Sí | Apache 2.0 | Checkpoint BF16 sin cuantizar, referencia de calidad |
| `meta-models/Muse-Glimmer-1.5-30B` (base original) | 30B | 32K | Sí | Apache 2.0 | Modelo original sin edición Thinkingless |
| `meta-models/Muse-Glimmer-1.5-30B-assistant` | No disponible | No disponible | No disponible | No disponible | Asistente DFlash 2 para decodificación especulativa |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni composición del dataset de entrenamiento; deben asumirse los sesgos habituales de modelos entrenados con datos web.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados en la información disponible.
- La cuantización int4 g128 simétrica introduce una pérdida de precisión no medida frente al BF16 base; no se han publicado comparativas de calidad entre ambos.
- El modelo está validado únicamente con el runtime Xenithium (`muse_glimmer`); la compatibilidad con `transformers`, vLLM o llama.cpp no está documentada, aunque el tag de librería es `transformers`.
- La variante Thinkingless desaconseja `low`/`medium` reasoning effort (regresan en LCB difícil), lo que limita la configuración de esfuerzo en producción.
- El asistente de decodificación especulativa es un checkpoint separado y no viene incluido en este repositorio.
- Licencia Apache 2.0 permite uso comercial con atribución, pero el modelo base y el adaptador del autor deben revisarse por licencias encadenadas.
- El recuento de parámetros de 30B proviene del nombre del modelo y no ha sido verificado por el sistema de Hugging Face; planificar hardware y presupuesto de KV con margen.

## Enlaces

- Hugging Face: https://huggingface.co/muni501/Muse-Glimmer-1.5-30B-Thinkingless-GPTQ-Int4-G128
- Modelo base BF16: https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
