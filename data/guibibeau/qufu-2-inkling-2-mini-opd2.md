# guibibeau/QuFu-2-Inkling-2-Mini-OPD2

## Resumen
QuFu-2 Inkling-2-Mini-OPD2 es un adaptador LoRA de rango 32 publicado por el usuario guibibeau sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4B de parametros totales y 3,4B activos. El adaptador se ha entrenado con una variante de destilacion online con privilegios (length-gated OPD) usando como profesor un Inkling-2-Small de 594B totales y 17B activos. El objetivo es especializar el modelo base en sintesis de codigo Rust verificable y matematicas en precision FP64 dentro de dominios de finanzas cuantitativas.

Es relevante para desarrolladores e investigadores porque el autor reporta que un adaptador de 1,5 GB permite superar al profesor de 22,5 veces mas parametros en su benchmark propio, manteniendo despliegue en una sola GPU de 96 GB con pesos fusionados en NVFP4+BF16 y una velocidad estimada de 350-615 tokens por segundo. El repositorio incluye el adaptador PEFT (safetensors en FP32, 1.390,93 MB) y depende del modelo base.

La licencia declarada es Apache-2.0 y el dataset asociado, guibibeau/inkling-2-frontier-k20-distill, tambien se publica como Apache-2.0. No se han publicado datos de idiomas soportados ni especificaciones completas del modelo base en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Mini); adaptador LoRA/PEFT de rango 32 con alpha 32 sobre capas de atencion y capas lineales MoE de 128 expertos |
| Parametros totales | 26,4B (modelo base Inkling-2-Mini) |
| Parametros activos | 3,4B (modelo base Inkling-2-Mini) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en safetensors FP32; el autor menciona despliegue fusionado NVFP4+BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, 1.390,93 MB en FP32) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 con alpha 32 aplicado sobre las capas de atencion y las capas lineales de un modelo MoE con 128 expertos del Inkling-2-Mini (26,4B totales, 3,4B activos). El entrenamiento se realiza sobre el dataset ejecutable y verificado guibibeau/inkling-2-frontier-k20-distill (1.409 trayectorias, 10,38M tokens) mediante una tecnica que el autor llama Family-Adaptive Length-Gated Online Privileged Distillation (OPD^2), con un profesor Inkling-2-Small de 594B totales y 17B activos previamente entrenado con TeacherGRPO, usando la API Tinker de Thinking Machines.

El metodo introduce una compuerta de longitud dependiente de la familia de tareas para limitar la influencia de la verbosidad del profesor en sintesis Rust larga. Segun el autor, esta compuerta corrige la interferencia por verbosidad frente a una version no gated con rango 32 o rango 64. El benchmark propio (N=252) mide Pass@1, Pass@4, CEGIS-3, Compile@1 y tokens medios generados, con verificacion local mediante rustc --test y verificadores Python FP64. Los prompts son sin pistas y el conjunto de evaluacion es disjunto del de entrenamiento.

## Capacidades
- Generacion de codigo Rust verificable: sintesis de funciones y contratos ejecutables bajo tests (rustc --test).
- Razonamiento matematico en precision FP64 y operadores matematicos de dificultad tipo concurso.
- Razonamiento en dominios de microestructura de mercados: subastas de liquidacion, netting CLMM, backtesting.
- Generacion de texto mediante el pipeline text-generation heredado del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Sintesis verifiable de modulos Rust de netting y subastas de liquidacion: usar el adaptador sobre Inkling-2-Mini para producir codigo que pase un arnes de tests rustc --test en pipelines de investigacion de smart contracts y CLMM. El propio autor reporta 83,33% de Compile@1 y 69,44% de Pass@4 en la familia rust_clmm_backrun_netting del benchmark N=252.
- Generacion de bots de backtesting en Rust para trading cuantitativo: el adaptador esta entrenado con trayectorias de ejecucion de estrategias (datasets de microestructura cross-venue) y puede generar controladores de impulso de caida con verificacion local.
- Composicion de restricciones multiples en codigo: util para generar artefactos codificados con varias invariantes simultaneas, donde el autor reporta 85,42% de Pass@4 en la familia synth_multi_constraint_composition.
- Evaluacion interna de modelos mediante harnesses reproducibles: el propio benchmark N=252 (252 contratos con 0 solapamiento y 0 errores de API) sirve como referencia comparativa contra el modelo base y el profesor de 594B.
- Despliegue de un asistente cuantitativo autocontenido en una sola GPU: con 19 GB en NVFP4+BF16 fusionado y velocidad estimada de 350-615 tok/s en una RTX de 96 GB, es viable servir consultas de analisis financiero con requisitos de verifiabilityes de codigo.
- Destilacion e investigacion de tecnicas OPD: el adaptador y sus ablaciones (rango 32 frente a 64, con y sin compuerta de longitud) sirven como referencia reproducible para estudiar la interferencia por verbosidad del profesor en destilacion con refuerzo.
- Generacion de ejercicios y validadores de matematicas financieras: la familia synth_frontier_math_operators obtiene 87,5% en Pass@1 y 100% en Compile@1, por lo que puede usarse para generar y verificar problemas numericos en entornos de formacion.

