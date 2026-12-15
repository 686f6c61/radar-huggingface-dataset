# goldnode/gemma-4-26B-A4B-it-LowBit-GGUF

## Resumen

Este repositorio contiene las cuantizaciones GGUF de baja precision (low-bit) del modelo `google/gemma-4-26B-A4B-it`, generadas por el usuario goldnode. Se trata de un conjunto de 17 ficheros que cubren todos los tipos low-bit disponibles en llama.cpp, con un rango nominal de 1,6 a 4,5 bits por peso, pensados originalmente como material de prueba para el desarrollo de las herramientas tenslib y tensrun.

El modelo base es Gemma 4 26B-A4B-it de Google, una arquitectura Mixture of Experts (MoE) con 25.233.142.046 parametros totales segun los metadatos del Hub. El nombre indica que se activan aproximadamente 4.000 millones de parametros por token (A4B), lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano.

La relevancia de este repositorio es limitada desde el punto de vista de uso en produccion: el propio autor advierte que, a estos niveles de bits, la salida se aleja mucho de la del modelo original, especialmente en el extremo inferior. Para uso diario recomienda un fichero de 4 bits o mas procedente de otro repositorio GGUF del mismo modelo. Su valor real es como banco de pruebas reproducible para validar que todos los tipos de cuantizacion de llama.cpp cargan y se ejecutan correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun la nomenclatura del modelo base (A4B = aproximadamente 4.000 millones de parametros activos); detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (25,25 mil millones) |
| Parametros activos | Aproximadamente 4.000 millones (inferido del sufijo A4B del nombre; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 17 tipos GGUF low-bit: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con matriz de importancia imatrix incluida) |

Datos adicionales de los ficheros: el tamano del repositorio es de 193,0 GB en total. Los ficheros individuales van desde 8,29 GB (IQ1_S) hasta 14,44 GB (IQ4_NL), con un rango real de 2,63 a 4,57 bits por peso promedio.

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture of Experts de Google, aunque la model card del repositorio cuantizado no detalla el numero de expertos, la dimension de las capas ni la composicion del dataset de entrenamiento. Los parametros totales son 25.233.142.046 y el sufijo A4B indica que se activan del orden de 4.000 millones de parametros por token.

