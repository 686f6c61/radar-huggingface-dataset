# LogicBombaklot/Ling-3.3-Flash-PIMP-Q-RCO-140GB-GGUF

## Resumen

Ling-3.3-Flash-PIMP-Q-RCO-140GB-GGUF es una cuantización GGUF de 139,85 GB (130,24 GiB) del modelo inclusionAI/Ling-3.3-flash, publicada por LogicBombaklot. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura híbrida de atención lineal y atención completa, de 563,95 mil millones de parámetros totales y unos 25 mil millones activos por token, con una longitud de contexto nativa de 1.048.576 tokens (1M).

El problema que resuelve esta release es la viabilidad de ejecutar un modelo de clase 560B: comprime el checkpoint oficial FP8 (~566,5 GB) en un 4,05× hasta un GGUF estándar compatible con llama.cpp, reteniendo el 100 % de los 512 expertos enrutados sin cuantización IQ1_S de extrema agresividad (1,98 bits por peso). Según la model card, mantiene un 97,15 % de retención de perplejidad frente al modelo profesor y añade una calibración de eficiencia de razonamiento (WSP/GEPA-WSP) fusionada en los propios pesos, sin LoRA externos en tiempo de ejecución.

Es relevante para desarrolladores e investigadores que necesiten evaluar o desplegar modelos de contexto muy largo con razonamiento en entornos de memoria unificada de 192 GB, ya que el conjunto con KV cache f16 nativo a 1M y el modelo borrador especulativo DSpark queda alrededor de 160,7 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 72 capas (63 capas de atención lineal KDA + 9 capas de atención completa CSA/MLA), 4 capas FFN densas (blk.0-3), 68 bloques de 512 expertos enrutados con enrutamiento agrupado (8 activos + 1 compartido) |
| Parametros totales | 563,95B en el backbone de texto (547,61B en expertos enrutados); 563.946.483.520 según metadatos del Hub |
| Parametros activos | 25B |
| Longitud de contexto | 1.048.576 tokens (1M) nativa |
| Tipos de cuantizacion | GGUF cuantizado a 1,98 bpw (formato PIMP-Q-RCO propio del autor); KV cache en f16 para contexto completo; modelo borrador DSpark en Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | MIT para la cuantización; el checkpoint base hereda la licencia de inclusionAI/Ling-3.3-flash (no detallada en la información disponible) |
| Formato de pesos | GGUF (5 shards independientes, librería llama.cpp, arquitectura bailingmoe3) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de 72 capas que combina 63 capas de atención lineal KDA con 9 capas de atención completa CSA/MLA en una proporción 7:1, lo que permite el contexto nativo de 1M tokens con un coste de atención sublineal en la mayoría de capas. Las cuatro primeras capas son FFN densas y las 68 restantes agrupan 512 expertos enrutados por capa, con 8 expertos activos más un experto compartido por token. El modelo base se distribuye oficialmente en F8_E4M3 + BF16 con ~566,5 GB.

La contribución principal de esta release es el proceso de cuantización y calibración: el autor comprime a 1,98 bits por peso con un esquema denominado PIMP-Q, sin recurrir a IQ1_S, y fusiona en los pesos una calibración de eficiencia de razonamiento (WSP / GEPA-WSP / Concept-Country) entrenada sobre 12 tareas reservadas con un límite de 8.192 tokens por generación. Según la model card, esa calibración reduce los tokens de razonamiento un 52,4 % de media sin degradar la paridad en modo no-thinking (`enable_thinking: false`). La model card no detalla la composición del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento explícito con modo thinking, con etiquetas think gestionadas por la plantilla de chat Jinja embebida en el GGUF.
- Comprensión de contexto muy largo: hasta 1.048.576 tokens nativos.
- Decodificación especulativa opcional mediante el modelo borrador DSpark Q8_0 (6,37 GiB, 6,43B parámetros, bloques de 5 tokens).
- Inferencia compatible con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Plantilla de chat oficial Jinja incrustada, sin necesidad de ficheros .jinja externos.
- No se anuncian capacidades de visión, audio ni de tool calling en la información disponible.

## Casos de uso

- Análisis de repositorios y corpus técnicos extensos: el contexto nativo de 1M tokens permite cargar documentación, código y trazas completas sin troceado agresivo ni recuperación intermedia obligatoria.
- Asistente de investigación sobre bibliografía larga: resumen y preguntas cruzadas sobre libros, tesis o colecciones de artículos que exceden las ventanas típicas de 128K.
- Evaluación local de modelos de clase 560B en una única máquina con 192 GB de memoria unificada, para experimentación académica sin clúster multinodo.
- Generación de texto con razonamiento controlado: la calibración WSP/GEPA-WSP reduce los tokens de pensamiento un 52,4 % de media según la model card, lo que abarata las inferencias razonadas en producción.
- Servicio de inferencia vía llama.cpp con DSpark para throughput especulativo: la model card reporta medias de 26,7 a 32,7 tok/s en las pruebas ejecutadas.
- Investigación en cuantización extrema de MoE: la release sirve como referencia reproducible para medir retención de logits y perplejidad (Top-5 97,42 %, PPL +0,137) frente al profesor FP8.
- Despliegue en entornos bilingües inglés-chino, como atención técnica o soporte de documentación para usuarios de habla china.

