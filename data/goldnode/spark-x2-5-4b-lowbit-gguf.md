# goldnode/Spark-X2.5-4B-LowBit-GGUF

## Resumen

Spark-X2.5-4B-LowBit-GGUF es un repositorio de cuantizaciones GGUF de baja precision generado por el usuario goldnode a partir del modelo base XHToken/Spark-X2.5-4B, un modelo de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) con licencia Apache-2.0. Incluye 17 tipos de cuantizacion de llama.cpp que abarcan desde 2,37 hasta 4,81 bits por peso en promedio, con tamanos de archivo entre 1,22 GB y 2,48 GB.

El repositorio no es una publicacion orientada al uso en produccion, sino un conjunto de pruebas creado durante el desarrollo de las herramientas tenslib y tensrun, pensado para verificar que cada tipo de cuantizacion de baja precision de llama.cpp carga y se ejecuta correctamente. El propio autor advierte de que, fuera del ambito de pruebas, estos archivos pueden no ser especialmente utiles: en estos rangos de bits la salida se aleja considerablemente de la del modelo original, y de forma muy marcada en el extremo inferior de la tabla.

La relevancia actual del repositorio reside en que proporciona mediciones de calidad reproducibles (KLD medio, KLD del percentil 99, coincidencia del token mas probable y perplejidad) para cada tipo de cuantizacion frente a los pesos originales en BF16, lo que permite evaluar el compromiso entre tamano y fidelidad en un modelo de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base XHToken/Spark-X2.5-4B; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.112.079.360 (aproximadamente 4,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 17 tipos GGUF de llama.cpp: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q3_K_L, IQ4_NL (entre 2,37 y 4,81 bits por peso en promedio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp con matriz de importancia imatrix) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base XHToken/Spark-X2.5-4B (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF o DPO). Lo unico que se detalla es el proceso de cuantizacion aplicado por goldnode.

El proceso de generacion de los archivos GGUF consta de cuatro pasos documentados: primero se convirtio el modelo base en el commit `0bcb35678590218655dff3765b9e61c83b35e9c4` a BF16 mediante `convert_hf_to_gguf.py` de llama.cpp; despues se calculo la matriz de importancia (`Spark-X2.5-4B.imatrix.gguf`, incluida en el repositorio) con `llama-imatrix` sobre 200 fragmentos de 512 tokens de un extracto fijo del texto de entrenamiento de WikiText-103 (los primeros 600 KB de `Salesforce/wikitext`, `wikitext-103-raw-v1`, CC BY-SA 4.0); a continuacion se genero cada archivo con `llama-quantize` usando la mezcla estandar de llama.cpp para su tipo; y finalmente se midio la calidad con `llama-perplexity` frente al archivo BF16 sobre 100 fragmentos de 512 tokens del texto de test de WikiText-2 (`wikitext-2-raw-v1`), sin solapamiento con el texto de calibracion. Las herramientas se ejecutaron con llama.cpp en el commit `7bcbc04fbf47`, compilado para CPU. El repositorio incluye un archivo `SHA256SUMS` para verificar la reproducibilidad.

## Capacidades

- Generacion de texto conversacional: el repositorio incluye la etiqueta `conversational`, aunque no se detallan capacidades especificas.
- Razonamiento, codigo, matematicas, vision o audio: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan indicados).
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.
- Compatibilidad de despliegue: los archivos son cuantizaciones nativas de llama.cpp y funcionan en llama.cpp, en los programas construidos sobre el y en tensrun.

## Casos de uso

