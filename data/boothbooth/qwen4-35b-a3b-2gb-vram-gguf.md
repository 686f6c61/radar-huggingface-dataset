# boothbooth/Qwen4-35B-A3B-2GB-VRAM-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token. Esta ficha documenta la cuantizacion GGUF publicada por el usuario boothbooth bajo el identificador `boothbooth/Qwen4-35B-A3B-2GB-VRAM-GGUF`, cuyo objetivo declarado es ejecutar el modelo en una GPU con solo 2 GiB de VRAM (concretamente una GeForce GTX 750 Ti, arquitectura Maxwell `sm_50`) apoyandose en 16 GiB de RAM de sistema.

La propuesta tecnica consiste en una receta de cuantizacion mixta denominada `D1-Q4_0`: las 435 matrices densas del modelo principal se recuantizan a `Q4_0`, las 40 compuertas de enrutamiento (router gates) a `F16`, mientras que los 120 expertos enrutados y el shard de embeddings por capa (PLE) de 11,52 GB se copian bit a bit desde la receta `UD-IQ2_XS` de Unsloth. El resultado son dos shards que suman 23,83 GB en disco (22,19 GiB).

El interes de esta publicacion es fundamentalmente de ingenieria de despliegue: demuestra que un MoE de gran tamano puede servirse en hardware de mas de una decada de antiguedad si se separa cuidadosamente que pesos residen en VRAM y cuales permanecen mapeados en disco o en RAM. La model card incluye una evaluacion comparativa propia sobre una NVIDIA A10 con perplexity de WikiText-2, HumanEval, GSM8K y ARC-Challenge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base Qwen4-35B-A3B; incluye 3 expertos draft MTP |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); 35B nominales segun nomenclatura |
| Parametros activos | A3B: aproximadamente 3 mil millones activos por token (top-8 expertos enrutados) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `D1-Q4_0` (recomendada): densas `Q4_0`, routers `F16`, expertos enrutados copiados de `UD-IQ2_XS`; `BF16-D1-Q4_0-Q2_K` (solo referencia de velocidad): densas `D1 Q4_0`, expertos enrutados `Q2_K`, expertos draft MTP `Q4_K` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards por variante |
| Tamano en disco | `D1-Q4_0`: 23,83 GB (22,19 GiB); `BF16-D1-Q4_0-Q2_K`: 24,21 GB (22,55 GiB) |
| Shard PLE | 11,52 GB (10,73 GiB), mapeado en memoria y leido bajo demanda |
| Herramienta de cuantizacion | llama.cpp (commit `aa16847d7c49c1094d076dc8e1cdd2413b485a98`, `1.1.1-dev`) |
| Imatrix | Importance matrix de Unsloth de 93 chunks (solo en la variante de referencia) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: 40 capas densas en el modelo principal, 120 expertos enrutados y 40 compuertas de enrutamiento, mas 3 expertos draft asociados a decodificacion especulativa multi-token prediction (MTP). La model card de la cuantizacion no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la diseccion del reparto de pesos entre VRAM y RAM. En la receta `UD-IQ2_XS` de Unsloth, el 86,2% de los pesos activos leidos por token (1.986,5 MB de 2.304,7 MB) corresponden a capas densas y routers de mayor precision, mientras que los top-8 expertos enrutados solo aportan 318,2 MB (13,8%). La receta `D1` reduce la porcion densa a 1.339,5 MB, de modo que las 40 capas densas y la cabeza de salida caben en 2 GiB de VRAM, y los expertos enrutados y los embeddings de tokens permanecen en RAM de sistema. El shard PLE se mantiene mapeado en disco. La variante de referencia de velocidad aplica cuantizacion en un solo paso desde el BF16 oficial con la imatrix de Unsloth.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas: la model card reporta resultados propios en GSM8K (95,00% con `D1-Q4_0`).
- Generacion de codigo: evaluada con HumanEval (91,46% pass@1 con `D1-Q4_0`).
- Modo no-thinking: las evaluaciones se ejecutaron con `enable_thinking=false` y `reasoning_effort=off`; el modelo base soporta etiquetas think, aunque esta cuantizacion se evalua explicitamente sin ellas.
- Decodificacion especulativa mediante 3 expertos draft MTP (deshabilitada en los benchmarks publicados).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware antiguo: ejecutar un MoE de 35B nominales en una GTX 750 Ti de 2 GiB mas 16 GiB de RAM, sin swap del proceso de inferencia en Linux, gracias al reparto entre VRAM (capas densas y routers) y RAM (expertos y embeddings).
- Laboratorio de bajo presupuesto: servir un modelo conversacional bilingue ingles-chino en estaciones de trabajo recicladas para experimentacion y docencia, donde el coste de GPU dedicada es prohibitivo.
- Evaluacion de recetas de cuantizacion: usar las dos variantes publicadas como banco de pruebas para medir el impacto de cuantizar expertos frente a cuantizar capas densas sobre perplexity y tareas de codigo y matematicas.
- Generacion de codigo asistida en entornos sin GPU moderna: con 91,46% de pass@1 en HumanEval, la variante `D1-Q4_0` es viable para autocompletado y generacion de funciones Python en un equipo de escritorio con 16 GiB de RAM.
- Razonamiento aritmetico y resolucion de problemas de nivel escolar: el 95,00% en GSM8K permite integrarlo en herramientas de tutoria o verificacion de calculos, siempre con validacion de la salida.
- Procesamiento de texto bilingue en servidores de borde: al mantener el shard PLE en disco y los expertos en RAM, el consumo de VRAM queda acotado, lo que facilita despliegues en maquinas con GPU integrada o de gama baja.
- Referencia de velocidad para benchmarking: la variante `BF16-D1-Q4_0-Q2_K` sirve para comparar throughput frente a calidad en pipelines de evaluacion de llama.cpp.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre NVIDIA A10 (24 GiB, `sm_86`), llama.cpp `1.1.1-dev`, decodificacion greedy (`temperature=0`, `seed=4460`), modo no-thinking, caches K/V `Q8_0`, flash attention, PLE mapeado en CPU y MTP deshabilitado.

