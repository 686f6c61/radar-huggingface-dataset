# Chris0105/Qwen4-35B-A3B-Loop-DFlash2

## Resumen

Qwen4-35B-A3B-Loop-DFlash2 es un modelo borrador (drafter) de decodificación especulativa publicado por el usuario Chris0105 en Hugging Face. No es un modelo generativo autónomo, sino un componente auxiliar de 395 millones de parámetros diseñado para acelerar la inferencia del modelo objetivo Chris0105/Qwen4-35B-A3B-Surgical-Loop, un transformer con bucle (looped transformer) de configuración T=2. El borrador emplea una arquitectura de difusión por bloques paralela denominada DFlash2, con un esquema dual de bloques (block=8 y short_block=4) que se adapta al nivel de concurrencia del servidor.

El modelo se ha destilado a partir de RadixArk/Qwen4-35B-A3B-Dflash2 (395M en BF16, 754 MB) y se presenta como compatible sin cambios con Radiance (mediante rad-convert --draft-model) y con SGLang (con --speculative-algorithm DFLASH). Su relevancia radica en que reduce el consumo de VRAM en aproximadamente 0,8 GiB por tarjeta frente al MTP nativo del MoE objetivo, lo que permite almacenar 63.900 tokens adicionales de caché KV i8 sin pérdida en configuraciones de 2× R9700 de 32 GB.

