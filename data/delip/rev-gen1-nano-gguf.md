# delip/Rev-gen1-nano-GGUF

## Resumen

Rev-gen1-nano-GGUF es la version cuantizada en formato GGUF de Rev-gen1-nano, un modelo de decision desarrollado por el usuario delip y afinado a partir de Qwen3.5-0.8B. No es un modelo generativo al uso: dado un contenido, una pregunta sobre el mismo y la descripcion de las respuestas permitidas, devuelve una probabilidad para cada respuesta de una decision binaria (Noul), nominal (Choice) u ordinal (Score). Esta orientado a tareas de evaluacion tipo LLM-as-a-judge, rubric evaluation y reward modeling.

El modelo base cuenta con 752.393.024 parametros y esta publicado bajo licencia Apache 2.0. Esta version GGUF permite ejecutarlo con llama.cpp, lo que facilita su despliegue en hardware modesto, incluidos equipos de sobremesa con Apple Silicon, como demuestra la evaluacion realizada en un Apple M4 Max. El repositorio ocupa 2,3 GB e incluye los pesos en BF16 (1,5 GB) y Q8_0 (0,8 GB), ademas de scripts auxiliares para el scoring.

La relevancia de esta ficha radica en que cubre un nicho concreto: modelos de evaluacion deterministas que no generan texto libre, sino que puntuan respuestas de forma controlada. Esto los hace utiles para pipelines de evaluacion automatica, filtrado de datos y sistemas de recompensa, donde la reproducibilidad y la calibracion importan mas que la fluidez generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Qwen3.5-0.8B), con cabeza de scoring por respuesta |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens configurados en el servidor de ejemplo; los inputs de typed-decisions son de hasta 600 tokens |
| Tipos de cuantizacion | BF16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16 y Q8_0); el modelo base original en safetensors |

## Arquitectura y entrenamiento

Rev-gen1-nano se construye sobre Qwen3.5-0.8B, un transformer decoder de aproximadamente 752 millones de parametros. La innovacion principal no esta en la arquitectura del backbone, sino en la cabeza de decision: el modelo no genera texto, sino que puntua cada respuesta candidata de forma independiente. Para cada respuesta, construye un input especifico y calcula el score como la diferencia entre el logit de "Yes" y el logit de "No" en el ultimo token de ese input. Una softmax sobre los scores de una misma pregunta produce la distribucion de probabilidad sobre las respuestas.

El modelo fue afinado sobre el dataset LocalLLaMA/typed-decisions, que contiene decisiones tipadas (Noul, Choice, Score) con sus descripciones de respuestas permitidas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La conversion a GGUF se realizo con convert_hf_to_gguf.py de llama.cpp (commit 3a4d304) pasando --no-mtp, ya que el checkpoint no contiene pesos de multi-token-prediction, y el archivo Q8_0 se genero con llama-quantize. Un detalle tecnico relevante: el scorer multiplica cada hidden state por la diferencia entre las filas de embedding FP32 de "Yes" y "No" del release original, almacenadas en rev_readout.json, de modo que solo el backbone se ejecuta a la precision del archivo GGUF.

## Capacidades

