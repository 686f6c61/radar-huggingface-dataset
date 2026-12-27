# guibibeau/QuFu-2-Inkling-2-Mini-OPD2

## Resumen

QuFu-2 (`Inkling-2-Mini-OPD2`) es un adaptador LoRA de rango 32 (`alpha=32`, 1.390,93 MB en safetensors FP32) entrenado por el usuario `guibibeau` sobre el modelo base `thinkingmachines/Inkling-2-Mini` (26,4B parametros totales, 3,4B activos, arquitectura MoE con 128 expertos). El adaptador se aplica sobre las capas de atencion y sobre las capas lineales del MoE, y se distribuye bajo licencia Apache-2.0 en formato PEFT.

El entrenamiento emplea una tecnica propia denominada Family-Adaptive Length-Gated Online Privileged Distillation (`OPD^2`), destilando desde un profesor `thinkingmachines/Inkling-2-Small` (594B totales, 17B activos) previamente afinado con `TeacherGRPO`. El objetivo es mejorar el razonamiento ejecutable en Rust y matematicas en FP64, reduciendo la verbosidad del modelo y manteniendo un despliegue viable en una sola GPU consumer de gama alta.

Su relevancia actual radica en que, segun la model card, el modelo de 26,4B supera al profesor de 594B (22,5 veces mayor) en el benchmark ejecutable de Rust y matematicas FP64 en `Pass@4` (91,67% frente a 87,50%) y `Compile@1` (88,89% frente a 83,33%), con respuestas un 12% mas cortas y un despliegue fusionado NVFP4+BF16 de 19 GB en una unica RTX de 96 GB a 350-615 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador LoRA de rango 32 (PEFT) sobre `thinkingmachines/Inkling-2-Mini` (128 expertos) |
| Parametros totales | 26,4B (modelo base); el adaptador LoRA ocupa 1.390,93 MB en FP32 |
| Parametros activos | 3,4B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fusionado NVFP4+BF16 (19 GB en una GPU de 96 GB); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA de rango 32 y `alpha=32` sobre el modelo base `thinkingmachines/Inkling-2-Mini`, una arquitectura MoE de 26,4B parametros totales y 3,4B activos con 128 expertos. El adaptador modifica las capas de atencion y las capas lineales del MoE, y se guarda como safetensors FP32 de aproximadamente 1,39 GB. El modelo base pertenece a la familia Thinking Machines (Inkling) y el adaptador se ha entrenado mediante la API Tinker.

El entrenamiento sigue el metodo Family-Adaptive Length-Gated Online Privileged Distillation (`OPD^2`), una variante de destilacion online con peso adaptativo por familia de tarea y compuerta de longitud. El profesor es `thinkingmachines/Inkling-2-Small` (594B totales, 17B activos) afinado con `TeacherGRPO`. El dataset de entrenamiento es `guibibeau/inkling-2-frontier-k20-distill` (Apache-2.0), con 1.409 trayectorias verificadas por ejecucion y 10,38M de tokens. Segun la model card, la compuerta de longitud combate la interferencia de verbosidad del profesor: la destilacion no condicionada con un profesor de 594B degrada el rendimiento en tareas de sintesis Rust limitadas por truncacion, y la compuerta adaptativa evita ese efecto. Se realizo ademas una ablacion controlada que compara `SFT + Verifier RL-Only` (`w_opd=0`) frente a `OPD^2` con y sin compuerta de longitud.

## Capacidades