La propuesta técnica se centra en alinear la distribución de estados ocultos del modelo con bucle: las capas de destino [19, 23, 27] provienen del núcleo de la primera pasada y [31, 35] de la Coda LoRA, de modo que la destilación se realiza sobre las activaciones exactas del objetivo en T=2 y sobre los logits congelados de lm_head. El entrenamiento combina bloques de tamaño 8 y 4 al 50% para cubrir tanto la decodificación de baja latencia en un solo flujo como el rendimiento en alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2: borrador de difusión por bloques paralela con backbone de 5 capas y selector de candidatos (hidden_projection, predecessor_codebook, successor_codebook) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es un MoE; el modelo objetivo sí lo es) |
| Longitud de contexto | no disponible (el ejemplo de servicio usa --max-ctx 4096 para la conversión) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; el pipeline de servicio emplea receta iq8r para el modelo objetivo y caché KV i8 |
| Idiomas soportados | no disponible (los datos de entrenamiento cubren chino tradicional, chino, inglés, código y matemáticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (81 tensores, 754 MB); librería declarada: sglang |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa basado en DFlash2, una técnica de difusión por bloques paralela que propone varios tokens a la vez en lugar de generarlos secuencialmente. El backbone consta de 5 capas y se acompaña de un selector de candidatos compuesto por una proyección oculta y dos libros de códigos (predecesor y sucesor). Se inicializa a partir de RadixArk/Qwen4-35B-A3B-Dflash2 y se destila específicamente para el modelo objetivo con bucle T=2, tomando como referencia las activaciones de las capas [19, 23, 27] de la primera pasada y [31, 35] de la Coda LoRA, junto con los logits congelados de lm_head.

El entrenamiento utiliza 2.133 trayectorias on-policy del modelo Surgical Loop, libres de contaminación, que suman 2,28 millones de tokens y cubren los dominios tw_agentic, zh_prose, en_prose, code, math_reasoning y reasoning, en los modos off, low y high. La destilación es dual: se entrena el backbone DFlash2 con KL contra la cabeza congelada más 0,15 de entropía cruzada, y el selector de candidatos con 0,35 de entropía cruzada. El esquema de bloques es dual (50% con block=8 y 50% con short_block=4) para que el borrador funcione tanto en decodificación de un solo flujo como en concurrencia alta, donde Radiance cambia automáticamente a short_block=4 mediante --draft-short-from 2.

## Capacidades

- Aceleración de decodificación especulativa: propone tokens candidatos que el modelo objetivo verifica, con ganancia de longitud de aceptación (AL) medida en 6 dominios.
- Decodificación de baja latencia en un solo flujo con block=8 (7 propuestas paralelas): 261-284 tok/s en matemáticas y código.
- Decodificación orientada a concurrencia con short_block=4 (3 propuestas paralelas) para C=4, 8 y 16.
- Compatibilidad directa con Radiance (rad-convert --draft-model) y SGLang (--speculative-algorithm DFLASH).
- Soporte de selector de candidatos conjunto para mejorar la tasa de aceptación.
- Cobertura multilingüe en los datos de entrenamiento: chino tradicional (tw_agentic), chino (zh_prose) e inglés (en_prose).
- Cobertura de dominios de razonamiento: matemáticas difíciles, lógica, código y prosa técnica.
- No es un modelo de chat ni de generación autónoma: no dispone de tool calling, agentes ni modo thinking propios; hereda el comportamiento del modelo objetivo que acelera.

## Casos de uso

- Servicio de matemáticas de alta exigencia en un solo flujo: con block=8 y concurrencia C=1 en modo high, el borrador eleva la longitud de aceptación de 3,55 a 4,43 en MATH_T0, lo que se traduce en 283,5 tok/s frente a 229,8 tok/s del borrador sin entrenar.
- Razonamiento lógico y matemático en producción: en el dominio reasoning la AL pasa de 4,588 a 5,150 (+12,2%), adecuado para pipelines que ya sirven el modelo Surgical Loop y necesitan reducir la latencia por token sin cambiar el objetivo.
- Generación de código asistida: en CODE_T0 la AL sube de 3,69 a 4,16 y el throughput de 230,5 a 260,8 tok/s, útil en asistentes de programación que requieren respuestas largas y verificables.
- Evaluación de benchmarks a gran concurrencia: en AIME 24+25 con 60 preguntas y C=16, el sistema completo pasa de 684,2 a 748,7 tok/s y reduce el tiempo de 961,6 s a 900,7 s, lo que agiliza suites de evaluación masivas.
- Despliegue con memoria limitada: al ahorrar unos 0,8 GiB por tarjeta frente al MTP nativo, permite mantener 1.162.980 tokens de caché KV i8 sin pérdida en 2× R9700 de 32 GB, frente a 1.099.080 con MTP-4.
- Atención al cliente y agentes en chino tradicional: el dominio tw_agentic es el que más mejora (+50,3% en block=8 y +29,9% en short_block=4), por lo que resulta adecuado para asistentes con herramientas en ese idioma.
- Servicio mixto con múltiples usuarios: con C=4 la configuración mixta alcanza 392,2 tok/s agregados y 114,9 tok/s por flujo, y con C=8 llega a 84,2 tok/s por flujo, lo que permite dimensionar servidores para cargas interactivas concurrentes.

## Benchmarks y rendimiento

Ganancias de validación sobre 130 trayectorias no vistas (2.600 bloques):

| Dominio | block=8 (C=1) base → entrenado | Ganancia | short_block=4 (C=4/8/16) base → entrenado | Ganancia |
|---|---:|---:|---:|---:|
| Global (2.600 bloques) | 2,691 → 3,339 | +24,1% | 2,281 → 2,623 | +15,0% |
| tw_agentic | 2,319 → 3,485 | +50,3% | 2,092 → 2,718 | +29,9% |
| math_reasoning | 3,754 → 4,561 | +21,5% | 2,871 → 3,200 | +11,5% |
| reasoning | 4,588 → 5,150 | +12,2% | 3,150 → 3,325 | +5,6% |
| code | 3,153 → 3,666 | +16,3% | 2,589 → 2,797 | +8,0% |
| zh_prose | 2,073 → 2,474 | +19,3% | 1,911 → 2,221 | +16,2% |
| en_prose | 2,391 → 2,765 | +15,6% | 2,141 → 2,346 | +9,6% |

Rendimiento en hardware real (2× R9700 32GB, TP2, Surgical Loop perf3, caché KV i8 de 1M):

| Carga | MTP-4 nativo (perf3) | DFlash2 base sin entrenar | DFlash2 dual-block entrenado | Ganancia vs. MTP-4 |
|---|---:|---:|---:|---:|
| Capacidad de caché KV i8 sin pérdida | 1.099.080 tok | 1.162.980 tok | 1.162.980 tok | +63.900 tok |
| MATH_T0 (C=1, high) | 228,6 tok/s (AL=2,56) | 229,8 tok/s (AL=3,55) | 283,5 tok/s (AL=4,43) | +24,0% |
| MATH_T1 (C=1, high) | 219,8 tok/s (AL=2,46) | 234,6 tok/s (AL=3,66) | 271,3 tok/s (AL=4,20) | +23,4% |
| CODE_T0 (C=1, high) | 225,9 tok/s (AL=2,58) | 230,5 tok/s (AL=3,69) | 260,8 tok/s (AL=4,16) | +15,4% |
| GSM8K_T0 (C=1, high) | 206,0 tok/s (AL=2,59) | 209,5 tok/s (AL=3,55) | 236,1 tok/s (AL=4,02) | +14,6% |
| AIME 24+25, 60Q (C=16) | 684,2 tok/s (961,6 s) | no disponible | 748,7 tok/s (900,7 s) | +9,4% (−61 s) |
| C=4 mixto (agregado / por flujo) | 388,9 / 107,6 tok/s | 338,2 / 106,9 tok/s | 392,2 / 114,9 tok/s | +6,8% por flujo |
| C=8 mixto (por flujo) | 79,9 tok/s | 75,1 tok/s | 84,2 tok/s (s=1) / 81,7 (s=2) | +5,4% por flujo |

La model card indica que la decodificación especulativa es matemáticamente sin pérdida, verificada con prod_smoke 10/10 sin fugas y paridad en AIME 24+25 T=0 con 60 problemas.

## Requisitos de hardware

- VRAM del borrador: 754 MB en BF16 (0,8 GB de repositorio); el ahorro de unos 0,8 GiB por tarjeta se refiere al sistema completo frente al MTP nativo del MoE objetivo.
- GPU validadas: 2× AMD R9700 de 32 GB en TP2, según los benchmarks publicados.
- GPU de referencia del ecosistema: no disponible para A100, H100 o RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: el borrador en sí ocupa menos de 1 GB, pero requiere el modelo objetivo Qwen4-35B-A3B (35B totales, 3B activos) para funcionar.
- Despliegue: Radiance con rad-convert --draft-model y SGLang con --speculative-algorithm DFLASH; la librería declarada es sglang.
- Configuración recomendada en Radiance: num-speculative-tokens 7, draft-coupling on, draft-verify traversal, draft-window fixed, draft-short-from 2.
- Latencia y throughput: 283,5 tok/s en MATH_T0 (C=1) y 748,7 tok/s agregados en AIME 24+25 con C=16 sobre el hardware validado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Loop-DFlash2 | 395M (borrador) | no disponible | Decodificación especulativa DFlash2 dual-block para Surgical Loop T=2 | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395M (borrador) | no disponible | Decodificación especulativa DFlash2 base, sin destilar para el bucle | no disponible | Hugging Face |
| MTP nativo del MoE objetivo | no disponible | no disponible | Predicción multi-token integrada en Qwen4-35B-A3B | no disponible | Integrado en el modelo objetivo |

El borrador entrenado supera al DFlash2 base en los 6 dominios y al MTP nativo en throughput y capacidad de caché KV, según los datos de la model card. No se dispone de comparación con otros borradores de terceros.

## Limitaciones y advertencias

- El modelo es exclusivamente un borrador de decodificación especulativa: no genera texto por sí mismo ni puede usarse como modelo de chat independiente.
- Está destilado específicamente para Chris0105/Qwen4-35B-A3B-Surgical-Loop con T=2; su uso con otro objetivo o con otra configuración de bucle no está validado y probablemente degrade la tasa de aceptación.
- Los benchmarks se han medido únicamente en 2× AMD R9700 de 32 GB con TP2; el rendimiento en otras GPU no está documentado.
- Los idiomas soportados no se declaran formalmente; la cobertura lingüística se infiere de los dominios de entrenamiento (chino tradicional, chino e inglés).
- La longitud de contexto del borrador no se especifica; el ejemplo de conversión usa --max-ctx 4096.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- No se han publicado análisis de sesgos ni de alucinación; al ser un componente de decodificación sin pérdida, el riesgo de alucinación recae en el modelo objetivo.
- La licencia apache-2.0 permite uso comercial, pero el modelo base RadixArk/Qwen4-35B-A3B-Dflash2 y el objetivo deben cumplir sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-DFlash2
- Modelo objetivo: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Surgical-Loop
- Modelo base del borrador: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paper, blog o repositorio adicionales: no disponible en la información proporcionada.
