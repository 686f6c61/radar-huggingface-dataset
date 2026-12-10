# ai-v5/Qwen4-35B-A3B-Ascend-W4A8

## Resumen

Qwen4-35B-A3B-Ascend-W4A8 es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario ai-v5 bajo licencia Apache 2.0. Se trata de una cuantizacion W4A8 especifica para aceleradores Ascend, en la que los pesos de los expertos enrutados (routed experts) se almacenan en MXFP4 y las activaciones de dichos expertos en MXFP8. El objetivo es reducir el coste de memoria y mejorar la eficiencia de inferencia del modelo base en hardware Ascend sin degradar de forma significativa la calidad.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 40.717.134.483 parametros totales segun los tensores safetensors del repositorio, y una designacion comercial de 35B-A3B que indica aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El repositorio ocupa 45,1 GB y contiene pesos en formato safetensors.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion (W4A8 con MXFP4/MXFP8) aplicada a un MoE de gran tamano; por otro, incluye una evaluacion emparejada de calidad sobre 16.631 peticiones en ocho benchmarks publicos, comparando el checkpoint cuantizado con el FP8 oficial y con otra cuantizacion MXFP4 de la comunidad. Esa evaluacion es el principal activo informativo del repositorio, ya que la model card no documenta la arquitectura interna ni los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun tag `qwen4_moe`; detalles internos no disponibles |
| Parametros totales | 40.717.134.483 (segun safetensors) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada; la evaluacion RULER cubre hasta 128K tokens |
| Tipos de cuantizacion | W4A8: pesos de expertos enrutados en MXFP4, activaciones de expertos enrutados en MXFP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (revision 4d35041) |
| Relacion con el base | Cuantizado |
| Tamano del repositorio | 45,1 GB |
| Fecha de creacion | 7 de diciembre de 2026 |
| Fecha de actualizacion | 9 de diciembre de 2026 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen4-35B-A3B-FP8, un transformer con capas de mezcla de expertos (MoE) segun la etiqueta `qwen4_moe`. La model card no detalla el numero de capas, la dimension oculta, el numero de expertos por capa ni el mecanismo de enrutamiento. Lo que si se especifica es que la cuantizacion se aplica de forma selectiva: solo los pesos de los expertos enrutados se almacenan en MXFP4, mientras que sus activaciones se calculan en MXFP8. Esto sugiere que el resto de componentes (atencion, embeddings, capas densas, router) conservan el formato del modelo base FP8, aunque la model card no lo confirma explicitamente.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones tecnicas del modelo base como decodificacion especulativa o atencion lineal. La aportacion tecnica de este checkpoint es exclusivamente la receta de cuantizacion W4A8 con formatos MX (Microscaling) para expertos enrutados y su receta de despliegue en vLLM sobre Ascend, enlazada desde la model card.

## Capacidades

