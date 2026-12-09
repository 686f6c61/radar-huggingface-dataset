# ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-W4A8

## Resumen

Qwen4-35B-A3B-Ascend-MXFP4-W4A8 es un checkpoint cuantizado del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicado por el usuario ai-v5. Se trata de una cuantizacion W4A8 que aplica pesos MXFP4 a los expertos enrutados (routed experts) y activaciones MXFP8 a dichos expertos, manteniendo el resto de la red en el formato del checkpoint base. El objetivo es reducir la huella de memoria del modelo para facilitar su despliegue en hardware Ascend con soporte de precisiones microscaladas (MX).

El modelo base es un Mixture-of-Experts (MoE) con aproximadamente 40.700 millones de parametros totales y unos 3.000 millones de parametros activos por token, segun la nomenclatura A3B. Esta orientado a tareas de razonamiento, matematicas, codigo y contexto largo, con ventanas de evaluacion que alcanzan los 128K tokens en las pruebas RULER reportadas.

La relevancia de esta publicacion radica en que ofrece una evaluacion pareada rigurosa frente al checkpoint oficial W8 y frente a otra cuantizacion comunitaria MXFP4, con intervalos de confianza bootstrap, lo que permite valorar la perdida de precision introducida por la cuantizacion de 4 bits en los expertos. La licencia es Apache 2.0, lo que facilita su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Qwen4 (transformer con expertos enrutados) |
| Parametros totales | 40.717.134.483 (segun safetensors) |
| Parametros activos | ~3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 128K evaluado en RULER (contexto nativo del base no disponible en la informacion) |
| Tipos de cuantizacion | W4A8: pesos MXFP4 en expertos enrutados, activaciones MXFP8 en expertos enrutados; resto segun checkpoint base FP8 |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 45,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (revision 4d35041) |
| Relacion con el base | Quantized |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento desde cero. Hereda la arquitectura del Qwen4-35B-A3B-FP8: un transformer con capa de mezcla de expertos, donde una fraccion pequena de los parametros (alrededor de 3.000 millones) se activa por token, mientras que el total ronda los 40.700 millones. La innovacion de esta publicacion es la aplicacion de precisiones microscaladas: MXFP4 (4 bits con escala compartida por bloque) para los pesos de los expertos enrutados y MXFP8 para las activaciones de dichos expertos, dejando el resto de la red en el formato del base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card se centra en el proceso de cuantizacion y en la evaluacion pareada. El autor indica que el checkpoint se genero a partir de tecnicas publicas y que las instrucciones de carga estan documentadas en una receta de despliegue de LLMDeploy para vLLM con soporte de expertos enrutados W4A8.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con resultados destacados en MATH-500 (96,40%) y AIME 2024 (83,33%).
- Razonamiento matematico de competicion, evaluado con modo de razonamiento alto (high reasoning) en las pruebas de matematicas.
- Generacion y resolucion de codigo, con 67,30% de pass@1 en LiveCodeBench v6 mediante evaluacion basada en ejecucion.
- Comprension de contexto largo: puntuaciones RULER de 93,58% a 8K, 94,95% a 32K y 93,81% a 128K.
- Manejo de instrucciones estrictas a nivel de prompt (IFEval strict, 79,85%).
- Capacidades multilingues parcialmente evidenciadas por C-Eval (78,45%), que evalua conocimiento en chino; la lista oficial de idiomas no esta disponible.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking) y etiquetas think: la evaluacion menciona razonamiento alto o desactivado segun la tarea, lo que sugiere control de razonamiento, aunque la model card no detalla la interfaz.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 96,40% en MATH-500 y 83,33% en AIME 2024, por lo que resulta adecuado para tutoria, verificacion de demostraciones y generacion de problemas resueltos paso a paso en entornos educativos o de investigacion.
- Generacion de codigo en produccion: con 67,30% de pass@1 en LiveCodeBench v6 y evaluacion basada en ejecucion, puede integrarse en pipelines de CI/CD para generar parches, tests unitarios o revisiones automatizadas de fragmentos de codigo.
- Analisis de documentos largos: sus puntuaciones RULER a 32K y 128K (94,95% y 93,81%) lo hacen util para resumir contratos, informes tecnicos o expedientes extensos dentro de una ventana de contexto amplia.
- Asistentes de conocimiento en chino e ingles: C-Eval (78,45%) y MMLU-Pro (48,95%) indican capacidad para responder preguntas de dominio en contextos bilingues, util en atencion al cliente o bases de conocimiento internas.
- Cumplimiento de instrucciones en flujos automatizados: IFEval strict (79,85%) permite usarlo en tareas donde el formato de salida es critico, como extraccion de campos o generacion de respuestas con restricciones estrictas.
- Despliegue en hardware Ascend con vLLM: la receta LLMDeploy documenta la carga del checkpoint W4A8 en vLLM con expertos enrutados, lo que lo hace adecuado para inferencia en infraestructura Ascend con requisitos de memoria reducidos.
- Evaluacion comparativa de cuantizaciones: al incluir una evaluacion pareada con intervalos de confianza frente a W8 y otra MXFP4 comunitaria, sirve como referencia para equipos que calibran el impacto de la cuantizacion en 4 bits.

## Benchmarks y rendimiento

Resultados de la evaluacion pareada publicada por el autor (16.631 peticiones, temperatura 0, semilla 20261206). Las diferencias se expresan en puntos porcentuales frente a cada referencia.