| Cuantizacion | WikiText-2 PPL 5 chunks | PPL 20 chunks | PPL 580 chunks | HumanEval pass@1 | GSM8K | ARC-Challenge estricto |
|---|---:|---:|---:|---:|---:|---:|
| Unsloth `UD-IQ2_XS` | 5,4055 | 7,0031 | 7,0864 | 152/164 (92,68%) | 1.254/1.319 (95,07%) | 1.080/1.172 (92,15%) |
| `BF16-D1-Q4_0-Q2_K` | 6,5970 | 8,5101 | 8,7785 | 142/164 (86,59%) | 1.247/1.319 (94,54%) | 870/1.172 (74,23%) |
| `D1-Q4_0` | 5,7267 | 7,3662 | 7,4893 | 150/164 (91,46%) | 1.253/1.319 (95,00%) | 799/1.172 (68,17%) |

Diagnostico de formato en ARC-Challenge (normalizando negritas Markdown y extrayendo la etiqueta inicial) sobre los 1.121 items con al menos una respuesta estrictamente correcta: `UD-IQ2_XS` 1.105/1.121 (98,57%), `D1-Q4_0` 1.097/1.121 (97,86%), `BF16-D1-Q4_0-Q2_K` 1.074/1.121 (95,81%). De las 335 respuestas invalidas de `D1-Q4_0`, 293 contenian marcadores de negrita Markdown.

## Requisitos de hardware

- VRAM minima: 2 GiB para la variante `D1-Q4_0`, suficiente para las 40 capas densas y la cabeza de salida (1.339,5 MB de pesos densos).
- RAM de sistema: 16 GiB en la maquina de referencia (Core i5-4460, DDR3-1600), con los expertos enrutados y los embeddings de tokens residentes en RAM.
- Almacenamiento: SSD recomendado; el shard PLE de 11,52 GB permanece mapeado en disco y se lee bajo demanda.
- GPU de referencia: GeForce GTX 750 Ti (Maxwell `sm_50`), sin swap del proceso de inferencia en Linux.
- GPU para benchmarks: NVIDIA A10 (24 GiB, `sm_86`).
- Despliegue: llama.cpp (unica via documentada); no se mencionan vLLM, Ollama ni TGI en la informacion proporcionada.
- Throughput y latencia: no disponibles como cifras absolutas; la model card solo indica de forma cualitativa que la variante `BF16-D1-Q4_0-Q2_K` decodifica mas rapido que `D1-Q4_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `D1-Q4_0` (esta ficha) | 56,4B totales / ~3B activos | no disponible | 91,46% | 95,00% | Apache 2.0 | GGUF en HF |
| Unsloth `UD-IQ2_XS` | mismo modelo base | no disponible | 92,68% | 95,07% | Apache 2.0 (modelo base) | GGUF en HF |
| `BF16-D1-Q4_0-Q2_K` | mismo modelo base | no disponible | 86,59% | 94,54% | Apache 2.0 | GGUF en HF |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada; la comparativa se limita a las tres recetas de cuantizacion evaluadas por el autor sobre el mismo modelo base.

## Limitaciones y advertencias

- La variante `BF16-D1-Q4_0-Q2_K` pierde 8 pasos de HumanEval y 6 respuestas de GSM8K frente a `D1-Q4_0`, eleva la perplexity completa de WikiText-2 un 17,2% y solo supera 1 de 3 comprobaciones locales de escritorio; el autor la desaconseja como opcion diaria.
- El resultado estricto de ARC-Challenge de `D1-Q4_0` (68,17%) esta penalizado por deriva de formato: 293 de 335 respuestas invalidas incluyen negritas Markdown. En produccion conviene normalizar la salida antes de evaluar.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- No se documentan sesgos conocidos, tasas de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.
- La model card advierte de que los scripts de evaluacion no se publican, por lo que los resultados no son reproducibles de forma independiente con los artefactos del repositorio.
- El rendimiento depende criticamente de la velocidad de disco y RAM: el shard PLE se lee bajo demanda y los expertos residen en RAM de sistema.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente sin validacion comunitaria.
- La ficha se basa en la model card del cuantizador; no se dispone de documentacion propia del modelo base Qwen4-35B-A3B en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/boothbooth/Qwen4-35B-A3B-2GB-VRAM-GGUF
- Variante recomendada: https://huggingface.co/boothbooth/Qwen4-35B-A3B-2GB-VRAM-GGUF/tree/main/D1-Q4_0
- Variante de referencia de velocidad: https://huggingface.co/boothbooth/Qwen4-35B-A3B-2GB-VRAM-GGUF/tree/main/BF16-D1-Q4_0-Q2_K
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- HumanEval: https://github.com/openai/human-eval
- GSM8K: https://github.com/openai/grade-school-math
- ARC: https://huggingface.co/datasets/allenai/ai2_arc
