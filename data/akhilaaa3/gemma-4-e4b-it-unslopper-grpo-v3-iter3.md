# akhilaaa3/gemma-4-E4B-it-unslopper-grpo-v3-iter3

## Resumen

Gemma-4 E4B-it Controllable Unslopper es un ajuste fino (fine-tuning) del modelo multimodal `google/gemma-4-E4B-it` de Google, desarrollado por el usuario `akhilaaa3` para la competición WhiteCircle Halo (pista `ft-gemma`). El modelo resuelve un problema muy concreto: transformar prosa inflada, jerga corporativa, markdown ruidoso o "slop" generado por IA en texto humano directo y conciso, con control explícito sobre siete dimensiones de estilo mediante etiquetas en el prompt.

El entrenamiento se realizó en dos fases: un SFT con 5.623 ejemplos (53% humanos sin eslóganes, 47% generados por un profesor Gemini 4 Neon) seguido de tres iteraciones de GRPO offline con recompensas centradas en calibración de cobertura, densidad léxica, cumplimiento de formato y vetos factuales. Los pesos completos declarados en el Hub suman 7.941.100.874 parámetros (aproximadamente 8B), con un repositorio de 15,9 GB en safetensors.

La relevancia actual del modelo es acotada pero clara: demuestra que un ajuste fino con RL offline puede mejorar de forma medible la capacidad de un modelo base para reescribir y "des-slopificar" texto, con ganancias verificadas en tres semillas y una comparación ciega favorable frente al modelo base. No obstante, es un artefacto de competición con cero descargas y sin pipeline declarado, por lo que debe evaluarse como experimento reproducible más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), ajuste fino sobre `google/gemma-4-E4B-it`; `attn_implementation: sdpa` |
| Parametros totales | 7.941.100.874 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer multimodal de la familia Gemma 4 con aproximadamente 8B parámetros, y se entrena en BF16 completo con `enable_thinking=False` y atención SDPA. La primera fase (Halo SFT) usa 5.623 ejemplos de la receta `unslopper/recipes/ft_gemma4_e4b_sft_v3_scaled.yaml`, compuestos por un 53% de texto humano sin eslóganes y un 47% de ejemplos generados por un profesor Gemini 4 Neon.

La segunda fase aplica tres iteraciones de GRPO offline (receta `unslopper/recipes/ft_gemma4_e4b_offline_grpo.yaml`) con `kl_beta=0.08`. Las recompensas excluyen explícitamente el castigo por palabras "slop" (`w_clean=0.0`) y por baja perplejidad (`w_ppl=0.0`), y en su lugar optimizan: calibración de cobertura mediante un verificador de dos pasadas `Qwen/Qwen3-8B` sin fuente, densidad de palabras con puerta cuadrática de cobertura, cumplimiento de formato con protecciones contra sangrado entre formatos, paráfrasis anti-copia (`copy_5gram <= 0.30`) y vetos duros de factualidad, pines y bucles de repetición. La innovación técnica destacable es precisamente este diseño de recompensas, que evita el atajo trivial de "eliminar palabras prohibidas" y obliga al modelo a aprender control real de cobertura y formato.

## Capacidades

- Reescritura controlada de texto: convierte prosa inflada, jerga corporativa y markdown ruidoso en texto directo.
- Control mediante siete etiquetas de prompt: `coverage` (50/70/90/100/auto), `audience` (eli5/plain/technical/expert), `format` (prose/bullets/post/thread/qa), `tone` (direct/neutral/conversational), `cut` (light/normal/brutal), `hype` (off/low/med/high) y `preserve` (none/numbers/code/quotes/links).
- Calibración de cobertura: el modelo ajusta la longitud y densidad del resumen al nivel solicitado, con un error absoluto medio (MAE) de cobertura de 0,117 frente a 0,179 del base.
- Preservación de elementos sensibles: números, código, citas y enlaces pueden fijarse mediante `preserve`, con una supervivencia de pines del 96,8%.
- Cumplimiento de formato: 0,99 de adherencia al formato solicitado, con protecciones contra mezcla de formatos.
- Capacidades heredadas del base Gemma 4 (multimodalidad, generación de texto): no verificadas específicamente en la model card.
- Tool calling / function calling: no disponible.
- Modo thinking: desactivado explícitamente (`enable_thinking=False`).

## Casos de uso

