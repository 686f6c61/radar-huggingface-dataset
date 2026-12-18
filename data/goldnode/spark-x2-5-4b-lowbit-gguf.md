# goldnode/Spark-X2.5-4B-LowBit-GGUF

## Resumen

Spark-X2.5-4B-LowBit-GGUF es un repositorio de cuantizaciones GGUF de baja precision (17 tipos distintos, entre 2,37 y 4,81 bits por peso) del modelo XHToken/Spark-X2.5-4B, un modelo de generacion de texto de 4.112.079.360 parametros (aproximadamente 4,1 B) publicado bajo licencia Apache-2.0. El repositorio lo mantiene el usuario goldnode y su proposito declarado es servir de banco de pruebas para el desarrollo de las herramientas tenslib y tensrun, verificando que todos los tipos de cuantizacion low-bit de llama.cpp cargan y se ejecutan correctamente.

El modelo base Spark-X2.5-4B no es un modelo de razonamiento de gran escala ni un MoE: se trata de un transformer denso de 4,1 B de parametros, etiquetado como "conversational" y "text-generation" en el Hub. La relevancia de este repositorio es fundamentalmente tecnica y de evaluacion: incluye una tabla completa de calidad medida (KLD medio, KLD en el percentil 99, coincidencia del token top-1 y perplejidad) para cada uno de los 17 ficheros, lo que permite cuantificar con rigor el coste de compresion a partir de 4 bits.

