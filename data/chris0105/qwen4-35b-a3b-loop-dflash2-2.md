# Chris0105/Qwen4-35B-A3B-Loop-Dflash2

## Resumen

Qwen4-35B-A3B-Loop-Dflash2 es un drafter de decodificación especulativa (speculative decoding) de tipo diffusion paralela por bloques, desarrollado por el usuario Chris0105. No es un modelo generativo autónomo, sino un modelo auxiliar de 395 millones de parámetros diseñado específicamente para acelerar la inferencia del modelo objetivo `Chris0105/Qwen4-35B-A3B-Loop`, un transformer con bucle (looped transformer) de tipo Mixture-of-Experts con 35B de parámetros totales y 3B activos.

El modelo implementa una arquitectura de doble bloque (block=8 y short_block=4) entrenada con destilación on-policy sobre las activaciones exactas del modelo objetivo en su configuración T=2. Su función es proponer tokens candidatos que el modelo grande verifica en paralelo, reduciendo la latencia de decodificación sin pérdida de calidad (la decodificación especulativa es matemáticamente lossless).

Es relevante porque permite servir el modelo objetivo con mejoras medibles de throughput (hasta +24% en tok/s en cargas de matemáticas a concurrencia 1) y reduce el consumo de VRAM en aproximadamente 0,8 GiB por tarjeta frente al MTP nativo, lo que se traduce en 63.900 tokens adicionales de caché KV i8 a 1M de contexto en un par de R9700 de 32 GB. Está publicado con licencia Apache 2.0 y es compatible de forma directa con Radiance y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 parallel block-diffusion drafter (backbone de 5 capas) con selector de candidatos conjunto |
| Parametros totales | 395.158.784 (395M) |
| Parametros activos | no disponible (el drafter no es MoE; el modelo objetivo sí es MoE 35B-A3B) |
| Longitud de contexto | no disponible de forma explícita; validado en serving con max-ctx 4096 y caché KV de hasta 1M tokens en el objetivo |
| Tipos de cuantizacion | BF16 (pesos del checkpoint); el modelo objetivo se sirve en i8r con caché KV i8 |
| Idiomas soportados | no disponible (los datos de entrenamiento cubren chino tradicional, chino, inglés y código) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (81 tensores, 754 MB, repo de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es un drafter de difusión por bloques paralela con doble configuración de bloque: `block=8` (7 propuestas paralelas) para decodificación de baja latencia a concurrencia 1, y `short_block=4` (3 propuestas paralelas) para serving con alta concurrencia (C=4/8/16). El backbone DFlash2 consta de 5 capas y se complementa con un `candidate_selector` que integra `hidden_projection`, `predecessor_codebook` y `successor_codebook`. El entrenamiento parte de un warm-start desde `RadixArk/Qwen4-35B-A3B-Dflash2` (395M en BF16, 81 tensores exactos).

La destilación se realizó on-policy sobre las activaciones exactas del modelo objetivo con bucle T=2: las capas tap `[19, 23, 27]` provienen del Pass-1 Core y `[31, 35]` del Coda LoRA (media de 4 streams `mhc_contract`), lo que elimina el desajuste de hidden states del Pass-1. Se usaron 2.133 trayectorias Surgical Loop descontaminadas (2,28M tokens) que cubren `tw_agentic`, `zh_prose`, `en_prose`, `code`, `math_reasoning` y `reasoning` en modos `off`/`low`/`high`. La función de pérdida combina KL con la cabeza congelada y 0,15 de entropía cruzada para el backbone, más 0,35 de entropía cruzada para el selector de candidatos. El entrenamiento mezcla al 50% `block=8` y 50% `block=4` para alinear la distribución de longitudes de aceptación con la concurrencia real de serving.

## Capacidades

- Generación de propuestas de tokens especulativas para decodificación acelerada del modelo objetivo `Qwen4-35B-A3B-Loop`.
- Soporte de decodificación de baja latencia a concurrencia 1 mediante `block=8` (7 propuestas paralelas).
- Soporte de serving con alta concurrencia (C=4/8/16) mediante `short_block=4` (3 propuestas paralelas) activado por `--draft-short-from 2`.
- Selector de candidatos entrenado conjuntamente para mejorar la longitud de aceptación (acceptance length).
- Cobertura de seis dominios: agentes y herramientas en chino tradicional, prosa en chino, prosa técnica en inglés, código, matemáticas duras y razonamiento lógico-matemático.
- Compatibilidad directa con Radiance (`rad-convert --draft-model`) y SGLang (`--speculative-algorithm DFLASH`).
- Decodificación matemáticamente lossless: verificado con `prod_smoke 10/10` sin fugas y paridad en 60 problemas de AIME 24+25 a T=0.
- No es un modelo de chat ni de generación autónoma; requiere el modelo objetivo para funcionar.

## Casos de uso

- Serving de alta concurrencia del modelo objetivo: en despliegues con C=4/8/16 el drafter cambia automáticamente a `short_block=4`, mejorando el throughput por stream entre un 5,4% y un 6,8% en cargas mixtas respecto al MTP nativo.
- Decodificación de baja latencia en matemáticas: a C=1 con modo `high`, alcanza 283,5 tok/s en `MATH_T0` (frente a 228,6 tok/s del MTP-4), adecuado para asistentes interactivos de razonamiento matemático.
- Generación de código en producción: en `CODE_T0` a C=1 logra 260,8 tok/s con acceptance length de 4,16, útil en pipelines de autocompletado o generación de parches donde la latencia importa.
- Evaluación de modelos de razonamiento a gran escala: en la batería de 60 problemas de AIME 24+25 a C=16 completa la ejecución en 900,7 s (frente a 961,6 s del MTP-4), reduciendo el coste de cómputo de benchmarks.
- Agentes con tool calling en chino tradicional: el dominio `tw_agentic` es el que más mejora experimenta (+50,3% en `block=8` y +29,9% en `short_block=4`), por lo que es adecuado para asistentes de agentes en ese idioma.
- Maximización de contexto en hardware limitado: al ahorrar unos 0,8 GiB por tarjeta frente al MTP nativo, permite 1.162.980 tokens de caché KV i8 lossless a 1M de contexto en 2× R9700 32GB, útil para servir documentos largos sin sacrificar throughput.
- Resúmenes y prosa técnica: las mejoras en `zh_prose` (+19,3%) y `en_prose` (+15,6%) a C=1 lo hacen adecuado para tareas de síntesis y redacción asistida sobre el modelo objetivo.

## Benchmarks y rendimiento

Ganancias de validación held-out sobre 130 trayectorias no vistas (2.600 bloques), comparando base sin entrenar frente al drafter entrenado:

| Dominio | block=8 (C=1) base → entrenado | Ganancia | short_block=4 (C=4/8/16) base → entrenado | Ganancia |
|---|---:|---:|---:|---:|
| Global (2.600 bloques) | 2,691 → 3,339 | +24,1% | 2,281 → 2,623 | +15,0% |
| tw_agentic | 2,319 → 3,485 | +50,3% | 2,092 → 2,718 | +29,9% |
| math_reasoning | 3,754 → 4,561 | +21,5% | 2,871 → 3,200 | +11,5% |
| reasoning | 4,588 → 5,150 | +12,2% | 3,150 → 3,325 | +5,6% |
| code | 3,153 → 3,666 | +16,3% | 2,589 → 2,797 | +8,0% |
| zh_prose | 2,073 → 2,474 | +19,3% | 1,911 → 2,221 | +16,2% |
| en_prose | 2,391 → 2,765 | +15,6% | 2,141 → 2,346 | +9,6% |

Benchmarks en hardware real (2× R9700 32GB, TP2, Surgical Loop `perf3`, caché KV i8 real de 1M):

| Carga | MTP-4 nativo (`perf3`) | DFlash2 base sin entrenar | DFlash2 doble bloque entrenado | Ganancia vs. MTP-4 |
|---|---:|---:|---:|---:|
| Capacidad KV i8 lossless a 1M | 1.099.080 tok | 1.162.980 tok | 1.162.980 tok | +63.900 tok |
| MATH_T0 (C=1, high) | 228,6 tok/s (AL=2,56) | 229,8 tok/s (AL=3,55) | 283,5 tok/s (AL=4,43) | +24,0% |
| MATH_T1 (C=1, high) | 219,8 tok/s (AL=2,46) | 234,6 tok/s (AL=3,66) | 271,3 tok/s (AL=4,20) | +23,4% |
| CODE_T0 (C=1, high) | 225,9 tok/s (AL=2,58) | 230,5 tok/s (AL=3,69) | 260,8 tok/s (AL=4,16) | +15,4% |
| GSM8K_T0 (C=1, high) | 206,0 tok/s (AL=2,59) | 209,5 tok/s (AL=3,55) | 236,1 tok/s (AL=4,02) | +14,6% |
| AIME 24+25, 60Q end-to-end (C=16) | 684,2 tok/s (961,6 s) | no disponible | 748,7 tok/s (900,7 s) | +9,4% (-61 s) |
| C=4 mixto (off agg / por stream) | 388,9 / 107,6 tok/s | 338,2 / 106,9 tok/s | 392,2 / 114,9 tok/s | +6,8% por stream |
| C=8 mixto (off por stream) | 79,9 tok/s | 75,1 tok/s | 84,2 tok/s (s=1) / 81,7 (s=2) | +5,4% por stream |

Los valores de AL corresponden a la longitud media de aceptación (acceptance length). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K como métricas de calidad del modelo) en la información disponible, ya que se trata de un drafter y no de un modelo generativo.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 0,8 GiB en BF16 (754 MB de pesos), aligerando el consumo frente al MTP nativo en unos 0,8 GiB por tarjeta.
- VRAM total: depende del modelo objetivo `Qwen4-35B-A3B-Loop` (35B totales, 3B activos); el drafter añade una fracción mínima.
- GPU validadas: 2× R9700 32GB en TP2 según los benchmarks del autor. No se han publicado pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: el drafter en sí cabe en cualquier GPU consumer moderna, pero el modelo objetivo de 35B requiere cuantización agresiva o múltiples GPU; no hay datos publicados de despliegue en una sola RTX 4090.
- Opciones de despliegue: SGLang (`--speculative-algorithm DFLASH`) y Radiance (`rad-convert --draft-model` con receta `qwen4-35b-a3b-iq8r-dflash2.recipe`).
- Configuración recomendada en Radiance: `num-speculative-tokens: 7`, `draft-coupling: on`, `draft-verify: traversal`, `draft-window: fixed`, `draft-short-from: 2`.
- Throughput y latencia: entre 236 y 283 tok/s a C=1 según carga (GSM8K, CODE, MATH) y hasta 748,7 tok/s agregados a C=16 en AIME 24+25.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Loop-Dflash2 (este) | Drafter DFlash2 doble bloque | 395M | no disponible | +24,1% AL a C=1 y +15,0% a C≥4 vs. base | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash2 (base) | 395M | no disponible | Base de referencia; sin mejoras de destilación loop | no disponible | Hugging Face |
| MTP nativo de Qwen4-35B-A3B | Multi-token prediction integrado | no disponible | no disponible | AL 2,46–2,59 a C=1; menor throughput que el drafter entrenado | no disponible | Integrado en el modelo objetivo |

