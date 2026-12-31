# Hypoxanthine/Qwen3.8-27B-Chiral-GGUF

## Resumen

Qwen3.8-27B-Chiral-GGUF es una colección de pesos GGUF pre-cuantizados en el formato propietario Chiral para el modelo base Qwen/Qwen3.8-27B, un transformer híbrido denso de 27,3 mil millones de parámetros que alterna capas Gated DeltaNet (atención lineal) con capas de atención completa. La publicación corre a cargo del usuario Hypoxanthine, autor también del formato Chiral, del paper asociado (arXiv:2612.42837) y del fork llama.cpp-chiral necesario para ejecutar estos pesos.

El problema que resuelve es el de desplegar un modelo de 27B en una única GPU de consumo: el formato Chiral reduce los pesos a entre 12,10 y 15,61 GiB, frente a los 27,05 GiB del ancla Q8_0, manteniendo una perplejidad en WikiText-2 estadísticamente indistinguible del Q8_0 en las variantes de 4,5 bits y con velocidades de generación superiores (84,77-96,80 tok/s en una RTX 5090). Es relevante porque habilita inferencia local de un modelo de esta escala con contextos de hasta 128K en GPUs de 16, 24 y 32 GB, algo que los formatos estándar de llama.cpp no permiten sin recurrir a cuantizaciones más agresivas.

El modelo es multimodal (pipeline image-text-to-text), aunque los archivos publicados cubren únicamente el backbone de texto y requieren emparejarse con un fichero `mmproj` externo para entradas de imagen y vídeo. La licencia es Apache 2.0 y la fecha de publicación es el 31 de diciembre de 2026, sin descargas ni likes registrados en el momento de la ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso: 3 capas Gated DeltaNet (atención lineal) por cada 1 capa de atención completa |
| Parametros totales | 27,3 mil millones (27,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K verificados en los benchmarks de buffers CUDA0; `n_ctx_train = 262.144` |
| Tipos de cuantizacion | Chiral-3.5 (`CHIRAL_35`), Chiral-4.5 (`CHIRAL_45`), Chiral-4.5 M (`CHIRAL_45_M`, con `Q6_K` en capas de borde/periódicas); KV cache `chiral_35`; se comparan contra `Q8_0`, `Q4_K_M` e `IQ3_S` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere el fork `llama.cpp-chiral`; no compatible con llama.cpp upstream) |

## Arquitectura y entrenamiento

El backbone es un transformer híbrido denso de 27,3B parámetros que alterna tres capas de Gated DeltaNet —un mecanismo de atención lineal recurrente— con una capa de atención completa. Esta proporción 3:1 explica el crecimiento compacto del KV cache: en el preset medido con `chiral_35` y flash attention activada, 8K de contexto ocupa 112 MiB de KV, 32K ocupa 448 MiB y 128K ocupa 1.792 MiB, además de un estado recurrente fijo de 149,62 MiB.

