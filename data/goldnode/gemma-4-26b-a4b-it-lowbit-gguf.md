# goldnode/gemma-4-26B-A4B-it-LowBit-GGUF

## Resumen

`goldnode/gemma-4-26B-A4B-it-LowBit-GGUF` es un repositorio de cuantizaciones GGUF de baja precision (entre 1,6 y 4,5 bits por peso nominales) del modelo `google/gemma-4-26B-A4B-it`, generadas por el usuario goldnode con `llama.cpp`. Incluye 17 tipos de cuantizacion distintos, desde IQ1_S (8,29 GB) hasta IQ4_NL (14,44 GB), cada uno acompanado de metricas medidas de calidad frente a los pesos originales en BF16.

El modelo base es un Gemma 4 de 25.233.142.046 parametros (25,25 B) con arquitectura MoE segun la nomenclatura A4B (4 B de parametros activos), disenado para generacion de texto conversacional. El repositorio se creo como material de prueba para el desarrollo de las herramientas `tenslib` y `tensrun`, no como una distribucion pensada para uso diario.

Su relevancia es doble: por un lado, permite ejecutar un modelo de 25 B en hardware muy limitado (los ficheros mas pequenos caben en GPU de 8-10 GB); por otro, publica una tabla comparativa de KLD y perplejidad para cada nivel de cuantizacion, algo poco habitual y muy util para decidir que compromiso calidad/tamano aceptar. El propio autor advierte de que, a estos niveles de bits, la salida se aleja notablemente del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (nomenclatura A4B: 4 B de parametros activos) |
| Parametros totales | 25.233.142.046 (25,25 B) |
| Parametros activos | ~4 B (segun la nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 17 tipos GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con matriz de importancia `imatrix` incluida |
| Tamano del repositorio | 193,0 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos (MoE) con 25,25 B de parametros totales y aproximadamente 4 B activos por token, segun la convencion A4B del nombre. El sufijo `-it` indica ajuste por instrucciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que el repositorio es una cuantizacion y no documenta el entrenamiento del modelo original.

El proceso de cuantizacion esta documentado con detalle: los pesos originales se convirtieron a BF16 con `convert_hf_to_gguf.py` de llama.cpp (commit `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`), se calculo una matriz de importancia con `llama-imatrix` sobre 200 fragmentos de 512 tokens de WikiText-103 (primeros 600 KB de `Salesforce/wikitext`, `wikitext-103-raw-v1`), y cada fichero se genero con `llama-quantize` usando la mezcla estandar de llama.cpp para su tipo, sin modificaciones adicionales. La calidad se midio con `llama-perplexity` sobre 100 fragmentos de 512 tokens de WikiText-2 test, un conjunto disjunto del de calibracion. Todo se ejecuto con llama.cpp en el commit `7bcbc04fbf47`, compilado para CPU.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (idiomas concretos no disponibles en la informacion).
- Razonamiento y matematicas heredados del modelo base Gemma 4, aunque degradados segun el nivel de cuantizacion.
- Generacion de codigo, con calidad dependiente del tipo de cuantizacion elegido.
- Capacidad multimodal del modelo base (lectura de imagenes): el repositorio solo contiene el modelo de lenguaje; el proyector visual (`mmproj`) debe obtenerse de otro repositorio GGUF del mismo modelo.
- Compatibilidad con `endpoints_compatible` y uso mediante llama.cpp, Ollama y programas basados en llama.cpp.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.

## Casos de uso

- Pruebas de regresion de motores de inferencia: el repositorio nace para validar que `tenslib` y `tensrun` cargan y ejecutan correctamente cada tipo de cuantizacion GGUF de llama.cpp. Un fichero de cada tipo, generado de forma reproducible, permite detectar regresiones de carga o de calculo en el motor.
- Evaluacion de compromisos calidad/tamano: la tabla de KLD medio, KLD del percentil 99, coincidencia de token mas probable y perplejidad permite elegir el tipo de cuantizacion que cumple un presupuesto de memoria concreto sin adivinar.
- Inferencia en equipos con poca VRAM: los ficheros IQ1_S (8,29 GB) e IQ1_M (8,67 GB) permiten cargar un modelo de 25 B en GPU consumer de 8-12 GB, a cambio de una calidad muy reducida.
- Experimentacion en CPU: al estar generados y medidos con llama.cpp compilado para CPU, son adecuados para probar modelos MoE de 25 B en servidores sin GPU, aunque con latencia alta.
- Investigacion sobre cuantizacion de baja precision: los datos de KLD por percentil y la comparacion con BF16 (perplejidad 22393,409 en el texto de evaluacion) sirven para estudiar como se degrada la distribucion de salida al bajar de 4 bits.
- Prototipado de aplicaciones conversacionales en entornos aislados: para demos sin acceso a GPU de datacenter, un GGUF de 3-4 bits de este repositorio permite levantar un chatbot local, siempre que se acepte la perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad frente a los pesos BF16 sobre WikiText-2 test (100 fragmentos de 512 tokens):

| Fichero | Tipo | Tamano | Bits/peso medio | KLD medio | KLD p99 | Mismo top token | Perplejidad |
|---|---|---:|---:|---:|---:|---:|---:|
| gemma-4-26B-A4B-it-IQ1_S.gguf | IQ1_S | 8,29 GB | 2,63 | 6,7094 | 23,694 | 21,2% | 7332,160 |
| gemma-4-26B-A4B-it-IQ1_M.gguf | IQ1_M | 8,67 GB | 2,75 | 6,3120 | 23,038 | 26,7% | 9561,425 |
| gemma-4-26B-A4B-it-IQ2_XXS.gguf | IQ2_XXS | 9,30 GB | 2,95 | 6,8039 | 25,754 | 25,9% | 5257,772 |
| gemma-4-26B-A4B-it-IQ2_XS.gguf | IQ2_XS | 9,82 GB | 3,11 | 5,8886 | 24,326 | 30,1% | 17531,818 |
| gemma-4-26B-A4B-it-IQ2_S.gguf | IQ2_S | 9,87 GB | 3,13 | 5,1918 | 21,509 | 32,4% | 28964,697 |
| gemma-4-26B-A4B-it-IQ2_M.gguf | IQ2_M | 10,38 GB | 3,29 | 4,5312 | 19,974 | 34,8% | 16462,483 |
| gemma-4-26B-A4B-it-Q2_K.gguf | Q2_K | 10,58 GB | 3,35 | 4,6524 | 19,329 | 34,2% | 24127,307 |
| gemma-4-26B-A4B-it-Q2_K_S.gguf | Q2_K_S | 10,62 GB | 3,37 | 5,1352 | 21,471 | 33,1% | 9111,391 |
| gemma-4-26B-A4B-it-IQ3_XXS.gguf | IQ3_XXS | 11,33 GB | 3,59 | 4,0293 | 19,403 | 38,9% | 17650,003 |
| gemma-4-26B-A4B-it-IQ3_XS.gguf | IQ3_XS | 11,64 GB | 3,69 | 3,5331 | 19,612 | 44,6% | 20596,981 |
| gemma-4-26B-A4B-it-IQ3_S.gguf | IQ3_S | 12,22 GB | 3,87 | 3,3402 | 18,494 | 45,0% | 28611,995 |
| gemma-4-26B-A4B-it-Q3_K_S.gguf | Q3_K_S | 12,22 GB | 3,87 | 4,5836 | 23,426 | 38,2% | 30269,878 |
| gemma-4-26B-A4B-it-IQ3_M.gguf | IQ3_M | 12,39 GB | 3,93 | 3,1117 | 19,173 | 47,0% | 69091,182 |
| gemma-4-26B-A4B-it-Q3_K_M.gguf | Q3_K_M | 13,29 GB | 4,21 | 4,2049 | 21,135 | 40,1% | 48238,779 |
| gemma-4-26B-A4B-it-Q3_K_L.gguf | Q3_K_L | 13,82 GB | 4,38 | 3,6646 | 20,126 | 44,3% | 31706,354 |
| gemma-4-26B-A4B-it-IQ4_XS.gguf | IQ4_XS | 13,92 GB | 4,41 | 2,4378 | 17,877 | 53,5% | 17508,354 |
| gemma-4-26B-A4B-it-IQ4_NL.gguf | IQ4_NL | 14,44 GB | 4,57 | 2,2492 | 17,030 | 55,0% | 18361,223 |

Referencia: los pesos originales en BF16 tienen una perplejidad de 22393,409 sobre el mismo texto. Los bits/peso medios superan el nominal del tipo porque la mezcla de llama.cpp mantiene los embeddings de tokens y algunas tensores sensibles en mayor precision.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 9-10 GB para IQ1_S (8,29 GB de pesos) hasta unos 15-16 GB para IQ4_NL (14,44 GB), anadiendo ~1-2 GB de overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: RTX 3090/4090 (24 GB) para cualquier variante con contexto amplio; RTX 4060 Ti 16 GB o RTX 4070 Ti Super 16 GB para IQ3/IQ4; RTX 3060 12 GB para IQ2/IQ3_S; GPU de 8 GB solo con IQ1_S/IQ1_M y contexto corto.
- Cabe en GPU consumer: si, en toda la gama de 8 a 24 GB segun el tipo elegido.
- Opciones de despliegue: llama.cpp (CLI, servidor), Ollama, y cualquier programa basado en llama.cpp; tambien `tensrun`. No se menciona soporte de vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4 B activos, el coste por token es menor que el de un modelo denso de 25 B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---:|---|---|---|
| goldnode/gemma-4-26B-A4B-it-LowBit-GGUF | 25,25 B totales (~4 B activos) | no disponible | GGUF 1,6-4,5 bits | Apache 2.0 | Cuantizaciones de baja precision con metricas KLD publicadas |
| google/gemma-4-26B-A4B-it | 25,25 B totales (~4 B activos) | no disponible | safetensors (BF16) | Apache 2.0 | Modelo original; requiere ~50 GB en BF16 |
| Otros repositorios GGUF de gemma-4-26B-A4B-it | 25,25 B totales | no disponible | GGUF Q4+ | Apache 2.0 | Recomendados por el autor para uso diario |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria (por ejemplo, otros MoE abiertos de 20-30 B). La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Calidad degradada: el propio autor indica que, a estos niveles de bits, la salida se aleja mucho del modelo original, y "muy lejos" en el extremo bajo. El KLD medio va de 2,25 (IQ4_NL) a 6,80 (IQ2_XXS) y la coincidencia de token mas probable no supera el 55% incluso en IQ4_NL.
- No apto para uso diario: la model card recomienda usar un fichero de 4 bits o mas de otro repositorio GGUF de este modelo para uso cotidiano.
- Sin proyector multimodal: el repositorio solo contiene el modelo de lenguaje; para entrada de imagenes hay que descargar un `mmproj` de otro repositorio.
- Sin datos de idiomas: no se especifica que idiomas soporta el modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion; la degradacion de la distribucion de salida en cuantizaciones de 1-3 bits aumenta el riesgo de respuestas incoherentes.
- Sesgos: no documentados en la informacion disponible; heredados del modelo base.
- Longitud de contexto: no disponible; los ficheros de baja precision pueden degradar el comportamiento en contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base `google/gemma-4-26B-A4B-it` por si imponen condiciones adicionales.
- Repositorio de 193 GB: descargar todos los ficheros es costoso; conviene descargar solo el tipo deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-LowBit-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Revision del modelo base usada: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Proyecto tenslib: https://github.com/tenslib/tenslib
- Proyecto tensrun: https://github.com/goldnode/tensrun
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/7bcbc04fbf4724eb864d05b706638eb5256cc434
- Dataset de calibracion: https://huggingface.co/datasets/Salesforce/wikitext
