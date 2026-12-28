# Gavin-chen/gemma-4-E4B-it-Q3_8-Q2_8-GGUF

## Resumen

`Gavin-chen/gemma-4-E4B-it-Q3_8-Q2_8-GGUF` es un repositorio de checkpoints GGUF pre-cuantizados de **Gemma 4 E4B Instruct**, generados por el usuario Gavin-chen a partir del BF16 nativo de `unsloth/gemma-4-E4B-it-GGUF` (14,02 GiB). El autor aplica una familia propia de cuantización en cuatro niveles (`Q3_8`, `Q3_16`, `Q2_8`, `Q2_16`) basada en micro-bloques con códigos espejo asimétricos, `QK = 256` y matriz de importancia (`imatrix`) de Unsloth, sin dependencias de kernels `IQ`.

El interés del repositorio no reside en el modelo base, sino en el formato experimental: requiere un fork específico de `llama.cpp` (`Gavin0725/llama.cpp-q3_8`) para cargar los tensores, porque el upstream todavía no ha integrado el tipo de tensor. Los metadatos del Hub reportan 7.518.069.290 parámetros totales y un tamaño de repositorio de 16,9 GB (suma de las cuatro variantes publicadas).

Es relevante ahora porque propone una alternativa de cuantización agresiva (3,46-4,42 GiB por fichero) con ganancias de throughput medibles frente a los formatos `UD-*` de Unsloth en una RTX 4060 de 8 GB, y porque abre la puerta a discusión en el RFC/PR de `llama.cpp` sobre formatos de bajo ancho de bits. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, con Per-Layer Embeddings); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_8, Q3_16, Q2_8, Q2_16 (micro-bloque asimétrico con `QK = 256`, 2-byte aligned, imatrix de Unsloth) |
| Idiomas soportados | No disponibles en la ficha del Hub; el modelo base es Instruct (Gemma 4) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (variantes `gemma-4-E4B-it-Q3_8.gguf`, `Q3_16`, `Q2_8`, `Q2_16`) |

## Arquitectura y entrenamiento

El checkpoint deriva de **Gemma 4 E4B Instruct**, un transformer de 7,52 mil millones de parámetros con **Per-Layer Embeddings (PLE)**: el modelo base incluye tensores `per_layer_token_embd.weight` (2.205 MiB) y `token_embd.weight` (525 MiB) que dominan el tamaño del fichero. El autor no entrena ningún modelo; únicamente cuantiza el BF16 nativo usando una matriz de importancia (`imatrix_unsloth.gguf_file`) y una familia de tipos GGUF propia en cuatro niveles, con precisión mixta estática y sin kernels `IQ`.

Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO, contexto) no se incluyen en la información proporcionada. Una nota técnica sí queda registrada: con la cuantización por defecto de `llama-quantize`, PLE y embeddings consumen el 60 % del tamaño del fichero y solo quedan 1.548 MiB para los 308 tensores core del transformer, lo que explica que Unsloth `UD-*` puntúe mejor en Top-1 al comprimir PLE/embd y destinar más presupuesto a capas core. La evaluación se realizó sobre 30c Chat-Aligned WikiText-2 con una RTX 4060 de 8 GB, usando `gemma-4-E4B-it-Q6_K.gguf` (6,59 GiB, PPL = 56,95) como referencia.

## Capacidades

- Generación de texto conversacional (variante Instruct).
- Inferencia local en `llama.cpp` mediante el fork `Gavin0725/llama.cpp-q3_8`; los GGUFs no cargan en `llama.cpp` upstream.
- Decodificación con `llama-cli -cnv` (modo conversacional) y parámetros estándar de generación.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: **no disponibles** en la información proporcionada para este checkpoint; el autor solo documenta validación mediante "Smoke Test".
- Multilingüismo: **no disponible**.

## Casos de uso

