# goldnode/LFM2.5-1.2B-Instruct-LowBit-GGUF

## Resumen

`goldnode/LFM2.5-1.2B-Instruct-LowBit-GGUF` es un repositorio de cuantizaciones GGUF de baja precision del modelo instructivo LiquidAI/LFM2.5-1.2B-Instruct, publicado por el usuario goldnode. Incluye 17 tipos de cuantizacion de llama.cpp (familia IQ y Q_K) con un rango nominal de 1,6 a 4,5 bits por peso, generados con una matriz de importancia (imatrix) calculada sobre WikiText-103 y evaluados frente a los pesos originales en BF16.

El proposito declarado por el autor no es el uso cotidiano, sino servir como conjunto de pruebas para verificar que cada tipo de cuantizacion de baja precision carga y se ejecuta correctamente en herramientas como tenslib y tensrun. La model card advierte explicitamente de que, en estos rangos de bits, la salida se aleja mucho de la del modelo original, especialmente en el extremo inferior (IQ1_S e IQ1_M), y recomienda emplear ficheros de 4 bits o mas de otros repositorios GGUF para uso diario.

El modelo subyacente tiene 1.170.340.608 parametros (1,17 B), se distribuye bajo licencia lfm1.0 y esta pensado para conversacion e inferencia en entornos con recursos limitados mediante llama.cpp y programas compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-1.2B-Instruct; formato GGUF para llama.cpp) |
| Parametros totales | 1.170.340.608 (1,17 B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 17 tipos de llama.cpp: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (conversion BF16 mediante `convert_hf_to_gguf.py` de llama.cpp) |

Datos adicionales del repositorio: tamano total 8,5 GB, creado el 2026-11-22 y actualizado el 2026-12-15, con 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se documenta en la informacion disponible la arquitectura interna del modelo base (tipo de transformer, atencion, capas, etc.), ni los datos de entrenamiento, numero de tokens, composicion del dataset o si hubo fases de RLHF/DPO. El unico detalle tecnico relevante del repositorio es el proceso de cuantizacion:

1. Se parte de LiquidAI/LFM2.5-1.2B-Instruct en el commit `b9d816ab510f9a28dca37cb182e9da8b0226e13c`, convertido a BF16 con `convert_hf_to_gguf.py`.
2. Se calcula una matriz de importancia (`LFM2.5-1.2B-Instruct.imatrix.gguf`, incluida en el repo) con `llama-imatrix` sobre 200 fragmentos de 512 tokens de un extracto fijo de WikiText-103 (primeros 600 KB de `wikitext-103-raw-v1`, CC BY-SA 4.0).
3. Cada fichero se genera con `llama-quantize` a partir del BF16 y esa imatrix, usando la mezcla estandar de llama.cpp para cada tipo, sin modificaciones adicionales de los pesos.
4. La calidad se mide con `llama-perplexity` frente al BF16 sobre 100 fragmentos de 512 tokens de WikiText-2 test (`wikitext-2-raw-v1`), que no comparte texto con el de calibracion.

La version de llama.cpp utilizada es el commit `7bcbc04fbf47`, compilada para CPU. El repositorio incluye `SHA256SUMS` para verificar la reproducibilidad de cada fichero.

## Capacidades

- Generacion de texto conversacional e instrucciones (etiqueta `conversational` en el Hub).
- Ejecucion en llama.cpp y en programas construidos sobre el (incluido tensrun), gracias al formato GGUF.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento multi-paso ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).

## Casos de uso

- Pruebas de conformidad de cuantizaciones: el proposito principal declarado es verificar que cada tipo de cuantizacion de baja precision de llama.cpp carga y produce salida correcta en tenslib y tensrun, comparando frente a los valores de KLD y perplejidad publicados.
- Validacion de pipelines de cuantizacion: sirve como referencia reproducible (imatrix incluida y `SHA256SUMS`) para comprobar que una build de llama.cpp en un commit concreto regenera los mismos ficheros desde el BF16.
- Experimentos de compresion extrema en entornos academicos: los ficheros IQ1_S (0,30 GB) e IQ1_M (0,33 GB) permiten estudiar el degradado de calidad a 2,08 y 2,23 bits por peso con metricas objetivas (KLD medio de 3,3215 y 2,3758; perplejidad de 353,610 y 137,688 frente a 19,347 del BF16).
- Evaluacion de impacto de la imatrix: al incluir la matriz y el texto de calibracion descrito, se puede reproducir el efecto de la calibracion sobre cada tipo y comparar con cuantizaciones sin imatrix.
- Inferencia en CPU con muy poca memoria: los ficheros de 0,30 a 0,70 GB caben en practicamente cualquier equipo, aunque la model card desaconseja su uso cotidiano por la perdida de calidad.
- Banco de pruebas de cuantizacion en CI: integrar la carga de los 17 tipos en pruebas automatizadas para detectar regresiones de llama.cpp en el soporte de tipos IQ/Q_K.
- Comparacion de metricas de fidelidad: usar las columnas de KLD medio, percentil 99 de KLD y coincidencia de token superior para seleccionar el tipo minimo aceptable en una aplicacion concreta (por ejemplo, IQ4_NL con 84,7 % de coincidencia frente a IQ1_S con 22,7 %).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de la cuantizacion frente al BF16 original (perplejidad de referencia del BF16: 19,347 sobre WikiText-2 test):

