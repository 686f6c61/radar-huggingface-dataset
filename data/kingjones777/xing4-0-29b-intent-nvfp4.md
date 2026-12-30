# kingjones777/Xing4.0-29B-Intent-NVFP4

## Resumen

Xing4.0-29B-Intent-NVFP4 es una compilación cuantizada en NVFP4 (W4A4) del modelo XingChen-AGI/Xing4.0-29B-Intent, un LLM de 29B parámetros totales con aproximadamente 4B activos especializado en clasificación de intenciones guiada por esquema y extracción estructurada. Lo publica el usuario de Hugging Face kingjones777 y mantiene la licencia Apache 2.0 del modelo base.

El modelo emplea una arquitectura MoE con multi-head latent attention (MLA), manifold-constrained hyper-connections (MHC) y una cabeza MTP (multi-token prediction) que permite decodificación especulativa. La cuantización NVFP4 reduce los pesos de 58,1 GiB en BF16 a 21,5 GiB, con una caída mínima de precisión en las tareas de extracción (F1 de 60,43 frente a 59,85 del BF16) y una mejora de velocidad de 1,75× sin decodificación especulativa y de 2,55× con MTP 2.

Es relevante porque demuestra que la cuantización FP4 de extremo a extremo (activaciones y pesos) es viable en hardware Blackwell (GB10, sm_121) para tareas de extracción estructurada sensibles a la precisión, siempre que se mantengan en BF16 las proyecciones de atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA, MHC y cabeza MTP |
| Parametros totales | 29B (recuento no verificado por el autor de la ficha) |
| Parametros activos | ~4B (aproximado, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) con compressed-tensors; expertos y MLP en FP4, atención en BF16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con multi-head latent attention (MLA), manifold-constrained hyper-connections (MHC) y una cabeza de predicción multi-token (MTP) que se conserva en esta compilación para habilitar decodificación especulativa. La cuantización se realizó con llmcompressor y compressed-tensors, dejando los expertos y las capas MLP en FP4 mientras que las proyecciones de atención (`q_a_proj`, `q_b_proj`, `kv_a_proj_with_mqa`, `kv_b_proj`, `o_proj`) permanecen en BF16. Según el autor, cuantizar también la atención cuesta 3 puntos de F1 con kernels FP4 nativos y provoca bucles en listas largas de argumentos de eventos (CASIE: 20-21 respuestas alcanzan el límite de longitud frente a 12 en BF16).

Los datos de entrenamiento del modelo base no se detallan en la información disponible; el dataset asociado es XingChen-AGI/Xing4.0-29B-Intent-oss. No se indica si hubo RLHF o DPO. La evaluación se realizó sobre el split de test de ese dataset con 320 peticiones (40 por conjunto, 2 por tarea, inglés y chino), decodificación greedy y modo thinking desactivado.

## Capacidades

- Clasificación de intenciones guiada por esquema (intent recognition) en inglés y chino.
- Extracción estructurada de información: NER, relación de entidades y extracción de eventos (EE).
- Generación de texto conversacional en inglés y chino.
- Soporte de tool calling / function calling (verificado con `get_weather`, aunque requiere `skip_special_tokens: false` para que el parser vea las etiquetas tool_call).
- Decodificación especulativa mediante la cabeza MTP conservada (tasas de aceptación de 0,858 con MTP 1 y 0,723 con MTP 2).
- Modo thinking (desactivado en las evaluaciones del autor).
- Salida en JSON estructurado conforme al esquema proporcionado en el prompt.

## Casos de uso

- Clasificación de intenciones en atención al cliente: el modelo sigue esquemas de intención definidos en el prompt y devuelve la categoría con campos estructurados, adecuado para enrutar tickets o consultas en inglés y chino con F1 de 88-89 en SNIPS y SMP2019.
- Extracción de entidades nombradas en noticias: NER sobre CoNLL2003 (F1 78,75) y WeiboNER (F1 56,54) para poblar bases de conocimiento o índices de búsqueda a partir de texto periodístico.
- Extracción de relaciones en dominios financieros y de noticias: RE sobre CoNLL2004 (F1 58,30) y DuIE (F1 79,75) para construir grafos de conocimiento o alimentar pipelines de análisis.
- Extracción de eventos en ciberseguridad: EE sobre CASIE (F1 33,40) para detectar y estructurar incidentes descritos en informes técnicos; el rendimiento es bajo y debe tratarse como señal preliminar.
- Despliegue en DGX Spark / GB10: el modelo está medido y optimizado para un único GB10 con vLLM 0.32.0 y el plugin xing4-vllm-plugin, con 31,93 tok/s en decodificación de prosa y 386 s para el conjunto completo de 320 peticiones.
- Procesamiento por lotes de documentos estructurados: con 4 peticiones concurrentes y MTP 2 el conjunto de 320 peticiones se completa en 265 s (2,55× frente a BF16), adecuado para backfills nocturnos de extracción.
- Integración en pipelines con tool calling: el modelo emite etiquetas tool_call que pueden parsearse para invocar funciones, siempre que la configuración de servido no elimine los tokens especiales.

## Benchmarks y rendimiento

Evaluación del autor sobre el split de test de Xing4.0-29B-Intent-oss, 320 peticiones, greedy, thinking off:

| Build | F1 macro 8 conjuntos | F1 macro 7 conjuntos | Respuestas no parseables | PPL wikitext-2 | Tool calls |
|---|---:|---:|---:|---:|---:|
| BF16, plugin sin patch | 57,84 | 66,05 | 14 | 10,8468 | 0/2 |
| BF16, plugin con patch | 59,85 | 68,40 | 13 | 9,6617 | 1/3 |
| NVFP4 todo (atención incluida), kernels FP4 nativos | 56,77 | 64,68 | 20 | 10,6183 | 0/3 |
| NVFP4 todo, kernels Marlin | 60,00 | 68,44 | 21 | 10,1643 | 1/3 |
| NVFP4 expertos + MLP, atención BF16 (este repo) | 60,43 | 69,00 | 12 | 9,9701 | 1/3 |
| Este repo, kernels Marlin | 58,80 | 67,20 | 17 | 9,7266 | no disponible |

