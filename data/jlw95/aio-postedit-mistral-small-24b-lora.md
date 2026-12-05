# jlw95/aio-postedit-mistral-small-24b-lora

## Resumen

El modelo `jlw95/aio-postedit-mistral-small-24b-lora` es un adaptador LoRA (entrenado con QLoRA) sobre Mistral Small 24B Instruct 2501, desarrollado por el usuario jlw95. Su funcion no es traducir desde cero, sino actuar como post-editor de traducciones al ingles de inscripciones griegas antiguas: recibe una traduccion borrador y la reescribe para ajustarla al estilo editorial de un corpus epigrafico concreto, principalmente Attic Inscriptions Online (AIO), aunque tambien se entreno con IRCyr, IAph, IGCyr, IOSPE, ISicily, IIP y EAGLE.

El adaptador es la tercera etapa de un pipeline RAG (`aio_rag`): recuperacion de paralelos mediante BM25 sobre 4-gramas de caracteres, generacion de un borrador por un LLM fuerte, post-edicion con este adaptador y, obligatoriamente, una comprobacion final cambio por cambio contra el griego original. El autor advierte explicitamente que sin esa cuarta etapa el adaptador inventa nombres, fechas y formulas, omite clausulas, elimina corchetes editoriales y puede entrar en bucles en pasajes largos.

Se trata de un modelo de nicho, con 9 descargas y 0 likes en el momento de la consulta, orientado a investigadores en epigrafia y humanidades digitales. El repositorio ocupa 0,4 GB (solo los pesos del adaptador, no el modelo base) y se distribuye bajo licencia Apache 2.0. El contexto de trabajo esta limitado a 2.048 tokens, con particion de textos largos por lineas griegas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer denso (Mistral Small 24B Instruct 2501) |
| Parametros totales | 24B en el modelo base; el adaptador LoRA es de rango 16 sobre todas las proyecciones de atencion y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima de entrenamiento e inferencia) |
| Tipos de cuantizacion | 4-bit (bnb-4bit) para el modelo base; el adaptador se carga en precision nativa |
| Idiomas soportados | Ingles (en) y griego antiguo (grc) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral Small 24B Instruct 2501, un transformer denso de 24.000 millones de parametros. El entrenamiento empleo QLoRA con rango 16, alpha 16, dropout 0, sobre todas las proyecciones de atencion y MLP, con el modelo base cargado en 4 bits. La perdida se calculo unicamente sobre la respuesta del asistente, no sobre el prompt. Se realizaron 2 epocas (720 pasos) con tasa de aprendizaje 1e-4, programacion coseno, 3% de warm-up, batch efectivo de 16, longitud maxima de 2.048 tokens, AdamW de 8 bits, bf16 y semilla 2026. La perdida de validacion final fue de 0,83.

El conjunto de datos consta de 5.752 ejemplos de entrenamiento y 181 de validacion (5.284 y 154 textos respectivamente), extraidos de ocho corpus con traducciones al ingles publicadas: AIO (1.709 textos), IRCyr (1.503), IAph (686), IGCyr/GVCyr (572), IOSPE (354), ISicily (343), IIP (267) y EAGLE (4). Cada ejemplo contiene una etiqueta de estilo, el texto griego en convenciones de Leiden y un borrador generado por Opus 5.5 con el prompt de recuperacion (paralelos leave-one-out); el objetivo es la traduccion publicada. Se excluyeron los 200 textos de evaluacion reservados de AIO. No se menciona RLHF ni DPO; el ajuste es puramente supervisado sobre pares borrador-revision.

## Capacidades

- Post-edicion de traducciones al ingles de inscripciones griegas antiguas, ajustandolas a las convenciones de un corpus nombrado en la etiqueta de estilo (`[style: AIO]`, `IRCyr`, `IAph`, `IGCyr`, `IOSPE`, `ISicily`, `IIP`, `EAGLE`).
- Generacion de texto conversacional con la plantilla de chat de Mistral, en un unico turno de usuario.
- Manejo de texto griego en convenciones de Leiden (corchetes editoriales, letras perdidas, abreviaturas).
- Particion automatica de textos largos: los pasajes de mas de 2.048 tokens se dividen en lineas griegas y se etiquetan `[passage i of n]` mediante los scripts `build_sft.py` y `postedit_infer.py`.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma nativa; el pipeline lo usa como una etapa fija.
- Capacidades multilingues limitadas a ingles y griego antiguo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Normalizacion estilistica de traducciones epigraficas para publicacion: el adaptador reescribe un borrador ingles para que coincida con las convenciones de AIO (tratamiento de formulas, nombres propios, abreviaturas y corchetes), reduciendo el trabajo de edicion manual antes de la revision del epigrafista.
- Integracion en el pipeline `aio_rag` como etapa de post-edicion: tras la recuperacion BM25 de paralelos y la generacion del borrador, el adaptador produce una version mas cercana al estilo del corpus, y la etapa de comprobacion contra el griego filtra los cambios no respaldados.
- Preparacion de corpus paralelos para entrenamiento: al generar variantes estilisticas de traducciones existentes, puede alimentar modelos de traduccion automatica especializados en griego antiguo.
- Armonizacion de traducciones entre corpus: con las etiquetas de estilo `IRCyr`, `IAph`, `IGCyr`, `IOSPE`, `ISicily` o `IIP`, permite adaptar un borrador a las convenciones de cada publicacion sin reentrenar.
- Asistencia a editores de revistas de epigrafia: revision de traducciones enviadas por autores para detectar desviaciones de estilo antes de la revision por pares, siempre con comprobacion humana posterior.
- Investigacion sobre post-edicion de bajo rango: al ser un adaptador LoRA de rango 16 sobre un modelo de 24B, sirve como caso de estudio reproducible de ajuste eficiente en dominios especializados con pocos datos (menos de 6.000 ejemplos).
- Despliegue en hardware modesto: al caber en una GPU de 16 GB en 4 bits, permite a grupos de investigacion sin infraestructura grande ejecutar la etapa de post-edicion en local.

