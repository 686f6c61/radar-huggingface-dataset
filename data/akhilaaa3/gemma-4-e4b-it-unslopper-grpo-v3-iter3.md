# akhilaaa3/gemma-4-E4B-it-unslopper-grpo-v3-iter3

## Resumen

`akhilaaa3/gemma-4-E4B-it-unslopper-grpo-v3-iter3` es un ajuste fino (fine-tune) del modelo `google/gemma-4-E4B-it` orientado a una tarea muy concreta: reescribir texto generado por IA y markdown desordenado para convertirlo en prosa humana clara y directa sin perder informacion factual. Lo desarrolla el usuario `akhilaaa3` en el marco de la competicion WhiteCircle Halo (pista `ft-gemma`, equipo liderado por `@adola700`).

El modelo parte de la arquitectura Gemma 4 (variante E4B, con 7.941.100.874 parametros segun los metadatos del Hub) y se entrena en dos fases: un SFT con 5.623 ejemplos (53 % humanos y 47 % generados por un profesor Gemini 4 Neon) y tres iteraciones de GRPO offline con recompensas centradas en calibracion de cobertura, densidad informativa, cumplimiento de formato y vetos de alucinacion.

Su relevancia radica en que expone siete controles explicitos por prompt (cobertura, audiencia, formato, tono, nivel de recorte, nivel de hype y elementos a preservar) y publica resultados verificados frente al modelo base en metricas de slop estructural, MAE de cobertura y comparaciones ciegas H2H. Es un modelo de nicho, no un asistente generalista, y su uso principal es post-procesado de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.941.100.874 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16 por el metodo de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `google/gemma-4-E4B-it` y se entrena con `attn_implementation: sdpa` en BF16 completo y con `enable_thinking=False`. No se documentan cambios arquitectonicos sobre el base; el trabajo se concentra en el ajuste de comportamiento mediante dos fases.

La primera fase es un SFT estilo Halo con 5.623 ejemplos libres de esloganes, compuestos por un 53 % de textos humanos y un 47 % generados por el profesor Gemini 4 Neon (receta `unslopper/recipes/ft_gemma4_e4b_sft_v3_scaled.yaml`). La segunda fase aplica tres iteraciones de GRPO offline con una recompensa compuesta que, de forma destacable, fija a cero los terminos de lista negra de palabras "slop" (`w_clean=0.0`) y de baja perplejidad (`w_ppl=0.0`). En su lugar optimiza la calibracion de cobertura mediante un verificador de dos pasadas sin fuente (`Qwen/Qwen3-8B`), la densidad informativa con una puerta de cobertura cuadratica, el cumplimiento de formato con guardas de sangrado (bleed guards), la parafrasis anti-copia perezosa (`copy_5gram <= 0.30`) y vetos duros de fidelidad factual, supervivencia de "pins" y bucles de repeticion, con `kl_beta=0.08`.

## Capacidades

- Generacion y reescritura de texto en prosa a partir de salidas de otros modelos.
- Control explicito por prompt mediante siete parametros: `coverage` (50, 70, 90, 100, auto), `audience` (eli5, plain, technical, expert), `format` (prose, bullets, post, thread, qa), `tone` (direct, neutral, conversational), `cut` (light, normal, brutal), `hype` (off, low, med, high) y `preserve` (none, numbers, code, quotes, links).
- Limpieza de markdown y reduccion de "slop" estructural y de tabla.
- Calibracion de cobertura: el modelo ajusta cuanto detalle conserva segun la instruccion.
- Preservacion de elementos sensibles (numeros, codigo, citas, enlaces) cuando se activa el control correspondiente.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling, uso de agentes y razonamiento multi-paso: no documentados; el modo thinking esta desactivado por diseno (`enable_thinking=False`).
- Vision y audio: no documentados.

## Casos de uso

- Post-procesado de respuestas de LLM en produccion: enviar la salida de un asistente conversacional a este modelo con `cut=normal` y `hype=off` para eliminar muletillas, relleno y markdown innecesario antes de mostrarla al usuario final.
- Normalizacion de documentacion tecnica: convertir notas generadas por IA con `format=prose`, `audience=technical` y `preserve=code,numbers` para obtener guias legibles sin perder bloques de codigo ni cifras.
- Redaccion de resumenes ejecutivos: usar `coverage=70` y `audience=plain` sobre informes largos para producir resumenes con densidad informativa controlada y sin frases de relleno.
- Limpieza de hilos y publicaciones para redes: `format=thread` o `format=post` con `tone=direct` para transformar borradores generados por IA en publicaciones concisas.
- Generacion de preguntas y respuestas: `format=qa` con `preserve=quotes,links` para construir FAQ a partir de transcripciones o articulos sin alterar citas ni enlaces.
- Evaluacion de calidad de texto generado: usar los controles de cobertura como sonda para medir cuanto detalle conserva una reescritura, util en pipelines de evaluacion interna (la model card reporta una mejora de 3,2x en `CovR` frente al base).
- Reescritura para audiencias no tecnicas: `audience=eli5` y `cut=brutal` sobre documentacion tecnica destinada a usuarios finales.