- Validacion de herramientas de cuantizacion: el proposito declarado del repositorio es disponer de un archivo de cada tipo de baja precision de llama.cpp, fabricado de forma conocida, para comprobar que cada tipo carga y se ejecuta correctamente en tenslib y tensrun. Es el caso de uso principal y el unico respaldado explicitamente por el autor.
- Pruebas de regresion en pipelines de CI: los archivos y el archivo `SHA256SUMS` permiten verificar que una version de llama.cpp reproduce las mismas cuantizaciones a partir del BF16 y la matriz de importancia incluida.
- Evaluacion del compromiso calidad-tamano: la tabla de KLD medio, KLD del percentil 99, coincidencia del token mas probable y perplejidad permite comparar tipos de cuantizacion sobre un mismo modelo y un mismo texto de evaluacion, util para decidir que tipo usar en un despliegue concreto.
- Investigacion sobre cuantizacion de baja precision: los datos de perplejidad (desde 51102,678 en IQ1_S hasta 49,865 en IQ4_NL, frente a 41,299 del BF16) sirven como referencia empirica del deterioro en rangos de 2 a 3 bits.
- Despliegue en entornos con memoria muy limitada: los archivos mas pequenos (IQ1_S de 1,22 GB, IQ1_M de 1,28 GB, IQ2_XXS de 1,39 GB) permiten ejecutar un modelo de 4,1B en equipos con poca RAM o VRAM, aunque el autor advierte de que la calidad es muy inferior a la del original.
- Comparacion entre cuantizaciones legacy (Q2_K, Q3_K) e i-quants (IQ2, IQ3, IQ4): la tabla permite contrastar, por ejemplo, IQ3_XS (0,5841 de KLD medio, 45,776 de perplejidad) frente a Q3_K_S (0,9119 de KLD medio, 84,638 de perplejidad) con tamanos muy proximos (1,91 GB frente a 1,90 GB).
- Uso conversacional cotidiano: segun el propio autor, para uso diario es mejor elegir un archivo de 4 bits o mas de otro repositorio GGUF de este mismo modelo.

## Benchmarks y rendimiento

La informacion proporcionada incluye mediciones de calidad por tipo de cuantizacion frente a los pesos originales en BF16 (perplejidad de referencia: 41,299 sobre el mismo texto). No se incluyen resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Archivo | Tipo | Tamano | Bits por peso (media) | KLD medio | KLD percentil 99 | Mismo token top | Perplejidad |
|---|---|---:|---:|---:|---:|---:|---:|
| Spark-X2.5-4B-IQ1_S.gguf | IQ1_S | 1,22 GB | 2,37 | 8,5559 | 17,284 | 1,8% | 51102,678 |
| Spark-X2.5-4B-IQ1_M.gguf | IQ1_M | 1,28 GB | 2,50 | 5,8629 | 15,181 | 9,5% | 4404,104 |
| Spark-X2.5-4B-IQ2_XXS.gguf | IQ2_XXS | 1,39 GB | 2,70 | 4,6482 | 12,499 | 15,0% | 1399,568 |
| Spark-X2.5-4B-IQ2_XS.gguf | IQ2_XS | 1,49 GB | 2,89 | 3,0111 | 9,922 | 31,3% | 357,126 |
| Spark-X2.5-4B-IQ2_S.gguf | IQ2_S | 1,55 GB | 3,02 | 1,2698 | 5,528 | 52,7% | 73,573 |
| Spark-X2.5-4B-IQ2_M.gguf | IQ2_M | 1,64 GB | 3,18 | 1,0116 | 4,881 | 56,5% | 68,524 |
| Spark-X2.5-4B-Q2_K_S.gguf | Q2_K_S | 1,68 GB | 3,26 | 2,5524 | 9,570 | 38,9% | 298,351 |
| Spark-X2.5-4B-Q2_K.gguf | Q2_K | 1,79 GB | 3,47 | 1,4310 | 6,919 | 52,3% | 134,644 |
| Spark-X2.5-4B-IQ3_XXS.gguf | IQ3_XXS | 1,80 GB | 3,50 | 0,6912 | 3,943 | 64,3% | 59,994 |
| Spark-X2.5-4B-Q3_K_S.gguf | Q3_K_S | 1,90 GB | 3,70 | 0,9119 | 5,024 | 61,0% | 84,638 |
| Spark-X2.5-4B-IQ3_XS.gguf | IQ3_XS | 1,91 GB | 3,72 | 0,5841 | 3,350 | 66,7% | 45,776 |
| Spark-X2.5-4B-IQ3_S.gguf | IQ3_S | 1,98 GB | 3,85 | 0,5101 | 2,897 | 68,3% | 40,233 |
| Spark-X2.5-4B-IQ3_M.gguf | IQ3_M | 2,04 GB | 3,97 | 0,4661 | 2,875 | 70,0% | 48,619 |
| Spark-X2.5-4B-Q3_K_M.gguf | Q3_K_M | 2,17 GB | 4,21 | 0,4635 | 2,986 | 71,1% | 58,852 |
| Spark-X2.5-4B-IQ4_XS.gguf | IQ4_XS | 2,38 GB | 4,62 | 0,2586 | 1,848 | 77,8% | 49,016 |
| Spark-X2.5-4B-Q3_K_L.gguf | Q3_K_L | 2,39 GB | 4,65 | 0,3996 | 2,630 | 73,0% | 61,332 |
| Spark-X2.5-4B-IQ4_NL.gguf | IQ4_NL | 2,48 GB | 4,81 | 0,2580 | 1,863 | 77,5% | 49,865 |

