# expedient-ai/CTRL-15B-A2.5B-GGUF

## Resumen

CTRL-15B-A2.5B-GGUF es la distribucion en formato GGUF del modelo CTRL-15B-A2.5B, desarrollado por expedient-ai y publicado bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, derivado del modelo base MiniCPM5-15B-A2.5B de OpenBMB mediante post-entrenamiento orientado a responder preguntas sobre historia documentada a partir del registro fechado.

El modelo emplea atencion completa en todas sus capas y ofrece una ventana de contexto de 512.000 tokens, lo que lo situa en la categoria de modelos de contexto largo. Esta publicacion concreta corresponde a los ficheros cuantizados en GGUF, pensados para su uso en llama.cpp, Ollama, LM Studio y terrabeam, con un rango de cuantizacion que va desde BF16 hasta 1 bit.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 15B con solo 2,5B activos en hardware de consumo, a costa de una perdida de calidad controlada y medida mediante divergencia KL. No obstante, el propio autor advierte de que estos ficheros se han construido a partir del checkpoint publicado, que responde peor que su modelo base a las preguntas de conocimiento de Expedient, y que seran sustituidos por una version posterior ponderada por Expedient.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con atencion completa en todas las capas |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones por token |
| Longitud de contexto | 512.000 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

CTRL-15B-A2.5B es un transformer de mezcla de expertos con 15B parametros totales y 2,5B activos por token, con atencion completa en todas las capas y un contexto de 512.000 tokens. Deriva de MiniCPM5-15B-A2.5B de OpenBMB, sobre el que se ha aplicado un post-entrenamiento orientado a responder preguntas sobre historia documentada a partir del registro fechado. Los expertos enrutados concentran aproximadamente el 90% de los pesos, mientras que la atencion, los expertos compartidos y la primera capa densa permanecen en precisiones de 5 a 8 bits en todos los ficheros GGUF.

Los ficheros `LB-` se generaron sin layouts dinamicos publicados para MiniCPM5: cada uno hereda, tensor por tensor y segun su rol, los tipos por tensor que Unsloth publico para el fichero homonimo de Qwen4-35B-A3B. Las proyecciones de atencion y la puerta de salida de atencion de MiniCPM5 se mapean a las proyecciones de atencion completa de Unsloth, los expertos enrutados por capa al nivel de profundidad relativa equivalente de Qwen4, y los expertos compartidos y la primera capa densa a los expertos compartidos de Unsloth. La cuantizacion se realizo con `llama-quantize` estandar y una matriz de importancia calculada sobre los pesos BF16 de CTRL-15B-A2.5B con 256 x 512 tokens de texto mixto (`imatrix.gguf`). El pensamiento esta activado por defecto y se puede desactivar pasando `enable_thinking: false` en los argumentos de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas sobre historia documentada a partir del registro fechado.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante la plantilla de chat.
- Contexto largo de hasta 512.000 tokens, con un coste de 28 KB por token en KV cache a f16 (28 capas, 2 cabezas KV de 128 dimensiones).
- Ejecucion en llama.cpp, Ollama, LM Studio y terrabeam mediante ficheros GGUF.
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del repositorio).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Consulta de archivos historicos documentados: el modelo puede responder preguntas sobre hechos fechados y su contexto, aprovechando su post-entrenamiento especifico sobre el registro historico y su ventana de 512K tokens para incorporar grandes volumenes de documentacion primaria.
- Analisis de corpus documentales extensos: con 512.000 tokens de contexto, permite cargar actas, cronologias o expedientes completos en una sola pasada sin fragmentacion, lo que resulta adecuado para tareas de sintesis y extraccion de hechos.
- Despliegue en estaciones de trabajo sin GPU de datacenter: los ficheros `LB-Q4_K_XL` (10,4 GB) o `LB-IQ4_XS` (8,7 GB) permiten ejecutar el modelo en GPUs de consumo, manteniendo una divergencia KL baja (0,161 y 0,165 en corpus mixto respectivamente).
- Asistentes conversacionales de contexto largo: el modelo mantiene coherencia en conversaciones multi-turno extensas gracias a la ventana de 512K y al ledger de sesion que ofrece terrabeam para conversaciones largas.
- Investigacion sobre cuantizacion de MoE: la tabla de divergencia KL por fichero, con medidas sobre corpus mixto y WikiText, sirve como referencia para estudiar el impacto de la cuantizacion en modelos de mezcla de expertos con expertos enrutados dominantes.
- Prototipado local con Ollama o LM Studio: los ficheros de 1 y 2 bits (desde 4,1 GB) permiten probar el modelo en maquinas con recursos muy limitados, aunque con una calidad notablemente inferior, segun advierte el autor.
- Evaluacion comparativa de variantes de cuantizacion: la metrica de "mismo token superior" (same top token) frente a BF16, entre el 74,8% y el 96,9% segun el fichero, facilita decisiones informadas sobre el equilibrio tamano-calidad en produccion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye una tabla de calidad de cuantizacion medida como divergencia KL frente al fichero BF16 del propio repositorio, sobre dos textos reservados (corpus mixto y WikiText, 16 x 2.048 tokens cada uno):