El propio autor advierte de que estas cuantizaciones no estan pensadas para uso diario: en los niveles mas bajos la salida se aleja mucho de la del modelo original (perplejidad de 51.102,678 en IQ1_S frente a 41,299 en BF16), y recomienda usar ficheros de 4 bits o mas de otro repositorio GGUF del mismo modelo si el objetivo es produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base XHToken/Spark-X2.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.112.079.360 (aproximadamente 4,1 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 17 tipos GGUF low-bit: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q3_K_L, IQ4_NL (entre 2,37 y 4,81 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp; el original en BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 4,1 B de parametros. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (MHA, GQA, etc.), funcion de activacion ni sobre el dataset de entrenamiento, el numero de tokens vistos o si se aplico RLHF, DPO o alguna otra tecnica de alineacion. Tampoco se documenta si emplea decodificacion especulativa, atencion lineal u otra innovacion tecnica.

Lo que si esta documentado con detalle es el proceso de cuantizacion. El autor partio del checkpoint XHToken/Spark-X2.5-4B en el commit `0bcb35678590218655dff3765b9e61c83b35e9c4`, lo convirtio a BF16 con `convert_hf_to_gguf.py` de llama.cpp, calculo una matriz de importancia (`Spark-X2.5-4B.imatrix.gguf`, incluida en el repo) con `llama-imatrix` sobre 200 fragmentos de 512 tokens de WikiText-103 (primeros 600 KB de `wikitext-103-raw-v1`), y genero cada fichero con `llama-quantize` using la mezcla estandar de llama.cpp para cada tipo, sin modificar los pesos por otra via. La calidad se midio con `llama-perplexity` contra el BF16 sobre 100 fragmentos de 512 tokens de WikiText-2 test (`wikitext-2-raw-v1`), un conjunto disjunto del de calibracion. La version de llama.cpp usada es el commit `7bcbc04fbf47`, compilada para CPU. El repositorio incluye `SHA256SUMS` para verificar la reproducibilidad.

## Capacidades

- Generacion de texto conversacional (el modelo base esta etiquetado como "conversational" y "text-generation").
- Razonamiento, codigo y matematicas: no hay informacion disponible sobre capacidades especificas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub esta vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Carga y ejecucion en cualquier runtime compatible con GGUF: llama.cpp y programas construidos sobre el, ademas de tensrun.

## Casos de uso

- Validacion de runtimes GGUF: el caso de uso principal declarado por el autor. Cada fichero sirve para comprobar que un runtime (tenslib, tensrun, llama.cpp y derivados) carga y ejecuta correctamente los 17 tipos low-bit de llama.cpp, con un fichero de cada tipo generado de forma reproducible y con hashes publicados en `SHA256SUMS`.
- Investigacion sobre cuantizacion: la tabla de KLD medio, KLD percentil 99, coincidencia top-1 y perplejidad por tipo permite estudiar curvas de degradacion frente a bits por peso en un modelo de 4,1 B, util para calibrar heuristicas de seleccion de cuantizacion.
- Pruebas de regresion en pipelines de CI: los ficheros y sus hashes permiten montar tests automatizados que verifiquen que una nueva version de llama.cpp produce las mismas cuantizaciones o que los kernels low-bit no rompen la salida.
- Evaluacion de robustez en entornos con memoria muy limitada: los ficheros IQ1_S (1,22 GB) e IQ1_M (1,28 GB) permiten ejecutar el modelo en dispositivos con menos de 2 GB de RAM o VRAM, aceptando una degradacion severa de calidad, por ejemplo para pruebas de concepto en Raspberry Pi o moviles.
- Benchmarking de velocidad de kernels: al disponer de 17 tipos con el mismo modelo base, se pueden comparar throughput de decodificacion y de prefill entre tipos de cuantizacion en la misma GPU o CPU sin cambiar de modelo.
- Docencia y formacion: la tabla de calidad medida y la descripcion del proceso de cuantizacion (imatrix, calibracion con WikiText-103, evaluacion con WikiText-2) constituyen un material practico para explicar como funciona la cuantizacion post-entrenamiento en llama.cpp.
- Uso conversacional real: solo recomendable con los ficheros de 4 bits o mas (IQ4_XS, IQ4_NL, Q3_K_L), y aun asi el autor sugiere acudir a otro repositorio GGUF del mismo modelo con cuantizaciones de 4 bits o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de calidad de cuantizacion frente al BF16 original (perplejidad de referencia: 41,299):

| Fichero | Tipo | Tamano | Bits/peso | KLD medio | KLD p99 | Mismo top token | Perplejidad |
|---|---|---:|---:|---:|---:|---:|---:|
| Spark-X2.5-4B-IQ1_S.gguf | IQ1_S | 1,22 GB | 2,37 | 8,5559 | 17,284 | 1,8% | 51.102,678 |
| Spark-X2.5-4B-IQ1_M.gguf | IQ1_M | 1,28 GB | 2,50 | 5,8629 | 15,181 | 9,5% | 4.404,104 |
| Spark-X2.5-4B-IQ2_XXS.gguf | IQ2_XXS | 1,39 GB | 2,70 | 4,6482 | 12,499 | 15,0% | 1.399,568 |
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

Nota metodologica: los bits por peso son superiores a los nominales del tipo porque la mezcla de llama.cpp mantiene los embeddings y algunos tensores sensibles en mayor precision, y en un modelo de 4,1 B esa proporcion es significativa. La perplejidad se midio sobre 100 fragmentos de 512 tokens de WikiText-2 test, conjunto disjunto del de calibracion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 1,2 GB (IQ1_S) y 2,5 GB (IQ4_NL) solo para los pesos; hay que anadir la cache KV, cuyo tamano depende de la longitud de contexto (no disponible) y de la arquitectura interna del modelo.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM puede cargar los ficheros de 2 a 2,5 GB (RTX 3050 4 GB, RTX 4060 8 GB, RTX 3060 12 GB, RTX 4090 24 GB). En GPU de datacenter (A100 40/80 GB, H100 80 GB) el modelo queda sobradamente holgado y el cuello de botella sera el ancho de banda de memoria, no la capacidad.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 4 GB o mas; los ficheros IQ1 e IQ2 caben incluso en GPUs integradas o en CPU con 2-3 GB de RAM libre.
- Opciones de despliegue: llama.cpp y todos los programas construidos sobre el (llama-cli, llama-server, Ollama, LM Studio, kobold.cpp, etc.), ademas de tensrun. Al ser GGUF, es compatible con endpoints que acepten este formato.
- Latencia y throughput estimados: no disponibles. El autor indica que las mediciones se hicieron con llama.cpp compilado para CPU, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo base que permitan una comparativa de rendimiento con alternativas. La comparativa mas util es interna, entre los propios tipos de cuantizacion del repositorio:

| Alternativa | Tamano | Bits/peso | KLD medio | Perplejidad | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| IQ4_NL (este repo) | 2,48 GB | 4,81 | 0,2580 | 49,865 | Apache-2.0 | Hugging Face |
| IQ4_XS (este repo) | 2,38 GB | 4,62 | 0,2586 | 49,016 | Apache-2.0 | Hugging Face |
| IQ3_M (este repo) | 2,04 GB | 3,97 | 0,4661 | 48,619 | Apache-2.0 | Hugging Face |
| IQ2_M (este repo) | 1,64 GB | 3,18 | 1,0116 | 68,524 | Apache-2.0 | Hugging Face |
| IQ1_S (este repo) | 1,22 GB | 2,37 | 8,5559 | 51.102,678 | Apache-2.0 | Hugging Face |
| BF16 original | no disponible | 16 | 0 | 41,299 | Apache-2.0 | Hugging Face (XHToken/Spark-X2.5-4B) |

Frente a modelos de otros autores de tamano similar (por ejemplo, familias de 3-4 B como Qwen, Llama o Phi), no se dispone de datos comparativos en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Degradacion severa de calidad en los niveles bajos: en IQ1_S la coincidencia del token top-1 con el original es del 1,8% y la perplejidad es de 51.102,678 frente a 41,299 en BF16. En la practica, la salida de los ficheros IQ1 e IQ2_XXS es incoherente.
- No apto para produccion en configuraciones low-bit: el propio autor indica que estos ficheros se hicieron para probar tenslib y tensrun, y que para uso diario conviene un GGUF de 4 bits o mas de otro repositorio.
- Riesgo de alucinacion: no documentado especificamente para el modelo base, pero inherente a cualquier cuantizacion agresiva; a partir de 3 bits la distribucion de siguiente token se aleja notablemente de la original.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en el Hub ni en la model card.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con obligacion de conservar el aviso de licencia y el fichero LICENSE incluido. Las cuantizaciones derivan de los pesos originales y heredan la misma licencia.
- Reproducibilidad: los ficheros se generaron con una version concreta de llama.cpp (commit `7bcbc04fbf47`); otras versiones pueden producir ficheros distintos aunque el tipo sea el mismo. Usar `SHA256SUMS` para verificar.
- Matriz de importancia incluida: el fichero `Spark-X2.5-4B.imatrix.gguf` forma parte del repo (31,1 GB en total), lo que explica el tamano del repositorio frente al de los ficheros individuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/Spark-X2.5-4B-LowBit-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Commit del modelo base usado: https://huggingface.co/XHToken/Spark-X2.5-4B/tree/0bcb35678590218655dff3765b9e61c83b35e9c4
- tenslib: https://github.com/tenslib/tenslib
- tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/7bcbc04fbf4724eb864d05b706638eb5256cc434
- Dataset de calibracion: https://huggingface.co/datasets/Salesforce/wikitext
