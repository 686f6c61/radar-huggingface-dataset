# goldnode/gemma-4-E2B-it-LowBit-GGUF

## Resumen

Repositorio de cuantizaciones GGUF de baja precision (low-bit) del modelo google/gemma-4-E2B-it, publicadas por el usuario goldnode. Incluye los 17 tipos de cuantizacion de baja precision de llama.cpp (nominalmente entre 1,6 y 4,5 bits por peso), cada uno con su calidad medida frente a los pesos originales en BF16. El modelo base tiene 4.647.450.147 parametros segun los metadatos del Hub y la licencia declarada es Apache 2.0.

El proposito declarado de estos ficheros es servir de banco de pruebas para el desarrollo de las herramientas tenslib y tensrun, verificando que cada tipo de cuantizacion carga y se ejecuta correctamente. El propio autor advierte que, fuera de ese contexto de pruebas, estos ficheros pueden no ser especialmente utiles: a estos niveles de bits la salida se aleja mucho del original, y de forma muy acusada en el extremo inferior de la tabla. Para uso diario recomienda un fichero de 4 bits o mas de otro repositorio GGUF del mismo modelo.

Estos ficheros contienen unicamente el modelo de lenguaje (texto). El modelo original tambien procesa imagenes, pero llama.cpp mantiene esa parte en un fichero proyector separado (mmproj) que no esta incluido en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B-it; los ficheros son cuantizaciones GGUF de llama.cpp) |
| Parametros totales | 4.647.450.147 (4,66 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 17 tipos: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base google/gemma-4-E2B-it en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion: los pesos originales en BF16 (commit `4adf15748de9e1a0097b6274cee9c15836c41c37`) se convirtieron con `convert_hf_to_gguf.py` de llama.cpp, se calculo una matriz de importancia (`gemma-4-E2B-it.imatrix.gguf`, incluida en el repositorio) con `llama-imatrix` sobre 200 fragmentos de 512 tokens de un extracto fijo del texto de entrenamiento de WikiText-103, y cada fichero se genero con `llama-quantize` usando la mezcla estandar de llama.cpp para su tipo.

Detalle tecnico relevante: 40 pesos se mantienen en Q8_0 en todos los ficheros (attn_k.weight y attn_v.weight de 20 capas), porque el modelo no los utiliza en ejecucion (los toma de otras capas), de modo que la matriz de importancia no tiene datos para ellos. Al ser pesos no usados, su tipo no afecta a la salida. La calidad se midio con `llama-perplexity` frente al fichero BF16 sobre 100 fragmentos de 512 tokens del texto de test de WikiText-2, sin solapamiento con el texto de calibracion. Herramientas usadas: llama.cpp en el commit `7bcbc04fbf47`, compilado para CPU.

## Capacidades

- Generacion de texto conversacional (el modelo base es una variante instruct, sufijo `-it`).
- El modelo base original lee imagenes, pero estos ficheros GGUF no incluyen el proyector multimodal (mmproj); para vision habria que usar un mmproj de otro repositorio GGUF del mismo modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Banco de pruebas de cuantizacion para desarrolladores de herramientas: verificar que los 17 tipos low-bit de llama.cpp cargan y se ejecutan correctamente en tenslib y tensrun, que es el proposito declarado por el autor.
- Evaluacion comparativa de degradacion por cuantizacion: usar la tabla de KLD y perplejidad incluida para estudiar como se degrada la distribucion de siguiente token segun el tipo de cuantizacion, con datos de referencia frente al BF16 (perplejidad 168,898).
- Validacion de pipelines de conversion GGUF: comprobar que un fichero generado con `llama-quantize` y una matriz de importancia imatrix produce resultados coherentes con las metricas esperadas.
- Pruebas de integracion en llama.cpp y derivados: disponer de un fichero de cada tipo low-bit para detectar regresiones de carga o de kernel en builds de CPU.
- Experimentacion en entornos con memoria muy limitada: los ficheros mas pequenos (IQ1_S, 2,34 GB) permiten cargar un modelo de 4,66 mil millones de parametros en equipos con poca RAM, aceptando una perdida de calidad severa.
- Reproduccion de experimentos academicos sobre cuantizacion de baja precision: el repositorio documenta el commit exacto, el dataset de calibracion y los hashes sha256, lo que facilita la reproducibilidad.

## Benchmarks y rendimiento

Metricas de calidad medidas por el autor con `llama-perplexity` frente al BF16 original (perplejidad del BF16: 168,898) sobre 100 fragmentos de 512 tokens de WikiText-2 test:

| Fichero | Tipo | Tamano | Bits/peso medio | KLD media | KLD p99 | Mismo token top | Perplejidad |
|---|---|---:|---:|---:|---:|---:|---:|
| gemma-4-E2B-it-IQ1_S.gguf | IQ1_S | 2,34 GB | 4,01 | 4,4916 | 14,231 | 23,9% | 705,845 |
| gemma-4-E2B-it-IQ1_M.gguf | IQ1_M | 2,38 GB | 4,08 | 3,7279 | 12,008 | 29,3% | 281,236 |
| gemma-4-E2B-it-IQ2_XXS.gguf | IQ2_XXS | 2,44 GB | 4,20 | 3,0462 | 11,386 | 37,5% | 200,983 |
| gemma-4-E2B-it-IQ2_XS.gguf | IQ2_XS | 2,50 GB | 4,29 | 2,4872 | 9,984 | 41,3% | 131,990 |
| gemma-4-E2B-it-IQ2_S.gguf | IQ2_S | 2,52 GB | 4,33 | 2,1307 | 9,617 | 46,2% | 129,307 |
| gemma-4-E2B-it-IQ2_M.gguf | IQ2_M | 2,57 GB | 4,42 | 1,6183 | 8,702 | 52,9% | 125,724 |
| gemma-4-E2B-it-IQ3_XXS.gguf | IQ3_XXS | 2,67 GB | 4,58 | 0,8904 | 6,081 | 64,7% | 112,987 |
| gemma-4-E2B-it-Q2_K_S.gguf | Q2_K_S | 2,94 GB | 5,06 | 1,4633 | 7,372 | 53,5% | 121,304 |
| gemma-4-E2B-it-Q2_K.gguf | Q2_K | 3,00 GB | 5,16 | 1,0274 | 6,028 | 60,1% | 98,751 |
| gemma-4-E2B-it-IQ3_XS.gguf | IQ3_XS | 3,08 GB | 5,29 | 0,7364 | 5,077 | 66,9% | 98,015 |
| gemma-4-E2B-it-Q3_K_S.gguf | Q3_K_S | 3,12 GB | 5,36 | 0,8665 | 5,622 | 63,1% | 121,422 |
| gemma-4-E2B-it-IQ3_S.gguf | IQ3_S | 3,12 GB | 5,37 | 0,5956 | 4,394 | 70,2% | 113,840 |
| gemma-4-E2B-it-IQ3_M.gguf | IQ3_M | 3,15 GB | 5,41 | 0,4883 | 3,962 | 72,8% | 122,219 |
| gemma-4-E2B-it-Q3_K_M.gguf | Q3_K_M | 3,21 GB | 5,52 | 0,5465 | 4,473 | 71,3% | 157,513 |
| gemma-4-E2B-it-Q3_K_L.gguf | Q3_K_L | 3,29 GB | 5,66 | 0,5192 | 4,447 | 72,4% | 187,332 |
| gemma-4-E2B-it-IQ4_XS.gguf | IQ4_XS | 3,31 GB | 5,69 | 0,1933 | 1,959 | 83,5% | 174,651 |
| gemma-4-E2B-it-IQ4_NL.gguf | IQ4_NL | 3,37 GB | 5,79 | 0,1708 | 1,696 | 84,3% | 171,674 |

Notas sobre las metricas: los bits por peso medios son superiores a los nominales del tipo porque la mezcla de llama.cpp mantiene los embeddings de tokens y algunos tensores sensibles a mayor precision; cuanto menor es el modelo, mayor es su peso relativo. La KLD media es la divergencia KL de la distribucion de siguiente token de cada fichero respecto al original, promediada sobre todos los tokens; la KLD p99 corresponde al peor 1% de tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 2,34 GB (IQ1_S) y 3,37 GB (IQ4_NL) solo para los pesos, mas la memoria de contexto y las estructuras de ejecucion de llama.cpp.
- GPU recomendadas: no disponible en la informacion proporcionada; las mediciones del autor se hicieron con llama.cpp compilado para CPU.
- Cabe en GPU de consumo: si, por el tamano de los ficheros (2,3-3,4 GB) cabe en cualquier GPU con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 y superiores), aunque el autor no aporta mediciones de rendimiento en GPU.
- Opciones de despliegue: llama.cpp y los programas construidos sobre el (incluido tensrun); los ficheros GGUF son compatibles con las herramientas habituales del ecosistema GGUF. Compatibilidad con vLLM, TGI u Ollama: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria. Como referencia interna, la comparativa relevante es entre los propios ficheros del repositorio: frente al BF16 original (perplejidad 168,898), IQ4_NL e IQ4_XS son los mas cercanos (KLD media 0,1708 y 0,1933; mismo token top 84,3% y 83,5%), mientras que IQ1_S e IQ1_M son los mas degradados (KLD media 4,4916 y 3,7279; mismo token top 23,9% y 29,3%). El autor recomienda, para uso real, un fichero de 4 bits o mas de otro repositorio GGUF del mismo modelo base.

