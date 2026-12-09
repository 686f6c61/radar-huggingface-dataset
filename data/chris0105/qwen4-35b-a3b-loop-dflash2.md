# Chris0105/Qwen4-35B-A3B-Loop-DFlash2

## Resumen

Qwen4-35B-A3B-Loop-DFlash2 es un drafter de decodificación especulativa (parallel block-diffusion) destilado por Chris0105 para el modelo Qwen4-35B-A3B-Loop, una variante de tipo Looped Transformer con T=2 del Qwen4-35B-A3B. No es un modelo generativo autónomo: es un módulo auxiliar que propone tokens candidatos que el modelo objetivo verifica, acelerando la inferencia sin alterar la distribución de salida (la decodificación especulativa es matemáticamente lossless).

El checkpoint parte de RadixArk/Qwen4-35B-A3B-Dflash2 (395M parámetros en BF16, 81 tensores, 754 MB) y se destila sobre las taps exactas del modelo looped objetivo (capas [19, 23, 27] de Pass-1 Core y [31, 35] de Coda LoRA). Incorpora un esquema dual-block (block=8 para baja latencia en C=1 y short_block=4 para alta concurrencia) y un selector de candidatos optimizado conjuntamente.

Su relevancia es práctica: reduce el consumo de VRAM frente al MTP nativo del MoE (~0,8 GiB por tarjeta), lo que en un despliegue 2× R9700 32GB se traduce en 63.900 tokens adicionales de caché KV i8 a 1M de contexto, y mejora la longitud de aceptación en los seis dominios evaluados. Está pensado para servirse con Radiance o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DFlash2 (parallel block-diffusion) sobre backbone de 5 capas, con candidate_selector; destilado para modelo objetivo Looped Transformer T=2 |
| Parametros totales | 395.158.784 (395M) |
| Parametros activos | No aplica (el drafter no es MoE; el modelo objetivo sí es MoE 35B-A3B) |
| Longitud de contexto | No disponible como spec del drafter; validado en serving con caché KV i8 de 1M tokens en el modelo objetivo |
| Tipos de cuantizacion | Pesos en BF16; el modelo objetivo se sirve en i8 KV (receta iq8r) |
| Idiomas soportados | No disponibles (evaluado en chino tradicional, chino, inglés y código/matemáticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

El drafter es un backbone de 5 capas que propone bloques de tokens en paralelo (block diffusion) en lugar de token a token. Se entrena en modo dual-block: 50% de las muestras con block=8 (7 propuestas paralelas, orientado a C=1) y 50% con short_block=4 (3 propuestas, orientado a concurrencia C=4/8/16). La destilación se realiza sobre las taps exactas del modelo looped objetivo y su lm_head congelado, con una pérdida que combina KL contra la cabeza congelada y 0,15 de cross-entropy para el backbone, más 0,35 de CE para el candidate_selector (hidden_projection, predecessor_codebook, successor_codebook).

El conjunto de entrenamiento son 2.133 trayectorias on-policy descontaminadas ("Surgical Loop"), 2,28M tokens, cubriendo tw_agentic, zh_prose, en_prose, code, math_reasoning y reasoning en modos off/low/high. La innovación principal es el alineamiento de distribución con el loop: al destilar sobre las taps T=2 reales se elimina el desajuste de hidden states de Pass-1 que arrastraba el drafter base. El resultado es compatible drop-in con Radiance (rad-convert --draft-model) y SGLang (--speculative-algorithm DFLASH).

## Capacidades

- Generación de propuestas especulativas de tokens para acelerar la decodificación del modelo objetivo Qwen4-35B-A3B-Loop.
- Modo dual-block: block=8 para baja latencia en un solo stream y short_block=4 para servir con concurrencia.
- Selección de candidatos mediante candidate_selector entrenado conjuntamente (codebooks de predecesor y sucesor).
- Cobertura entrenada en seis dominios: agentic con herramientas (chino tradicional), prosa en chino, prosa técnica en inglés, código, matemáticas difíciles y razonamiento lógico-matemático.
- Integración con tool calling y flujos agénticos heredada del modelo objetivo (el drafter acelera esas cargas, no las implementa por sí mismo).
- Decodificación lossless: la verificación del modelo objetivo garantiza paridad de salida (verificado prod_smoke 10/10 y paridad en AIME 24+25 T=0).
- No soporta visión, audio ni generación autónoma: es exclusivamente un acelerador de inferencia.

## Casos de uso

- Serving de matemáticas de alta dificultad en un solo stream: con block=8 y modo high alcanza 283,5 tok/s en MATH_T0 (AL=4,43), un 24% más que el MTP-4 nativo, adecuado para evaluaciones tipo AIME con latencia baja.
- Generación de código en producción: 260,8 tok/s en CODE_T0 (AL=4,16), un 15,4% más que MTP-4, útil en pipelines de CI/CD que autocompletan o revisan código.
- Razonamiento lógico-matemático interactivo: 271,3 tok/s en MATH_T1, apropiado para asistentes que resuelven problemas paso a paso con el modelo looped.
- Servicio concurrente multi-usuario: con short_block=4 y C=16 completa AIME 24+25 (60 preguntas) en 900,7 s frente a 961,6 s del MTP-4, un 9,4% menos de tiempo con 748,7 tok/s agregados.
- Cargas mixtas con concurrencia media: en C=4 mixto ofrece 392,2 tok/s agregados y 114,9 tok/s por stream (+6,8% por stream frente a MTP-4).
- Despliegues con contexto muy largo y VRAM ajustada: al ahorrar ~0,8 GiB por tarjeta permite 1.162.980 tokens de caché KV i8 lossless en 2× R9700 32GB, 63.900 más que el MTP nativo, para documentos largos o historiales extensos.
- Flujos agénticos con herramientas en chino tradicional: es el dominio con mayor mejora de aceptación (+50,3% en block=8), útil en asistentes que encadenan llamadas a funciones.

## Benchmarks y rendimiento

Validación held-out (130 trayectorias no vistas, 2.600 bloques; longitud de aceptación media):

| Dominio | block=8 (C=1) base → entrenado | Ganancia | short_block=4 (C=4/8/16) base → entrenado | Ganancia |
|---|---:|---:|---:|---:|
| Overall | 2,691 → 3,339 | +24,1% | 2,281 → 2,623 | +15,0% |
| tw_agentic | 2,319 → 3,485 | +50,3% | 2,092 → 2,718 | +29,9% |
| math_reasoning | 3,754 → 4,561 | +21,5% | 2,871 → 3,200 | +11,5% |
| reasoning | 4,588 → 5,150 | +12,2% | 3,150 → 3,325 | +5,6% |
| code | 3,153 → 3,666 | +16,3% | 2,589 → 2,797 | +8,0% |
| zh_prose | 2,073 → 2,474 | +19,3% | 1,911 → 2,221 | +16,2% |
| en_prose | 2,391 → 2,765 | +15,6% | 2,141 → 2,346 | +9,6% |

Benchmarks en hardware real (2× R9700 32GB, TP2, Surgical Loop perf3, KV i8 1M):

| Carga | MTP-4 nativo | DFlash2 base sin entrenar | DFlash2 dual-block entrenado | Ganancia vs. MTP-4 |
|---|---:|---:|---:|---:|
| Capacidad KV i8 1M | 1.099.080 tok | 1.162.980 tok | 1.162.980 tok | +63.900 tok |
| MATH_T0 (C=1, high) | 228,6 tok/s (AL=2,56) | 229,8 tok/s (AL=3,55) | 283,5 tok/s (AL=4,43) | +24,0% |
| MATH_T1 (C=1, high) | 219,8 tok/s (AL=2,46) | 234,6 tok/s (AL=3,66) | 271,3 tok/s (AL=4,20) | +23,4% |
| CODE_T0 (C=1, high) | 225,9 tok/s (AL=2,58) | 230,5 tok/s (AL=3,69) | 260,8 tok/s (AL=4,16) | +15,4% |
| GSM8K_T0 (C=1, high) | 206,0 tok/s (AL=2,59) | 209,5 tok/s (AL=3,55) | 236,1 tok/s (AL=4,02) | +14,6% |
| AIME 24+25 60Q (C=16) | 684,2 tok/s (961,6 s) | — | 748,7 tok/s (900,7 s) | +9,4% (−61 s) |
| C=4 mixto (agg / por stream) | 388,9 / 107,6 tok/s | 338,2 / 106,9 tok/s | 392,2 / 114,9 tok/s | +6,8% / stream |
| C=8 mixto (por stream) | 79,9 tok/s | 75,1 tok/s | 84,2 tok/s (s=1) / 81,7 (s=2) | +5,4% / stream |

## Requisitos de hardware

- VRAM del drafter: pesos BF16 de 395M parámetros, ~754 MB (repo de 0,8 GB). Ahorra ~0,8 GiB por tarjeta frente al MTP nativo del MoE objetivo.
- GPU de referencia validadas: 2× AMD R9700 32GB con TP2. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Consumer GPU: el drafter en sí cabe en cualquier GPU con ~1 GB libre; el requisito real lo impone el modelo objetivo Qwen4-35B-A3B-Loop (MoE 35B totales, ~3B activos), que necesita cuantización para GPUs de consumo.
- Despliegue: Radiance (rad-convert --draft-model con receta qwen4-35b-a3b-iq8r-dflash2.recipe) y SGLang (--speculative-algorithm DFLASH). Parámetros recomendados en Radiance: num-speculative-tokens 7, draft-coupling on, draft-verify traversal, draft-window fixed, draft-short-from 2.
- Latencia y throughput: 236–284 tok/s en C=1 según carga, 748,7 tok/s agregados en C=16, 114,9 tok/s por stream en C=4 y 84,2 tok/s por stream en C=8 (medidos en el hardware de referencia).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Loop-DFlash2 | Drafter especulativo dual-block | 395M | Validado con KV 1M | MATH_T0 283,5 tok/s (AL=4,43) | Apache 2.0 | Hugging Face (74 descargas) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash2 base | 395M | No disponible | MATH_T0 229,8 tok/s (AL=3,55) | No disponible en la información | Hugging Face (modelo base) |
| MTP-4 nativo del MoE | Módulo de predicción multi-token integrado | No disponible | No disponible | MATH_T0 228,6 tok/s (AL=2,56) | La del modelo objetivo | Integrado en Qwen4-35B-A3B |

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como drafter junto al modelo objetivo Chris0105/Qwen4-35B-A3B-Loop; usarlo con otro objetivo invalida las garantías de aceptación y de pérdida nula.
- Las ganancias de aceptación están medidas sobre las taps T=2 del looped transformer; cambiar la configuración del objetivo (T distinto, otras taps) degrada el rendimiento.
- Los benchmarks proceden de un único entorno (2× R9700 32GB, TP2, SGLang/Radiance); no hay datos en NVIDIA ni en otros backends.
- Riesgo de alucinación: el drafter no genera salida final, pero hereda los sesgos y errores del modelo objetivo, incluida la distribución de idiomas del mismo.
- Idiomas: la model card no declara lista de idiomas; el entrenamiento cubre chino tradicional, chino, inglés, código y matemáticas, sin garantías para otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base RadixArk/Qwen4-35B-A3B-Dflash2 y del objetivo Qwen4-35B-A3B-Loop antes de producción.
- Madurez: 74 descargas y 0 likes; es un checkpoint reciente (diciembre de 2026) sin validación externa independiente.
- La paridad lossless está verificada con prod_smoke 10/10 y AIME 24+25 T=0, pero no cubre todos los dominios posibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-DFlash2
- Modelo objetivo: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop
- Modelo base del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