## Benchmarks y rendimiento

Resultados publicados en la model card frente al modelo base `google/gemma-4-E4B-it` (evaluacion held-out con semillas 42, 43 y 44):

| Metrica (held-out estricto) | Base E4B | unslopper-grpo | Delta |
|---|---:|---:|---:|
| Recompensa `eval_main` (3 semillas) | 0,553 ± 0,013 | 0,624 ± 0,019 | +0,071 (>5 sigma) |
| Coverage MAE | 0,179 | 0,117 | -35 % |
| Counterfactual Coverage Steering (CovR) | 0,27 | 0,87 | 3,2x |
| Pin Survival % | 96,5 % | 96,8 % (3,90x comp) | +0,3 pp |
| Format Compliance | 0,95 | 0,99 | +0,04 |
| Held-Out Table Slop (Slop1k, `w_clean=0`) | 50,3 | 26,7 | -47 % |
| Held-Out Structural Slop (Str1k) | 2,17 | 0,48 | -78 % |
| Goldilocks PPL % (`w_ppl=0`) | 54,2 % | 66,2 % | +12,0 pp |
| Blind Gemini 4 Neon H2H vs Base (25 pares) | 0W-25L | 25W-0L (100 %) | Slop 3,92 a 1,60 |
| Late-2026 Frontier OOD (136, DeepSeek-V4.1 + Kimi-3.1) | 0,662 | 0,765 | +0,103 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (7,94 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; el tamano del repositorio es de 15,9 GB.
- En cuantizacion de 8 bits el peso ronda los 8 GB; en 4 bits, unos 4 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado; GPUs consumer de 8-12 GB solo con cuantizacion agresiva.
- Cabe en GPU consumer: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: no documentadas por el autor. El script de evaluacion se ejecuta dentro de la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`. Al ser pesos safetensors de un modelo Gemma 4, deberia ser compatible con frameworks estandar de inferencia (vLLM, TGI, transformers), aunque no hay confirmacion en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `akhilaaa3/gemma-4-E4B-it-unslopper-grpo-v3-iter3` | 7,94 B | no disponible | Reescritura controlada anti-slop | gemma | Hugging Face (28 descargas, 1 like) |
| `google/gemma-4-E4B-it` (base) | 7,94 B | no disponible | Asistente generalista | gemma | Hugging Face |
| `Qwen/Qwen3-8B` | ~8 B | no disponible | Asistente generalista; usado como verificador en el entrenamiento | no disponible en esta ficha | Hugging Face |

La comparativa con alternativas especializadas en reescritura o eliminacion de slop no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: esta disenado para reescritura y control de estilo, no como asistente generalista; su rendimiento en tareas abiertas de razonamiento o codigo no esta documentado.
- Riesgo de alucinacion: aunque el entrenamiento incluye vetos de fidelidad factual y supervivencia de pins, toda reescritura puede introducir o eliminar matices; conviene revisar en dominios sensibles.
- El control `cut=brutal` y `coverage` bajo pueden descartar informacion relevante por diseno.
- Idiomas soportados no documentados; el entrenamiento se describe con ejemplos en ingles, por lo que el comportamiento en castellano no esta verificado.
- Licencia `gemma`: sujeta a los terminos de uso de Gemma, con restricciones y obligaciones especificas para uso comercial que deben revisarse antes de desplegar.
- El modo thinking esta desactivado (`enable_thinking=False`), por lo que no se beneficia de razonamiento extendido.
- Resultados de benchmarks publicados por el propio autor en la model card; no hay evaluacion independiente.
- Repositorio con muy poca traccion (28 descargas, 1 like) y creado en diciembre de 2026; sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhilaaa3/gemma-4-E4B-it-unslopper-grpo-v3-iter3
- Dataset y trayectorias: https://huggingface.co/datasets/akhilaaa3/unslopper-ft-gemma-data
- Demo interactiva (Space): https://huggingface.co/spaces/akhilaaa3/halo-controllable-unslopper
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
