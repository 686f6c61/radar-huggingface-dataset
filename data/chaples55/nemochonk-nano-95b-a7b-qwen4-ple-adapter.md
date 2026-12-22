# chaples55/NemoChonk-Nano-95B-A7B-Qwen4-PLE-Adapter

## Resumen

NemoChonk-Nano-95B-A7B-Qwen4-PLE-Adapter es un adaptador experimental de investigacion publicado por el usuario chaples55 sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE hibrido de 95,2B parametros totales y 6,7B activos. El adaptador implementa la tecnica XMemTransfer descrita en el paper arXiv:2608.17050, que consiste en transferir una tabla de memoria N-gram congelada (Per-Layer N-gram Embedding, PLE) de 20,48B parametros procedente de `Qwen/Qwen4-35B-A3B-FP8` a un backbone de arquitectura y tokenizador distintos, sin reentrenar ni el backbone ni la tabla donante.

El objetivo es estudiar si la memoria externa congelada a escala de frontera (95B) puede mejorar el rendimiento de un modelo de razonamiento sin modificar sus pesos. Solo se entrenan dos modulos `WideResidualEngramReader` en los bloques logicos (3, 16), con 62.965.780 parametros (120,12 MiB en BF16). El autor declara explicitamente que se trata de un artefacto de investigacion no destinado a uso diario ni en produccion, y publica tanto resultados positivos (reduccion de perplejidad en 7 dominios, entre -1,8% y -62%) como negativos (mejora modesta de precision downstream: +1,0 pp, 123/200 frente a 121/200).

