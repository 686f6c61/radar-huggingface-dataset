# Elorenzojr/Tensor-Volta

## Resumen

Tensor Volta es un fork de llama.cpp desarrollado por Tensor Games (autor de Hugging Face Elorenzojr) que implementa kernels CUDA personalizados, gestion avanzada de la KV-cache y RPC multi-GPU para tarjetas NVIDIA Volta, en concreto la Tesla V100. El problema que aborda es que el software de inferencia actual (Turing y posteriores) deja a Volta con caminos lentos de ejecucion, desaprovechando el HBM2 de aproximadamente 900 GB/s y los tensor cores de la V100. Tensor Volta reemplaza esos caminos con kernels propios: atencion de prompt y decodificacion dispersa, productos Q6_K para mezclas de expertos, indexador de Qwen4, fusion de hyper-connections y un pool compartido de memoria de tarjeta para multiples chats.

Es un lanzamiento de codigo fuente (build `volta-v1.0`, licencia MIT): no incluye pesos ni binarios. Se desarrollo para `Qwen4-35B-A3B` en cuatro V100-PCIE-16GB repartidas en dos equipos unidos por Ethernet de 10 Gbit/s, con cuantizacion Q6_K y KV cache q8_0. El repositorio pesa 0,1 GB y en la informacion disponible figura como biblioteca `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: es un motor de inferencia (fork de llama.cpp con kernels CUDA, scheduler, servidor y RPC). El modelo de referencia probado es Qwen4-35B-A3B, de arquitectura `qwen4exp` (MoE) |
| Parametros totales | No disponible (motor; el modelo de referencia Qwen4-35B-A3B tiene 35 000 millones totales) |
| Parametros activos | No disponible (motor; el modelo de referencia Qwen4-35B-A3B tiene 3 000 millones activos) |
| Longitud de contexto | Hasta 8 slots de 1 048 576 tokens (1M) con el pool compartido; rendimiento medido con prompts de 94k y chats de ~1M tokens |
| Tipos de cuantizacion | Peso en Q6_K (prueba principal); kernels de pesos para NVFP4, MXFP4, FP8 (E4M3) y BF16; KV cache en q8_0 |
| Idiomas soportados | No disponible (propios del modelo cargado) |
| Licencia | MIT |
| Formato de pesos | GGUF (cargado mediante llama.cpp); distribucion en tarball fuente, parche y checksums |

## Arquitectura y entrenamiento

No aplica entrenamiento: Tensor Volta es un parche de inferencia de 76 ficheros y unas 15 900 lineas anadidas sobre llama.cpp en el commit `72a780e6a6b5e64aee96379f67765760003d7948`. La base upstream aporta carga de modelos, GGUF, backends CUDA y RPC, servidor, grafo del modelo Qwen4, decodificacion especulativa MTP y el gather original de flash-attention disperso. Tensor Volta anade kernels Volta con acumulacion F32, productos Q6_K de MoE en tensor cores, un indexador y cadena de seleccion especificos de Qwen4, mezcla fusionada de hyper-connections y pasos de generacion fusionados.

En gestion de contexto y memoria incorpora un pool unico de memoria de tarjeta commiteado por paginas, una cache de bloques bajo demanda para generar mientras la mayoria de filas K/V residen en NVMe, swapping de contexto con E/S directa e incrementales, grupos de streams por chat, grafos preparados, solapamiento del trabajo MTP con el decode principal y reparto justo entre lectura y generacion. El RPC multi-GPU incluye pipeline asincrono entre maquinas, respuestas etiquetadas en dos canales y copias tarjeta-a-tarjeta en cola.

## Capacidades

- Motor de inferencia optimizado para Tesla V100-PCIE-16GB (`sm_70`) con kernels CUDA propios.
- Atencion de prompt y atencion dispersa de decodificacion con acumulacion en F32.
- Productos de mezcla de expertos en Q6_K sobre tensor cores y soporte de pesos NVFP4, MXFP4, FP8 (E4M3) y BF16.
- Decodificacion especulativa MTP heredada de llama.cpp y solapada con el decode principal.
- Pool compartido de memoria para hasta 8 chats simultaneos de 1 048 576 tokens cada uno.
- Cache KV por bloques bajo demanda con gran parte de las filas K/V en disco NVMe y swapping incremental.
- Scheduler con grupos de stream por chat y grafos preparados.
- RPC multi-GPU entre maquinas con pipeline asincrono y lectura por bloques en streaming.
- Servidor de llama.cpp heredado (API HTTP) mas soporte de tool calling y agentes segun el modelo cargado, no del motor.
- Alcance de modelos: atencion, seleccion, hyper-connections y cache de bloques son especificos de `qwen4exp` (Qwen4-35B-A3B); los kernels de formatos de peso benefician a cualquier modelo que use esos formatos (medidos en Spark-X2.6 4B FP8 y Granite 4.0 H BF16).

## Casos de uso

- Inferencia de LLM en flotas antiguas de V100: permite reutilizar tarjetas de 16 GB con 900 GB/s de HBM2 para servir modelos MoE de 35B en Q6_K, con velocidad de generacion medida de 123-131 tok/s en un chat corto con cuatro V100.
- Chats de contexto ultralargo (~1M tokens): con el pool de hasta 8 slots de 1 048 576 tokens y 89,4 tok/s de generacion a 1M de profundidad en una V100 medida frente a 57,6 tok/s de partida, resulta util para analisis de repositorios o documentos extensos.
- Servicio multiusuario en un mismo nodo: hasta cuatro chats de 1M tokens generando a la vez con 109,7 tok/s agregados (44,2 + 46,8 tok/s en dos chats) gracias al reparto justo entre lectura y generacion.
- Laboratorios con dos equipos modestos unidos por 10 Gbit/s: el RPC multi-GPU asincrono permite repartir Qwen4-35B-A3B entre dos PCs con dos V100 cada uno, sin GPUs conectadas por NVLink.
- Procesamiento por lotes con presupuesto de memoria reducido: la cache de bloques por demanda y el swapping sobre NVMe permiten generar aunque la mayor parte de K/V este en disco, con guardado de un chat de 1M tokens estacionado en 0,19-0,28 s.
- Analisis de prompts largos: lectura de un prompt de 94k tokens a 4 541 tok/s frente a 319 tok/s en llama.cpp compilado b12974, adecuado para recuperacion aumentada sobre corpus largos.
- Evaluacion de nuevos formatos de pesos en Volta: NVFP4, MXFP4, FP8 (E4M3) y BF16 en tensor cores para probar modelos ya cuantizados en esos formatos.
- Integracion de pipelines de agentes con el servidor de llama.cpp: al mantenerse el servidor y el grafo de modelo upstream, las herramientas existentes de tool calling de Qwen4 siguen disponibles.

## Benchmarks y rendimiento

Resultados publicados por el autor para Qwen4-35B-A3B en Q6_K, KV cache q8_0, sobre cuatro Tesla V100-PCIE-16GB en dos maquinas:

| Medida | Antes | Con Tensor Volta |
|---|---|---|
| Lectura de un prompt de 94k tokens | 319 tok/s | 4 541 tok/s |
| Generacion, un chat corto | 65,9 tok/s | 123-131 tok/s aprox. |
| Generacion, un chat de ~1M tokens de profundidad | 57,6 tok/s (checkpoint 40 del propio proyecto) | 89,4 tok/s |
| Dos chats de ~1M tokens generando a la vez | el segundo tenia que esperar | 44,2 + 46,8 tok/s |
| Cuatro chats de ~1M tokens a la vez | no posible | 109,7 tok/s (suma de tasas) |
| Guardar de nuevo un chat de 1M tokens estacionado | 17,8-21,0 s | 0,19-0,28 s |

Caveat indicado por el autor: las dos cifras "antes" corresponden a su configuracion con llama.cpp b12974, que ademas llevaba un flag `-ot` que desactivaba el paralelismo de pipeline, y los cambios posteriores de batch-size forman parte tambien de la cifra "despues". Los datos de FP8 y BF16 se midieron en Spark-X2.6 4B FP8 y Granite 4.0 H BF16. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: Tesla V100-PCIE-16GB (`sm_70`), probada; otras Volta (V100 SXM2, V100 32 GB, Titan V) no probadas; Pascal y anteriores no soportadas; AMD, Intel y Apple no soportadas.
- Turing y posteriores: los kernels Volta se desactivan solos y corren kernels stock; los cambios de scheduler, servidor y RPC siguen activos, pero no estan probados.
- VRAM: no es un modelo, por lo que no hay estimacion de VRAM propia; en las pruebas se repartio Qwen4-35B-A3B (35B MoE en Q6_K) entre cuatro V100 de 16 GB. El pool compartido soporta hasta 8 slots de 1 048 576 tokens.
- Disco: para chats almacenados en NVMe se requiere ext4 local con soporte `O_DIRECT` y espacio libre de aproximadamente 14,5 GB por chat de 1M tokens.
- Software: Linux x86-64 (desarrollado en base Ubuntu 24.04), drivers NVIDIA serie 580 (probado 580.178.04, ultima rama con soporte Volta), CUDA 12.x (probado 12.0.140 con GCC 12.4); CUDA 13 ha eliminado Volta y no compila.
- Red: Ethernet de 10 Gbit/s entre las dos maquinas usadas para el RPC.
- Despliegue: compilacion del tarball `volta-v1.0-src.tar.gz` o del parche sobre llama.cpp en el commit fijado; servidor llama.cpp heredado. No hay binarios ni pesos precompilados en el repo.
- Latencia y throughput: los valores medidos figuran en la tabla de benchmarks (123-131 tok/s en chat corto, 89,4 tok/s a 1M de profundidad, 4 541 tok/s de lectura en prompt de 94k). La latencia por token no esta publicada.

## Comparativa con modelos similares

| Aspecto | Tensor Volta | llama.cpp upstream (b12974) | Otros motores CUDA para Volta |
|---|---|---|---|
| Tipo | Fork de llama.cpp con kernels Volta | Motor de inferencia generico | No disponible en la informacion |
| Volta (`sm_70`) | Optimizado (atencion, MoE Q6_K, indexer, cache) | Caminos lentos en Volta | No disponible |
| Formato de pesos | GGUF; kernels de NVFP4, MXFP4, FP8, BF16 | GGUF | No disponible |
| Contexto | Hasta 8 x 1 048 576 tokens con cache en NVMe | Sin pool compartido de este tipo | No disponible |
| Multi-GPU | RPC asincrono entre maquinas con pipeline | RPC sincrono | No disponible |
| Licencia | MIT | MIT | No disponible |
| Distribucion | Fuente y parche sobre commit fijado | Fuente y binarios | No disponible |

Frente al propio llama.cpp, el autor reporta mejoras de 14x en lectura de prompts (319 a 4 541 tok/s), casi 2x en generacion de chat corto (65,9 a 123-131 tok/s) y de aproximadamente 90x en guardado de contextos largos. No se dispone de comparativas publicadas contra vLLM, TGI u otros motores en Volta dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Es un fork independiente: no esta afiliado a llama.cpp, NVIDIA ni Qwen, y los problemas no deben reportarse en el proyecto upstream.
- No incluye pesos ni binarios; el usuario debe compilar con CUDA 12.x y la rama de drivers 580. CUDA 13 no es valido.
- Solo Linux x86-64; sin soporte para AMD, Intel ni Apple.
- Los kernels criticos dependen de la arquitectura `qwen4exp` (Qwen4-35B-A3B); con otros modelos solo mejora el camino de formatos de pesos.
- Turing y posteriores no han sido probados con este parche; el comportamiento de los kernels stock tras desactivarse los kernels Volta no esta validado.
- Otras tarjetas Volta distintas de la V100-PCIE-16GB no estan probadas.
- Las cifras "antes" del benchmark incluyen un flag `-ot` que desactivaba el paralelismo de pipeline y cambios de batch-size mezclados en "despues": las ganancias no son aislamientos limpios respecto a stock.
- El almacenamiento de chats en NVMe exige ext4 con `O_DIRECT` y unos 14,5 GB libres por chat de 1M tokens; sin ello no funciona esa parte.
- Las respuestas, alucinaciones, sesgos e idiomas dependen del modelo cargado, no del motor. No hay datos publicados de evaluacion de calidad en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el autor no ofrece soporte ni garantias; el estado del proyecto (0 descargas, 0 likes, creado el mismo dia de fecha) indica que no existen senales de adopcion en la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Elorenzojr/Tensor-Volta
- Arbol fuente del proyecto: https://huggingface.co/Elorenzojr/Tensor-Volta/tree/main/source
- Parche sobre upstream: https://huggingface.co/Elorenzojr/Tensor-Volta/resolve/main/patches/volta-v1.0.patch
- Tarball de fuente: https://huggingface.co/Elorenzojr/Tensor-Volta/resolve/main/volta-v1.0-src.tar.gz
- Checksums: https://huggingface.co/Elorenzojr/Tensor-Volta/resolve/main/SHA256SUMS
- Benchmarks por kernel: https://huggingface.co/Elorenzojr/Tensor-Volta/tree/main/benchmarks
- Documentacion de rendimiento: docs/PERFORMANCE.md (dentro del repo)
- Documentacion de contribuciones: docs/CONTRIBUTIONS.md (dentro del repo)
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