- Generacion de texto y razonamiento: la evaluacion incluye MATH-500 y AIME 2024 con modo de razonamiento `high`, lo que indica soporte de thinking mode con presupuesto de tokens configurable.
- Razonamiento matematico: 96,40% en MATH-500 y 83,33% en AIME 2024 bajo el protocolo de evaluacion del autor.
- Generacion de codigo: evaluado en LiveCodeBench v6 con pass@1 del 67,30%, con generacion libre y verificacion por ejecucion.
- Conocimiento general y multilingue: MMLU-Pro (48,95%) y C-Eval (78,45%, benchmark en chino), lo que sugiere capacidades en ingles y chino, aunque la lista oficial de idiomas no esta disponible.
- Seguimiento de instrucciones: IFEval con precision estricta a nivel de prompt del 79,85%.
- Contexto largo: evaluado en RULER a 8K, 32K y 128K, con puntuaciones superiores al 93% en las tres longitudes, y en LongBench v2 (50,89%).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene un 96,40% en MATH-500 y un 83,33% en AIME 2024 con thinking mode `high`, por lo que es adecuado para tutoria matematica, verificacion de demostraciones y generacion de problemas resueltos con presupuesto de hasta 8.192-16.384 tokens de salida.
- Generacion de codigo en produccion: con un 67,30% de pass@1 en LiveCodeBench v6 y generacion de hasta 16.384 tokens, puede integrarse en pipelines de revision de codigo o generacion de tests, siempre que se valide la ejecucion del codigo generado.
- Procesamiento de documentos largos: las puntuaciones RULER por encima del 93% hasta 128K tokens permiten resumir contratos, informes tecnicos o expedientes extensos en una sola pasada, sin troceado agresivo.
- Analisis de literatura cientifica: la combinacion de contexto largo y razonamiento matematico permite extraer resultados, comparar metodologias y resumir articulos completos con sus tablas y ecuaciones.
- Atencion al cliente con contexto extendido: la ventana de contexto evaluada hasta 128K permite mantener historiales de conversacion multi-turno largos y consultar bases de conocimiento extensas en la misma peticion.
- Evaluacion de calidad de cuantizaciones: el repositorio incluye un protocolo de evaluacion emparejada con intervalos bootstrap, util para equipos que necesiten decidir entre el checkpoint FP8 oficial y una cuantizacion de 4 bits antes de desplegar en produccion.
- Despliegue en hardware Ascend: la model card enlaza una receta de despliegue en vLLM para Ascend, lo que lo hace candidato para entornos con aceleradores Ascend donde no se dispone de GPUs NVIDIA.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16.631 peticiones en ocho benchmarks, con decodificacion greedy (temperatura 0) y semilla 20261206. La columna "Routed W4A8" corresponde a este checkpoint; "Community MXFP4" es kutup-project/Qwen4-35B-A3B-Quark-MXFP4; "Official W8" es el checkpoint base FP8 fijado.

| Benchmark y metrica | Preguntas | Routed W4A8 | Community MXFP4 | Official W8 |
|---|---:|---:|---:|---:|
| MATH-500 accuracy | 500 | 96,40% | 97,00% | 96,60% |
| AIME 2024 accuracy | 30 | 83,33% | 80,00% | 80,00% |
| MMLU-Pro accuracy | 12.032 | 48,95% | 48,77% | 50,76% |
| C-Eval accuracy | 1.346 | 78,45% | 76,97% | 80,09% |
| LiveCodeBench v6 pass@1 | 1.055 | 67,30% | 66,64% | 66,54% |
| IFEval strict prompt accuracy | 541 | 79,85% | 81,70% | 82,26% |
| RULER 8K score | 208 | 93,58% | 94,71% | 94,91% |
| RULER 32K score | 208 | 94,95% | 94,38% | 94,83% |
| RULER 128K score | 208 | 93,81% | 94,47% | 95,59% |
| LongBench v2 accuracy | 503 | 50,89% | 51,49% | 51,29% |

Diferencias pareadas frente a las referencias (puntos porcentuales, intervalo de confianza del 95% por bootstrap emparejado con 3.000 remuestreos):

| Benchmark | Delta vs. community MXFP4 | Delta vs. W8 |
|---|---:|---:|
| MATH-500 | -0,60 [-2,20, +1,00] | -0,20 [-1,80, +1,40] |
| AIME 2024 | +3,33 [-6,67, +16,67] | +3,33 [-6,67, +16,67] |
| MMLU-Pro | +0,18 [-0,57, +0,91] | -1,80 [-2,51, -1,13] |
| C-Eval | +1,49 [-0,45, +3,49] | -1,63 [-3,34, +0,07] |
| LiveCodeBench v6 | +0,66 [-1,71, +3,13] | +0,76 [-1,80, +3,32] |
| IFEval | -1,85 [-5,18, +1,48] | -2,40 [-5,18, +0,37] |
| RULER 8K | -1,13 [-3,05, +0,84] | -1,33 [-3,49, +0,64] |
| RULER 32K | +0,57 [-1,31, +2,69] | +0,12 [-1,56, +1,80] |
| RULER 128K | -0,66 [-2,27, +0,71] | -1,78 [-3,73, -0,29] |
| LongBench v2 | -0,60 [-3,98, +2,78] | -0,40 [-3,58, +2,58] |

Solo dos diferencias frente al FP8 oficial tienen intervalos completamente por debajo de cero: MMLU-Pro (-1,80 pp) y RULER 128K (-1,78 pp). El resto de intervalos incluyen el cero, tanto frente al FP8 oficial como frente a la cuantizacion de la comunidad.