- Limpieza de documentación técnica: aplicar `[format=prose|tone=direct|cut=normal|preserve=code,links]` a READMEs y guías generadas por IA para eliminar relleno sin perder bloques de código ni enlaces.
- Resumen ejecutivo con cobertura fija: usar `[coverage=50|audience=expert]` para condensar informes largos a la mitad de su extensión manteniendo los datos clave, gracias a la calibración de cobertura entrenada.
- Adaptación de audiencia: reescribir el mismo texto con `[audience=eli5]` para materiales divulgativos y con `[audience=technical]` para documentación de API, reutilizando el mismo modelo.
- Moderación de estilo en publicaciones: convertir borradores con hype excesivo en posts neutros mediante `[hype=off|tone=neutral]`, útil en comunicación corporativa o prensa.
- Preparación de hilos y posts para redes: `[format=thread|cut=brutal]` para fragmentar un artículo en mensajes cortos y directos.
- Normalización de QA interna: `[format=qa|preserve=numbers]` para transformar transcripciones o notas en pares pregunta-respuesta conservando cifras exactas.
- Preprocesado de datasets: aplicar el modelo como filtro de "des-slopificación" sobre corpus generados sintéticamente antes de usarlos en otros entrenamientos, dado su rendimiento en métricas de slop estructural.

## Benchmarks y rendimiento

Resultados verificados frente al modelo base `google/gemma-4-E4B-it` con tres semillas (42, 43, 44), según la model card:

| Metrica (held-out estricto) | Base E4B | Entrenado (v3-iter3) | Delta |
|---|---:|---:|---:|
| Reward `eval_main` (3 semillas) | 0,553 ± 0,013 | 0,624 ± 0,019 | +0,071 (>5σ) |
| MAE de cobertura | 0,179 | 0,117 | -35% |
| Steering contrafactual de cobertura (CovR) | 0,27 | 0,87 | 3,2× |
| Supervivencia de pines | 96,5% | 96,8% (3,90× comp) | +0,3 pp |
| Cumplimiento de formato | 0,95 | 0,99 | +0,04 |
| Slop de tabla held-out (Slop1k) | 50,3 | 26,7 | -47% |
| Slop estructural held-out (Str1k) | 2,17 | 0,48 | -78% |
| Goldilocks PPL | 54,2% | 66,2% | +12,0 pp |
| H2H ciego Gemini 4 Neon vs base (25 pares) | 0W–25L | 25W–0L (100%) | Slop 3,92 → 1,60 |
| OOD frontier late-2026 (136 casos) | 0,662 | 0,765 | +0,103 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas de la tarea de des-slopificación y del pipeline de evaluación del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 20-24 GB como mínimo.
- Cuantización a 8 bits: en torno a 8-9 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 sin compromisos; RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, en GPUs de 12-16 GB (RTX 4080, 4070 Ti Super), aunque sin versiones GGUF publicadas habría que generarlas.
- Opciones de despliegue: vLLM, TGI o transformers con `attn_implementation: sdpa`; llama.cpp/Ollama requerirían conversión a GGUF no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-unslopper-grpo-v3-iter3 | ~7,9B | no disponible | Reescritura controlada (SFT + GRPO offline) | gemma | Hub, 0 descargas |
| google/gemma-4-E4B-it (base) | ~8B | no disponible | Modelo generalista multimodal | gemma | Hub, ampliamente usado |
| Qwen/Qwen3-8B | ~8B | no disponible | Modelo generalista; usado aquí como verificador | Apache 2.0 (según el modelo original) | Hub |

La comparación con alternativas de la misma categoría (modelos especializados en reescritura o "de-sloppificación") no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de competición: cero descargas y cero likes en el Hub; no hay evidencia de uso en producción ni revisión independiente.
- Las métricas proceden del pipeline de evaluación del propio autor, con verificador `Qwen/Qwen3-8B` y recompensas diseñadas por él; el sesgo de evaluación es plausible.
- El modo thinking está desactivado, lo que puede limitar tareas de razonamiento complejo heredadas del base.
- No se documentan idiomas soportados; el entrenamiento se centra en inglés ("eli5", "slop", datos de Gemini), por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación y de alteración de hechos al reescribir: los vetos factuales reducen pero no eliminan este riesgo; conviene revisar manualmente textos con datos sensibles.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los Gemma Terms of Use antes de cualquier despliegue.
- No hay pesos cuantizados ni GGUF publicados, lo que dificulta el despliegue en hardware de consumo.
- El formato de pesos es safetensors en BF16 (15,9 GB), sin pipeline declarado en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhilaaa3/gemma-4-E4B-it-unslopper-grpo-v3-iter3
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset y trayectorias: https://huggingface.co/datasets/akhilaaa3/unslopper-ft-gemma-data
- Demo interactiva (Space): https://huggingface.co/spaces/akhilaaa3/halo-controllable-unslopper
- Repositorio Halo: https://github.com/whitecircle/halo
