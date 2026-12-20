# BobClawblaw/Inkling-2-Small-DERISKED-EXL3-2.5bpw-mul1

## Resumen

Inkling-2-Small-DERISKED-EXL3-2.5bpw-mul1 es una cuantización EXL3 de 2,501 bits por peso (bpw) del modelo Inkling 2 Small, publicada por el usuario BobClawblaw sobre el checkpoint base Blackfrost-Research/Inkling-2-Small-Derisked. Se trata de un modelo de arquitectura MoE (mixture of experts) con 18.432 expertos cuantizados (9.232 a 3 bits y 9.200 a 2 bits), orientado a generación de texto y conversación en inglés, y empaquetado en el formato propietario `kortexa-inkling2-exl3-v1` para su uso con el runtime TensorFold sobre Apple Silicon (Metal 4 NAX).

El pack integra el "derisking bake" del modelo base (alpha=3,8 aplicado a `wo_ud.weight` en las capas L20–L37) directamente en los pesos densos, además de un drafter especulativo nativo denominado Small DSpark (`mtp.safetensors`). Su relevancia radica en que comprime un modelo MoE de gran tamaño hasta 187,09 GiB en disco, permitiendo ejecutarlo con contexto nativo de 1.048.576 tokens en equipos Apple M5 Ultra de 256 GB y 512 GB de memoria unificada, con velocidades de decodificación de entre 54 y 110 tok/s según la carga.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con pesos densos y expertos separados; incluye drafter especulativo Small DSpark (MTP) |
| Parametros totales | no disponible (18.432 expertos cuantizados: 9.232 a 3 bits, 9.200 a 2 bits; 8 capas a 3,0 bpw y 40 capas a 2,40 bpw) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | EXL3 mixed 2,501 bpw con codebook `mul1`; densos y unembed en BF16 en disco, cuantizados en carga a Q8/64 simétrico en GPU; drafter en Q4/64 con cabeza Markov Q8/64 transpuesta |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | `kortexa-inkling2-exl3-v1` (`model-dense.safetensors`, carpeta `experts/` y `mtp.safetensors`); librería `tensorfold` |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling 2 Small, una arquitectura MoE con 48 capas cuantizadas (8 a 3,0 bpw y 40 a 2,40 bpw) y 18.432 expertos. La cuantización emplea el esquema EXL3 con codebook `mul1`, basado en un hash SWAR en registro que evita búsquedas en tablas LUT, lo que reduce el coste de decodificación. Los pesos densos y el unembed se almacenan en BF16 y se cuantizan en tiempo de carga a Q8/64 simétrico en GPU en aproximadamente 25 ms mediante TensorFold M5+ NAX. El pack incluye además el drafter especulativo nativo Small DSpark (`mtp.safetensors`), con capas Q4/64 y una cabeza Markov Q8/64 transpuesta, que acelera la decodificación mediante especulación.

