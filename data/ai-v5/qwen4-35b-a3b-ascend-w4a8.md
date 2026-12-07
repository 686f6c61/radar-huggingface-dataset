# ai-v5/Qwen4-35B-A3B-Ascend-W4A8

## Resumen

Qwen4-35B-A3B-Ascend-W4A8 es una cuantizacion W4A8 de los expertos enrutados del checkpoint Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario ai-v5. Se trata de una conversion de precision mixta que mantiene los pesos de los expertos enrutados en MXFP4 (4 bits) y sus activaciones en MXFP8, con el objetivo de reducir el peso en memoria y el coste de inferencia del modelo base sin renunciar de forma significativa a la calidad. El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Qwen4, con 40.717.134.483 parametros totales segun los tensores safetensors del repositorio.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion especifica (W4A8 sobre expertos enrutados, orientada a aceleradores Ascend) y, por otro, aporta una evaluacion de calidad emparejada frente al checkpoint oficial en W8 y frente a otra cuantizacion MXFP4 de la comunidad. Esa evaluacion, realizada sobre 16.631 peticiones en ocho benchmarks publicos, permite cuantificar la perdida de precision asociada a la cuantizacion de 4 bits.

El repositorio tiene 45,1 GB y licencia Apache 2.0. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni la composicion del entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer; pesos de expertos enrutados en MXFP4 y activaciones en MXFP8 (W4A8) |
| Parametros totales | 40.717.134.483 |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (pesos de expertos enrutados) + MXFP8 (activaciones enrutadas); checkpoint base en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 45,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (revision 4d35041) |
| Fecha de publicacion | 2026-12-07 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un modelo entrenado desde cero. Hereda la arquitectura del modelo base Qwen4-35B-A3B-FP8, un transformer de tipo mixture-of-experts con 40.717.134.483 parametros totales. La innovacion propia de este repositorio es el esquema de cuantizacion: los pesos de los expertos enrutados se almacenan en MXFP4 (formato de coma flotante de 4 bits con escala compartida por bloque) y las activaciones correspondientes se calculan en MXFP8. El resto de componentes del modelo (atencion, embeddings, capas densas) no se detalla en la informacion disponible.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card unicamente documenta el proceso de conversion y la evaluacion de calidad emparejada. Para el despliegue, el autor remite a una receta de LLMDeploy orientada a vLLM en aceleradores Ascend.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4.
- Razonamiento matematico: la evaluacion reporta 96,40% en MATH-500 y 83,33% en AIME 2024.
- Generacion de codigo: 67,30% pass@1 en LiveCodeBench v6 con evaluacion basada en ejecucion.
- Seguimiento de instrucciones: 79,85% de precision estricta en IFEval.
- Comprension de contextos largos: puntuaciones RULER de 93,58% a 8K, 94,95% a 32K y 93,81% a 128K, y 50,89% en LongBench v2.
- Capacidades multilingues: evaluado en C-Eval (chino) con 78,45%; el resto de idiomas no esta documentado.
- Modo de razonamiento: la evaluacion menciona que las tareas de matematicas y LiveCodeBench se ejecutaron con razonamiento alto y el resto con razonamiento desactivado, lo que implica soporte de un modo de razonamiento configurable (etiquetas think).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo mantiene un 96,40% en MATH-500 tras la cuantizacion, por lo que es adecuado para tutoria o verificacion de problemas matematicos donde el coste de inferencia importa y la perdida de precision es aceptable.
- Generacion de codigo en pipelines: con 67,30% pass@1 en LiveCodeBench v6, puede integrarse en herramientas de autocompletado o generacion de tests, ejecutando la validacion en un paso posterior.
- Procesamiento de documentos largos: las puntuaciones RULER a 32K y 128K por encima del 93% lo hacen util para resumen y extraccion sobre contratos, informes o expedientes extensos.
- Analisis de textos en chino: la puntuacion de 78,45% en C-Eval lo respalda para tareas de comprension y clasificacion en ese idioma.
- Despliegue con restricciones de memoria: al reducir los pesos de los expertos a 4 bits, el checkpoint de 45,1 GB permite servir el modelo en entornos con menor huella de memoria que la version FP8, especialmente en aceleradores Ascend mediante vLLM.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para equipos que quieran medir el impacto real de W4A8 frente a W8 o MXFP4 en su propia carga de trabajo antes de adoptar una cuantizacion.
- Investigacion sobre formatos MXFP4/MXFP8: util para estudiar el comportamiento de pesos de 4 bits con activaciones de 8 bits en modelos MoE.