## Limitaciones y advertencias

- Calidad degradada de forma severa en los tipos low-bit: en IQ1_S el token top coincide con el original solo el 23,9% de las veces y la perplejidad sube a 705,845 frente a 168,898 del BF16. El autor advierte explicitamente que estos ficheros no son especialmente utiles fuera de pruebas.
- Sin soporte de vision en este repositorio: falta el fichero proyector (mmproj); habria que tomarlo de otro repositorio GGUF del mismo modelo.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible de forma especifica; cabe esperar que aumente con la degradacion de la cuantizacion, segun los datos de KLD y perplejidad.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: el repositorio declara apache-2.0; conviene verificar la licencia del modelo base google/gemma-4-E2B-it antes de uso comercial, ya que la licencia del derivado puede no coincidir con la del original.
- Caveat de produccion: 40 pesos se mantienen en Q8_0 en todos los ficheros porque el modelo no los usa en ejecucion; no es un fallo de la cuantizacion, pero conviene tenerlo en cuenta al auditar el repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el autor no es el desarrollador del modelo base.
- Tamano del repositorio: 49,0 GB en total, al contener los 17 ficheros y la matriz de importancia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E2B-it-LowBit-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Commit del modelo base usado: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- tenslib: https://github.com/tenslib/tenslib
- tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/7bcbc04fbf4724eb864d05b706638eb5256cc434
- Dataset de calibracion (WikiText-103): https://huggingface.co/datasets/Salesforce/wikitext
