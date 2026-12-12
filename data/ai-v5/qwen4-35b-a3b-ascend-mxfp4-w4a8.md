# ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-W4A8

## Resumen

Qwen4-35B-A3B-Ascend-MXFP4-W4A8 es un checkpoint cuantizado del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicado por el usuario ai-v5. Se trata de una cuantizacion W4A8 (pesos de 4 bits en formato MXFP4 y activaciones de 8 bits en MXFP8) aplicada especificamente a los expertos enrutados de una arquitectura Mixture-of-Experts. El objetivo es reducir el coste de memoria y computo en inferencia manteniendo una calidad cercana al checkpoint FP8 original.

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 40.717 millones de parametros totales (segun los safetensors) y aproximadamente 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos de razonamiento eficientes en inferencia. La cuantizacion se ha validado con una evaluacion pareada sobre 16.631 peticiones en ocho benchmarks publicos, comparando contra el checkpoint W8 oficial y contra una cuantizacion MXFP4 de la comunidad.

Es relevante para desarrolladores que necesitan desplegar un modelo MoE de gran tamano en hardware Ascend o en GPUs con limitaciones de VRAM, ya que reduce el peso del checkpoint a unos 45 GB y proporciona una receta de despliegue especifica para vLLM. La licencia Apache 2.0 facilita su uso comercial, aunque el autor no documenta idiomas soportados ni detalles completos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; cuantizacion W4A8 con MXFP4 en pesos de expertos enrutados y MXFP8 en activaciones |
| Parametros totales | 40.717.134.483 |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado hasta 128K en RULER) |
| Tipos de cuantizacion | MXFP4 (pesos de expertos enrutados), MXFP8 (activaciones); checkpoint base en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture-of-Experts, identificado como Qwen4-35B-A3B, con 40.717 millones de parametros totales y aproximadamente 3.000 millones activos por token (denominacion A3B). La cuantizacion W4A8 afecta unicamente a los expertos enrutados: los pesos de dichos expertos se almacenan en MXFP4 (4 bits) y sus activaciones se procesan en MXFP8 (8 bits), mientras que el resto de componentes conserva el esquema del checkpoint FP8 original. Esta separacion permite reducir el peso del checkpoint a 45,1 GB y mantener precision en las partes sensibles del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La model card del checkpoint cuantizado no documenta innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos. El proceso de cuantizacion se ha validado con una evaluacion pareada sobre 16.631 peticiones en ocho benchmarks publicos, con prompts congelados, decodificacion greedy (temperatura 0) y semilla fija 20261206, comparando contra el checkpoint W8 oficial y contra la cuantizacion MXFP4 de la comunidad kutup-project.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de pensamiento (thinking) configurable en niveles `high` y `off`.
- Razonamiento matematico: resultados de 96,40% en MATH-500 y 83,33% en AIME 2024 con thinking `high`.
- Generacion de codigo: 67,30% pass@1 en LiveCodeBench v6 con evaluacion basada en ejecucion.
- Comprension de contexto largo: evaluado en RULER a 8K, 32K y 128K, con puntuaciones entre 93,58% y 94,95%.
- Manejo de instrucciones estrictas: 79,85% en IFEval strict prompt accuracy.
- Capacidades multilingues: no documentadas en la informacion disponible (C-Eval sugiere soporte de chino, pero no se confirma en la model card).
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking y los resultados en benchmarks de razonamiento lo hacen plausible.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 96,40% en MATH-500 y 83,33% en AIME 2024 con thinking `high`, por lo que es adecuado para tutoria matematica, verificacion de demostraciones y generacion de problemas resueltos en plataformas educativas.
- Generacion de codigo en produccion: con 67,30% pass@1 en LiveCodeBench v6, puede integrarse en pipelines de CI/CD para generar tests, parchear funciones y revisar pull requests, siempre con validacion por ejecucion.
- Analisis de documentos largos: los resultados en RULER 128K (93,81%) y LongBench v2 (50,89%) permiten usarlo en resumen y extraccion de informacion sobre contratos, informes o articulos de decenas de miles de tokens.
- Despliegue en hardware Ascend: la receta LLMDeploy documenta la carga en vLLM sobre Ascend, lo que lo hace idoneo para entornos con aceleradores NPU donde no hay GPUs NVIDIA disponibles.
- Servicio de inferencia con restricciones de VRAM: al ocupar 45,1 GB en disco y usar pesos MXFP4 en los expertos, es viable en nodos con menos memoria que el checkpoint FP8 original, manteniendo calidad cercana al W8.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para equipos que investigan el impacto de W4A8 en modelos MoE, ya que la model card incluye intervalos de confianza bootstrap pareados frente a W8 y a otra cuantizacion MXFP4.
- Atencion al cliente automatizada: el modo thinking `off` con respuestas restringidas y la ventana de contexto larga permiten gestionar conversaciones multi-turno con historial extenso, aunque no se documenta soporte de tool calling.

## Benchmarks y rendimiento

Resultados de la evaluacion pareada publicada en la model card (16.631 peticiones, 8 benchmarks, decodificacion greedy, semilla 20261206). Las diferencias son Routed W4A8 menos la referencia indicada, en puntos porcentuales.