- Evaluacion de decisiones binarias (Noul): devuelve la probabilidad de que una respuesta sea correcta o no ante una pregunta dada.
- Evaluacion de decisiones nominales (Choice): clasifica una respuesta en una de varias categorias definidas por el usuario mediante criterios con descripcion.
- Evaluacion de decisiones ordinales (Score): asigna puntuaciones ordenadas segun criterios definidos.
- LLM-as-a-judge: actua como juez automatico de calidad, correccion factual, coherencia logica u otros criterios especificados en la pregunta.
- Reward modeling: puede emplearse como modelo de recompensa para puntuar respuestas en pipelines de RL o filtrado de datos.
- Rubric evaluation: soporta evaluacion guiada por rubricas explicitas incluidas en la instruccion.
- Integracion con llama.cpp: funciona a traves del endpoint de embeddings de llama-server con pooling de ultimo token.
- No genera texto libre; su salida es una distribucion de probabilidad sobre respuestas predefinidas.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Evaluacion automatica de respuestas en pipelines de RLHF o DPO: el modelo puntua cada respuesta candidata con una probabilidad calibrada, lo que permite construir senales de recompensa sin depender de un LLM generativo de mayor coste.
- Filtrado de datasets de instrucciones: dado un par pregunta-respuesta, se usa una decision Noul con la instruccion "Is the answer factually correct?" para descartar ejemplos incorrectos antes del entrenamiento.
- Clasificacion de errores en respuestas generadas: con una decision Choice y criterios como "factual", "logical" o "none", se categoriza el tipo de fallo de cada respuesta para analisis de calidad.
- Evaluacion de sistemas RAG: se puntua si la respuesta de un sistema de recuperacion es fiel al contexto y correcta, usando decisiones Noul o Score segun la rubrica definida.
- Moderacion y control de calidad en produccion: al ser un modelo de 752 millones de parametros cuantizado a Q8_0 (0,8 GB), puede desplegarse en un servidor modesto o en un Apple M4 Max para puntuar respuestas en tiempo casi real.
- Benchmarking interno de modelos: se emplea como juez reproducible para comparar las salidas de distintos LLMs sobre un conjunto fijo de preguntas, con la ventaja de que su scoring es determinista y no depende de la generacion libre.
- Investigacion en evaluacion con rubricas: permite experimentar con formatos de decision tipados (Noul, Choice, Score) y medir la calibracion de las probabilidades devueltas.

## Benchmarks y rendimiento

La model card proporciona resultados de accuracy sobre las 2.000 preguntas del split publico de test de typed-decisions, medidos con rev_score_gguf.py en un Apple M4 Max. La fila de referencia corresponde a Rev-gen1-nano con pesos safetensors originales en GPU.

| Version | Pesos | Tamano | Accuracy typed-decisions | Misma respuesta top que el original |
|---|---|---:|---:|---:|
| Rev-gen1-nano-BF16.gguf | BF16 | 1,5 GB | 75,10% | 99,55% |
| Rev-gen1-nano-Q8_0.gguf | Q8_0 | 0,8 GB | 75,25% | 99,35% |
| Rev-gen1-nano (referencia) | BF16 y FP32 | no disponible | 75,15% | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB para BF16 y 0,8 GB para Q8_0, mas el overhead del servidor llama.cpp y el contexto configurado (8192 tokens en el ejemplo).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; el modelo se ha validado en un Apple M4 Max con backend Metal.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en equipos integrados con suficiente memoria unificada.
- Opciones de despliegue: llama.cpp mediante llama-server en modo embedding con --pooling last, -c 8192, -b 8192 y -ub 8192; el scoring se realiza desde Python con el script rev_score_gguf.py incluido en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del numero de respuestas a puntuar por pregunta.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Qwen3.5-0.8B es un LLM generativo de 752 millones de parametros, mientras que Rev-gen1-nano reutiliza ese backbone con una cabeza de scoring para tareas de evaluacion. Otras alternativas de la categoria (modelos juez o reward models de tamano similar) no se detallan en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Rev-gen1-nano-GGUF | 752.393.024 | 8192 (configurado) | apache-2.0 | GGUF (BF16, Q8_0) | Scoring de decisiones tipadas |
| Qwen3.5-0.8B (base) | 752.393.024 | no disponible | no disponible | safetensors | Generacion de texto |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No genera texto: cualquier caso de uso que requiera generacion libre queda fuera de su alcance.
- La accuracy reportada en typed-decisions es del 75,15% en el modelo de referencia, lo que implica un 24,85% de errores en ese conjunto; no debe tratarse como un juez perfecto.
- Riesgo de alucinacion en el sentido de asignar probabilidades erroneas a respuestas cuando la pregunta o los criterios no estan bien formulados; la calidad del scoring depende de la claridad de las instrucciones y de las descripciones de las respuestas.
- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3.5-0.8B, puede heredar sesgos del modelo base y del dataset typed-decisions.
- Limitacion de contexto: aunque el servidor se configura con 8192 tokens, los inputs de entrenamiento son de hasta 600 tokens; entradas mucho mas largas pueden degradar el rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-0.8B y del dataset LocalLLaMA/typed-decisions.
- Requiere un flujo de despliegue especifico (llama-server en modo embedding con pooling de ultimo token y el script rev_score_gguf.py); no es un modelo plug-and-play en frameworks genericos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/delip/Rev-gen1-nano-GGUF
- Modelo base Rev-gen1-nano: https://huggingface.co/delip/Rev-gen1-nano
- Dataset typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
