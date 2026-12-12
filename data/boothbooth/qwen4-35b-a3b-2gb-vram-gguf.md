# boothbooth/Qwen4-35B-A3B-2GB-VRAM-GGUF

## Resumen

Qwen4-35B-A3B-2GB-VRAM-GGUF es una recopilación de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario boothbooth. El objetivo declarado es permitir la inferencia de un modelo MoE de gran tamaño en hardware muy antiguo: una GPU con solo 2 GiB de VRAM (referencia: GeForce GTX 750 Ti, arquitectura Maxwell sm_50) junto con 16 GiB de RAM de sistema. Para ello se separa el modelo en dos shards: el shard principal y un shard de embeddings por capa (PLE) de 11,52 GB que permanece mapeado en disco y se lee bajo demanda.

El modelo base es un transformer con arquitectura MoE (35B parámetros totales, 3B activos según la nomenclatura A3B; el dato real de safetensors indica 56.376.690.560 parámetros totales). La receta D1-Q4_0 re-cuantiza las 435 matrices densas a Q4_0 y las 40 compuertas de enrutamiento a F16, manteniendo los 120 expertos enrutados y el shard PLE copiados bit a bit desde la receta UD-IQ2_XS de Unsloth. El resultado ocupa 23,83 GB en dos shards.

La relevancia de esta publicación es práctica: demuestra que es posible ejecutar un modelo MoE de decenas de miles de millones de parámetros en una GPU de 2014 con 2 GiB, a costa de mantener gran parte de los pesos en RAM y disco. Incluye benchmarks reproducibles en una NVIDIA A10 comparando tres recetas de cuantización sobre WikiText-2, HumanEval, GSM8K y ARC-Challenge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real de safetensors); nomenclatura comercial 35B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: D1-Q4_0 (matrices densas Q4_0, routers F16, expertos copiados bit-exact desde UD-IQ2_XS) y BF16-D1-Q4_0-Q2_K (densas Q4_0, expertos enrutados Q2_K, 3 expertos MTP draft en Q4_K) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en dos shards: principal + PLE de 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parámetros totales con 3B activos por token según la nomenclatura del autor del modelo base (el recuento real de safetensors es de 56.376.690.560 parámetros). La arquitectura incluye 40 capas densas en el modelo principal, 120 expertos enrutados y 3 expertos MTP (multi-token prediction) draft, además de un shard de embeddings por capa (PLE) de 11,52 GB. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La innovación de esta publicación no está en el modelo base sino en la receta de cuantización. En la receta UD-IQ2_XS de Unsloth, el 86,2% de los pesos activos leídos por token (1.986,5 MB de 2.304,7 MB) provienen de las capas densas y compuertas de enrutamiento en mayor precisión, mientras que los 8 expertos enrutados de mayor rango solo aportan 318,2 MB (13,8%). La receta D1 reduce la porción densa a 1.339,5 MB, de modo que las 40 capas densas del modelo principal y la cabeza de salida caben en 2 GiB de VRAM, mientras que los expertos enrutados y los embeddings de token permanecen en RAM de sistema. El shard PLE se mantiene mapeado en disco y se lee bajo demanda. Los scripts de parcheo y cuantización están publicados y fijados al commit `aa16847d` de llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y resolución de problemas matemáticos (evaluado en GSM8K).
- Generación de código (evaluado en HumanEval pass@1).
- Razonamiento de sentido común y preguntas de opción múltiple (evaluado en ARC-Challenge).
- Modo no-thinking configurable (`enable_thinking=false`, `reasoning_effort=off`) y soporte de etiquetas think en el modelo base.
- Decodificación especulativa mediante 3 expertos MTP draft (desactivada en los benchmarks publicados).
- Compatibilidad con endpoints y con llama.cpp.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en hardware legacy: ejecutar un MoE de 35B en una GTX 750 Ti de 2 GiB con 16 GiB de RAM, usando la receta D1-Q4_0 como opción diaria. Adecuado para entornos sin presupuesto de GPU moderna donde se prioriza la privacidad y la ejecución local.
- Asistente de código en estación de trabajo antigua: con 91,46% de pass@1 en HumanEval, el modelo puede autocompletar y resolver funciones Python en un equipo de escritorio de gama baja, integrado en editores mediante llama.cpp.
- Resolución de problemas matemáticos de primaria y secundaria: 95,00% de precisión en GSM8K con decodificación greedy, útil para herramientas educativas offline que no pueden depender de APIs en la nube.
- Chat multilingüe inglés-chino: atención al cliente o asistencia interna bilingüe en despliegues con recursos limitados, aprovechando los dos idiomas soportados.
- Evaluación y benchmarking de recetas de cuantización: los scripts publicados y los resultados en A10 permiten reproducir y comparar recetas (UD-IQ2_XS, D1-Q4_0, BF16-D1-Q4_0-Q2_K) para investigación sobre compresión de modelos MoE.
- Despliegue en entornos air-gapped: al ser un GGUF autónomo con licencia Apache 2.0 y pesos en disco, puede operarse sin conexión en instalaciones aisladas con hardware modesto.
- Prototipado de pipelines de razonamiento con modo no-thinking: la configuración documentada (`reasoning_effort=off`, cachés K/V en Q8_0, flash attention) sirve como base para medir latencia y calidad en hardware objetivo antes de escalar.

## Benchmarks y rendimiento

Resultados publicados por el autor en una NVIDIA A10 (24 GiB, sm_86) con llama.cpp `aa16847d`, decodificación greedy zero-shot, modo no-thinking, cachés K/V en Q8_0, flash attention, PLE mapeado en CPU y MTP desactivado.

