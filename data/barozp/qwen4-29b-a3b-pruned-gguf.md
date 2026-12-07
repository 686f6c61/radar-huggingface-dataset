# barozp/Qwen4-29B-A3B-Pruned-GGUF

## Resumen

Qwen4-29B-A3B-Pruned-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Qwen en la que se han eliminado 51 de los 256 expertos enrutados de cada capa (un 19,9 % menos), dejando 205 expertos por capa y un total de 29.314.232.192 parámetros. El resultado es un modelo de arquitectura MoE con 3 mil millones de parámetros activos por token que puede ejecutarse en GPUs de consumo de 10 GB de VRAM, algo imposible con el modelo original. Lo publica el usuario barozp bajo licencia Apache 2.0.

La relevancia de esta ficha está en el enfoque: no se reentrena ni se fusiona nada, sino que se toman los cuantizados dinámicos de Unsloth y se recortan los tensores de los expertos descartados, ajustando el router para que coincida. Cada tensor conservado mantiene el tipo de cuantización y los bytes originales de Unsloth. El autor publica además una tabla n-gram (denominada engram) que permanece en RAM del sistema, no en la GPU, y se carga con la opción `--ple` de llama.cpp.

El modelo se distribuye en un único archivo GGUF IQ1_M de 9,03 GB, pensado para tarjetas de 10 GB, con un pico medido de 9.106 MiB a 16k de contexto con caché KV q8_0. El autor reconoce explícitamente que esta variante conserva el 95,50 % de la puntuación MMLU-Pro del original, por debajo del umbral del 96,9 % que se había fijado, y que en la misma clase de tamaño Unsloth UD-IQ1_S obtiene mejor KLD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos enrutados por capa en el original, 205 conservados tras la poda |
| Parámetros totales | 29.314.232.192 (29,31 B) |
| Parámetros activos | 3 B (A3B) |
| Longitud de contexto | 16k y 32k verificados en las mediciones del autor (contexto nativo del modelo base no disponible en la información proporcionada) |
| Tipos de cuantización | IQ1_M (único archivo de este repo); repos hermanos con IQ2_XXS, IQ2_S, IQ2_XS, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados por capa, de los que se activan 3 mil millones de parámetros por token. Esta variante no introduce ningún entrenamiento nuevo: parte de los cuantizados dinámicos GGUF publicados por Unsloth y aplica una poda de expertos estructurada, eliminando 51 expertos por capa (19,9 % del total) y recortando el router para que la selección de expertos coincida con los índices conservados. No hay fine-tuning, merging ni recuantización: cada tensor conservado mantiene el tipo de cuantización y los bytes de Unsloth.

La innovación técnica del despliegue es la tabla n-gram (engram) que acompaña al modelo. Se descarga aparte (11,5 GB en IQ4_NL o 5,8 GB en Q2_0), reside en RAM del sistema o en disco y se carga con la opción `--ple` de llama.cpp, de modo que no consume VRAM. El autor documenta los criterios de selección de expertos y valida la calidad con KLD sobre una muestra sellada de GovReport y con MMLU-Pro sobre 3.000 y 12.032 ítems, usando intervalos de confianza bootstrap pareados del 95 %.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y respuesta a preguntas de conocimiento: el autor reporta MMLU-Pro como métrica principal de calidad.
- Ejecución local en llama.cpp con cuantización de muy baja precisión (IQ1_M), lo que permite inferencia en GPUs de 10 GB.
- Soporte de contexto largo verificado hasta 32k tokens con caché KV q8_0 en las mediciones del autor.
- Uso de tabla n-gram externa (engram) cargada en RAM mediante `--ple` para mejorar la decodificación sin coste de VRAM.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- Capacidades específicas del modelo base (tool calling, agentes, multilingüismo, visión) no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de 10 GB: el archivo IQ1_M tiene un pico medido de 9.106 MiB a 16k de contexto con caché KV q8_0, dejando 1.134 MiB libres en una tarjeta de 10 GB. Adecuado para estaciones de trabajo modestas o portátiles con GPU de gama media-alta.
- Asistentes conversacionales autoalojados: al ser un modelo MoE con 3 B de parámetros activos, el coste por token es bajo y permite mantener conversaciones multi-turno con contexto de hasta 32k tokens.
- Procesamiento de documentos largos: la ventana de 32k verificada permite resumir o extraer información de informes, contratos o artículos sin truncar, manteniendo la tabla engram en RAM para no penalizar la VRAM.
- Prototipado y evaluación de pipelines de IA: al ser un GGUF compatible con llama.cpp, se integra en flujos de prueba con Ollama o servidores locales sin necesidad de infraestructura de datacenter.
- Despliegue en entornos con restricciones de hardware: la licencia Apache 2.0 y el formato GGUF facilitan su uso en productos comerciales y en sistemas embebidos o de borde con GPU limitada.
- Comparación de estrategias de poda y cuantización: investigadores que estudien el impacto de eliminar expertos en modelos MoE pueden usar esta variante y sus repos hermanos (33B, 31B, 29B) como referencia empírica con métricas KLD y MMLU-Pro publicadas.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan esta variante con los cuantizados de Unsloth del mismo tamaño. MMLU-Pro se mide sobre 3.000 ítems (puntuación sobre 100; el modelo completo en ggml-org Q8_0 obtiene 79,33 en esos ítems). KLD se mide sobre una muestra sellada de GovReport (menor es mejor).