| Benchmark y metrica | Preguntas | Routed W4A8 | Community MXFP4 | Official W8 | Delta vs. community [IC 95%] | Delta vs. W8 [IC 95%] |
|---|---:|---:|---:|---:|---:|---:|
| MATH-500 accuracy | 500 | 96,40% | 97,00% | 96,60% | -0,60 [-2,20, +1,00] | -0,20 [-1,80, +1,40] |
| AIME 2024 accuracy | 30 | 83,33% | 80,00% | 80,00% | +3,33 [-6,67, +16,67] | +3,33 [-6,67, +16,67] |
| MMLU-Pro accuracy | 12.032 | 48,95% | 48,77% | 50,76% | +0,18 [-0,57, +0,91] | -1,80 [-2,51, -1,13] |
| C-Eval accuracy | 1.346 | 78,45% | 76,97% | 80,09% | +1,49 [-0,45, +3,49] | -1,63 [-3,34, +0,07] |
| LiveCodeBench v6 pass@1 | 1.055 | 67,30% | 66,64% | 66,54% | +0,66 [-1,71, +3,13] | +0,76 [-1,80, +3,32] |
| IFEval strict prompt accuracy | 541 | 79,85% | 81,70% | 82,26% | -1,85 [-5,18, +1,48] | -2,40 [-5,18, +0,37] |
| RULER 8K score | 208 | 93,58% | 94,71% | 94,91% | -1,13 [-3,05, +0,84] | -1,33 [-3,49, +0,64] |
| RULER 32K score | 208 | 94,95% | 94,38% | 94,83% | +0,57 [-1,31, +2,69] | +0,12 [-1,56, +1,80] |
| RULER 128K score | 208 | 93,81% | 94,47% | 95,59% | -0,66 [-2,27, +0,71] | -1,78 [-3,73, -0,29] |
| LongBench v2 accuracy | 503 | 50,89% | 51,49% | 51,29% | -0,60 [-3,98, +2,78] | -0,40 [-3,58, +2,58] |

Solo MMLU-Pro y RULER 128K muestran intervalos pareados completamente por debajo de cero frente al W8 oficial; el resto de intervalos incluyen cero. En la repeticion de 150 preguntas de MMLU-Pro con thinking por defecto, el checkpoint obtiene 84,00% (126/150) frente al 85,33% (128/150) del FP8 oficial, una diferencia de -1,33 pp con intervalo [-6,00, +3,33].

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 45,1 GB en safetensors; con overhead de activaciones MXFP8 y cache KV para contexto largo, se recomienda al menos 48-64 GB de memoria de acelerador.
- GPU recomendadas: no se especifican en la informacion disponible; la receta oficial apunta a hardware Ascend. Para GPUs NVIDIA, un A100 80GB o H100 80GB son opciones razonables por capacidad, aunque no estan confirmadas por el autor.
- Cabe en GPU de consumo: improbable en RTX 4090 (24 GB) por el tamano del checkpoint; no se documenta una variante GGUF para llama.cpp u Ollama.
- Opciones de despliegue: vLLM mediante la receta LLMDeploy del autor; no se documentan integraciones con TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|---|
| Qwen4-35B-A3B-Ascend-MXFP4-W4A8 (este) | 40,7B | ~3B | No disponible (evaluado a 128K) | Apache 2.0 | Safetensors MXFP4/MXFP8 | Cuantizacion W4A8 de expertos enrutados |
| Qwen/Qwen4-35B-A3B-FP8 | No disponible | ~3B | No disponible | Apache 2.0 (heredada) | Safetensors FP8 | Checkpoint base oficial; referencia W8 en los benchmarks |
| kutup-project/Qwen4-35B-A3B-Quark-MXFP4 | No disponible | ~3B | No disponible | No disponible | Safetensors MXFP4 | Cuantizacion de la comunidad usada como referencia pareada |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A8 degrada ligeramente la precision frente al W8 oficial: MMLU-Pro cae 1,80 pp y RULER 128K cae 1,78 pp con intervalos de confianza que excluyen el cero.
- El resultado de MMLU-Pro (48,95%) se obtuvo con thinking desactivado y respuestas restringidas a letras de opcion; no representa el rendimiento con thinking `high` ni con presupuestos de salida mayores.
- La model card no documenta sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; se recomienda evaluacion propia antes de produccion.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico, lo que limita su uso directo en pipelines de agentes sin validacion adicional.
- El checkpoint esta orientado a hardware Ascend segun la receta del autor; el rendimiento en GPUs NVIDIA no esta verificado ni documentado.
- El tamano del repositorio (45,1 GB) y la ausencia de variantes GGUF dificultan el despliegue en entornos de consumo o con poca memoria.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B-FP8 y de los datasets de evaluacion utilizados.
- El checkpoint tiene un uso comunitario bajo (94 descargas, 2 likes) en el momento de la consulta, por lo que la validacion externa es escasa.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-W4A8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (revision `4d35041`)
- Cuantizacion de referencia de la comunidad: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4 (revision `4f3a720`)
- Receta de despliegue LLMDeploy: https://ai-v5.github.io/LLMDeploy/en/a5/950dt/vllm-qwen4-w4a8-routed.html
- Dataset MMLU-Pro fijado: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro (revision `b189ec7`)