## Benchmarks y rendimiento
El autor publica un benchmark propio (N=252 contratos disjuntos, 0 solapamiento con entrenamiento, 0 pistas, verificacion local). No son benchmarks estandar como MMLU o HumanEval.

| Modelo (N=252) | Pass@1 | Pass@4 | CEGIS-3 | Compile@1 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini (26,4B) | 40,87% (103/252) | 51,98% (131/252) | 41,67% (105/252) | 45,63% (115/252) | no disponible |
| v1 OPD^2 sin compuerta (r=32) | 59,92% (151/252) | 83,33% (210/252) | 62,30% (157/252) | 75,00% (189/252) | 6.312 |
| QuFu-2 (length-gated OPD^2, r=32) | 63,10% (159/252) | 88,89% (224/252) | 69,84% (176/252) | 88,89% (224/252) | 5.382 |

Ablacion controlada sobre N=72 estratificado (12 por familia) y comparativa con el profesor:

| Modelo (N=72) | Pass@1 | Pass@4 | CEGIS-3 | Compile@1 | rust_clmm Pass@4 | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini (26,4B) | 41,67% | 48,61% | 44,44% | 45,83% | 0,00% (0/12) | 9.071 |
| Ablation 1: r=32 sin compuerta OPD^2 | 58,33% | 86,11% | 66,67% | 73,61% | 25,00% (3/12) | 6.840 |
| Ablation 2: r=32 SFT + RL verifier (w_opd=0) | 61,11% | 84,72% | 69,44% | 81,94% | 41,67% (5/12) | 5.936 |
| Ablation 3: r=64 Rust-heavy global length-gated | 56,94% | 77,78% | 63,89% | 87,50% | 50,00% (6/12) | 5.583 |
| Ablation 4: r=64 balanced family-adaptive | 56,94% | 79,17% | 63,89% | 76,39% | 25,00% (3/12) | 5.914 |
| QuFu-2 (r=32 balanced family-adaptive) | 59,72% | 91,67% (66/72) | 66,67% | 88,89% (64/72) | 83,33% (10/12) | 5.772 |
| Inkling-2-Small (594B, profesor) | 68,06% | 87,50% (63/72) | 83,33% | 83,33% (60/72) | 41,67% (5/12) | 6.554 |

Desglose por familia en N=252 (Pass@4 de QuFu-2 frente a base):

| Familia | n | Entrenada | Base Pass@4 | QuFu-2 Pass@4 | QuFu-2 Pass@1 / Compile@1 |
|---|---:|---|---:|---:|---:|
| rust_clmm_backrun_netting | 36 | Si | 0,00% | 69,44% (25/36) | 25,0% / 52,8% |
| rust_q60_60_liquidation_auction | 36 | Si | 0,00% | 83,33% (30/36) | 27,8% / 88,9% |
| synth_multi_constraint_composition | 48 | Si | 25,00% | 85,42% (41/48) | 52,1% / 87,5% |
| synth_cross_venue_microstructure | 48 | Si | 75,00% | 93,75% (45/48) | 77,1% / 97,9% |
| rust_crash_impulse_controller | 36 | No (zero-shot) | 97,22% | 100,00% (36/36) | 100,0% / 100,0% |
| synth_frontier_math_operators | 48 | No (zero-shot) | 100,00% | 97,92% (47/48) | 87,5% / 100,0% |

Pruebas estadisticas reportadas: McNemar exacto con correccion Holm-Bonferroni; frente al modelo base 26,4B se reportan +22,22 pp en Pass@1 (62W/6L, p=8,18e-13), +36,90 pp en Pass@4 (96W/3L, p=5,11e-25), +43,25 pp en Compile@1 (109W/0L, p=3,08e-33). Frente a la version v1 sin compuerta, +13,89 pp en Compile@1 (p=5,13e-6) y -930 tokens generados (-14,7%).