| Comparación | MMLU-Pro | Diferencia vs Unsloth (IC 95 %) | KLD |
|---|---|---|---|
| 29B IQ1_M (este repo, 9,03 GB) | 71,40 | −0,97 [−2,50, +0,53] vs UD-IQ1_S (72,37) | 0,1968 vs 0,1905 |
| 33B IQ2_XXS (12 GB) | 74,37 | −1,33 [−2,67, +0,00] vs UD-IQ1_M (75,70) | 0,1380 vs 0,1490 |
| 33B IQ2_S (16 GB) | 76,33 | −1,77 [−3,07, −0,50] vs UD-IQ2_XS (78,10) | 0,1020 vs 0,0959 |
| 31B IQ2_XXS | no disponible en detalle | −1,40 [−2,77, −0,07] vs UD-IQ1_M | 0,1547 vs 0,1490 |
| 31B IQ2_XS | no disponible en detalle | −1,47 [−2,80, −0,17] vs UD-IQ2_XXS | 0,1363 vs 0,1189 |

Retención de calidad frente al original: el 29B conserva el 95,50 % de la puntuación MMLU-Pro del modelo original (94,41 % en ítems válidos en ambos brazos), por debajo del umbral del 96,9 % fijado por el autor. El 33B IQ1_M retiene el 98,55 %. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MMLU estándar) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9.106 MiB de pico a 16k de contexto con caché KV q8_0 para el archivo IQ1_M (9,03 GB); a 32k también cabe según el autor.
- GPU recomendadas: tarjetas de 10 GB o más para el IQ1_M; los repos hermanos cubren 12 GB (33B IQ2_XXS, pico 10.818 MiB) y 16 GB (33B IQ2_S, pico 12.654 MiB).
- Cabe en GPU de consumo: sí, en tarjetas de 10 GB con el IQ1_M; el autor advierte que las mediciones se hicieron en Colab CUDA y no en las tarjetas reales.
- La tabla n-gram (engram) no ocupa VRAM: 11,5 GB en IQ4_NL o 5,8 GB en Q2_0 en RAM del sistema o disco, cargada con `--ple`.
- Opciones de despliegue: llama.cpp (librería declarada), con compatibilidad de endpoints; Ollama y vLLM no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro (3.000 ítems) | KLD | Licencia | Tamaño del archivo |
|---|---|---|---|---|---|---|
| Qwen4-29B-A3B-Pruned IQ1_M (este repo) | 29,31 B (3 B activos) | 32k verificado | 71,40 | 0,1968 | Apache 2.0 | 9,03 GB |
| Unsloth Qwen4-35B-A3B UD-IQ1_S | 35 B (3 B activos) | no disponible | 72,37 | 0,1905 | Apache 2.0 (modelo base) | 9,75 GB aprox. |
| barozp Qwen4-33B-A3B-Pruned IQ1_M | 33 B (3 B activos) | 32k verificado | +1,52 vs original en 12.032 ítems | 0,1660 | Apache 2.0 | 9,91 GB |
| Unsloth Qwen4-35B-A3B UD-IQ2_XS | 35 B (3 B activos) | no disponible | 78,10 | 0,0959 | Apache 2.0 (modelo base) | 12,95 GB |

El autor señala que, por 0,88 GB más, el 33B IQ1_M de su propio repositorio hermano tiene menor KLD (0,1660 frente a 0,1968), mayor retención (98,55 % frente a 95,50 %) y va por delante de UD-IQ1_S en el conjunto MMLU-Pro de 12.032 ítems. Frente a otros publicadores, el autor indica que Poindexter-Labs Lite (10,21 GB de backbone) es mejor pero requiere 1,6 GB más.

## Limitaciones y advertencias

- La poda elimina el 19,9 % de los expertos por capa; el autor reconoce que la retención de MMLU-Pro (95,50 %) queda por debajo de su umbral interno del 96,9 %.
- En la clase de 10 GB, el archivo IQ1_M tiene peor KLD que Unsloth UD-IQ1_S (0,1968 frente a 0,1905), que es 0,72 GB más grande.
- Las mediciones de VRAM se hicieron en Colab CUDA, no en tarjetas de 10 GB reales; el ajuste en hardware físico puede variar.
- La cuantización IQ1_M es de muy baja precisión y puede degradar tareas sensibles a la fidelidad, como matemáticas o código, más allá de lo que refleja MMLU-Pro.
- La tabla engram debe descargarse por separado y cargarse con `--ple`; sin ella el modelo funciona, pero se pierde la mejora de decodificación prevista.
- Idiomas soportados no disponibles en la información proporcionada; no se puede confirmar el comportamiento multilingüe.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los cuantizados de Unsloth deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizados de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repo hermano 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Repo hermano 31B: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Variante sin censura 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Archivo IQ1_M: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF/blob/main/Qwen4-29B-A3B-Pruned-IQ1_M.gguf