- Generacion de texto y razonamiento orientado a codigo ejecutable en Rust.
- Sintesis de codigo Rust verificada mediante `rustc --test`, incluyendo logica de redes de liquidacion, subastas y controladores de impulso.
- Razonamiento matematico en FP64 con verificadores ejecutables.
- Composición de restricciones multiples en tareas sinteticas.
- Generacion con trayectorias mas cortas que el modelo base (5.382 tokens de media en `Pass@1` frente a 9.071 del base en el escalon estratificado).
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito con etiquetas think.
- Cobertura multilingue no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo financiero en Rust para matching engines y redes de netting: el modelo ha sido entrenado sobre trayectorias de la familia `rust_clmm_backrun_netting` y logra un 69,44% de `Pass@4` frente al 0% del base, por lo que es adecuado para generar modulos de netting back-to-back compilables y verificables con `rustc --test`.
- Subastas de liquidacion tipo Q60/60: en la familia `rust_q60_60_liquidation_auction` alcanza un 83,33% de `Pass@4` y un 88,9% de `Compile@1`, util para generar logica de subasta de liquidacion en entornos de microestructura de mercado.
- Controladores de impulso ante caidas de mercado: la familia `rust_crash_impulse_controller` se supera en modo zero-shot (100% de `Pass@4` sin entrenamiento en esa familia), lo que permite usarla para generar controladores reactivos no vistos durante el entrenamiento.
- Microestructura multi-venue: en `synth_cross_venue_microstructure` obtiene 93,75% de `Pass@4` y 97,9% de `Compile@1`, adecuada para generar simuladores o agregadores de precios entre venues.
- Razonamiento matematico ejecutable: en `synth_frontier_math_operators` consigue 100% de `Compile@1` y 97,92% de `Pass@4` en zero-shot, apropiada para pipelines que requieran operadores matematicos en FP64 verificados por ejecucion.
- Destilacion y ajuste sobre modelos base Inkling: al ser un adaptador LoRA rango 32 sobre `Inkling-2-Mini`, puede fusionarse con el base para servir un modelo compacto en una sola RTX de 96 GB con cuantizacion NVFP4+BF16 (19 GB), util para entornos donde el profesor de 594B no es desplegable.
- Investigacion de metodos de destilacion: el adaptador y las ablaciones publicadas (compuerta de longitud, pesos `w_opd=0`) permiten reproducir experimentos sobre interferencia de verbosidad del profesor en modelos MoE de 26,4B.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y corresponden a un benchmark ejecutable propio de 252 contratos sin solapamiento con entrenamiento y sin pistas (`eval_benchmark_252.jsonl`), verificado con `rustc --test` y verificadores Python en FP64.

| Modelo (`N=252`) | Pass@1 | Pass@4 | CEGIS-3 | Compile@1 | Tokens medios (Pass@1) |
|---|---|---|---|---|---|
| Base Inkling-2-Mini (26,4B) | 40,87% (103/252) | 51,98% (131/252) | 41,67% (105/252) | 45,63% (115/252) | no disponible |
| v1: Inkling-2-Mini-Frontier-OPD2 (OPD^2 sin compuerta) | 59,92% (151/252) | 83,33% (210/252) | 62,30% (157/252) | 75,00% (189/252) | 6.312 |
| QuFu-2 (Family-Adaptive Length-Gated OPD^2) | 63,10% (159/252) | 88,89% (224/252) | 69,84% (176/252) | 88,89% (224/252) | 5.382 |

| Modelo (`N=72` estratificado, 12 por familia) | Pass@1 | Pass@4 | CEGIS-3 | Compile@1 | rust_clmm Pass@4 | Tokens medios |
|---|---|---|---|---|---|---|
| Base Inkling-2-Mini (26,4B) | 41,67% | 48,61% | 44,44% | 45,83% | 0,00% (0/12) | 9.071 |
| Ablacion 1: r=32 sin compuerta | 58,33% | 86,11% | 66,67% | 73,61% | 25,00% (3/12) | 6.840 |
| Ablacion 2: r=32 SFT + RL con verificador | 61,11% | 84,72% | 69,44% | 81,94% | 41,67% (5/12) | 5.936 |
| Ablacion 3: r=64 Rust-heavy con compuerta global | 56,94% | 77,78% | 63,89% | 87,50% | 50,00% (6/12) | 5.583 |
| Ablacion 4: r=64 balanceado con compuerta | 56,94% | 79,17% | 63,89% | 76,39% | 25,00% (3/12) | 5.914 |
| QuFu-2: r=32 balanceado con compuerta adaptativa | 59,72% | 91,67% (66/72) | 66,67% | 88,89% (64/72) | 83,33% (10/12) | 5.772 |
| Profesor Inkling-2-Small (594B, referencia) | 68,06% | 87,50% (63/72) | 83,33% | 83,33% (60/72) | 41,67% (5/12) | 6.554 |

| Familia (`N=252`) | n | Entrenada | Pass@4 base | Pass@4 QuFu-2 | Pass@1 / Compile@1 QuFu-2 | p de Holm |
|---|---|---|---|---|---|---|
| rust_clmm_backrun_netting | 36 | Si | 0,00% | 69,44% (25/36) | 25,0% / 52,8% | 2,98e-7 |
| rust_q60_60_liquidation_auction | 36 | Si | 0,00% | 83,33% (30/36) | 27,8% / 88,9% | 1,12e-8 |
| synth_multi_constraint_composition | 48 | Si | 25,00% | 85,42% (41/48) | 52,1% / 87,5% | 5,24e-7 |
| synth_cross_venue_microstructure | 48 | Si | 75,00% | 93,75% (45/48) | 77,1% / 97,9% | 0,0117 |
| rust_crash_impulse_controller | 36 | Zero-shot | 97,22% | 100,00% (36/36) | 100,0% / 100,0% | 1,0 |
| synth_frontier_math_operators | 48 | Zero-shot | 100,00% | 97,92% (47/48) | 87,5% / 100,0% | 1,0 |

