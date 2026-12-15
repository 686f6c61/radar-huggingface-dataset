# goldnode/Spark-X2.5-1.7B-LowBit-GGUF

## Resumen

Spark-X2.5-1.7B-LowBit-GGUF es un repositorio de cuantizaciones GGUF de baja precision generadas por el usuario goldnode a partir del modelo XHToken/Spark-X2.5-1.7B, un modelo de 1.707.657.216 parametros (aproximadamente 1,71 mil millones) publicado bajo licencia Apache-2.0. El repositorio incluye 17 tipos de cuantizacion de llama.cpp, desde IQ1_S (2,57 bits por peso, 0,55 GB) hasta IQ4_NL (4,95 bits por peso, 1,06 GB), todas creadas con una matriz de importancia (imatrix) calculada sobre WikiText-103.

El proposito declarado por el autor no es el uso en produccion, sino servir como banco de pruebas para verificar que todos los tipos low-bit de llama.cpp cargan y se ejecutan correctamente en las herramientas tenslib y tensrun. El propio autor advierte que, a estos niveles de bit, la salida se aleja mucho de la del modelo original, especialmente en el extremo inferior de la tabla, y recomienda para uso diario un archivo de 4 bits o mas procedente de otro repositorio GGUF del mismo modelo.

La relevancia actual es doble: por un lado, ofrece mediciones cuantitativas de calidad (KLD medio, KLD del percentil 99, coincidencia de top token y perplejidad) frente a los pesos BF16 originales; por otro, documenta de forma reproducible el proceso completo de cuantizacion con llama.cpp, incluyendo hashes SHA-256 y el commit exacto de la herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base XHToken/Spark-X2.5-1.7B; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.707.657.216 (~1,71 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 17 tipos: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q3_K_L, IQ4_NL |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp, con imatrix incluida) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base XHToken/Spark-X2.5-1.7B en los datos proporcionados: no se especifica si es un transformer denso, MoE, SSM o hibrido, ni el numero de capas, dimensiones o atencion utilizada. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion. Los pesos originales se convirtieron a BF16 mediante `convert_hf_to_gguf.py` de llama.cpp (commit `7bcbc04fbf47`), y la matriz de importancia se calculo con `llama-imatrix` sobre 200 fragmentos de 512 tokens de un extracto fijo del texto de entrenamiento de WikiText-103 (primeros 600 KB de `Salesforce/wikitext`, `wikitext-103-raw-v1`, CC BY-SA 4.0, sha256 `3d71e859502ec3c3dbc7139fec169857a555addc156e7dfd3828627ecd6c26ac`). Cada archivo se genero con `llama-quantize` usando la mezcla estandar de llama.cpp para su tipo, sin modificaciones adicionales de los pesos. La calidad se midio con `llama-perplexity` frente al archivo BF16 sobre 100 fragmentos de 512 tokens del conjunto de test de WikiText-2 (`wikitext-2-raw-v1`, sha256 `bbf94c53a05abe9ee670d3b6343608095822c85e26de37c70b24fc571964574a`), que no comparte datos con el texto de calibracion.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del repositorio indica que el modelo base esta orientado a dialogo.
- El resto de capacidades del modelo base (razonamiento, codigo, matematicas, vision, tool calling, agentes, multilingue) no estan documentadas en la informacion disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse a traves de infraestructura compatible con la API de Hugging Face.
- Ejecucion en llama.cpp y programas derivados, segun indica el autor.
- No se menciona ningun modo especial (thinking, vision, audio) en la model card.

## Casos de uso

- Pruebas de regresion de cuantizadores: el proposito declarado es verificar que los 17 tipos low-bit de llama.cpp cargan y producen salida en tenslib y tensrun, usando un archivo de cada tipo generado de forma conocida.
- Validacion de implementaciones de llama.cpp: los archivos permiten comprobar que una build concreta (por ejemplo, el commit `7bcbc04fbf47`) reproduce los mismos resultados de perplejidad y KLD documentados.
- Benchmarking de cuantizacion en modelos pequenos: la tabla de KLD y perplejidad sirve para estudiar como degrada la calidad un modelo de 1,71 mil millones de parametros al bajar de 4 bits, un regimen donde los embeddings de tokens tienen un peso relativo mayor.
- Experimentos de investigacion sobre cuantizacion: la matriz de importancia incluida (`Spark-X2.5-1.7B.imatrix.gguf`) permite reproducir la generacion de los archivos y comparar variantes de calibracion.
- Despliegue en entornos con memoria muy limitada: los archivos IQ1_S a IQ2_M (0,55 a 0,71 GB) caben en dispositivos con poca RAM, aunque el autor advierte de que la calidad es muy baja y no los recomienda para uso cotidiano.
- Uso conversacional en local con 4 bits: para aplicaciones reales, el autor recomienda un GGUF de 4 bits o mas de otro repositorio del mismo modelo base, ejecutable con llama.cpp en CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan metricas de calidad de cuantizacion frente a los pesos BF16 originales (perplejidad BF16 de referencia: 137,064 sobre el mismo texto):