Repeticion de 150 preguntas de MMLU-Pro con thinking por defecto y generacion libre (limite combinado de 16.384 tokens):

| Checkpoint | Respuestas largas con thinking | Respuestas cortas sin thinking | Respuestas largas truncadas | Respuestas largas no parseables |
|---|---:|---:|---:|---:|
| MXFP4-W4A8 | 84,00% (126/150) | 48,67% (73/150) | 5 | 5 |
| Official Qwen4 FP8 | 85,33% (128/150) | 49,33% (74/150) | 2 | 2 |

La diferencia en respuestas largas es de -1,33 pp (intervalo pareado del 95%: [-6,00, +3,33]).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 45,1 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos en el formato publicado, mas el espacio para cache KV y activaciones.
- GPU recomendadas: el checkpoint esta orientado a aceleradores Ascend, con una receta de despliegue en vLLM para Ascend enlazada en la model card. No se documentan requisitos para GPUs NVIDIA.
- Cabe en GPU de consumo: no disponible. Los 45,1 GB de pesos en MXFP4/MXFP8 superan la VRAM de las GPUs de consumo habituales (24 GB en RTX 4090), por lo que no es desplegable en una unica GPU de consumo con el formato publicado.
- Opciones de despliegue: vLLM sobre Ascend segun la receta enlazada. Soporte en llama.cpp, Ollama, TGI u otros motores no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-W4A8 (este) | 40.717.134.483 totales; ~3B activos | No disponible (evaluado hasta 128K) | Apache 2.0 | safetensors | Cuantizacion W4A8 para Ascend |
| Qwen4-35B-A3B-FP8 (base oficial) | 40.717.134.483 totales; ~3B activos | No disponible (evaluado hasta 128K) | Apache 2.0 | safetensors | Referencia de calidad; ligera ventaja en MMLU-Pro y RULER 128K |
| kutup-project/Qwen4-35B-A3B-Quark-MXFP4 | Mismo modelo base; ~3B activos | No disponible (evaluado hasta 128K) | Apache 2.0 | safetensors | Cuantizacion MXFP4 de la comunidad; calidad practicamente equivalente |

No se dispone de informacion sobre otros modelos de la misma categoria (por ejemplo, alternativas MoE de otros laboratorios) en la informacion proporcionada, por lo que la comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- Perdida de calidad medible en MMLU-Pro y RULER 128K: las diferencias frente al FP8 oficial son de -1,80 pp y -1,78 pp respectivamente, con intervalos de confianza completamente por debajo de cero.
- Mayor tasa de truncamiento en respuestas largas: en la repeticion de MMLU-Pro, 5 de 150 respuestas largas se truncaron frente a 2 del FP8 oficial, y 5 resultaron no parseables frente a 2.
- Protocolo de evaluacion especifico: los resultados de MMLU-Pro y C-Eval se obtuvieron con thinking desactivado y respuestas restringidas a letras de opcion (32 tokens maximos), por lo que no representan el rendimiento con thinking alto ni con presupuestos largos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplica el riesgo habitual de los modelos generativos, especialmente en tareas de conocimiento factual.
- Idiomas soportados: no disponible. La evaluacion incluye C-Eval, lo que sugiere capacidad en chino, pero no hay lista oficial de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B-FP8 y de los datasets de evaluacion utilizados.
- Dependencia de hardware Ascend: la receta de despliegue documentada es para vLLM sobre Ascend; el soporte en otros motores o GPUs no esta documentado.
- Modelo con pocas descargas (55) y pocos likes (2) en el momento de la consulta: no hay validacion independiente de la comunidad sobre la calidad del checkpoint.
- No se documentan capacidades de tool calling, agentes, vision ni audio, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-W4A8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- Cuantizacion de referencia de la comunidad: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4/tree/4f3a720999969be8a791045f0325f10890659dfa
- Receta de despliegue en vLLM para Ascend: https://ai-v5.github.io/LLMDeploy/en/a5/950dt/vllm-qwen4-w4a8-routed.html
- Dataset MMLU-Pro fijado: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