Comparaciones estadisticas declaradas en la model card: QuFu-2 frente al base 26,4B con McNemar exacto da +22,22 pp en `Pass@1` (62 aciertos/6 fallos, p=8,18e-13), +36,90 pp en `Pass@4` (96/3, p=5,11e-25), +28,17 pp en `CEGIS-3` (77/6, p=8,45e-17) y +43,25 pp en `Compile@1` (109/0, p=3,08e-33). Frente a la version sin compuerta v1, obtiene +5,56 pp en `Pass@4` (29/15, p=0,0488) y +13,89 pp en `Compile@1` (47/12, p=5,13e-6), con 930 tokens menos (-14,7%).

## Requisitos de hardware

- Despliegue fusionado con cuantizacion NVFP4+BF16: 19 GB, viable en una unica GPU de 96 GB (RTX Blackwell) segun la model card.
- Rendimiento declarado de 350-615 tokens por segundo en ese escenario de una sola GPU RTX de 96 GB.
- VRAM del modelo base sin fusionar/cuantizar: no disponible en la informacion proporcionada.
- Opciones de despliegue documentadas: ecosistema PEFT sobre el modelo base; vLLM, llama.cpp, Ollama y TGI no se citan en la informacion disponible.
- Cabe en GPU consumer de gama alta solo en el formato fusionado NVFP4+BF16 sobre una RTX de 96 GB; no se indican requisitos para RTX 4090 u otras tarjetas de 24 GB.
- Latencia y throughput para configuraciones distintas de la indicada: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Pass@4 (N=252 / N=72) | Compile@1 (N=252 / N=72) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QuFu-2 (Inkling-2-Mini-OPD2) | 26,4B / 3,4B (adaptador LoRA r=32) | no disponible | 88,89% / 91,67% | 88,89% / 88,89% | Apache-2.0 | Hugging Face (`guibibeau/QuFu-2-Inkling-2-Mini-OPD2`) |
| Inkling-2-Mini base | 26,4B / 3,4B | no disponible | 51,98% / 48,61% | 45,63% / 45,83% | no disponible en la informacion | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Inkling-2-Small (profesor) | 594B / 17B | no disponible | 87,50% / 87,50% | 83,33% / 83,33% | no disponible en la informacion | Hugging Face (`thinkingmachines/Inkling-2-Small`) |
| Inkling-2-Mini-Frontier-OPD2 (v1) | 26,4B / 3,4B (adaptador LoRA r=32) | no disponible | 83,33% / 86,11% (N=72, ablacion 1) | 75,00% / 73,61% (N=72, ablacion 1) | no disponible en la informacion | Hugging Face (`guibibeau/Inkling-2-Mini-Frontier-OPD2`) |

## Limitaciones y advertencias

- Evaluacion limitada a un benchmark propio del autor de 252 contratos en Rust y matematicas FP64 con verificadores ejecutables; no hay resultados MMLU, HumanEval ni GSM8K en la informacion disponible.
- El modelo base sobre el que se aplica es un MoE de 26,4B con 3,4B activos; el adaptador requiere cargar el base para funcionar, por lo que no es un modelo autonomo.
- La comparacion contra el profesor de 594B procede de `N=72` estratificado y, en el caso del profesor, el `Pass@1` es superior (68,06% frente a 59,72%), aunque el `Pass@4` sea inferior; el resultado debe interpretarse segun la metrica.
- En la familia `synth_frontier_math_operators` en zero-shot, `Pass@4` de QuFu-2 (97,92%) es ligeramente inferior al base (100,00%) y al profesor con la misma metrica.
- No se documentan datos de sesgo, cobertura linguistica ni riesgos de alucinacion fuera del ambito ejecutable.
- Riesgo de alucinacion en texto generico no cuantificado en la informacion disponible.
- Licencia Apache-2.0 declarada para el adaptador; no se especifica la licencia del modelo base en la informacion proporcionada, lo que debe verificarse antes de uso comercial.
- Los artefactos publicados ocupan 1,5 GB en el repositorio del adaptador; la cuantizacion NVFP4+BF16 es un resultado declarado de despliegue, no un archivo publicado en el repo.
- Fechas de creacion y actualizacion muy recientes (diciembre de 2026) y solo 34 descargas en el momento de la consulta, sin validacion independiente externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/guibibeau/QuFu-2-Inkling-2-Mini-OPD2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo profesor: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Version v1 sin compuerta de longitud: https://huggingface.co/guibibeau/Inkling-2-Mini-Frontier-OPD2
- Dataset de entrenamiento: https://huggingface.co/datasets/guibibeau/inkling-2-frontier-k20-distill
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