| Fichero | Tipo | Tamano | Bits/peso medios | KLD medio | KLD p99 | Mismo token superior | Perplejidad |
|---|---|---:|---:|---:|---:|---:|---:|
| IQ1_S | IQ1_S | 0,30 GB | 2,08 | 3,3215 | 10,125 | 22,7 % | 353,610 |
| IQ1_M | IQ1_M | 0,33 GB | 2,23 | 2,3758 | 8,743 | 33,0 % | 137,688 |
| IQ2_XXS | IQ2_XXS | 0,37 GB | 2,49 | 1,3957 | 6,223 | 46,9 % | 51,877 |
| IQ2_XS | IQ2_XS | 0,40 GB | 2,71 | 1,0388 | 4,964 | 52,8 % | 36,711 |
| IQ2_S | IQ2_S | 0,40 GB | 2,76 | 0,8675 | 4,480 | 56,7 % | 30,838 |
| IQ2_M | IQ2_M | 0,43 GB | 2,96 | 0,6919 | 3,852 | 61,1 % | 25,679 |
| Q2_K_S | Q2_K_S | 0,46 GB | 3,15 | 0,8279 | 4,207 | 57,3 % | 30,786 |
| Q2_K | Q2_K | 0,48 GB | 3,30 | 0,6809 | 3,801 | 60,9 % | 26,879 |
| IQ3_XXS | IQ3_XXS | 0,49 GB | 3,35 | 0,3979 | 2,530 | 69,5 % | 22,493 |
| IQ3_XS | IQ3_XS | 0,54 GB | 3,67 | 0,3307 | 2,061 | 72,1 % | 21,308 |
| IQ3_S | IQ3_S | 0,56 GB | 3,81 | 0,2916 | 1,926 | 73,4 % | 21,522 |
| Q3_K_S | Q3_K_S | 0,56 GB | 3,81 | 0,3685 | 2,416 | 70,7 % | 23,831 |
| IQ3_M | IQ3_M | 0,57 GB | 3,87 | 0,2632 | 1,743 | 75,1 % | 21,144 |
| Q3_K_M | Q3_K_M | 0,60 GB | 4,10 | 0,2364 | 1,688 | 76,3 % | 20,755 |
| Q3_K_L | Q3_K_L | 0,64 GB | 4,34 | 0,2139 | 1,525 | 77,2 % | 20,664 |
| IQ4_XS | IQ4_XS | 0,66 GB | 4,53 | 0,0959 | 0,703 | 84,2 % | 19,714 |
| IQ4_NL | IQ4_NL | 0,70 GB | 4,75 | 0,0911 | 0,657 | 84,7 % | 20,082 |

Nota del autor: los bits por peso medios son superiores a los nominales del tipo porque la mezcla de llama.cpp mantiene los embeddings de tokens y algunos tensores sensibles en mayor precision; cuanto menor es el modelo, mayor es su peso relativo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,30 GB (IQ1_S) y 0,70 GB (IQ4_NL) de pesos, mas la memoria de contexto y el overhead de llama.cpp; no se proporcionan cifras oficiales de VRAM total.
- GPU recomendadas: no disponible en la informacion proporcionada; las mediciones se realizaron con llama.cpp compilado para CPU.
- Cabe en GPU de consumo: si, por tamano de pesos cualquier GPU consumer actual es suficiente; no se indica un modelo concreto.
- Opciones de despliegue: llama.cpp y programas basados en el (por ejemplo, tensrun); el repositorio esta marcado como `endpoints_compatible` en el Hub.
- Latencia y throughput: no disponibles. Solo se indica que la evaluacion se hizo en CPU con el commit `7bcbc04fbf47` de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---:|---|---|---|---|
| goldnode/LFM2.5-1.2B-Instruct-LowBit-GGUF | 1,17 B | no disponible | GGUF (17 tipos, 1,6-4,5 bits) | lfm1.0 | Cuantizaciones de prueba con metricas de fidelidad publicadas; 0 descargas |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,17 B | no disponible | safetensors (BF16) | lfm1.0 | Modelo base original; perplejidad 19,347 en WikiText-2 test |
| Otros repositorios GGUF del mismo modelo base | 1,17 B | no disponible | GGUF | lfm1.0 | La model card recomienda usar ficheros de 4 bits o mas de otros repositorios para uso diario; no se especifican nombres |

No se dispone de datos de contexto ni de benchmarks de tareas para establecer comparaciones de rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El autor advierte de que estos ficheros se hicieron para pruebas y que, fuera de ese contexto, pueden no ser utiles: en estos rangos de bits la salida se aleja mucho del original y muy mucho en el extremo inferior.
- En IQ1_S solo el 22,7 % de tokens predice el mismo token superior que el BF16, con KLD medio de 3,3215 y perplejidad de 353,610 frente a 19,347; en IQ1_M, 33,0 % y perplejidad 137,688.
- Para uso cotidiano se recomienda un fichero de 4 bits o mas de otro repositorio GGUF del mismo modelo.
- La licencia lfm1.0 (etiqueta `other`) se aplica tambien a estos ficheros; la model card pide leerla antes de usar, en particular las clausulas que aparecen truncadas en la informacion disponible.
- No se informan idiomas soportados, longitud de contexto, arquitectura ni datos de entrenamiento en la informacion disponible.
- No se documentan sesgos conocidos ni tasas de alucinacion; al tratarse de cuantizaciones de baja precision, el riesgo de degradacion de coherencia y de errores de formato aumenta respecto al modelo original.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad en el momento de la consulta.
- La matriz de importancia se calculo sobre WikiText-103 y la evaluacion sobre WikiText-2; el rendimiento en otros dominios (codigo, conversacion, multilingue) no esta medido.
- La reproducibilidad depende de usar el commit exacto de llama.cpp (`7bcbc04fbf47`) y de verificar los hashes con `SHA256SUMS`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/LFM2.5-1.2B-Instruct-LowBit-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Commit del modelo base usado: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- tenslib: https://github.com/tenslib/tenslib
- tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/7bcbc04fbf4724eb864d05b706638eb5256cc434
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
