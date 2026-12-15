# mxxm-t/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF es una cuantización comunitaria en formato GGUF del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario mxxm-t. El modelo base lo desarrolla DeepSeek y se distribuye con licencia MIT. Se trata de un modelo MoE multimodal (texto e imagen) de aproximadamente 748.500 millones de parámetros totales, orientado a inferencia en llama.cpp y en el fork mx-llama.cpp, con soporte para decodificación especulativa mediante DSpark y DFly2.

La relevancia de esta ficha radica en que permite ejecutar un modelo de escala frontera en hardware multi-GPU mediante cuantización MXFP4 de los expertos enrutados, junto con un encoder de visión separado en F16. El repositorio ocupa 1246,3 GB e incluye doce shards del modelo principal, un sidecar de draft y un fichero mmproj para entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados, encoder de visión de 32 capas y etapas de draft MTP/DSpark) |
| Parametros totales | 748.494.684.784 (~748,5 mil millones) |
| Parametros activos | no disponible (el sidecar indica 128 expertos enrutados con 3 activos por etapa de draft; no se especifica el total de activos del modelo principal) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 32768`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), Q8_0 (tensores FP8 dequantizados), F32 (norms, coeficientes hyper-connection, sesgos de router e imagen), BF16 (router, markov, confidence), F16 (encoder de visión en mmproj) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base, Copyright (c) 2023 DeepSeek) |
| Formato de pesos | GGUF (12 shards principales, sidecar DSpark y mmproj) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek. La cuantización conserva la arquitectura original: expertos enrutados repackados de FP4 a MXFP4 (cambio de formato, no recuantización), tensores FP8 block-scaled dequantizados a Q8_0, y componentes sensibles en F32 o BF16. El sidecar DSpark contiene tres etapas `mtp.*` con 128 expertos enrutados y 3 activos cada una, que toman la entrada de atención de las capas objetivo 37, 38 y 39, actuando como draft para decodificación especulativa. El fichero mmproj incluye un encoder de visión de 32 capas, un patch merger 3x3, el proyector y los embeddings de inicio, fin y salto de línea de imagen.

Los shards 00009 y 00011 contienen cada uno una tabla Engram (unos 97 GiB en total) que se leen de forma aleatoria durante el procesamiento del prompt y permanecen en disco en lugar de VRAM. Los tensores de sesgo de enrutamiento de imagen (`blk.N.exp_probs_b_vl.bias`, 40 tensores) residen en los ficheros principales porque el router MoE del modelo de lenguaje los usa sobre tokens de imagen. No se indican datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional y razonamiento; las respuestas de chat se colocan en `reasoning_content`.
- Procesamiento de imagen (pipeline image-text-to-text) mediante el mmproj; las imágenes se redimensionan a un máximo de 1024 tokens de imagen.
- Decodificación especulativa con DSpark (sidecar incluido) y con DFly2 (drafter alternativo, soporte en desarrollo).
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible.
- Ejecución multi-GPU con paralelismo de pipeline por capas (`-sm layer`) y paralelismo de tensores (`-sm tensor -tps N`, con N de 1, 2, 4 u 8) con AllReduce personalizado.

## Casos de uso

- Inferencia multimodal en clúster multi-GPU: desplegar el modelo con `llama-server` y `--mmproj` para atender consultas texto-imagen sobre diez GPUs de 32 GB, usando `-sm layer` que ocupa unos 288 GiB de pesos.
- Asistente conversacional de contexto largo: usar `-c 32768` con `-fa 1` y decodificación especulativa DSpark para reducir latencia en generación de respuestas largas.
- Análisis de documentos con imágenes: pasar capturas o fotografías a `llama-mtmd-cli` con `--image` para extraer información combinando el encoder de visión y el modelo de lenguaje.
- Servicio de chat con razonamiento separado: aprovechar el campo `reasoning_content` para separar la traza de razonamiento de la respuesta final en aplicaciones de cliente.
- Evaluación de modelos frontera en hardware AMD/ROCm o NVIDIA/CUDA: usar las imágenes Docker de mx-llama.cpp para reproducir inferencia multi-GPU con paralelismo de tensores.
- Investigación en decodificación especulativa: comparar DSpark y DFly2 como drafters sobre los mismos ficheros principales para medir aceleración y tasa de aceptación.
- Despliegue con almacenamiento rápido: mantener los shards de tablas Engram en disco NVMe para acelerar el procesamiento de prompts largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 288 GiB de pesos en diez tarjetas con `-sm layer`; 305 GiB con `-sm tensor -tps 2`.
- GPU recomendadas: diez GPU de 32 GB (el ejemplo usa MI50 sobre PCIe); se mencionan imágenes precompiladas para AMD/ROCm y NVIDIA/CUDA.
- Cabe en consumer GPU: no, el tamaño del modelo (748,5 mil millones de parámetros y 375,8 GiB en shards principales) excede la VRAM de tarjetas de consumo.
- Opciones de despliegue: mx-llama.cpp (`llama-server`, `llama-mtmd-cli`), llmx, imágenes Docker en `mxxm/mx-llama.cpp`.
- Almacenamiento: los shards 00009 y 00011 (tablas Engram, ~97 GiB) se leen de disco durante el procesamiento del prompt, por lo que conviene almacenamiento rápido.
- Latencia: con imágenes y DSpark a `-c 32768` en diez tarjetas de 32 GB se requiere `--no-mmproj-offload`; el encoder se ejecuta en CPU con 10 a 20 segundos por imagen.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GGUF (esta ficha) | ~748,5 mil millones | no disponible | MIT | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | MIT | checkpoint original en Hugging Face |
| DeepSeek-V4.1-Flash (versión previa) | no disponible | no disponible | MIT | rama `v4.1-flash-previous` |

## Limitaciones y advertencias

- El modelo requiere builds recientes de mx-llama.cpp: desde el 17 de noviembre de 2026 los ficheros principales incluyen 40 tensores de sesgo de enrutamiento de imagen; builds anteriores fallan al cargar con error de recuento de tensores.
- La entrada de imagen necesita un build actual de mx-llama.cpp con soporte de imagen para DeepSeek-V4.1.
- El sidecar DSpark no es un modelo independiente y no puede generar por sí solo.
- Los ficheros DFly2 no se pueden cargar hasta que el soporte en mx-llama.cpp y llmx esté implementado.
- Con imágenes y DSpark a `-c 32768` en diez tarjetas de 32 GB, el drafter, el encoder de visión y los buffers de imagen no caben juntos en la primera tarjeta; el encoder pasa a CPU con 10-20 s por imagen.
- Los shards de tablas Engram se leen de disco de forma aleatoria durante el procesamiento del prompt, lo que puede limitar el rendimiento si el almacenamiento no es rápido.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Licencia MIT: permite uso comercial con atribución, según los términos del fichero LICENSE incluido (Copyright (c) 2023 DeepSeek).
- El modelo base no ha sido reentrenado ni ajustado; la cuantización solo altera el formato de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mxxm-t/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Rama de versión previa: https://huggingface.co/mxxm-t/DeepSeek-V4.1-Flash-1017-GGUF/tree/v4.1-flash-previous
- Fork mx-llama.cpp: https://github.com/mxxm-t/mx-llama.cpp
- Imágenes Docker: https://hub.docker.com/r/mxxm/mx-llama.cpp
- Runtime llmx: https://github.com/mxxm-t/llmx
- Drafter DFly2 (GGUF): https://huggingface.co/mxxm-t/DeepSeek-V4.1-Flash-DFly2-GGUF
- Drafter DFly2 (base): https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