Los pesos cuantizados se generaron a partir de los shards BF16 originales (50,90 GiB en total) mediante el formato Chiral, descrito en el paper "Chiral: A 3.5-Bit Mirrored-Coset Format and Microarchitecture for Low-Bit LLM Inference" (arXiv:2612.42837). Todas las variantes se cuantizan con la misma matriz de importancia multi-dominio de 100 chunks (`c=2048`, `--parse-special`) y sin post-refinado offline. La variante Chiral-4.5 M añade una política que aplica `Q6_K` a las capas de borde y periódicas. No se proporcionan datos sobre el corpus de entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el backbone de texto cubierto por los pesos publicados.
- Capacidad multimodal declarada (pipeline `image-text-to-text`), pero requiere un fichero `mmproj` compatible de `unsloth/Qwen3.8-27B-GGUF` para procesar imagen y vídeo; los GGUF publicados no incluyen la proyección multimodal.
- Contexto largo de hasta 128K con buffers verificados en una sola tarjeta.
- Soporte de plantillas de chat vía `--jinja` en `llama-server`, lo que habilita tool calling y function calling cuando el modelo base lo soporta (no se detalla explícitamente en la información disponible).
- Ejecución en `llama-server` y `llama-cli` del fork `llama.cpp-chiral`, con soporte CUDA y flash attention cuantizada.
- Idiomas soportados no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo de 16 GB: la variante Chiral-3.5 ocupa 11,76 GiB de buffers CUDA0 a 8K de contexto y 12,11 GiB a 32K, por lo que cabe en una tarjeta de 16 GB y permite trabajar con un modelo de 27B sin descargar capas a CPU.
- Asistentes con contexto largo en una sola tarjeta: con Chiral-3.5 y KV `chiral_35`, 128K de contexto consumen 13,52 GiB totales de buffers CUDA0, lo que hace viable el análisis de documentos extensos o conversaciones multi-turno muy largas en hardware de consumo.
- Despliegue en servidores de 24 GB o 32 GB: Chiral-4.5 M (15,61 GiB) y Chiral-4.5 (14,65 GiB) igualan la perplejidad del ancla Q8_0 dentro de la incertidumbre, siendo adecuados para tareas sensibles a la calidad como generación de código o resúmenes técnicos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye la imatrix multi-dominio (`26,08 MiB`) y los checksums, lo que permite reproducir exactamente el pipeline de cuantización y comparar Chiral frente a `Q4_K_M`, `IQ3_S` y `Q8_0` bajo las mismas condiciones.
- Prototipado de pipelines multimodales: emparejando estos pesos con un `mmproj` de `unsloth/Qwen3.8-27B-GGUF` se puede montar un servidor local imagen-texto con `llama-server --jinja` para clasificación de imágenes o descripción de documentos escaneados.
- Benchmarking de kernels CUDA en investigación: el fork `llama.cpp-chiral` expone los kernels `CHIRAL_35`/`CHIRAL_45` y las opciones de compilación (`GGML_CUDA_FA_QUANTS`) necesarias para medir throughput (`pp512`, `tg128`) y perplejidad con `llama-perplexity` y `llama-bench`.

## Benchmarks y rendimiento

Resultados verificados en una única RTX 5090 (`sm_120`) con los mismos flags (`llama-perplexity -c 2048 -b 512 -ub 512 -fa on -ngl 99 -t 32`, 145 chunks; `llama-bench -p 512 -n 128 -fa 1 -ngl 99 -r 3`):

| Modelo | Tamano (GiB) | WT2 PPL (145c) | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|
| `Q8_0` (ancla de referencia) | 27,05 | 6,3541 ± 0,04056 | 4777,70 ± 73,69 | 56,16 ± 0,05 |
| `Chiral-4.5 M` | 15,61 | 6,3409 ± 0,04036 | 3031,28 ± 68,41 | 84,77 ± 0,20 |
| `Chiral-4.5` | 14,65 | 6,3411 ± 0,04026 | 2948,32 ± 20,82 | 87,63 ± 0,17 |
| `Q4_K_M` | 15,66 | 6,2980 ± 0,03985 | 4378,15 ± 37,71 | 88,64 ± 0,05 |
| `Chiral-3.5` | 12,10 | 6,5578 ± 0,04253 | 2870,85 ± 22,36 | 96,80 ± 0,31 |
| `IQ3_S` | 11,74 | 6,5500 ± 0,04097 | 4458,75 ± 101,34 | 101,57 ± 0,33 |

Footprint de buffers CUDA0 medido con `Chiral-KV-3.5` (`-fa on -ctk chiral_35 -ctv chiral_35`):