## Benchmarks y rendimiento

Evaluacion sobre 200 textos AIO reservados, traducidos por Opus 5.5 con guia de estilo y paralelos BM25 (`rag`), post-editados por este adaptador (`postedit`) y comprobados cambio por cambio contra el griego (`checked`). Juez ciego Opus 5.5, escala 1-10.

| Arm | chrF | Judge overall | Accuracy | Completeness | Conventions |
|---|---|---|---|---|---|
| rag | 68,5 | 7,72 | 8,28 | 9,05 | 6,60 |
| postedit | 72,9 | 7,04 | 7,36 | 8,17 | 6,62 |
| checked | 70,0 | 7,85 | 8,29 | 9,06 | 6,88 |

Diferencia del juez frente a `rag`: `postedit` -0,68 (IC 95% -0,92 a -0,44); `checked` +0,12 (IC 95% +0,06 a +0,19). El adaptador mejora chrF en 4,4 puntos pero empeora la valoracion global del juez, la precision y la exhaustividad; solo la comprobacion posterior recupera y supera ligeramente al borrador original.

## Requisitos de hardware

- VRAM estimada: el autor indica que cabe en una GPU de 16 GB con el modelo base en 4 bits; el adaptador en si ocupa 0,4 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 (40/80 GB) o H100 para mayor throughput; cualquier GPU con al menos 16 GB y soporte bf16.
- Cabe en GPU de consumo: si, en RTX 4080, 4090 y modelos con 16 GB o mas en cuantizacion 4-bit.
- Opciones de despliegue: `unsloth` con `FastLanguageModel` (metodo documentado), PEFT estandar, y potencialmente vLLM o TGI cargando el adaptador sobre el modelo base; llama.cpp y Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponible. La decodificacion es greedy, lo que reduce la latencia frente a muestreo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jlw95/aio-postedit-mistral-small-24b-lora | 24B (adaptador rango 16) | 2.048 | Post-edicion epigrafica | Apache 2.0 | Hugging Face |
| Mistral Small 24B Instruct 2501 (base) | 24B | 32.768 (segun modelo base) | Instruccion general | Apache 2.0 | Hugging Face |
| Modelos de traduccion griego antiguo especializados | no disponible | no disponible | Traduccion directa | no disponible | no disponible |

No se dispone de datos publicados de otros adaptadores de post-edicion epigrafica comparables en la informacion proporcionada. La comparacion mas directa es con el propio modelo base sin adaptador, que no esta especializado en convenciones de corpus epigraficos.

## Limitaciones y advertencias

- El autor advierte explicitamente: no usar la salida del adaptador sin comprobacion. Sin la etapa de verificacion contra el griego, el adaptador inventa nombres, fechas y formulas, omite clausulas, elimina corchetes editoriales y puede repetirse en pasajes largos.
- Entrenado exclusivamente con inscripciones; no se ha validado en otros generos textuales del griego antiguo ni en griego moderno.
- Contexto limitado a 2.048 tokens; los textos mas largos requieren particion manual o mediante los scripts del repositorio, lo que puede romper la coherencia entre pasajes.
- El juez automatico (Opus 5.5) muestra que la post-edicion empeora la precision (-0,92) y la exhaustividad (-0,88) frente al borrador, aunque mejora chrF; el beneficio solo aparece tras la comprobacion.
- Riesgo de alucinacion documentado y cuantificado en la evaluacion; no es un modelo adecuado para traduccion sin supervision humana.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus se limita a ocho colecciones con traduccion publicada, lo que puede infrarepresentar variedades dialectales o periodos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- Comunidad muy pequena (9 descargas, 0 likes) y creacion reciente (noviembre de 2026); sin garantias de mantenimiento.
- No soporta tool calling ni agentes; cualquier integracion en pipelines debe orquestarse externamente.

## Enlaces

- Hugging Face: https://huggingface.co/jlw95/aio-postedit-mistral-small-24b-lora
- Modelo base: https://huggingface.co/unsloth/Mistral-Small-24B-Instruct-2501-bnb-4bit
- Repositorio del pipeline `aio_rag` (scripts `build_sft.py` y `postedit_infer.py`): no disponible como enlace directo en la informacion proporcionada
- Attic Inscriptions Online (AIO): no disponible como enlace en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
