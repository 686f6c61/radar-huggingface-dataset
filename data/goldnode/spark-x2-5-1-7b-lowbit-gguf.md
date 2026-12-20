# goldnode/Spark-X2.5-1.7B-LowBit-GGUF

## Resumen

Spark-X2.5-1.7B-LowBit-GGUF es un conjunto de 17 cuantizaciones GGUF de baja precision del modelo XHToken/Spark-X2.5-1.7B, publicadas por el usuario goldnode. El modelo base tiene 1.707.657.216 parametros (aproximadamente 1,7 mil millones) y esta orientado a generacion de texto conversacional. La relevancia de este repositorio no reside en la calidad del modelo resultante, sino en su proposito: servir como banco de pruebas para verificar que todos los tipos de cuantizacion de baja precision de llama.cpp (de IQ1_S a IQ4_NL) cargan y se ejecutan correctamente en herramientas como tenslib y tensrun.

El autor advierte explicitamente de que estos ficheros no estan pensados para uso cotidiano: a estos niveles de bits la salida se aleja mucho de la de los pesos originales, y de forma extrema en el extremo inferior de la tabla. Para uso real recomienda emplear un GGUF de 4 bits o mas procedente de otro repositorio del mismo modelo. Cada fichero incluye metricas medidas de calidad (KLD medio, KLD del percentil 99, coincidencia del token mas probable y perplejidad) frente a los pesos originales en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 1,7B; la model card del cuantizador no detalla la arquitectura) |
| Parametros totales | 1.707.657.216 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 17 tipos GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q3_K_L, IQ4_NL (de 2,57 a 4,95 bits por peso en promedio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generados con llama-quantize de llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el entrenamiento del modelo base XHToken/Spark-X2.5-1.7B; se limita a cuantizar sus pesos. El proceso de cuantizacion parte del commit `7552f08b85980cb9fe68c29213554293cb79bc07` del modelo base, convertido a BF16 con `convert_hf_to_gguf.py` de llama.cpp. A continuacion se calculo una matriz de importancia (`Spark-X2.5-1.7B.imatrix.gguf`, incluida en el repo) con `llama-imatrix` sobre 200 fragmentos de 512 tokens de un extracto fijo de WikiText-103 (primeros 600 KB de `wikitext-103-raw-v1`, CC BY-SA 4.0). Cada fichero se genero con `llama-quantize` aplicando la mezcla estandar de llama.cpp para su tipo, sin modificaciones adicionales de los pesos.

La evaluacion se realizo con `llama-perplexity` frente al fichero BF16, sobre 100 fragmentos de 512 tokens del conjunto de test de WikiText-2 (`wikitext-2-raw-v1`), sin solapamiento con el texto de calibracion. Se uso llama.cpp en el commit `7bcbc04fbf47`, compilado para CPU. El repositorio incluye un fichero `SHA256SUMS` para verificar la reproducibilidad de todos los ficheros.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, etiqueta `conversational`).
- Cuantizacion de baja precision: permite ejecutar el modelo en espacios de memoria muy reducidos (desde 0,55 GB).
- Compatibilidad con llama.cpp y programas construidos sobre el (incluido tensrun).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- El soporte multilingue no esta documentado (idiomas: no disponibles).

## Casos de uso

- Validacion de motores de inferencia: el proposito declarado es comprobar que cada tipo de cuantizacion de baja precision de llama.cpp carga y produce salidas correctas en tenslib y tensrun, usando el conjunto de 17 ficheros como bateria de pruebas reproducible.
- Pruebas de regresion en CI de herramientas GGUF: los ficheros y sus hashes (`SHA256SUMS`) permiten verificar de forma determinista que una version nueva de un loader o de un kernel de dequantizacion reproduce los mismos resultados.
- Experimentos academicos sobre degradacion por cuantizacion: la tabla de KLD y perplejidad por tipo (de 9,2597 de KLD medio en IQ1_S a 0,5333 en IQ4_NL) sirve como referencia empirica de la relacion entre bits por peso y fidelidad de la distribucion de tokens.
- Desarrollo de tecnicas de calibracion: la matriz de importancia incluida permite reproducir exactamente los ficheros y comparar variantes de calibracion con un punto de partida fijo.
- Prototipado en entornos con memoria muy limitada: con ficheros de 0,55 a 1,06 GB, es posible cargar el modelo en dispositivos embebidos o contenedores pequenos para pruebas de integracion, asumiendo la perdida de calidad.
- Demostraciones de cuantizacion extrema: para ilustrar visualmente el efecto de los esquemas IQ1/IQ2 frente a IQ4 en charlas o material docente, con las metricas objetivas de la tabla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si proporciona metricas de fidelidad de la cuantizacion frente al BF16 original (perplejidad del BF16: 137,064 sobre el mismo texto):

| Tipo | Tamano | Bits/peso | KLD medio | KLD p99 | Mismo token top | Perplejidad |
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

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,55 GB (IQ1_S) y 1,06 GB (IQ4_NL) solo para los pesos, mas la cache KV y el overhead del runtime; el modelo completo cabe comodamente en cualquier GPU de consumo actual.
- GPU recomendadas: cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU, ya que las mediciones se hicieron con llama.cpp compilado para CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con mas de 2 GB de VRAM.
- Opciones de despliegue: llama.cpp y cualquier programa construido sobre el; tensrun; el repo esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles; la model card no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Spark-X2.5-1.7B-LowBit-GGUF | 1,7B | no disponible | GGUF (17 tipos de baja precision) | Apache-2.0 | Banco de pruebas de cuantizacion; calidad degradada |
| XHToken/Spark-X2.5-1.7B | 1,7B | no disponible | pesos originales (BF16 y otros) | Apache-2.0 | Modelo base; referencia de calidad |
| Otros GGUF de 1,7B en 4 bits o mas | ~1,7B | segun modelo | GGUF | segun modelo | Recomendados por el propio autor para uso real |

No se dispone de datos de benchmarks para comparar el rendimiento del modelo base frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Calidad muy degradada: el propio autor indica que a estos niveles de bits la salida se aleja mucho de la original, y de forma extrema en IQ1_S e IQ1_M (perplejidad de 123805 y 24226 frente a 137,064 del BF16; coincidencia del token top del 0,7 % y 3,7 %).
- Aviso explicito del autor: fuera de tareas de prueba, estos ficheros pueden no ser utiles; para uso diario recomienda un GGUF de 4 bits o mas de otro repositorio del mismo modelo.
- Riesgo de alucinacion elevado en las cuantizaciones de menor bit, dado el KLD medio de hasta 9,26.
- Idiomas soportados no documentados; no se puede garantizar el comportamiento multilingue.
- Longitud de contexto no documentada en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero las cuantizaciones de baja precision no son aptas para produccion por su perdida de calidad.
- Los pesos solo han sido modificados por cuantizacion; no hay ajuste fino ni correccion de sesgos en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/Spark-X2.5-1.7B-LowBit-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Commit del modelo base usado: https://huggingface.co/XHToken/Spark-X2.5-1.7B/tree/7552f08b85980cb9fe68c29213554293cb79bc07
- tenslib: https://github.com/tenslib/tenslib
- tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/7bcbc04fbf4724eb864d05b706638eb5256cc434
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