| Modelo | Contexto | Modelo CUDA0 | KV (`chiral_35`) | Rotation | Estado recurrente | Compute | Total CUDA0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Chiral-3.5` | 8K | 11.668,63 MiB | 112,00 MiB | 4,25 MiB | 149,62 MiB | 110,18 MiB | 11,76 GiB |
| `Chiral-3.5` | 32K | 11.668,63 MiB | 448,00 MiB | 4,25 MiB | 149,62 MiB | 134,18 MiB | 12,11 GiB |
| `Chiral-3.5` | 128K | 11.668,63 MiB | 1.792,00 MiB | 4,25 MiB | 149,62 MiB | 230,18 MiB | 13,52 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,76 GiB (Chiral-3.5 a 8K), 12,11 GiB (Chiral-3.5 a 32K), 13,52 GiB (Chiral-3.5 a 128K), 15,40 GiB (Chiral-4.5 M a 32K con KV `chiral_35`), todos como buffers CUDA0 totales.
- GPU recomendadas: RTX 5090 (`sm_120`, usada en los benchmarks) y RTX 4090 (`sm_89`, incluida en los ejemplos de compilación CMake); aptas tarjetas de 16, 24 y 32 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con la variante Chiral-3.5 (11,76-13,52 GiB según contexto) y en tarjetas de 24/32 GB con Chiral-4.5 o Chiral-4.5 M.
- Opciones de despliegue: `llama-server` y `llama-cli` del fork `llama.cpp-chiral` con `-ngl 99 -np 1 -fa on -ctk chiral_35 -ctv chiral_35 --jinja`. No es compatible con llama.cpp upstream, vLLM, TGI, Ollama ni llama.cpp estándar.
- Latencia y throughput estimados: `pp512` de 2870,85 tok/s (Chiral-3.5) a 3031,28 tok/s (Chiral-4.5 M); `tg128` de 84,77 tok/s (Chiral-4.5 M) a 96,80 tok/s (Chiral-3.5) en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WT2 PPL (145c) | tg128 (tok/s) | Tamano (GiB) | Licencia | Formato |
|---|---|---:|---:|---:|---:|---|---|
| Qwen3.8-27B-Chiral-3.5 | 27,3B | 128K verificados | 6,5578 ± 0,04253 | 96,80 | 12,10 | Apache 2.0 | GGUF Chiral (fork) |
| Qwen3.8-27B-Chiral-4.5 M | 27,3B | 128K verificados | 6,3409 ± 0,04036 | 84,77 | 15,61 | Apache 2.0 | GGUF Chiral (fork) |
| Qwen3.8-27B Q8_0 | 27,3B | 128K verificados | 6,3541 ± 0,04056 | 56,16 | 27,05 | Apache 2.0 | GGUF estándar |
| Qwen3.8-27B Q4_K_M | 27,3B | 128K verificados | 6,2980 ± 0,03985 | 88,64 | 15,66 | Apache 2.0 | GGUF estándar |
| Qwen3.8-27B IQ3_S | 27,3B | 128K verificados | 6,5500 ± 0,04097 | 101,57 | 11,74 | Apache 2.0 | GGUF estándar |

Las alternativas son cuantizaciones del mismo modelo base, no modelos distintos. En rendimiento de generación, Chiral-4.5 M y Chiral-4.5 superan al Q8_0 en más de un 50 % con un tamaño de fichero casi la mitad, mientras que Q4_K_M e IQ3_S mantienen ventaja en `pp512` (procesamiento de prompt). IQ3_S presenta mejor perplejidad que Chiral-3.5 con un tamaño ligeramente inferior.

## Limitaciones y advertencias

- Los pesos no funcionan con llama.cpp upstream: requieren compilar el fork `llama.cpp-chiral` con los kernels `CHIRAL_35`, `CHIRAL_45`, `CHIRAL_45_M` y `chiral_35` (flag `-DGGML_CUDA_FA_QUANTS="q4_0-q4_0;q8_0-q8_0;f16-f16;chiral_35-chiral_35"`). Esta dependencia limita la portabilidad y aumenta el coste de mantenimiento.
- Los archivos cubren solo el backbone de texto. Para entradas de imagen o vídeo hay que emparejarlos con un `mmproj` compatible de `unsloth/Qwen3.8-27B-GGUF`; sin él, las capacidades multimodales declaradas no están disponibles.
- No hay datos publicados sobre sesgos, idiomas soportados ni calidad fuera de WikiText-2.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 27,3B con cuantización de 3,5 bits en la variante Chiral-3.5, la pérdida de perplejidad frente a `Q4_K_M` (6,5578 frente a 6,2980) puede traducirse en degradación en tareas de razonamiento, código o matemáticas no medidas en esta ficha.
- Chiral-3.5 cae en perplejidad por debajo de IQ3_S y de Q4_K_M; usarlo solo cuando la restricción de memoria de 16 GB sea determinante.
- Los benchmarks se han medido únicamente en una RTX 5090; el rendimiento en RTX 4090 u otras arquitecturas no está verificado y depende de la compilación por arquitectura CUDA.
- La licencia Apache 2.0 del author no exime de cumplir las condiciones de licencia del modelo base Qwen/Qwen3.8-27B, que deben verificarse por separado antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha y fue creado el mismo día; no existe validación comunitaria de los artefactos publicados.
- El formato Chiral está definido en un paper (arXiv:2612.42837) y una implementación de un solo autor; su soporte futuro y compatibilidad no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Hypoxanthine/Qwen3.8-27B-Chiral-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper Chiral: https://arxiv.org/abs/2612.42837
- Código y especificación del formato Chiral: https://github.com/HypoxanthineOvO/Chiral
- Fork llama.cpp-chiral: https://github.com/HypoxanthineOvO/llama.cpp-chiral
- GGUF alternativo con `mmproj`: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