## Benchmarks y rendimiento

| Metrica | FP8 oficial (profesor) | PIMP-Q-RCO (140GB) |
|---|---|---|
| Huella total | ~566,5 GB (~8,03 bpw) | 139,85 GB / 130,24 GiB (1,98 bpw) |
| Compresion vs. FP8 | 1,00x | 4,05x |
| Top-5 token agreement (held-out) | 100,0 % | 97,42 % (KL = 0,2275 nats/tok) |
| Top-1 argmax exacto | 100,0 % | 82,82 % |
| Perplejidad de validacion (16 x 512) | 4,6831 | 4,8204 (+0,137 / 97,15 % ret.) |

Calibración de razonamiento en championship reservado de 12 tareas (límite 8.192 tokens, muestreo HF, DSpark Q8_0):

| Variante | Precisión 8K | Truncaciones | Media de tokens de pensamiento | Delta vs. base | Media DSpark |
|---|---|---|---|---|---|
| Base sin refinar | 50,0 % (6/12) | 6/12 | 6.837,8 tok | 0,0 % | 23,6 tok/s |
| Control sham | 41,7 % (5/12) | 7/12 | 6.656,1 tok | -2,7 % | 24,2 tok/s |
| WSP v3 | 91,7 % (11/12) | 1/12 | 3.935,5 tok | -42,4 % | 25,4 tok/s |
| GEPA-WSP v4.3 (esta release) | 100,0 % (12/12) | 0/12 | 3.258,2 tok | -52,4 % | 26,7 tok/s |

A 1M de contexto (KV cache f16 + DSpark Q8_0), la suite de 6 tareas reporta 100,0 % de aciertos, 698,0 tokens de pensamiento medios y hasta 37,7 tok/s. No se han publicado resultados de benchmarks estándar de referencia (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: 139,85 GB (130,24 GiB) solo para los pesos en cuantización 1,98 bpw; con KV cache f16 nativo a 1M y DSpark Q8_0 el conjunto ronda 160,7 GiB, con ~31 GiB de margen en un entorno de 192 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 192 GB o configuraciones equivalentes de memoria unificada; no cabe en GPUs consumer de 24-48 GB ni en GPUs de datacenter individuales (A100 80 GB, H100 80 GB), salvo con contexto muy reducido y cuantización adicional no publicada.
- Opciones de despliegue: llama.cpp (arquitectura bailingmoe3), con soporte de DSpark para decodificación especulativa; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: la model card reporta 26,7-32,7 tok/s medios con DSpark en las pruebas ejecutadas; el tiempo medio por tarea en el conjunto de 12 tareas fue de 154,4 s (frente a 326,4 s de la base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a profesor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inclusionAI/Ling-3.3-flash (FP8 oficial) | 563,95B (25B activos) | 1M | 100 % (profesor) | MIT | Hugging Face (~566,5 GB) |
| Ling-3.3-Flash IQ2_XS (est.) | 563,95B (25B activos) | 1M | no disponible (estimación analítica) | no disponible | no disponible |
| Ling-3.3-Flash Q4_K_M (est.) | 563,95B (25B activos) | 1M | no disponible (estimación analítica) | no disponible | no disponible |
| Ling-3.3-Flash-PIMP-Q-RCO-140GB | 563,95B (25B activos) | 1M | Top-5 97,42 %, PPL 97,15 % | MIT | Hugging Face (146,7 GB repo) |

No se dispone de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La retención de perplejidad del 97,15 % y el Top-5 del 97,42 % implican una pérdida medible de fidelidad respecto al modelo profesor FP8; el argmax exacto cae al 82,82 %.
- Los benchmarks reportados son internos del autor (12 tareas y suite de 6 tareas) y no benchmarks estándar de la industria, por lo que no son directamente comparables con MMLU o HumanEval.
- El modelo solo declara inglés y chino; no hay garantía de calidad en otros idiomas.
- El uso cubre en la práctica entornos con 192 GB de memoria unificada; por debajo de eso la ejecución a contexto completo no es viable con KV cache f16.
- Los datos de compresión de referencia IQ2_XS y 4-Bit son estimaciones analíticas del autor, no mediciones.
- El modelo base es de diciembre de 2026; pueden existir sesgos heredados del entrenamiento de inclusionAI no documentados en la ficha del cuantizador.
- La licencia de la cuantización es MIT, pero conviene verificar los términos del checkpoint base inclusionAI/Ling-3.3-flash antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.

## Enlaces

- [Hugging Face: LogicBombaklot/Ling-3.3-Flash-PIMP-Q-RCO-140GB-GGUF](https://huggingface.co/LogicBombaklot/Ling-3.3-Flash-PIMP-Q-RCO-140GB-GGUF)
- [Modelo base: inclusionAI/Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash)
- Referencia arXiv citada en las etiquetas: arxiv:2605.00649 (enlace directo no disponible)
- Modelo borrador DSpark: inclusionAI/Ling-3.3-flash-dspark (referenciado en la model card)