| Tipo | Tamano | Bits/peso medio | KLD medio | KLD p99 | Mismo top token | Perplejidad |
|---|---:|---:|---:|---:|---:|---:|
| IQ1_S | 0,55 GB | 2,57 | 9,2597 | 16,347 | 0,7 % | 123805,187 |
| IQ1_M | 0,57 GB | 2,69 | 7,4630 | 16,284 | 3,7 % | 24226,305 |
| IQ2_XXS | 0,62 GB | 2,89 | 6,0612 | 14,510 | 9,1 % | 8396,526 |
| IQ2_XS | 0,66 GB | 3,07 | 3,6087 | 10,645 | 22,0 % | 763,035 |
| IQ2_S | 0,68 GB | 3,17 | 2,0489 | 7,777 | 40,2 % | 309,775 |
| IQ2_M | 0,71 GB | 3,33 | 1,5317 | 6,870 | 48,4 % | 191,901 |
| Q2_K_S | 0,75 GB | 3,50 | 3,3422 | 10,262 | 24,3 % | 568,930 |
| IQ3_XXS | 0,78 GB | 3,64 | 1,3674 | 6,708 | 51,3 % | 237,355 |
| Q2_K | 0,79 GB | 3,70 | 1,9632 | 8,339 | 44,2 % | 357,558 |
| IQ3_XS | 0,84 GB | 3,93 | 1,3372 | 6,724 | 52,3 % | 278,418 |
| Q3_K_S | 0,84 GB | 3,95 | 1,3431 | 6,813 | 52,4 % | 183,536 |
| IQ3_S | 0,87 GB | 4,06 | 1,1879 | 6,096 | 54,2 % | 209,645 |
| IQ3_M | 0,89 GB | 4,16 | 1,0446 | 5,996 | 57,2 % | 206,693 |
| Q3_K_M | 0,94 GB | 4,38 | 1,0274 | 6,344 | 59,5 % | 273,242 |
| IQ4_XS | 1,02 GB | 4,76 | 0,5895 | 4,156 | 67,1 % | 173,349 |
| Q3_K_L | 1,02 GB | 4,76 | 0,8133 | 5,398 | 62,6 % | 238,350 |
| IQ4_NL | 1,06 GB | 4,95 | 0,5333 | 3,696 | 69,0 % | 178,354 |

El repositorio ocupa 13,6 GB en total, incluyendo los 17 archivos GGUF, la imatrix y el archivo `SHA256SUMS`.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 0,55 GB (IQ1_S) y 1,06 GB (IQ4_NL) solo para los pesos, segun la tabla; hay que anadir el contexto (KV cache) y el overhead de llama.cpp.
- Cabe en cualquier GPU de consumo, incluso integradas y en CPU: el mayor archivo, IQ4_NL, ocupa 1,06 GB. Tambien cabe en moviles y dispositivos embebidos con los tipos mas bajos.
- GPU recomendadas: no hay requisitos especificos publicados; cualquier GPU con al menos 2 GB de VRAM puede ejecutar los archivos de 4 bits, y cualquier CPU moderna puede ejecutar los de 1-2 bits.
- Opciones de despliegue: llama.cpp y programas construidos sobre el (indicado por el autor) y tensrun; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Las mediciones se hicieron con llama.cpp compilado para CPU en el commit `7bcbc04fbf47`, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar con modelos alternativos concretos. Como referencia interna, el propio repositorio compara sus archivos entre si y frente a los pesos BF16 originales (perplejidad 137,064). Para uso real, el autor remite a otros repositorios GGUF del mismo modelo base XHToken/Spark-X2.5-1.7B con cuantizaciones de 4 bits o mas.

## Limitaciones y advertencias

- Calidad muy degradada: el autor advierte explicitamente de que, a estos niveles de bit, la salida se aleja mucho de la original, y "muy lejos" en el extremo inferior. IQ1_S tiene una perplejidad de 123805,187 frente a 137,064 del BF16 y solo acierta el top token el 0,7 % de las veces.
- No apto para uso cotidiano: la model card recomienda usar un GGUF de 4 bits o mas de otro repositorio del mismo modelo para uso diario.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; presumiblemente elevado en los tipos de 1-2 bits por la divergencia de distribucion medida (KLD medio superior a 6 en IQ1_S, IQ1_M e IQ2_XXS).
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: Apache-2.0, igual que el modelo original; permite uso comercial. Los archivos solo modifican los pesos originales mediante cuantizacion.
- Caveat de produccion: el repositorio se creo como banco de pruebas para tenslib y tensrun, no como distribucion para produccion. Las mediciones de calidad son de perplejidad/KLD sobre WikiText-2, no de tareas downstream.
- Los bits por peso medios son superiores a los nominales del tipo porque llama.cpp mantiene los embeddings de tokens y algunos tensores sensibles a mayor precision; en un modelo de 1,71 mil millones de parametros esa proporcion es mayor que en modelos grandes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/Spark-X2.5-1.7B-LowBit-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Commit del modelo base usado: https://huggingface.co/XHToken/Spark-X2.5-1.7B/tree/7552f08b85980cb9fe68c29213554293cb79bc07
- tenslib: https://github.com/tenslib/tenslib
- tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/7bcbc04fbf4724eb864d05b706638eb5256cc434
- Dataset de calibracion: https://huggingface.co/datasets/Salesforce/wikitext