Sobre el checkpoint base se ha aplicado el "derisking bake" de Blackfrost-Research/Inkling-2-Small-Derisked (alpha=3,8 sobre `wo_ud.weight` en las capas L20–L37), integrado directamente en los pesos densos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card tampoco detalla innovaciones adicionales más allá de la decodificación especulativa con Small DSpark y el soporte de modo thinking opcional (`reasoning_effort` con valores `low`, `medium` y `high`).

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento opcional mediante modo thinking, activable por petición con `reasoning_effort` (`low`, `medium`, `high`); desactivado por defecto (`--no-thinking`) para minimizar latencia.
- Tool calling y function calling, con soporte de `tool_choice: "required"` y decodificación restringida a JSON estricto mediante `xgrammar`.
- Decodificación especulativa con el drafter Small DSpark integrado, que acelera la generación en cargas de código, prosa y tool calling.
- Contexto largo nativo de hasta 1.048.576 tokens, con recuperación verificada en pruebas de needle recall a 3,5K, 11K y 23K tokens.
- Servicio concurrente multi-stream (hasta 4 streams en paralelo en el benchmark publicado).
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el modelo alcanza 94,9–99,7 tok/s en decodificación de código con caché LRU, lo que permite integrarlo en flujos de autocompletado y generación de código en un M5 Ultra sin depender de la nube.
- Atención al cliente automatizada: con 1M de tokens de contexto y decodificación de prosa a 54,4–54,9 tok/s, puede gestionar conversaciones multi-turno con historiales extensos y documentación de producto incrustada.
- Agentes con tool calling: el soporte de `tool_choice: "required"` y decodificación a 97,7 tok/s permite construir agentes que invocan funciones de forma fiable en pipelines de automatización.
- Generación de JSON estructurado: la decodificación restringida con `xgrammar` a 86,2 tok/s es adecuada para extracción de datos, validación de formularios y salidas de API estrictas.
- Análisis de documentos largos: el contexto de 1M tokens con needle recall verificado permite resumir, buscar y razonar sobre contratos, informes o bases de código extensas en una sola pasada.
- Razonamiento con esfuerzo configurable: el modo thinking con `reasoning_effort: "low"` (66,1 tok/s) permite activar razonamiento paso a paso solo en las peticiones que lo requieren, equilibrando coste y precisión.
- Servicio multi-usuario en estación de trabajo: con 4 streams concurrentes y 108,7–110,7 tok/s agregados, puede atender a varios usuarios simultáneamente en un único M5 Ultra de 512 GB.
- Co-residencia con otros modelos: el pack cabe en ~250 GiB de pico con contexto de 1M, lo que permite ejecutarlo junto a otro modelo de 2,5 bpw en un mismo equipo de 512 GB.

## Benchmarks y rendimiento

Calidad de cuantización frente a la referencia MXFP8-Derisked Gold (32.736 tokens):

| Dominio | Tokens | KL | RKL | Top-1 Agree | Top-5 Agree | Gold PPL | Quant PPL | Δ PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Overall | 32.736 | 0,02110 | 0,02292 | 94,46% | 99,90% | 4,825 | 4,879 | +1,10% |
| Code | 8.184 | 0,02054 | 0,02477 | 97,17% | 99,93% | 1,558 | 1,581 | +1,47% |
| Wiki | 8.184 | 0,02067 | 0,02207 | 94,39% | 99,84% | 4,775 | 4,828 | +1,12% |
| Technical | 8.184 | 0,01890 | 0,01957 | 93,61% | 99,93% | 9,087 | 9,175 | +0,97% |
| C4 | 8.184 | 0,02428 | 0,02527 | 92,69% | 99,90% | 8,022 | 8,090 | +0,84% |

Rendimiento medido en Apple M5 Ultra de 512 GB con TensorFold Metal 4 NAX (commit `0fa1673db`, `--no-thinking` por defecto, Small DSpark activado):

