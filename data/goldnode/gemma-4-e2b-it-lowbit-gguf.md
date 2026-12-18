# goldnode/gemma-4-E2B-it-LowBit-GGUF

## Resumen

`goldnode/gemma-4-E2B-it-LowBit-GGUF` es un repositorio de cuantizaciones GGUF de baja precision (17 tipos distintos, desde IQ1_S hasta IQ4_NL) del modelo `google/gemma-4-E2B-it`, publicadas por el usuario goldnode. El modelo base es un modelo de lenguaje conversacional de Google con 4.647.450.147 parametros, y este repositorio ofrece versiones comprimidas con llama.cpp que van de 2,34 GB a 3,37 GB en disco, con un promedio de 4,01 a 5,79 bits por peso.

El proposito declarado por el autor es servir de banco de pruebas para el desarrollo de sus herramientas `tenslib` y `tensrun`: dispone de un archivo de cada tipo de cuantizacion de baja precision de llama.cpp, generado de forma reproducible, para verificar que cada tipo carga y se ejecuta correctamente. El propio autor advierte que, fuera de ese contexto de test, estos archivos no son especialmente utiles: a esos niveles de bits la salida se aleja considerablemente de la del modelo original, sobre todo en el extremo inferior.

La relevancia practica del repositorio es doble: por un lado documenta de forma exhaustiva y medible el impacto de cada tipo de cuantizacion sobre la calidad (KLD medio, percentil 99 de KLD, coincidencia del token mas probable y perplejidad), y por otro pone a disposicion archivos GGUF compatibles con llama.cpp y con cualquier programa construido sobre el, ademas de una matriz de importancia (`imatrix`) incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E2B-it`; los archivos son GGUF de llama.cpp) |
| Parametros totales | 4.647.450.147 (4,66 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 17 tipos: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: tamano total del repo 49,0 GB; pipeline `text-generation`; etiquetas `gguf`, `imatrix`, `low-bit`, `llama.cpp`, `endpoints_compatible`, `conversational`; 2.834 descargas; creado el 2026-11-22 y actualizado el 2026-12-15.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base `google/gemma-4-E2B-it` en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion, que es reproducible y esta descrito paso a paso por el autor:

1. El modelo base `google/gemma-4-E2B-it` (commit `4adf15748de9e1a0097b6274cee9c15836c41c37`) se convierte a BF16 mediante `convert_hf_to_gguf.py` de llama.cpp.
2. Se calcula una matriz de importancia (`gemma-4-E2B-it.imatrix.gguf`, incluida en el repositorio) con `llama-imatrix` sobre 200 fragmentos de 512 tokens de un extracto fijo de WikiText-103 (primeros 600 KB de `Salesforce/wikitext`, `wikitext-103-raw-v1`, CC BY-SA 4.0; sha256 `3d71e859502ec3c3dbc7139fec169857a555addc156e7dfd3828627ecd6c26ac`).
3. Cada archivo se genera con `llama-quantize` a partir del BF16 y esa matriz, aplicando la mezcla estandar de llama.cpp para cada tipo, sin manipulaciones adicionales de los pesos.
4. 40 pesos se mantienen en Q8_0 en todos los archivos: `attn_k.weight` y `attn_v.weight` de 20 capas, que el modelo no utiliza al ejecutarse (los toma de otras capas), por lo que la matriz de importancia no tiene datos sobre ellos y su tipo no afecta a la salida.
5. La calidad se mide con `llama-perplexity` frente al archivo BF16 sobre 100 fragmentos de 512 tokens del texto de test de WikiText-2 (`wikitext-2-raw-v1`; sha256 `bbf94c53a05abe9ee670d3b6343608095822c85e26de37c70b24fc571964574a`), sin solapamiento con el texto de calibracion.

La herramienta se compilo para CPU con llama.cpp en el commit `7bcbc04fbf47`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multimodal en el modelo base: el autor indica que el original tambien lee imagenes, pero llama.cpp mantiene esa parte en un archivo proyector separado (`mmproj`) que no esta incluido en este repositorio; debe tomarse de otro repositorio GGUF del mismo modelo.
- Compatibilidad con endpoints (`endpoints_compatible`) y con cualquier programa basado en llama.cpp (y con `tensrun`).
- Razonamiento, codigo, matematicas, tool calling, agentes, multilingue y modo de pensamiento: no disponible en la informacion proporcionada para el modelo base.

## Casos de uso

- Validacion de implementaciones de cuantizacion: el proposito principal declarado. Un desarrollador que escriba o modifique un cargador GGUF puede comprobar que los 17 tipos se cargan y ejecutan correctamente, comparando la salida con la de los archivos de referencia.
- Evaluacion de la degradacion por cuantizacion: las metricas publicadas (KLD medio, percentil 99 de KLD, coincidencia del token mas probable y perplejidad) permiten trazar la curva calidad/tamano y decidir que tipo usar en funcion del presupuesto de memoria.
- Pruebas de regresion en pipelines de inferencia: al estar generados con un proceso reproducible y con hashes de los textos de calibracion y evaluacion, sirven como base fija para detectar cambios no deseados en kernels o en el codigo de cuantizacion.
- Benchmarking de hardware en CPU: los archivos se generaron con llama.cpp compilado para CPU, por lo que son adecuados para medir rendimiento de inferencia en escenarios sin GPU.
- Prototipado de aplicaciones conversacionales en entornos con memoria muy limitada: los archivos IQ2/IQ3 pueden servir para pruebas funcionales de integracion (formato de prompt, bucle de conversacion) aunque la calidad de la salida sea baja.
- Investigacion sobre cuantizacion de baja precision: el conjunto permite estudiar el comportamiento de los tipos IQ frente a los Q_K clasicos a un mismo tamano aproximado (por ejemplo, IQ3_XXS con 2,67 GB frente a Q2_K_S con 2,94 GB).

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion medidas con `llama-perplexity` frente al archivo BF16. La perplejidad del original en BF16 sobre el mismo texto es 168,898.

| Archivo | Tipo | Tamano | Bits/peso | KLD medio | KLD p99 | Mismo token top | Perplejidad |
|---|---|---:|---:|---:|---:|---:|---:|
| gemma-4-E2B-it-IQ1_S.gguf | IQ1_S | 2,34 GB | 4,01 | 4,4916 | 14,231 | 23,9 % | 705,845 |
| gemma-4-E2B-it-IQ1_M.gguf | IQ1_M | 2,38 GB | 4,08 | 3,7279 | 12,008 | 29,3 % | 281,236 |
| gemma-4-E2B-it-IQ2_XXS.gguf | IQ2_XXS | 2,44 GB | 4,20 | 3,0462 | 11,386 | 37,5 % | 200,983 |
| gemma-4-E2B-it-IQ2_XS.gguf | IQ2_XS | 2,50 GB | 4,29 | 2,4872 | 9,984 | 41,3 % | 131,990 |
| gemma-4-E2B-it-IQ2_S.gguf | IQ2_S | 2,52 GB | 4,33 | 2,1307 | 9,617 | 46,2 % | 129,307 |
| gemma-4-E2B-it-IQ2_M.gguf | IQ2_M | 2,57 GB | 4,42 | 1,6183 | 8,702 | 52,9 % | 125,724 |
| gemma-4-E2B-it-IQ3_XXS.gguf | IQ3_XXS | 2,67 GB | 4,58 | 0,8904 | 6,081 | 64,7 % | 112,987 |
| gemma-4-E2B-it-Q2_K_S.gguf | Q2_K_S | 2,94 GB | 5,06 | 1,4633 | 7,372 | 53,5 % | 121,304 |
| gemma-4-E2B-it-Q2_K.gguf | Q2_K | 3,00 GB | 5,16 | 1,0274 | 6,028 | 60,1 % | 98,751 |
| gemma-4-E2B-it-IQ3_XS.gguf | IQ3_XS | 3,08 GB | 5,29 | 0,7364 | 5,077 | 66,9 % | 98,015 |
| gemma-4-E2B-it-Q3_K_S.gguf | Q3_K_S | 3,12 GB | 5,36 | 0,8665 | 5,622 | 63,1 % | 121,422 |
| gemma-4-E2B-it-IQ3_S.gguf | IQ3_S | 3,12 GB | 5,37 | 0,5956 | 4,394 | 70,2 % | 113,840 |
| gemma-4-E2B-it-IQ3_M.gguf | IQ3_M | 3,15 GB | 5,41 | 0,4883 | 3,962 | 72,8 % | 122,219 |
| gemma-4-E2B-it-Q3_K_M.gguf | Q3_K_M | 3,21 GB | 5,52 | 0,5465 | 4,473 | 71,3 % | 157,513 |
| gemma-4-E2B-it-Q3_K_L.gguf | Q3_K_L | 3,29 GB | 5,66 | 0,5192 | 4,447 | 72,4 % | 187,332 |
| gemma-4-E2B-it-IQ4_XS.gguf | IQ4_XS | 3,31 GB | 5,69 | 0,1933 | 1,959 | 83,5 % | 174,651 |
| gemma-4-E2B-it-IQ4_NL.gguf | IQ4_NL | 3,37 GB | 5,79 | 0,1708 | 1,696 | 84,3 % | 171,674 |

Nota del autor: los bits por peso efectivos son superiores a los nominales del tipo porque la mezcla de llama.cpp mantiene los embeddings de tokens y algunos tensores sensibles en mayor precision, y en un modelo pequeno su proporcion es mayor. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el peso en disco va de 2,34 GB (IQ1_S) a 3,37 GB (IQ4_NL); hay que anadir el espacio del contexto (KV cache) y los buffers de ejecucion de llama.cpp, no cuantificados en la informacion disponible.
- Cabe en GPU de consumo: con 4 GB o mas de VRAM se puede cargar el archivo mas grande del repositorio; con 3 GB, los tipos IQ2/IQ3 de menor tamano. No se especifican modelos concretos de GPU en la documentacion.
- GPU recomendadas: no disponible.
- Opciones de despliegue: llama.cpp y cualquier programa construido sobre el (etiqueta `endpoints_compatible`), y `tensrun`. Los archivos se generaron y midieron con llama.cpp compilado para CPU (commit `7bcbc04fbf47`).
- Latencia y throughput: no disponibles.
- Vision: requiere un archivo `mmproj` de otro repositorio GGUF del mismo modelo; no esta incluido.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada. La comparativa mas directa posible es interna, entre los propios tipos de cuantizacion del repositorio (ver tabla de benchmarks): por ejemplo, IQ3_XXS (2,67 GB, KLD medio 0,8904) frente a Q2_K_S (2,94 GB, KLD medio 1,4633) muestra que el tipo IQ ofrece menor divergencia con menor tamano en ese rango, mientras que IQ4_XS (3,31 GB, KLD medio 0,1933) reduce la divergencia en mas de un orden de magnitud respecto a IQ1_S (2,34 GB, KLD medio 4,4916). Como alternativa practica, el autor recomienda usar un archivo de 4 bits o mas de otro repositorio GGUF del mismo modelo base para uso cotidiano.

## Limitaciones y advertencias

- El autor advierte explicitamente de que estos archivos se hicieron para pruebas y que, fuera de ese contexto, pueden no ser especialmente utiles: a estos niveles de bits la salida se aleja mucho del original, y muy mucho en el extremo inferior (perplejidad de 705,845 en IQ1_S frente a 168,898 en BF16; coincidencia del token mas probable del 23,9 %).
- No se incluye el proyector multimodal (`mmproj`): sin el, el modelo no procesa imagenes.
- Los archivos contienen solo el modelo de lenguaje; no se documentan capacidades de tool calling, agentes ni modo de pensamiento.
- Idiomas soportados: no disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; cabe esperar que se amplifiquen en los tipos de menor precision.
- Licencia: apache-2.0 segun los metadatos del repositorio; no se detallan restricciones adicionales del modelo base en la informacion proporcionada.
- 40 pesos (`attn_k.weight` y `attn_v.weight` de 20 capas) se mantienen en Q8_0 en todos los archivos pese a no usarse en ejecucion; no afectan a la salida, pero si al tamano final.
- Las metricas de calidad se midieron en CPU con una version concreta de llama.cpp; pueden variar con otras versiones o backends.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E2B-it-LowBit-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Revision concreta del modelo base usada: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Proyecto tenslib: https://github.com/tenslib/tenslib
- Proyecto tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/7bcbc04fbf4724eb864d05b706638eb5256cc434
- Dataset de calibracion: https://huggingface.co/datasets/Salesforce/wikitext