| Benchmark y metrica | Preguntas | Routed W4A8 | Community MXFP4 | Official W8 | Delta vs. community [IC 95%] | Delta vs. W8 [IC 95%] |
|---|---:|---:|---:|---:|---:|---:|
| MATH-500 accuracy | 500 | 96,40% | **97,00%** | 96,60% | -0,60 [-2,20, +1,00] | -0,20 [-1,80, +1,40] |
| AIME 2024 accuracy | 30 | **83,33%** | 80,00% | 80,00% | +3,33 [-6,67, +16,67] | +3,33 [-6,67, +16,67] |
| MMLU-Pro accuracy | 12.032 | **48,95%** | 48,77% | 50,76% | +0,18 [-0,57, +0,91] | -1,80 [-2,51, -1,13] |
| C-Eval accuracy | 1.346 | **78,45%** | 76,97% | 80,09% | +1,49 [-0,45, +3,49] | -1,63 [-3,34, +0,07] |
| LiveCodeBench v6 pass@1 | 1.055 | **67,30%** | 66,64% | 66,54% | +0,66 [-1,71, +3,13] | +0,76 [-1,80, +3,32] |
| IFEval strict prompt accuracy | 541 | 79,85% | **81,70%** | 82,26% | -1,85 [-5,18, +1,48] | -2,40 [-5,18, +0,37] |
| RULER 8K score | 208 | 93,58% | **94,71%** | 94,91% | -1,13 [-3,05, +0,84] | -1,33 [-3,49, +0,64] |
| RULER 32K score | 208 | **94,95%** | 94,38% | 94,83% | +0,57 [-1,31, +2,69] | +0,12 [-1,56, +1,80] |
| RULER 128K score | 208 | 93,81% | **94,47%** | 95,59% | -0,66 [-2,27, +0,71] | -1,78 [-3,73, -0,29] |
| LongBench v2 accuracy | 503 | 50,89% | **51,49%** | 51,29% | -0,60 [-3,98, +2,78] | -0,40 [-3,58, +2,58] |

Segun el autor, el checkpoint W4A8 obtiene puntuaciones inferiores al W8 oficial en MMLU-Pro y RULER 128K, con intervalos pareados completamente por debajo de cero; el resto de intervalos frente a W8 y todos los intervalos frente a la MXFP4 comunitaria incluyen el cero.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 45,1 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos en precision nativa; con cuantizaciones adicionales de los tensores no enrutados podria reducirse, aunque no se dispone de cifras oficiales.
- GPU recomendadas: el checkpoint esta disenado para hardware Ascend con soporte de MXFP4/MXFP8; para GPU NVIDIA se requiere soporte de precisiones microscaladas en el runtime de inferencia. No se detallan modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: no disponible; con 45,1 GB de pesos, no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM con la receta LLMDeploy para expertos enrutados W4A8 (documentada por el autor); llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-MXFP4-W4A8 (este) | ~40,7B totales, ~3B activos | Hasta 128K evaluado | Apache 2.0 | safetensors, W4A8 | Cuantizacion MXFP4 en expertos enrutados |
| Qwen4-35B-A3B-FP8 (oficial W8) | ~40,7B totales, ~3B activos | Hasta 128K evaluado | Apache 2.0 | safetensors, FP8 | Referencia oficial; mejor MMLU-Pro y RULER 128K |
| Qwen4-35B-A3B-Quark-MXFP4 (comunidad) | ~40,7B totales, ~3B activos | Hasta 128K evaluado | Apache 2.0 | safetensors, MXFP4 | Referencia comunitaria de 4 bits; mejor MATH-500, IFEval, RULER 8K/128K y LongBench v2 |

No se dispone de datos de benchmarks de otros modelos de la misma categoria fuera de los tres checkpoints comparados en la model card.

## Limitaciones y advertencias

- Perdida de precision medida: frente al W8 oficial, el checkpoint cae 1,80 pp en MMLU-Pro y 1,78 pp en RULER 128K, con intervalos de confianza que excluyen el cero; en el resto de pruebas la diferencia no es concluyente.
- El modelo base puede producir salidas inexactas, incompletas o sesgadas, segun advierte el autor en el descargo de responsabilidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos generativos de esta familia.
- Idiomas soportados no documentados; la evidencia de capacidades multilingues se limita a C-Eval (chino) y MMLU-Pro.
- Contexto nativo del modelo base no confirmado; las pruebas RULER llegan a 128K, pero no se especifica si es el limite maximo.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion, pero se deben respetar las condiciones del modelo base y de los datasets de evaluacion citados.
- Requiere runtime con soporte de MXFP4 y MXFP8; sin el, la carga y la inferencia pueden fallar o degradarse.
- Los resultados de AIME 2024 se basan en solo 30 preguntas, por lo que su intervalo de confianza es muy amplio y poco informativo.
- Los resultados corresponden a un protocolo de evaluacion concreto (temperatura 0, semilla fija, limite de salida comun); no deben extrapolarse a otros ajustes sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-W4A8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- Checkpoint comunitario de referencia: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4
- Revision del checkpoint comunitario: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4/tree/4f3a720999969be8a791045f0325f10890659dfa
- Receta de despliegue LLMDeploy (vLLM, W4A8 enrutado): https://ai-v5.github.io/LLMDeploy/en/a5/950dt/vllm-qwen4-w4a8-routed.html
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset AIME 2024: https://huggingface.co/datasets/HuggingFaceH4/aime_2024
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset C-Eval: https://huggingface.co/datasets/ceval/ceval-exam
- Dataset LiveCodeBench: https://huggingface.co/datasets/livecodebench/code_generation_lite
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset LongBench v2: https://huggingface.co/datasets/zai-org/LongBench-v2