| Fichero | Tamano | KL div. (mixto) | KL div. (WikiText) | Mismo token superior (mixto / WikiText) |
|---|---:|---:|---:|:---:|
| BF16 | 30,0 GB | referencia | referencia | 100% / 100% |
| Q8_0 | 16,0 GB | 0,105 | 0,005 | 94,3% / 96,9% |
| LB-Q6_K_XL | 12,7 GB | 0,110 | 0,006 | 94,4% / 96,5% |
| LB-Q5_K_XL | 11,7 GB | 0,121 | 0,007 | 94,0% / 95,9% |
| LB-Q4_K_XL | 10,4 GB | 0,161 | 0,012 | 92,6% / 94,4% |
| LB-IQ4_XS | 8,7 GB | 0,165 | 0,020 | 92,0% / 93,1% |
| LB-Q3_K_XL | 8,2 GB | 0,218 | 0,029 | 90,6% / 91,9% |
| LB-IQ3_XXS | 7,3 GB | 0,290 | 0,049 | 88,7% / 89,7% |
| LB-Q2_K_XL | 6,9 GB | 0,303 | 0,067 | 87,9% / 87,8% |
| LB-IQ2_M | 6,5 GB | 0,341 | 0,085 | 87,1% / 86,3% |
| LB-IQ2_XXS | 5,1 GB | 0,693 | 0,210 | 81,7% / 79,2% |
| LB-IQ1_M | 4,5 GB | 0,898 | 0,317 | 78,5% / 75,2% |
| LB-IQ1_S | 4,1 GB | 1,030 | 0,466 | 74,8% / 70,0% |

La calidad cae de forma pronunciada por debajo de `LB-IQ2_M`: la divergencia KL se duplica en `LB-IQ2_XXS`. El autor recomienda usar `LB-Q4_K_XL` o superior para la mayoria de casos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el KV cache. El contexto cuesta 28 KB por token en f16, de modo que el contexto completo de 512K requiere unos 15 GB de KV cache, o unos 8 GB con `-ctk q8_0 -ctv q8_0 -fa on`.
- GPU recomendadas: no disponible de forma explicita; por tamano de fichero, los modelos de 4 a 12 GB caben en GPUs de consumo.
- Cabe en GPU de consumo: si, con los ficheros desde `LB-IQ1_S` (4,1 GB) hasta `LB-Q6_K_XL` (12,7 GB) e incluso `Q8_0` (16,0 GB) en tarjetas de 16 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio y terrabeam. Ejemplo de arranque: `llama-server -m CTRL-15B-A2.5B-LB-Q4_K_XL.gguf -c 262144 -ngl 99 --jinja --temp 1.0 --top-p 0.95`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---:|---:|---:|---|---|
| CTRL-15B-A2.5B (este) | 15B | 2,5B | 512K | Apache 2.0 | GGUF / safetensors |
| MiniCPM5-15B-A2.5B (modelo base) | 15B | 2,5B | no disponible | no disponible | safetensors |
| Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | GGUF (referencia de layout de Unsloth) |

La comparacion de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada. El modelo base MiniCPM5-15B-A2.5B responde mejor que este checkpoint a las preguntas de conocimiento de Expedient, segun advierte el propio autor.

## Limitaciones y advertencias

- El checkpoint publicado responde peor que su modelo base a las preguntas de conocimiento de Expedient; el autor anuncia una version posterior ponderada por Expedient que sustituira estos ficheros, manteniendo los actuales como revision etiquetada.
- La calidad se degrada de forma acusada por debajo de `LB-IQ2_M`: la divergencia KL se duplica en `LB-IQ2_XXS`, y los ficheros de 1 y 2 bits solo se recomiendan cuando no cabe nada mas.
- El contexto completo de 512K exige unos 15 GB de KV cache en f16, lo que puede superar la VRAM disponible en muchas configuraciones; se recomienda cuantizar el KV cache a q8_0.
- El pensamiento esta activado por defecto; para respuestas directas hay que pasar `enable_thinking: false` en la plantilla de chat.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- No se han publicado resultados de benchmarks estandar, por lo que no es posible comparar su rendimiento con otros modelos de forma objetiva.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base MiniCPM5-15B-A2.5B del que deriva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B-GGUF
- Modelo base CTRL-15B-A2.5B: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
- Modelo original MiniCPM5-15B-A2.5B: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Ficheros del repositorio: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B-GGUF/tree/main
- Referencia de layout de Unsloth (Qwen4-35B-A3B-GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- terrabeam: https://github.com/chadstthomas-svg/terrabeam