Desglose por conjunto de test (BF16 frente a esta compilación NVFP4):

| Conjunto de test | F1 BF16 | F1 NVFP4 |
|---|---:|---:|
| intent_recognition_snips_phone_english | 88,09 | 89,13 |
| intent_recognition_smp2019_phone_chinese | 88,27 | 87,15 |
| ner_conll2003_news_english | 70,99 | 78,75 |
| ner_weiboner_news_chinese | 54,15 | 56,54 |
| re_conll2004_news_english | 62,82 | 58,30 |
| re_duie_news_chinese | 82,28 | 79,75 |
| ee_casie_cybersecurity_english | 32,23 | 33,40 |
| ee_duee_finance_chinese | 0,00 | 0,44 |

Rendimiento en un GB10 (flujo único):

| Ejecución | Decode prosa tok/s | Prefill 8K tok/s | Prefill 1K tok/s | Tasa acept. MTP | Longitud media aceptada | Ejecución 320 peticiones (s) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (plugin corregido) | 21,25 | 2153 | 1942 | — | — | 677 |
| NVFP4 (este repo) | 31,93 | 3113 | 3422 | — | — | 386 |
| NVFP4 + MTP 1 | 38,36 | 3008 | 3323 | 0,858 | 1,86 | 297 |
| NVFP4 + MTP 2 | 37,04 | 3002 | 3287 | 0,723 | 2,45 | 265 |
| NVFP4 + MTP 3 | 36,04 | 2973 | 3209 | 0,573 | 2,72 | no disponible |
| NVFP4, kernels Marlin | 31,42 | 2843 | 3116 | — | — | 407 |

Nota del autor: `ee_duee_finance_chinese` puntúa casi 0 en todos los builds porque el esquema del prompt utiliza nombres de categoría y campos distintos de las etiquetas de referencia (`财经/交易-上市` frente a `公司上市`), y el modelo sigue el esquema.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 21,5 GiB en NVFP4; la memoria total requerida depende de la longitud de contexto y del batching, no disponible con precisión.
- GPU recomendadas: NVIDIA GB10 (DGX Spark, sm_121), que es el hardware sobre el que se construyó y midió el modelo. No hay datos sobre otras GPU.
- Compatibilidad con GPU de consumo: los kernels FP4 nativos requieren hardware Blackwell; no hay datos publicados sobre otras arquitecturas.
- Opciones de despliegue: vLLM 0.32.0 con el plugin xing4-vllm-plugin (commit 00f9694) y el parche `xing4-vllm-plugin-mhc-fix.patch` incluido en el repo. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31,93 tok/s de decodificación en prosa y 3113 tok/s de prefill a 8K en GB10; con MTP 1 sube a 38,36 tok/s y con MTP 2 a 37,04 tok/s. El parche MHC reduce la velocidad de decodificación de 34,78 a 31,93 tok/s y el prefill 8K de 4032 a 3113 tok/s frente al plugin sin corregir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (evaluación del autor) | Licencia | Formato |
|---|---|---|---|---|---|
| Xing4.0-29B-Intent-NVFP4 (este) | 29B totales / ~4B activos | no disponible | 60,43 (macro 8 conjuntos) | Apache 2.0 | safetensors NVFP4 |
| XingChen-AGI/Xing4.0-29B-Intent (BF16) | 29B totales / ~4B activos | no disponible | 59,85 (macro 8 conjuntos) | Apache 2.0 | safetensors BF16 |
| NVFP4 completo (atención en FP4, kernels nativos, variante experimental) | 29B totales / ~4B activos | no disponible | 56,77 | Apache 2.0 | safetensors NVFP4 |
| Modelos occidentales de extracción estructurada comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento en extracción de eventos sobre CASIE (F1 33,40) y en relaciones sobre CoNLL2004 (F1 58,30) es bajo; no es adecuado para producción sin umbrales de confianza o validación humana.
- El conjunto `ee_duee_finance_chinese` presenta un desajuste entre el esquema del prompt y las etiquetas de referencia del dataset; los F1 cercanos a 0 en ese conjunto no reflejan necesariamente una incapacidad del modelo.
- La cuantización NVFP4 introduce presiones de bucle en listas largas de argumentos si se cuantiza también la atención; el repo mantiene la atención en BF16 precisamente para evitarlo.
- El tool calling requiere `skip_special_tokens: false`; en caso contrario, las etiquetas tool_call se eliminan antes de que el parser las vea y las llamadas fallan.
- El plugin de vLLM sin el parche MHC tiene una perplejidad de 11,2248 (NVFP4) frente a 9,9701 con parche; la evaluación y el despliegue deben usar la versión corregida.
- Las mediciones se realizaron exclusivamente en un GB10 con vLLM 0.32.0; no se ha verificado el comportamiento en otras GPU ni con otros backends.
- Solo se han documentado evaluaciones en chino e inglés; el rendimiento en otros idiomas no está disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda los posibles sesgos del modelo base, cuyos datos de entrenamiento no se detallan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Xing4.0-29B-Intent-NVFP4
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-Intent
- Dataset de evaluación: https://huggingface.co/datasets/XingChen-AGI/Xing4.0-29B-Intent-oss
- Plugin de vLLM: https://github.com/XingChen-AGI/xing4-vllm-plugin (commit 00f969429546f3e8b96d68954438d04a3e79d572)