Notas metodologicas de la model card: los bits por peso promedio se calculan como el tamano del archivo dividido entre los 4,11 mil millones de pesos del modelo, y resultan superiores a los bits nominales del tipo porque la mezcla de llama.cpp mantiene los embeddings de tokens y algunos tensores sensibles a mayor precision (cuanto mas pequeno es el modelo, mayor es su peso relativo). El KLD medio es la divergencia KL de la distribucion del siguiente token de cada archivo respecto a la del original, promediada sobre todos los tokens del texto; el KLD del percentil 99 es el mismo valor en el peor 1% de los tokens. La coincidencia del token mas probable indica con que frecuencia el token mas probable del archivo coincide con el del original. La perplejidad se mide sobre el mismo texto para comparar con la del original.

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos ocupan entre 1,22 GB (IQ1_S) y 2,48 GB (IQ4_NL) en disco; a esa cifra hay que sumar la memoria para el contexto KV y el overhead de llama.cpp, que no se detalla en la informacion disponible.
- GPU recomendadas: no se indican GPU concretas en la informacion proporcionada.
- Encaje en GPU de consumo: no se especifica, aunque por el tamano de los archivos (entre 1,22 GB y 2,48 GB) caben en tarjetas de consumo con 4 GB o mas de VRAM, sujeto al contexto y al overhead no documentados.
- Opciones de despliegue: llama.cpp y los programas construidos sobre el (por ejemplo, servidores compatibles con la API de llama.cpp), ademas de tensrun. El repositorio incluye la etiqueta `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La informacion proporcionada no incluye comparaciones con otros modelos. La unica referencia dentro del propio repositorio es la comparacion entre tipos de cuantizacion del mismo modelo, resumida en la tabla de benchmarks: el archivo mas fiel (IQ4_NL, 2,48 GB, 4,81 bits por peso, KLD medio 0,2580, perplejidad 49,865) y el menos fiel (IQ1_S, 1,22 GB, 2,37 bits por peso, KLD medio 8,5559, perplejidad 51102,678) frente a los pesos BF16 de referencia (perplejidad 41,299).

## Limitaciones y advertencias

- El autor advierte explicitamente de que estos archivos se crearon para pruebas durante el desarrollo de tenslib y tensrun y que, fuera de ese contexto, pueden no ser especialmente utiles.
- A estos recuentos de bits la salida se aleja mucho de la del modelo original, y de forma muy pronunciada en el extremo inferior: IQ1_S tiene un KLD medio de 8,5559, una coincidencia del token mas probable del 1,8% y una perplejidad de 51102,678 frente a 41,299 del BF16.
- Para uso cotidiano, el autor recomienda un archivo de 4 bits o mas de otro repositorio GGUF del mismo modelo.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, longitud de contexto, idiomas soportados ni capacidades especiales del modelo base.
- La licencia Apache-2.0 del modelo original se mantiene en las cuantizaciones, con una copia en el archivo `LICENSE` del repositorio; no se indican restricciones adicionales para uso comercial.
- La matriz de importancia se calculo sobre un extracto de WikiText-103 (CC BY-SA 4.0), y la evaluacion se hizo sobre WikiText-2, sin solapamiento entre ambos textos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no tiene pipeline declarado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/Spark-X2.5-4B-LowBit-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Revision concreta del modelo base usada: https://huggingface.co/XHToken/Spark-X2.5-4B/tree/0bcb35678590218655dff3765b9e61c83b35e9c4
- tenslib: https://github.com/tenslib/tenslib
- tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/7bcbc04fbf4724eb864d05b706638eb5256cc434
- Dataset de calibracion (WikiText-103): https://huggingface.co/datasets/Salesforce/wikitext