| Cuantizacion | WikiText-2 PPL (580 chunks) | HumanEval pass@1 | GSM8K | ARC-Challenge strict |
|---|---:|---:|---:|---:|
| Unsloth UD-IQ2_XS | 7,0864 | 152/164 (92,68%) | 1.254/1.319 (95,07%) | 1.080/1.172 (92,15%) |
| BF16-D1-Q4_0-Q2_K | 8,7785 | 142/164 (86,59%) | 1.247/1.319 (94,54%) | 870/1.172 (74,23%) |
| D1-Q4_0 | 7,4893 | 150/164 (91,46%) | 1.253/1.319 (95,00%) | 799/1.172 (68,17%) |

Diagnóstico de formato en ARC-Challenge: tras eliminar marcadores de negrita Markdown y extraer la etiqueta inicial, D1-Q4_0 alcanza 1.097/1.121 (97,86%) frente a 1.105/1.121 (98,57%) de UD-IQ2_XS. De las 335 respuestas inválidas de D1-Q4_0, 293 contenían marcadores de negrita. El autor atribuye la diferencia en ARC estricto a formato de respuesta, no a razonamiento. La variante BF16-D1-Q4_0-Q2_K pierde 8 aciertos en HumanEval y 6 en GSM8K respecto a D1-Q4_0, y eleva la perplejidad completa de WikiText-2 un 17,2%.

## Requisitos de hardware

- VRAM estimada: 2 GiB para la receta D1-Q4_0 (capas densas y cabeza de salida); los expertos enrutados y embeddings permanecen en RAM de sistema.
- RAM de sistema: 16 GiB DDR3-1600 en la máquina de referencia, con shard PLE de 11,52 GB mapeado en disco y leído bajo demanda.
- Almacenamiento: SSD recomendado; el repo completo ocupa 36,5 GB y la receta D1-Q4_0 ocupa 23,83 GB (22,19 GiB) en dos shards.
- GPU de referencia: GeForce GTX 750 Ti (2 GiB, Maxwell sm_50), Core i5-4460.
- GPU validadas en benchmarks: NVIDIA A10 (24 GiB, sm_86) para las tres recetas.
- Cabe en GPU consumer: sí, en GPUs de 2 GiB o más; el requisito de 2 GiB es el mínimo documentado.
- Opciones de despliegue: llama.cpp (commit `aa16847d`, versión `1.1.1-dev`), compatible con endpoints.
- Latencia y throughput: no disponible; el autor indica que la variante BF16-D1-Q4_0-Q2_K decodifica más rápido pero con menor calidad.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | HumanEval | GSM8K | Licencia |
|---|---|---:|---|---:|---:|---|
| Qwen4-35B-A3B D1-Q4_0 (esta ficha) | 56,38B (safetensors) | 3B | no disponible | 91,46% | 95,00% | Apache 2.0 |
| Qwen4-35B-A3B UD-IQ2_XS (Unsloth) | 56,38B (safetensors) | 3B | no disponible | 92,68% | 95,07% | Apache 2.0 |
| Qwen4-35B-A3B BF16-D1-Q4_0-Q2_K | 56,38B (safetensors) | 3B | no disponible | 86,59% | 94,54% | Apache 2.0 |

Las tres entradas son recetas de cuantización del mismo modelo base; no se dispone de datos de benchmarks de modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La variante BF16-D1-Q4_0-Q2_K es solo una referencia de velocidad: pierde 8 aciertos en HumanEval, 6 en GSM8K y eleva la perplejidad de WikiText-2 un 17,2% respecto a D1-Q4_0. El autor desaconseja usarla como opción diaria.
- El rendimiento en ARC-Challenge estricto de D1-Q4_0 (68,17%) está penalizado por formato: el modelo envuelve letras de opción en negrita Markdown, lo que provoca 335 respuestas inválidas de 1.172. Un evaluador con extracción de etiqueta lo corrige hasta 97,86%, pero en producción conviene normalizar la salida.
- La cuantización agresiva de las capas densas a Q4_0 puede degradar tareas que dependan de precisión fina no cubiertas por los benchmarks publicados.
- El shard PLE de 11,52 GB se lee de disco bajo demanda: un HDD en lugar de SSD incrementará la latencia de forma notable.
- Solo se documentan los idiomas inglés y chino; el rendimiento en castellano no está evaluado.
- El modelo base no incluye información sobre sesgos, alucinación o restricciones de uso más allá de la licencia Apache 2.0.
- Los benchmarks se ejecutaron con MTP desactivado y modo no-thinking; el rendimiento con decodificación especulativa o thinking mode no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el comportamiento del modelo en producción.
- El repo fue creado y actualizado el mismo día (2026-12-09), con 991 descargas y 1 like: ecosistema de validación aún muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/boothbooth/Qwen4-35B-A3B-2GB-VRAM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de parches, recetas y scripts de benchmark: https://github.com/wangbooth/Qwen4-35B-A3B-2GB-VRAM
- Directorio D1-Q4_0: https://huggingface.co/boothbooth/Qwen4-35B-A3B-2GB-VRAM-GGUF/tree/main/D1-Q4_0
- Directorio BF16-D1-Q4_0-Q2_K: https://huggingface.co/boothbooth/Qwen4-35B-A3B-2GB-VRAM-GGUF/tree/main/BF16-D1-Q4_0-Q2_K
- Scripts de benchmark: https://github.com/wangbooth/Qwen4-35B-A3B-2GB-VRAM/tree/main/benchmarks
- Dataset WikiText (Salesforce): https://huggingface.co/datasets/Salesforce/wikitext
- HumanEval (OpenAI): https://github.com/openai/human-eval
- GSM8K (OpenAI): https://github.com/openai/grade-school-math
- ARC (Ai2): https://huggingface.co/datasets/allenai/ai2_arc