El proceso de cuantizacion si esta documentado con precision. Se parte del commit `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` de `google/gemma-4-26B-A4B-it`, convertido a BF16 mediante `convert_hf_to_gguf.py` de llama.cpp. La matriz de importancia (`gemma-4-26B-A4B-it.imatrix.gguf`, incluida en el repo) se calculo con `llama-imatrix` sobre 200 fragmentos de 512 tokens de un extracto fijo del texto de entrenamiento de WikiText-103 (primeros 600 KB de `Salesforce/wikitext`, `wikitext-103-raw-v1`, CC BY-SA 4.0, sha256 `3d71e859502ec3c3dbc7139fec169857a555addc156e7dfd3828627ecd6c26ac`). Cada fichero se genero con `llama-quantize` aplicando la mezcla estandar de llama.cpp para su tipo, sin ninguna modificacion adicional de los pesos. La calidad se midio con `llama-perplexity` frente al fichero BF16 sobre 100 fragmentos de 512 tokens del texto de test de WikiText-2 (`wikitext-2-raw-v1`, sha256 `bbf94c53a05abe9ee670d3b6343608095822c85e26de37c70b24fc571964574a`), que no comparte nada con el texto de calibracion. Se uso llama.cpp en el commit `7bcbc04fbf47`, compilado para CPU.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` y el modelo base es la variante `-it` (instruction-tuned).
- Razonamiento y matematicas: capacidades propias del modelo base, no detalladas en la model card del repositorio.
- Generacion de codigo: capacidades propias del modelo base, no detalladas en la model card del repositorio.
- Capacidad multimodal de vision: el modelo original lee imagenes, pero estos ficheros GGUF contienen unicamente el modelo de lenguaje. La parte visual va en un fichero proyector separado (`mmproj`) que no esta incluido; el autor indica que debe usarse uno de otro repositorio GGUF del mismo modelo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Compatibilidad de despliegue: los ficheros funcionan en cualquier programa que soporte GGUF (llama.cpp y programas construidos sobre el, y tensrun).

## Casos de uso

- Validacion de implementaciones de cuantizacion: el proposito declarado del repositorio es disponer de un fichero de cada tipo low-bit, generado de forma conocida y reproducible, para comprobar que cada tipo carga y se ejecuta correctamente en llama.cpp o en herramientas derivadas como tensrun. Es el caso de uso principal.
- Pruebas de regresion en herramientas propias: con la matriz de importancia incluida y las sumas SHA256 documentadas, un desarrollador puede regenerar los ficheros desde la conversion BF16 y comparar resultados, lo que permite detectar regresiones en el codigo de cuantizacion.
- Experimentos academicos sobre degradacion por cuantizacion: la tabla de KLD media, KLD del percentil 99, coincidencia de token mas probable y perplejidad permite estudiar la relacion entre bits por peso y fidelidad de distribucion sin entrenar nada.
- Evaluacion de limites de memoria en hardware restringido: los ficheros de 8,29 a 14,44 GB permiten probar el modelo base en equipos donde la version BF16 (del orden de 50 GB para 25,25 mil millones de parametros) no cabe, aceptando una perdida de calidad importante.
- Prototipado rapido de interfaces conversacionales: para maquetar un chat o un flujo conversacional con el modelo Gemma 4 antes de invertir en infraestructura, un fichero IQ4_NL de 14,44 GB sirve para validar la integracion aunque la calidad no sea de produccion.
- Comparacion de tipos de cuantizacion en un mismo modelo: al existir los 17 tipos sobre los mismos pesos y con la misma calibracion, es posible medir el compromiso tamano-calidad de cada tipo de llama.cpp de forma controlada.
- Banco de pruebas de motores de inferencia alternativos: el autor menciona tensrun como destino de estos ficheros, por lo que sirven para verificar la compatibilidad de nuevos motores con el formato GGUF low-bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de cuantizacion frente a los pesos BF16 originales, medidas con `llama-perplexity` sobre WikiText-2 (100 fragmentos de 512 tokens). La perplejidad del original en BF16 sobre el mismo texto es 22393,409.

| Fichero | Tipo | Tamano | Bits/peso | KLD media | KLD p99 | Mismo token top | Perplejidad |
|---|---|---:|---:|---:|---:|---:|---:|
| IQ1_S | IQ1_S | 8,29 GB | 2,63 | 6,7094 | 23,694 | 21,2% | 7332,160 |
| IQ1_M | IQ1_M | 8,67 GB | 2,75 | 6,3120 | 23,038 | 26,7% | 9561,425 |
| IQ2_XXS | IQ2_XXS | 9,30 GB | 2,95 | 6,8039 | 25,754 | 25,9% | 5257,772 |
| IQ2_XS | IQ2_XS | 9,82 GB | 3,11 | 5,8886 | 24,326 | 30,1% | 17531,818 |
| IQ2_S | IQ2_S | 9,87 GB | 3,13 | 5,1918 | 21,509 | 32,4% | 28964,697 |
| IQ2_M | IQ2_M | 10,38 GB | 3,29 | 4,5312 | 19,974 | 34,8% | 16462,483 |
| Q2_K | Q2_K | 10,58 GB | 3,35 | 4,6524 | 19,329 | 34,2% | 24127,307 |
| Q2_K_S | Q2_K_S | 10,62 GB | 3,37 | 5,1352 | 21,471 | 33,1% | 9111,391 |
| IQ3_XXS | IQ3_XXS | 11,33 GB | 3,59 | 4,0293 | 19,403 | 38,9% | 17650,003 |
| IQ3_XS | IQ3_XS | 11,64 GB | 3,69 | 3,5331 | 19,612 | 44,6% | 20596,981 |
| IQ3_S | IQ3_S | 12,22 GB | 3,87 | 3,3402 | 18,494 | 45,0% | 28611,995 |
| Q3_K_S | Q3_K_S | 12,22 GB | 3,87 | 4,5836 | 23,426 | 38,2% | 30269,878 |
| IQ3_M | IQ3_M | 12,39 GB | 3,93 | 3,1117 | 19,173 | 47,0% | 69091,182 |
| Q3_K_M | Q3_K_M | 13,29 GB | 4,21 | 4,2049 | 21,135 | 40,1% | 48238,779 |
| Q3_K_L | Q3_K_L | 13,82 GB | 4,38 | 3,6646 | 20,126 | 44,3% | 31706,354 |
| IQ4_XS | IQ4_XS | 13,92 GB | 4,41 | 2,4378 | 17,877 | 53,5% | 17508,354 |
| IQ4_NL | IQ4_NL | 14,44 GB | 4,57 | 2,2492 | 17,030 | 55,0% | 18361,223 |

Notas sobre las metricas: los bits por peso se calculan como el tamano del fichero dividido entre los 25,25 mil millones de pesos; superan los bits nominales del tipo porque la mezcla de llama.cpp mantiene los embeddings de tokens y algunos tensores sensibles en mayor precision. La KLD media es la divergencia KL de la distribucion de siguiente token del fichero respecto a la del original, promediada sobre todos los tokens del texto. La KLD del percentil 99 corresponde al peor 1% de tokens. "Mismo token top" indica con que frecuencia el token mas probable del fichero coincide con el del original. Las perplejidades no son comparables de forma directa entre tipos porque los valores son muy altos y ruidosos en los rangos mas bajos; la KLD es la metrica mas informativa de la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,29 GB y 14,44 GB solo para los pesos, segun el fichero elegido. Hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto, que no esta documentada en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, los ficheros mas grandes (13-14 GB) requieren GPUs con al menos 16 GB de VRAM si se quiere mantener todo en memoria; los mas pequenos (8-10 GB) caben en GPUs de 12 GB o, con margen escaso, de 10 GB.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM para los ficheros IQ3 y superiores, y en tarjetas de 8-10 GB para los IQ1 e IQ2, siempre que se ajuste la longitud de contexto a la memoria restante.
- Opciones de despliegue: llama.cpp y cualquier programa construido sobre el (Ollama, LM Studio, entre otros), y tensrun. No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Las mediciones del autor se hicieron con llama.cpp compilado para CPU, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales frente a otras opciones del mismo modelo y categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| goldnode/gemma-4-26B-A4B-it-LowBit-GGUF (este repo) | 25,25 mil millones totales, ~4 mil millones activos | no disponible | Apache 2.0 | GGUF, 17 tipos low-bit de 2,63 a 4,57 bits/peso | Banco de pruebas; calidad degradada; sin proyector de vision |
| google/gemma-4-26B-A4B-it (modelo base) | 25,25 mil millones totales, ~4 mil millones activos | no disponible | Apache 2.0 | safetensors en BF16 (inferido) | Pesos de referencia; incluye capacidad de vision |
| Otro repositorio GGUF de gemma-4-26B-A4B-it con 4 bits o mas | 25,25 mil millones totales, ~4 mil millones activos | no disponible | Apache 2.0 | GGUF Q4 o superior | Recomendado por el propio autor para uso diario |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (MoE de ~26 mil millones con ~4 mil millones activos) con datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Calidad degradada de forma deliberada: el autor advierte explicitamente que a estos niveles de bits la salida se aleja mucho de la del modelo original, y muy mucho en el extremo inferior. La KLD media del mejor fichero (IQ4_NL) es 2,2492 y la del peor (IQ2_XXS) es 6,8039, frente a 0 del original.
- No apto para uso diario en produccion: la propia model card recomienda usar un fichero de 4 bits o mas de otro repositorio GGUF del mismo modelo para uso cotidiano.
- Sin capacidad de vision: los ficheros contienen solo el modelo de lenguaje. Para procesar imagenes hace falta un fichero `mmproj` de otro repositorio, que no se incluye.
- Riesgo de alucinacion elevado: con tasas de coincidencia de token mas probable entre el 21,2% y el 55,0%, la distribucion de salida se aparta sustancialmente de la del modelo original, lo que aumenta la probabilidad de respuestas incorrectas o incoherentes.
- Longitud de contexto desconocida: no se documenta en la informacion disponible, lo que impide planificar el consumo de memoria de la cache KV.
- Idiomas soportados no documentados: no se puede confirmar el soporte multilingue del modelo base a partir de esta ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia declarada es Apache 2.0, que permite uso comercial, pero conviene verificar los terminos del modelo base de Google antes de desplegarlo en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que otros usuarios hayan validado los ficheros en distintos entornos.
- Las metricas de perplejidad de la tabla son muy altas y poco interpretables de forma aislada; la KLD es la referencia mas fiable para comparar ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-LowBit-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Commit del modelo base usado para la conversion: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Repositorio tenslib: https://github.com/tenslib/tenslib
- Repositorio tensrun: https://github.com/goldnode/tensrun
- llama.cpp en el commit usado: https://github.com/ggml-org/llama.cpp/tree/7bcbc04fbf4724eb864d05b706638eb5256cc434
- Dataset de calibracion (WikiText-103): https://huggingface.co/datasets/Salesforce/wikitext
- Dataset de evaluacion (WikiText-2): https://huggingface.co/datasets/Salesforce/wikitext