Es relevante ahora porque, segun el autor, es el primer estudio de transferencia de memoria N-gram congelada a escala de MoE de frontera, y porque documenta de forma abierta los limites empiricos de la tecnica (techo de conocimiento del donante y techo de extraccion con backbone congelado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido sobre NemoChonk Nano: residual ancho de 3 flujos + Gated DeltaProduct + atencion dispersa DSA + Shortcut MoE; adaptador con dos modulos WideResidualEngramReader |
| Parametros totales | 95,2B en el backbone base; adaptador entrenado: 62.965.780 (120,12 MiB en BF16); tabla PLE donante congelada: 20,48B |
| Parametros activos | 6,7B (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (pesos del backbone), FP8 (tabla PLE donante), BF16 (adaptador) |
| Idiomas soportados | en, fr, de, es, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (libreria pytorch); tag gguf presente en el repositorio |

## Arquitectura y entrenamiento

El backbone es un MoE hibrido de 95,2B parametros totales y 6,7B activos que combina un residual ancho de tres flujos, capas Gated DeltaProduct, atencion dispersa DSA y Shortcut MoE. El adaptador anade dos modulos `WideResidualEngramReader` en los bloques logicos (3, 16) que leen de una tabla PLE congelada de 20,48B parametros (160.003.584 x 128 en FP8, 19,07 GiB) procedente de Qwen4-35B-A3B-FP8.

La alineacion entre tokenizadores se resuelve con doble tokenizacion causal online sin fugas, ya que el PLE donante indexa IDs BPE de Qwen (vocabulario de 248.044) y el backbone usa Mistral Tekken v15 (262.144, con offset de +1000 para especiales). La tasa de alineacion medida es del 95,96% en Wiki EN (99,95% en finales de palabra), 96,83% en PopQA/SimpleQA, 95,96% en codigo, 94,47% en JSON, 96-97% en fr/de/es, 86% en JA, 81,9% en RU y 74,3% en ZH. Se aplica una convolucion causal depthwise `conv1d(k=4)` para suavizar.

El entrenamiento se realizo en una unica GPU Blackwell de 102 GB (NVIDIA RTX PRO 6000), con un cargador de pesos MXFP4 empaquetados de 53,98 GiB y un dequantizador `torch.compile` BF16 LUT 10,31x mas rapido, alcanzando 1.670-1.680 tok/s con 83,6 GiB de VRAM pico. Se entrenaron 120.976 turnos emparejados con el formato de chat real de Tekken v15 (SYSTEM_PROMPT/INST/THINK). Un hallazgo clave es que el enmascaramiento de tokens de control (`tekken_id < 1000`) es obligatorio en modelos de razonamiento: sin el, se produjeron colisiones como `-user[THINK]` por un sesgo de inicio de documento aprendido en `<s>`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) en el backbone NemoChonk Nano.
- Recuperacion factual asistida por memoria N-gram externa congelada (PLE) transferida desde Qwen4-35B-A3B.
- Capacidades multilingues en ingles, frances, aleman, espanol, japones y chino.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- El adaptador es portable (120,1 MiB) y se aplica como modulo adicional sin redistribuir pesos base.

## Casos de uso

- Investigacion en memoria externa para LLM: el adaptador sirve como banco de pruebas reproducible para estudiar transferencia de memoria N-gram congelada entre arquitecturas y tokenizadores distintos, con codigo de entrenamiento, telemetria y trazas publicadas.
- Evaluacion de tecnicas de alineacion de tokenizadores: permite medir tasas de alineacion causal online entre Tekken v15 y BPE de Qwen4 en dominios concretos (Wiki, codigo, JSON, multilingue) usando los datos de auditoria incluidos.
- Experimentos de ablacion controlada: la tabla comparativa de condiciones (baseline, random_memory, permuted_keys, transferred) permite replicar estudios de direccionamiento semantico en modelos de 95B.
- Analisis de fallos en plantillas de chat: la documentacion de colisiones por tokens de control (`tekken_id < 1000`) es util para equipos que integran modelos de razonamiento con memorias externas en plantillas INST/THINK.
- Prototipado de recuperacion factual en dominios de conocimiento: las mejoras de perplejidad (-1,8% a -62% en 7 dominios) permiten explorar si la memoria transferida ayuda en tareas de QA factual (PopQA/SimpleQA) antes de comprometerse a un entrenamiento completo.
- Formacion y divulgacion tecnica: el repositorio incluye informes de ingenieria completos y resultados negativos, util como material docente sobre evaluacion honesta de tecnicas de memoria externa.

## Benchmarks y rendimiento

Resultados publicados en la model card (piloto controlado sobre 655.360 tokens de Wikipedia, 80 pasos):

| Condicion | Controla | val_wiki PPL (menor es mejor) | Diferencia vs controles |
|---|---|---|---|
| baseline | NemoChonk Nano 95,2B sin modificar | 6,139 | — |
| random_memory | +63M parametros de lector + ruido RMS-equiparado | 6,014 | — |
| permuted_keys | Distribucion exacta del PLE de Qwen4 con claves permutadas | 6,016 | — |
| transferred | PLE de Qwen4 con direccionamiento semantico | 5,959 | -0,055 |

Otros datos de rendimiento:

| Metrica | Valor |
|---|---|
| Mejora de perplejidad en validacion (7 dominios) | -1,8% a -62% |
| Precision downstream end-to-end | +1,0 pp en el optimo de damping (123/200 vs 121/200) |
| Glitches en hardware real | 0 en 899 peticiones (0 en 1.105+ tras el fix de enmascaramiento) |
| Throughput de entrenamiento | 1.670-1.680 tok/s |
| VRAM pico de entrenamiento | 83,6 GiB |
| AA-Omniscience (Qwen4-35B-A3B donante) | 18,9 |
| AA-Omniscience (NemoChonk Nano) | 19,7 |

## Requisitos de hardware

- El adaptador en si ocupa 120,12 MiB en BF16, pero requiere el backbone base de 95,2B y la tabla PLE donante de 20,48B (19,07 GiB en FP8) para funcionar.
- Entrenamiento realizado en una NVIDIA RTX PRO 6000 (Blackwell, 102 GB) con 83,6 GiB de VRAM pico y pesos MXFP4 empaquetados de 53,98 GiB.
- Inferencia del backbone completo: no disponible en la informacion proporcionada; por el tamano de pesos empaquetados (53,98 GiB) no cabe en GPUs de consumo como RTX 4090 (24 GB).
- La tabla PLE de 19,07 GiB se transmite desde la RAM del host (streaming), por lo que se necesita memoria de sistema suficiente ademas de la VRAM.
- Opciones de despliegue: el repositorio usa PyTorch; el tag gguf esta presente, pero no hay confirmacion de pesos GGUF funcionales. vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput de inferencia: no disponible (solo se publica throughput de entrenamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Qwen4-PLE-Adapter (este) | 95,2B totales / 6,7B activos + 20,48B PLE congelada + 63M adaptador | no disponible | val_wiki PPL 5,959 (con transferencia) vs 6,139 (baseline); AA-Omniscience del backbone 19,7 | apache-2.0 | Hugging Face, 529 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | no disponible | val_wiki PPL 6,139; AA-Omniscience 19,7 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (donante PLE) | 35B (A3B activos) | no disponible | AA-Omniscience 18,9 | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Hugging Face (BPE identico al de Qwen4) |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor advierte explicitamente que no esta destinado a uso diario ni en produccion.
- Mejora downstream modesta: +1,0 pp (123/200 vs 121/200) sobre un backbone de razonamiento congelado de 95B.
- Techo del donante: Qwen4-35B-A3B puntua 18,9 en AA-Omniscience frente a 19,7 del backbone, lo que limita el conocimiento transferible.
- Techo de extraccion con backbone congelado: no se actualizan pesos base, solo el lector.
- Obligatoriedad de enmascarar tokens de control (`tekken_id < 1000`): sin ello aparecen colisiones en la plantilla de chat (por ejemplo `-user[THINK]`).
- Alineacion de tokenizadores imperfecta en algunos idiomas: 86% en japones, 81,9% en ruso y 74,3% en chino, frente a ~96% en ingles y lenguas europeas.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 para el adaptador; las condiciones del backbone base y de la tabla donante no se detallan en la informacion proporcionada.
- El recuento de parametros no esta verificado por Hugging Face y no debe inferirse de el el tamano de pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/chaples55/NemoChonk-Nano-95B-A7B-Qwen4-PLE-Adapter
- Paper XMemTransfer: https://arxiv.org/abs/2608.17050
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Donante PLE: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