## Requisitos de hardware
- Inferencia con el modelo base fusionado (adaptador aplicado) en NVFP4+BF16: 19 GB segun el autor.
- GPU recomendada por el autor para el despliegue publicado: 1 x RTX de 96 GB (arquitectura Blackwell).
- Cabe en GPU consumer: no disponible en la informacion proporcionada (el modelo base tiene 26,4B parametros totales y 3,4B activos; se requieren cuantizaciones agresivas en GPUs de menos de 24 GB, pero el autor no aporta medidas para consumer).
- Adaptador LoRA en solitario: 1,5 GB en FP32 (1.390,93 MB); requiere cargar el modelo base aparte.
- Opciones de despliegue: no se especifican en la informacion; la libreria del repo es PEFT, y el autor menciona vias de inferencia con pesos fusionados NVFP4+BF16.
- Rendimiento reportado: 350-615 tokens por segundo en la configuracion Blackwell de 96 GB.
- No se publican cifras de latencia ni throughput para otras GPUs.

## Comparativa con modelos similares
| Modelo | Parametros (total / activos) | Contexto | Rendimiento en benchmark del autor (N=252) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| QuFu-2 (este adaptador sobre Inkling-2-Mini) | 26,4B / 3,4B | no disponible | Pass@1 63,10%; Pass@4 88,89%; Compile@1 88,89%; 5.382 tokens | Apache-2.0 | Hugging Face (guibibeau) |
| Inkling-2-Mini (base) | 26,4B / 3,4B | no disponible | Pass@1 40,87%; Pass@4 51,98%; Compile@1 45,63% | no disponible en la informacion | Hugging Face (thinkingmachines) |
| Inkling-2-Mini-Frontier-OPD2 (v1, sin compuerta) | 26,4B / 3,4B | no disponible | Pass@1 59,92%; Pass@4 83,33%; Compile@1 75,00%; 6.312 tokens | no disponible en la informacion | Hugging Face (guibibeau) |
| Inkling-2-Small (profesor, 594B) | 594B / 17B | no disponible | Pass@1 68,06%; Pass@4 87,50%; Compile@1 83,33% (N=72); 6.554 tokens | no disponible en la informacion | Hugging Face (thinkingmachines) |

No se dispone de comparativa con modelos de codigo de terceros (por ejemplo Code Llama, DeepSeek-Coder o Qwen-Coder) en la informacion proporcionada; el autor solo compara con base, profesor y variantes del propio adaptador.

## Limitaciones y advertencias
- Los benchmarks son propios del autor (N=252 y N=72) sobre tareas de Rust y finanzas cuantitativas; no hay resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estandar, por lo que la comparacion con modelos generalistas no esta respaldada.
- Las familias zero-shot en evaluacion (rust_crash_impulse_controller y synth_frontier_math_operators) muestran mejoras marginales o nulas; en la familia de matematicas el modelo pierde 1 caso frente al base (97,92% vs 100%).
- El modelo esta fuertemente especializado en finanzas cuantitativas y Rust; su rendimiento fuera de esos dominios no se ha publicado.
- Los prompts sin pistas y los verificadores locales (rustc --test, Python FP64) condicionan los resultados; sin ese arnes externo, la validation practica puede degradarse.
- No se ha publicado la longitud de contexto del modelo base en esta ficha; las tareas con ventanas largas dependen de ese dato desconocido.
- Riesgo de alucinacion en generacion de codigo y matematica: coherente con el uso de verificadores externos; no se recomienda confiar en la salida sin validacion ejecutable.
- Informacion no disponible sobre sesgos del modelo base y del adaptador.
- El adaptador requiere el modelo base thinkingmachines/Inkling-2-Mini; no es un modelo autonomo.
- La licencia Apache-2.0 se declara en este repositorio, pero el modelo base y el profesor tienen licencias que no constan en la informacion disponible; hay que verificarlas antes de su uso comercial.
- La model card del autor termina truncada en la seccion "Why Family-Adaptive Length-Gated OPD^2 Works"; no hay mas detalles tecnico del metodo.
- El autor declara 0 descargas y 0 likes en el momento de la consulta: es un artefacto de investigacion, no un modelo con comunidad validadora.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/guibibeau/QuFu-2-Inkling-2-Mini-OPD2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo profesor: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Adaptador v1 sin compuerta: https://huggingface.co/guibibeau/Inkling-2-Mini-Frontier-OPD2
- Dataset de entrenamiento: https://huggingface.co/datasets/guibibeau/inkling-2-frontier-k20-distill
- API Tinker de Thinking Machines: no disponible en la informacion proporcionada.