- **Despliegue local en GPU consumer de 8 GB**: los ficheros Q3_8 (4,42 GiB) y Q3_16 (4,28 GiB) caben en una RTX 4060 de 8 GB con el resto de memoria para overhead de CUDA y contexto, lo que permite servir un modelo de 7,5B en hardware de gama media.
- **Inferencia en servidores con VRAM limitada**: la variante Q2_8 (3,56 GiB) reduce la huella lo suficiente para compartir GPU entre varias instancias o ejecutar en tarjetas de 4-6 GB con cuantización agresiva.
- **Evaluación comparativa de formatos de cuantización**: el repositorio publica métricas de RMS Δp y Same-Top-1 frente a Q6_K, útil para investigadores que quieran reproducir la comparación entre Q3_8/Q3_16/Q2_8/Q2_16 y la familia `UD-*` de Unsloth.
- **Prototipado de pipelines en CPU**: la PR upstream #35964 es "CPU-first" y el autor ha diseñado los tipos sin kernels `IQ`; en escenarios sin GPU puede probarse la ejecución pura en CPU.
- **Tests de regresión de runtime**: el Smoke Test marcado como PASS (excepto Q2_16, que tiene nota aparte) sirve como caso de prueba mínimo para validar el fork de `llama.cpp` tras compilar.
- **Experimentación académica con imatrix**: la combinación de `imatrix` de Unsloth y micro-bloques asimétricos permite estudiar la relación entre presupuesto de bits, calidad (Same-Top-1) y velocidad en modelos de 7,5B.

## Benchmarks y rendimiento

Evaluación frente a `gemma-4-E4B-it-Q6_K.gguf` (6,59 GiB, 30c Chat-Aligned PPL = 56,95) en RTX 4060 8 GB con CUDA.

| Modelo | Tamano | RMS Delta p vs Q6_K | Same Top-1 vs Q6_K | pp512 (t/s) | tg128 (t/s) | Smoke Test |
|---|---:|---:|---:|---:|---:|---|
| gemma-4-E4B-it-Q3_8 | 4,42 GiB | 14,44 % | 77,50 % | 4.114,5 | 66,92 | PASS |
| gemma-4-E4B-it-Q3_16 | 4,28 GiB | 15,91 % | 73,74 % | 4.465,3 | 72,43 | PASS |
| Unsloth UD-Q3_K_XL (referencia) | 4,26 GiB | 11,25 % | 81,83 % | 3.734,5 | 57,61 | — |
| gemma-4-E4B-it-Q2_8 | 3,56 GiB | 24,17 % | 60,01 % | 4.046,6 | 75,54 | PASS |
| Unsloth UD-Q2_K_XL (referencia) | 3,48 GiB | 19,61 % | 68,38 % | 3.729,4 | 63,36 | — |
| gemma-4-E4B-it-Q2_16 | 3,46 GiB | 27,18 % | 55,50 % | 4.502,8 | 64,63 | Nota aparte |
| Unsloth UD-IQ2_M (referencia) | 3,29 GiB | 20,82 % | 65,97 % | 3.393,0 | 59,53 | — |

A igual tamaño (~4,28 GiB frente a ~4,26 GiB), `Q3_16` obtiene +19,6 % en prefill (4.465 frente a 3.734 t/s) y +25,7 % en decode (72,43 frente a 57,61 t/s) respecto a `UD-Q3_K_XL`. En calidad, los formatos del autor quedan por debajo de `UD-*` en Same-Top-1 (77,50 % frente a 81,83 % en Q3_8; 60,01 % frente a 68,38 % en Q2_8), atribuido a la política de no comprimir PLE/embeddings por defecto. Se recomienda, según la card, usar `Q3_8`/`Q3_16`/`Q2_8` o configurar `--target-size`/`--tensor-type` para comprimir PLE y liberar presupuesto hacia las capas core. No se presentan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 3,29-3,56 GiB para Q2_16/Q2_8; 4,26-4,42 GiB para Q3_16/Q3_8; a ello hay que sumar el KV cache y el overhead de CUDA, no cuantificados en la información disponible.
- **GPU probada**: RTX 4060 8 GB, con los cuatro ficheros cargando y ejecutando correctamente (throughput según tabla de benchmarks).
- **GPU recomendadas**: cualquier GPU con entre 6 y 8 GB de VRAM puede alojar estos ficheros; no se aportan datos para A100, H100 o RTX 4090.
- **Consumer GPU**: sí; los cuatro ficheros caben en RTX 4060 de 8 GB. Para tarjetas de 4-6 GB, solo Q2_8/Q2_16 son viables sin offload.
- **Opciones de despliegue**: el fork `Gavin0725/llama.cpp-q3_8` (requerido); el PR upstream #35964 (CPU-first) aún no está fusionado; no se confirma compatibilidad con vLLM, Ollama, TGI ni otros runtimes.
- **Latencia y throughput**: 4.046-4.503 t/s de prefill (pp512) y 64,6-75,5 t/s de decode (tg128) en RTX 4060 8 GB con CUDA.