## Benchmarks y rendimiento

Resultados de la evaluacion emparejada del autor sobre 16.631 peticiones en ocho benchmarks. Las diferencias se expresan en puntos porcentuales (pp) y los intervalos son de confianza al 95% por bootstrap emparejado con 3.000 remuestreos.

| Benchmark y metrica | Preguntas | Routed W4A8 | Community MXFP4 | Official W8 | Delta vs. MXFP4 [IC 95%], pp | Delta vs. W8 [IC 95%], pp |
|---|---:|---:|---:|---:|---:|---:|
| MATH-500 accuracy | 500 | 96,40% | **97,00%** | 96,60% | -0,60 [-2,20; +1,00] | -0,20 [-1,80; +1,40] |
| AIME 2024 accuracy | 30 | **83,33%** | 80,00% | 80,00% | +3,33 [-6,67; +16,67] | +3,33 [-6,67; +16,67] |
| MMLU-Pro accuracy | 12.032 | **48,95%** | 48,77% | 50,76% | +0,18 [-0,57; +0,91] | -1,80 [-2,51; -1,13] |
| C-Eval accuracy | 1.346 | **78,45%** | 76,97% | 80,09% | +1,49 [-0,45; +3,49] | -1,63 [-3,34; +0,07] |
| LiveCodeBench v6 pass@1 | 1.055 | **67,30%** | 66,64% | 66,54% | +0,66 [-1,71; +3,13] | +0,76 [-1,80; +3,32] |
| IFEval strict prompt accuracy | 541 | 79,85% | **81,70%** | 82,26% | -1,85 [-5,18; +1,48] | -2,40 [-5,18; +0,37] |
| RULER 8K score | 208 | 93,58% | **94,71%** | 94,91% | -1,13 [-3,05; +0,84] | -1,33 [-3,49; +0,64] |
| RULER 32K score | 208 | **94,95%** | 94,38% | 94,83% | +0,57 [-1,31; +2,69] | +0,12 [-1,56; +1,80] |
| RULER 128K score | 208 | 93,81% | **94,47%** | 95,59% | -0,66 [-2,27; +0,71] | -1,78 [-3,73; -0,29] |
| LongBench v2 accuracy | 503 | 50,89% | **51,49%** | 51,29% | -0,60 [-3,98; +2,78] | -0,40 [-3,58; +2,58] |

Segun el autor, la unica diferencia con intervalo de confianza completamente por debajo de cero frente al checkpoint W8 es en MMLU-Pro (-1,80 pp) y RULER 128K (-1,78 pp). El resto de intervalos frente a W8, y todos los intervalos frente a la cuantizacion MXFP4 de la comunidad, incluyen el cero. El protocolo uso temperatura 0, semilla 20261206, razonamiento alto en matematicas y LiveCodeBench, y razonamiento desactivado en el resto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 45,1 GB en disco, lo que da una cota inferior aproximada para cargar los pesos completos, a lo que hay que sumar la cache KV y el overhead del runtime.
- GPU recomendadas: el autor orienta el despliegue a aceleradores Ascend mediante vLLM, segun la receta de LLMDeploy enlazada. No se detallan modelos concretos ni requisitos de VRAM.
- Compatibilidad con GPU de consumo: no disponible. No se confirma soporte en RTX 4090 ni en otras GPU consumer.
- Opciones de despliegue: vLLM sobre Ascend segun la receta del autor. No se confirma soporte de llama.cpp, Ollama ni TGI para este formato MXFP4/MXFP8.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen4-35B-A3B-Ascend-W4A8 (este) | 40.717.134.483 | MXFP4 pesos / MXFP8 activaciones | no disponible | Apache 2.0 | Hugging Face (ai-v5) |
| Qwen4-35B-A3B-FP8 (base oficial) | no disponible | FP8 | no disponible | Apache 2.0 (segun base_model) | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Quark-MXFP4 (comunidad) | no disponible | MXFP4 | no disponible | no disponible | Hugging Face (kutup-project) |

