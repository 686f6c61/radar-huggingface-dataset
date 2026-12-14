# akhilaaa3/unslopper-grpo

## Resumen

Unslopper-GRPO es un ajuste fino del modelo `google/gemma-4-E4B-it` orientado a una tarea muy concreta: reescribir texto generado por IA (o markdown desordenado) para convertirlo en prosa humana clara y directa sin perder informacion factual. Lo desarrolla el usuario `akhilaaa3` en el contexto de la competicion WhiteCircle Halo (pista `ft-gemma`, equipo liderado por `@adola700`), y se publica bajo licencia Gemma.

El modelo parte de una arquitectura transformer densa con aproximadamente 7.941 millones de parametros segun los metadatos del Hub, con un repositorio de 15,9 GB en formato safetensors y BF16 completo. No se especifica la longitud de contexto en la informacion disponible, aunque hereda la del modelo base Gemma 4 E4B.

Su relevancia es acotada pero clara: no compite en razonamiento general ni en codigo, sino en controlabilidad estilistica. Expone siete controles explicitos de prompt (cobertura, audiencia, formato, tono, nivel de recorte, nivel de hype y elementos a preservar) y ha sido entrenado con SFT y tres iteraciones de GRPO offline para calibrar esos controles. Es un modelo de nicho, con cero descargas en el momento de redactar esta ficha, pensado para pipelines de post-procesado de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Gemma 4 E4B) |
| Parametros totales | 7.941.100.874 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Gemma |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-E4B-it |
| Implementacion de atencion | sdpa |
| Modo thinking | Desactivado (`enable_thinking=False`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo en BF16 sobre `google/gemma-4-E4B-it`, sin cambios arquitectonicos declarados. El entrenamiento se estructura en dos fases. La primera es un SFT con el framework Halo sobre 5.623 ejemplos, compuestos en un 53% por texto humano sin eslóganes y un 47% por ejemplos generados por un "Gemini 4 Neon Teacher". La segunda fase consiste en tres iteraciones de GRPO offline, tambien con Halo.

El diseno de la recompensa es lo mas interesante tecnicamente. Se anulan explicitamente dos senales habituales: la lista negra de palabras "slop" (`w_clean=0.0`) y la recompensa por baja perplejidad (`w_ppl=0.0`). En su lugar se optimizan: calibracion de cobertura mediante un verificador de dos pasadas sin fuente (`Qwen/Qwen3-8B`), densidad informativa con compuerta de cobertura cuadratica, cumplimiento de formato con proteccion contra sangrado entre formatos, parafraseo anti-copia perezosa (limite `copy_5gram <= 0.30`) y vetos duros por fallos factuales, pins y bucles de repeticion, con `kl_beta=0.08`.

## Capacidades

- Reescritura controlada de texto: transforma salidas de IA prolijas en prosa concisa mediante siete controles de prompt (`coverage`, `audience`, `format`, `tone`, `cut`, `hype`, `preserve`).
- Calibracion de cobertura: el control `coverage` admite valores 50, 70, 90, 100 o `auto`, y el modelo ajusta cuanto contenido conserva del original.
- Adaptacion de audiencia: `eli5`, `plain`, `technical` y `expert`.
- Formatos de salida: `prose`, `bullets`, `post`, `thread` y `qa`.
- Preservacion selectiva: `none`, `numbers`, `code`, `quotes` y `links`, con vetos factuales que protegen esos elementos.
- Control de tono (`direct`, `neutral`, `conversational`) y de intensidad de recorte (`light`, `normal`, `brutal`).
- Reduccion de hype: cuatro niveles (`off`, `low`, `med`, `high`).
- Generacion de texto general heredada del modelo base Gemma 4 E4B.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Post-procesado de respuestas de chatbots: colocar Unslopper-GRPO como segunda etapa tras un LLM generador para recortar relleno y hype antes de mostrar la respuesta al usuario, usando `cut=brutal` y `hype=off`.
- Limpieza de documentacion tecnica generada por IA: convertir borradores con markdown desordenado en prosa clara con `format=prose` y `preserve=code` para no romper bloques de codigo.
- Adaptacion de contenido por audiencia: regenerar un mismo texto en version `eli5` para usuarios noveles y `expert` para documentacion interna, manteniendo `preserve=numbers`.
- Resumen con cobertura controlada: usar `coverage=70` o `coverage=90` para condensar actas, informes o articulos largos conservando una fraccion explicita del contenido original.
- Generacion de hilos y posts para redes: `format=thread` o `format=post` con `tone=conversational` y `hype=low` para producir contenido sin grandilocuencia.
- Normalizacion de corpus para entrenamiento: pasar grandes volumenes de texto sintetico por el modelo para reducir "slop" estructural (`Str1k` cae un 78% segun el autor) antes de usarlo en datasets.
- Auditoria de estilo en pipelines editoriales: detectar y reescribir pasajes con densidad informativa baja usando la metrica de cobertura como senal.

## Benchmarks y rendimiento

Resultados declarados por el autor frente al base `google/gemma-4-E4B-it`, con tres semillas (42, 43, 44) sobre conjuntos estrictamente held-out. No se han verificado de forma independiente.

| Metrica (held-out) | Base E4B | unslopper-grpo | Delta |
|---|---:|---:|---:|
| Reward `eval_main` (3 semillas) | 0,553 ± 0,013 | 0,624 ± 0,019 | +0,071 (>5 sigma) |
| Coverage MAE (menor es mejor) | 0,179 | 0,117 | -35% |
| Counterfactual Coverage Steering (CovR) | 0,27 | 0,87 | 3,2x |
| Pin Survival % | 96,5% | 96,8% | +0,3 pp |
| Format Compliance | 0,95 | 0,99 | +0,04 |
| Held-Out Table Slop (Slop1k, menor es mejor) | 50,3 | 26,7 | -47% |
| Held-Out Structural Slop (Str1k, menor es mejor) | 2,17 | 0,48 | -78% |
| Goldilocks PPL % | 54,2% | 66,2% | +12,0 pp |
| Blind Gemini 4 Neon H2H (25 pares) | 0W-25L | 25W-0L | Slop 3,92 -> 1,60 |
| Late-2026 Frontier OOD (136 casos) | 0,662 | 0,765 | +0,103 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica conviene reservar 20-24 GB.
- Cuantizacion a 8 bits: alrededor de 8 GB de pesos; a 4 bits, alrededor de 4-5 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en BF16 con concurrencia; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en BF16 sin batching agresivo.
- Cabe en GPU de consumo: si en BF16 en RTX 4090 y RTX 3090 (24 GB) con contexto moderado; en 4 bits cabria en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI o transformers con `attn_implementation: sdpa`; llama.cpp/Ollama solo si se generan cuantizaciones GGUF propias, ya que no se publican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unslopper-grpo | 7,94 B | no disponible | Reescritura controlada / anti-slop | Gemma | Hugging Face |
| google/gemma-4-E4B-it | ~8 B | no disponible | LLM generalista | Gemma | Hugging Face |
| Qwen3-8B | 8 B | no disponible | LLM generalista, usado como verificador en el entrenamiento | Apache 2.0 | Hugging Face |

La comparacion directa con alternativas de la misma tarea (modelos especificos de "des-sloppificacion") no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: no esta pensado para razonamiento general, codigo o matematicas; su rendimiento en esas tareas no se documenta y probablemente degrade respecto al base.
- Riesgo de alucinacion: aunque el entrenamiento incluye vetos factuales y proteccion de pins, la reescritura puede introducir imprecisiones; conviene validar en produccion.
- Idiomas: no se declaran idiomas soportados; el dataset de entrenamiento parece centrado en ingles, por lo que el comportamiento en castellano es incierto.
- Contexto: no se especifica la ventana, lo que limita la planificacion de pipelines con documentos largos.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de desplegar.
- Cero adopcion: 0 descargas y 0 likes en el momento de la ficha; sin validacion independiente de los benchmarks declarados.
- Fecha de creacion futura (2026-12-12) en los metadatos, lo que sugiere datos inconsistentes o un entorno de publicacion sintetico.
- Sin cuantizaciones oficiales publicadas; el despliegue eficiente requiere generarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhilaaa3/unslopper-grpo
- Dataset y trayectorias: https://huggingface.co/datasets/akhilaaa3/unslopper-ft-gemma-data
- Demo interactiva (Space): https://huggingface.co/spaces/akhilaaa3/halo-controllable-unslopper
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