## Comparativa con modelos similares

| Modelo | Tamano | Same Top-1 vs Q6_K | Throughput (pp512 / tg128) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| gemma-4-E4B-it Q3_8 (este repo) | 4,42 GiB | 77,50 % | 4.114,5 / 66,92 | gemma | Fork llama.cpp-q3_8 |
| gemma-4-E4B-it Q3_16 (este repo) | 4,28 GiB | 73,74 % | 4.465,3 / 72,43 | gemma | Fork llama.cpp-q3_8 |
| Unsloth UD-Q3_K_XL | 4,26 GiB | 81,83 % | 3.734,5 / 57,61 | gemma | llama.cpp / Ollama |
| Unsloth UD-Q2_K_XL | 3,48 GiB | 68,38 % | 3.729,4 / 63,36 | gemma | llama.cpp / Ollama |
| Unsloth UD-IQ2_M | 3,29 GiB | 65,97 % | 3.393,0 / 59,53 | gemma | llama.cpp / Ollama |

Los cuatro formatos del autor comparten base (`unsloth/gemma-4-E4B-it-GGUF`, Gemma 4 E4B Instruct) y licencia `gemma`; la ventaja es de velocidad y la desventaja de calidad (Same-Top-1) frente a la familia `UD-*` de Unsloth. Longitud de contexto no está disponible para ninguna de las variantes en esta información.

## Limitaciones y advertencias

- **Compatibilidad limitada de runtime**: los ficheros `Q3_8`, `Q3_16`, `Q2_8` y `Q2_16` requieren el fork `Gavin0725/llama.cpp-q3_8`. No cargan en `llama.cpp` upstream ni, presumiblemente, en Ollama, LM Studio o vLLM hasta fusión del PR #35964.
- **Calidad degradada**: las pérdidas de Same-Top-1 frente a Q6_K son considerables (22,5 % para Q3_8; 44,5 % para Q2_16), y las variantes Q2_8/Q2_16 quedan por detrás de `UD-Q2_K_XL`/`UD-IQ2_M`. No se recomiendan para tareas sensibles a fidelidad factual.
- **Política por defecto de PLE/embd**: el propio autor advierte que, con los ajustes por defecto, PLE y embeddings consumen el 60 % del fichero, dejando el 308 tensores core con 1.548 MiB; conviene recomprimir PLE o usar `Q3_8`/`Q3_16`/`Q2_8`.
- **Q2_16 marcado con nota**: la card indica "Note below" en el Smoke Test de Q2_16 sin detallar el motivo exacto; no se recomienda para producción sin validación adicional.
- **Riesgo de alucinación y sesgos**: no se aportan evaluaciones específicas del modelo base en la información disponible; aplican los del modelo Gemma 4 E4B Instruct.
- **Idiomas y contexto**: no documentados para este repositorio. Verificar antes de usar en producción multilingüe o con ventanas largas.
- **Licencia Gemma**: uso comercial sujeto a los Gemma Terms of Use; restricciones detalladas no figuran en la información proporcionada.
- **Madurez del formato**: 0 descargas y 0 likes en el momento de la consulta; el RFC/PR de `llama.cpp` sigue abierto y la comunidad no ha validado el formato fuera del entorno del autor.
- **Tamaño del repo**: 16,9 GB en total; las descargas de los cuatro ficheros simultáneamente superan el doble del tamaño de una sola variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gavin-chen/gemma-4-E4B-it-Q3_8-Q2_8-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Fork de `llama.cpp`: https://github.com/Gavin0725/llama.cpp-q3_8
- RFC / discusión upstream: https://github.com/ggml-org/llama.cpp/discussions/35883
- PR upstream CPU-first: https://github.com/ggml-org/llama.cpp/pull/35964
- Informe completo de benchmarks: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