Rendimiento comparado (segun la tabla de benchmarks del autor): el checkpoint W4A8 queda por debajo del W8 en MMLU-Pro (-1,80 pp) y RULER 128K (-1,78 pp) con intervalos que excluyen el cero, y por encima del MXFP4 de la comunidad en MMLU-Pro, C-Eval, LiveCodeBench y RULER 32K, aunque sin significacion estadistica en la mayoria de casos. No se dispone de comparacion con modelos de otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible frente al checkpoint W8 en MMLU-Pro (-1,80 pp) y RULER 128K (-1,78 pp), con intervalos de confianza que excluyen el cero. En tareas de conocimiento general y contextos muy largos, la cuantizacion W4A8 no es equivalente al modelo original.
- AIME 2024 se evaluo con solo 30 preguntas, por lo que sus intervalos de confianza son muy amplios (+/-6,67 a +16,67 pp) y no permiten conclusiones firmes.
- Sesgos conocidos: no documentados en la informacion proporcionada. Al heredar el comportamiento del modelo base, es previsible que arrastre sus sesgos, pero no hay datos especificos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. La cuantizacion de 4 bits puede incrementar la tasa de error en tareas de conocimiento factual, como sugiere la caida en MMLU-Pro.
- Idiomas soportados: no documentados. Solo hay evidencia de evaluacion en ingles y chino (C-Eval); el rendimiento en castellano u otros idiomas no esta verificado.
- Longitud de contexto: no confirmada en la informacion. Las evaluaciones RULER llegan a 128K, pero no se especifica el limite oficial del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B-FP8 y de los datasets de evaluacion utilizados.
- Compatibilidad de despliegue limitada: el formato MXFP4/MXFP8 y la orientacion a Ascend pueden requerir runtimes especificos (vLLM con soporte Ascend); no se confirma funcionamiento en stacks convencionales como llama.cpp u Ollama.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de los resultados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-W4A8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (revision 4d35041: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c)
- Cuantizacion MXFP4 de la comunidad: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4 (revision 4f3a720: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4/tree/4f3a720999969be8a791045f0325f10890659dfa)
- Receta de despliegue LLMDeploy (ingles): https://ai-v5.github.io/LLMDeploy/en/a5/950dt/vllm-qwen4-w4a8-routed.html
- Receta de despliegue LLMDeploy (chino): https://ai-v5.github.io/LLMDeploy/a5/950dt/vllm-qwen4-w4a8-routed.html
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500/tree/6e4ed1a2a79af7d8630a6b768ec859cb5af4d3be
- Dataset AIME 2024: https://huggingface.co/datasets/HuggingFaceH4/aime_2024/tree/2fe88a2f1091d5048c0f36abc874fb997b3dd99a
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
- Dataset C-Eval: https://huggingface.co/datasets/ceval/ceval-exam/tree/617524a00b307ff6f9933702f724131fe12ca7ce
- Dataset LiveCodeBench release_v6: https://huggingface.co/datasets/livecodebench/code_generation_lite/tree/0fe84c3912ea0c4d4a78037083943e8f0c4dd505
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval/tree/966cd89545d6b6acfd7638bc708b98261ca58e84
- Dataset LongBench v2: https://huggingface.co/datasets/zai-org/LongBench-v2/tree/2b48e494f2c7a2f0af81aae178e05c7e1dde0fe9