No se dispone de información sobre otros drafters comparables de la familia Qwen4 en la documentación proporcionada.

## Limitaciones y advertencias

- Es un drafter, no un modelo generativo: no puede usarse de forma autónoma para generar texto, razonar o responder preguntas.
- Está destilado específicamente para `Chris0105/Qwen4-35B-A3B-Loop` en configuración T=2; su uso con otro modelo objetivo o con otra configuración de bucle invalidará las ganancias y puede degradar la acceptance length.
- Requiere infraestructura compatible (Radiance o SGLang con algoritmo DFLASH); no funciona en llama.cpp, Ollama ni TGI según la información disponible.
- Los benchmarks se limitan a 2× R9700 32GB en TP2; el rendimiento en otras GPU (A100, H100, RTX 4090) no está validado.
- Los datos de entrenamiento cubren chino tradicional, chino, inglés y código; el comportamiento en otros idiomas no está caracterizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `RadixArk/Qwen4-35B-A3B-Dflash2` y el modelo objetivo pueden tener condiciones adicionales que deben verificarse por separado.
- La decodificación especulativa es lossless respecto al modelo objetivo, pero la calidad final de las respuestas depende enteramente de `Qwen4-35B-A3B-Loop`; el drafter no introduce ni corrige sesgos del objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-Dflash2
- Modelo objetivo: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop
- Modelo base del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