| Benchmark | Resultado |
|---|---:|
| Decodificación de código (300 tok, caché LRU) | 94,9–99,7 tok/s (58,0 ms/ronda) |
| Decodificación de prosa (200 tok, B-trees) | 54,4–54,9 tok/s (41,9–43,0 ms/ronda) |
| Decodificación con tool calling (`tool_choice: "required"`) | 97,7 tok/s (48,3 ms/ronda) |
| JSON estricto (`xgrammar`) | 86,2 tok/s (46,5 ms/ronda) |
| Thinking opcional (`reasoning_effort: "low"`) | 66,1 tok/s (44,0 ms/ronda) |
| Decodificación concurrente de 4 streams | 108,7–110,7 tok/s agregados |
| Prefill de 3,5K (needle recall PASS) | 1.601 tok/s (2,21 s TTFT) |
| Prefill de 11K (needle recall PASS) | 1.675 tok/s (6,59 s TTFT) |
| Prefill de 23K (needle recall PASS) | 1.674 tok/s (13,77 s TTFT) |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Huella en disco: 187,09 GiB; pesos residentes más scratch: 203,08 GiB con Metal 4 NAX y cuantización en carga Q8/64 de densos y unembed.
- Contexto de 1M tokens: 36,92 GiB por stream más 4,02 GiB del drafter Small DSpark.
- Apple M5 Ultra de 512 GB: configuración de referencia con `INKLING2_LOAD_LIMIT_GB=440`, `--parallel 4 --context 1048576`; también permite co-residencia con un segundo modelo de 2,5 bpw en ~250 GiB de pico (`INKLING2_LOAD_LIMIT_GB=272 --parallel 1 --context 1048576 --prompt-cache-gib 6`).
- Apple M5 Ultra de 256 GB: configuración con `INKLING2_LOAD_LIMIT_GB=235 --parallel 1 --context 262144`.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) ni en aceleradores de 80 GB; el pack está diseñado específicamente para memoria unificada de Apple Silicon.
- Despliegue: exclusivamente mediante TensorFold (`zig build native -Doptimize=ReleaseFast -Dcpu=native`, rama `inkling2-small-metal` en el commit `0fa1673db` o posterior, que corrige un error de cálculo de presupuesto por token del DSpark de 128× en `inkling2_small.zig`). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks (54,4–110,7 tok/s en decodificación según carga; 1,6K tok/s en prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-DERISKED-EXL3-2.5bpw-mul1 | no disponible (MoE, 18.432 expertos, 2,501 bpw) | 1.048.576 | 94,9–99,7 tok/s en código; ΔPPL +1,10% frente a MXFP8 | no disponible | Hugging Face (99 descargas, 0 likes); runtime TensorFold |
| Blackfrost-Research/Inkling-2-Small-Derisked (base) | no disponible | no disponible | referencia MXFP8-Derisked Gold (PPL 4,825) | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash 2,5bpw | no disponible | 1M (según la model card, en co-residencia) | no disponible | no disponible | mencionado en la model card como co-residente en 512 GB |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría más allá de las referencias citadas en la model card.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Blackfrost-Research/Inkling-2-Small-Derisked antes de cualquier despliegue en producción.
- Solo inglés: los metadatos indican `en` como único idioma soportado; el rendimiento en castellano u otros idiomas no está garantizado.
- Dependencia total de TensorFold: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue a entornos Apple Silicon con el runtime específico.
- Requisitos de hardware muy altos: 187,09 GiB en disco y más de 200 GiB de memoria residente; no es viable en GPU de consumo ni en servidores x86 convencionales sin memoria unificada de gran capacidad.
- Versión mínima del runtime: es obligatorio usar TensorFold en el commit `0fa1673db` o posterior de la rama `inkling2-small-metal`; versiones anteriores tienen un error de presupuesto por token del DSpark que limita la admisión de contexto largo con memoria ajustada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; el modelo es de generación de texto y debe validarse en el dominio de uso.
- Sesgos: no se documenta información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Modo thinking desactivado por defecto: las respuestas sin `reasoning_effort` no realizan razonamiento explícito, lo que puede reducir la precisión en tareas complejas si no se activa manualmente.
- Calidad de cuantización: la pérdida frente a la referencia MXFP8 es de +1,10% de perplejidad global y +1,47% en código; en tareas sensibles a la precisión numérica conviene validar el impacto.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Inkling-2-Small-DERISKED-EXL3-2.5bpw-mul1
- Modelo base: https://huggingface.co/Blackfrost-Research/Inkling-2-Small-Derisked
- Runtime TensorFold (rama `inkling2-small-metal`): https://github.com/BobClawblaw/TensorFold/tree/inkling2-small-metal
- Receta y scripts del cuantizador: https://github.com/BobClawblaw/inkling2-small-derisked-exl3-m5-ultra
- Telemetría y catálogo de recetas: https://recipes.c21r.com/
