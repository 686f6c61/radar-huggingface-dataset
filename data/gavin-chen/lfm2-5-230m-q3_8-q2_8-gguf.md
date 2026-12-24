# Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF

## Resumen

Repositorio de ejemplo con dos cuantizaciones GGUF del modelo LFM2.5-230M (229.693.184 parámetros), un modelo conversacional ultra-pequeño. Lo relevante no es el modelo base, sino los nuevos formatos de cuantización Q3_8 (3,5625 bpw, 114 B/256 w) y Q2_8 (2,5625 bpw, 82 B/256 w), descritos como mirror-codebook asimétrico de sesgo cero. Los pesos proceden de una cuantización nativa desde F16 con `llama-quantize --imatrix`.

El autor, Gavin-chen, publica este repositorio como muestra para acompañar su fork `Gavin0725/llama.cpp-q3_8`, que implementa los tipos `ggml_type` 44 y 45 (`llama_ftype` 43 y 44). El interés reside en que, a bpw comparable, Q3_8 supera a IQ3_S y Q3_K_S, y Q2_8 supera a IQ2_S en PPL, KLD, coincidencia Top-1 y throughput CUDA sobre una GPU consumer como la RTX 4060 Laptop.

El repositorio ocupa 0,2 GB y contiene dos ficheros: `LFM2.5-230M-Q3_8.gguf` (124,01 MiB) y `LFM2.5-230M-Q2_8.gguf` (96,14 MiB). El modelo base es un conversacional de 230M parámetros pensado para entornos con recursos muy limitados; la model card no detalla arquitectura, contexto ni licencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 (no detallada en la model card; tag "conversational") |
| Parametros totales | 229.693.184 (230M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_8 (3,5625 bpw) y Q2_8 (2,5625 bpw); referencia de comparacion: F16, Q4_0, Q3_K_M, Q3_K_S, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); `ggml_type` 44 = Q3_8, 45 = Q2_8 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base LFM2.5-230M ni su entrenamiento (tokens, composición del dataset o uso de RLHF/DPO). Lo único que sí detalla es la cuantización: ambos ficheros se generan desde pesos nativos F16 con `llama-quantize --imatrix` y protección de precisión mixta por defecto. Los formatos Q3_8 y Q2_8 se describen como cuantización asimétrica de mirror-codebook con sesgo cero, con 114 B/256 w y 82 B/256 w respectivamente.

El autor publica además comparaciones con protección Unsloth (UD-Q3_K_XL y UD-IQ2_M) replicando mapas por tensor, y resultados en un modelo mayor (Qwen3.5-9B) para demostrar que la ventaja de Q3_8/Q2_8 crece con el tamaño. No hay información sobre innovaciones en el modelo base (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional (tag "conversational").
- Compatible con endpoints de la API de llama.cpp (`endpoints_compatible`).
- Ejecución en llama.cpp con kernels CUDA y `--ngl 99` para descarga completa en GPU.
- Soporte de cuantización selectiva por tensor mediante `--imatrix` (protección por capas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Idiomas y funciones especiales no disponibles en la información proporcionada.

## Casos de uso

- Prototipado de nuevos formatos de cuantización: usar los ficheros Q3_8 y Q2_8 como referencia reproducible para validar el fork `llama.cpp-q3_8` en local antes de cuantizar modelos mayores.
- Evaluación de calidad PPL/KLD: replicar el pipeline `llama-quantize --imatrix` y comparar frente a IQ3_S, Q3_K_S e IQ2_S en WikiText-2 como informe de referencia.
- Despliegue en GPU consumer: servir el modelo en una RTX 4060 Laptop a 762 t/s (Q3_8) o 864 t/s (Q2_8) en generación, tal como publica el autor en llama-bench.
- Integración en un pipeline llama.cpp compatible con la API de endpoints: cargar los GGUF en un servidor llama.cpp y consumirlos vía HTTP.
- Benchmark de throughput en CUDA: usar `llama-bench -ngl 99 -p 512 -n 128` para medir pp512/tg128 y comparar variantes de cuantización.
- Educación y experimentación sobre códigos asimétricos de mirror-codebook: analizar el tamaño (124 MiB / 96 MiB) y la calidad resultante frente a formatos IQ de llama.cpp.
- Interfaz CLI conversacional mínima mediante `llama-cli -ngl 99 -m ...` para pruebas puntuales de prompts cortos.

## Benchmarks y rendimiento

Datos publicados en la model card (WikiText-2 full, KLD sobre 100 chunks, RTX 4060 Laptop, CUDA 12.4):

| Formato | Tamano | PPL | Mean KLD vs F16 | Same Top-1 | pp512 / tg128 (t/s) |
|---|---:|---:|---:|---:|---:|
| F16 | 440,49 MiB | 37,13 | 0,0000 | 100,00% | 33.067 / 318,3 |
| Q4_0 | 142,33 MiB | 39,70 | 0,1235 | 79,60% | 50.169 / 773,8 |
| Q3_K_M | 127,56 MiB | 40,42 | 0,2166 | 73,65% | 47.431 / 726,0 |
| Q3_8 (este repo) | 124,01 MiB | 42,07 | 0,2365 | 71,72% | 49.322 / 762,3 |
| IQ3_S | 121,59 MiB | 42,55 | 0,2690 | 71,38% | 43.120 / 648,1 |
| Q3_K_S | 121,59 MiB | 46,07 | 0,3621 | 67,21% | 48.585 / 763,6 |
| IQ3_XXS | 105,54 MiB | 70,12 | 0,5275 | 61,20% | no disponible |
| IQ2_M | 97,40 MiB | 81,72 | 0,8228 | 52,30% | 50.347 / 727,2 |
| Q2_8 (este repo) | 96,14 MiB | 123,25 | 1,2424 | 44,67% | 51.123 / 864,2 |
| IQ2_S | 92,91 MiB | 149,88 | 1,3182 | 41,73% | 48.934 / 748,7 |

Comparación con protección Unsloth (per-tensor maps replicados desde F16 + `imatrix_unsloth.gguf_file`):

| Estrategia | Tamano | PPL | Mean KLD | Same Top-1 |
|---|---:|---:|---:|---:|
| UD-Q3_K_XL oficial | 133,22 MiB | 40,76 | 0,1607 | 76,54% |
| Q3_8 con protección UD-Q3_K_XL | 134,45 MiB | 39,11 | 0,1289 | 78,34% |
| Q3_8 sin IQ con protección UD-Q3_K_XL | 134,64 MiB | 38,66 | 0,1231 | 78,80% |
| UD-IQ2_M oficial | 100,57 MiB | 73,07 | 0,7153 | 55,36% |
| Q2_8 con protección UD-IQ2_M | 100,61 MiB | 95,34 | 0,8728 | 51,89% |
| Q2_8 + Q3_8 protección UD-IQ2_M | 102,83 MiB | 79,71 | 0,7693 | 54,50% |

Referencia a mayor escala publicada por el autor: en Qwen3.5-9B, Q3_8 alcanza Mean KLD 0,0666 frente a Q3_K 0,1250 e IQ3_S 0,0740; Q2_8 alcanza 0,3060 frente a IQ2_S 0,3834. No constan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 124 MiB para Q3_8 y 96 MiB para Q2_8, más overhead de contexto (dependiente del runtime; no documentado).
- GPU recomendada: RTX 4060 Laptop (sm_89) como referencia del autor; cualquier GPU con soporte CUDA 12.x sirve dada la escasa huella.
- Cabe en GPU consumer de forma holgada, incluso en iGPU con soporte CUDA/Metal/Vulkan; también en CPU.
- Opciones de despliegue: `llama.cpp` desde el fork `Gavin0725/llama.cpp-q3_8` (tipos nuevos 44 y 45, no disponibles en llama.cpp upstream), compilado con `-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=native -DGGML_NATIVE=ON`. vLLM, Ollama y TGI no están soportados con estos tipos sin soporte previo del formato.
- Rendimiento en RTX 4060 Laptop: Q3_8 49.322 t/s pp512 y 762,3 t/s tg128; Q2_8 51.123 t/s pp512 y 864,2 t/s tg128.
- Latencia: no disponible más allá de los t/s reportados.

## Comparativa con modelos similares

| Modelo / formato | Parametros | Tamano | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LFM2.5-230M Q3_8 (este repo) | 230M | 124,01 MiB | no disponible | no disponible | HF `Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF` |
| LFM2.5-230M Q2_8 (este repo) | 230M | 96,14 MiB | no disponible | no disponible | HF, mismo repo |
| LFM2.5-230M IQ3_S (referencia) | 230M | 121,59 MiB | no disponible | no disponible | conversión estándar llama.cpp |
| LFM2.5-230M UD-Q3_K_XL (referencia) | 230M | 133,22 MiB | no disponible | no disponible | conversión Unsloth Dynamic |

## Limitaciones y advertencias

- Los formatos Q3_8 y Q2_8 no están en llama.cpp upstream; requieren el fork `Gavin0725/llama.cpp-q3_8`. Otros runtimes (llama.cpp oficial, Ollama, vLLM, TGI) no pueden cargar los GGUF tal cual.
- El modelo base tiene 230M parámetros: a este tamaño todos los formatos de 2 bits incurren en KLD muy alto (Q2_8 Mean KLD 1,2424 vs F16); Q2_8 puede ser inservible para tareas sensibles a la precisión.
- La ventaja de Q3_8/Q2_8 sobre IQ3_S/IQ2_S se documenta en la model card del autor; no hay validación independiente.
- Bajo protección Unsloth UD-IQ2_M, IQ2_S mantiene ventaja en las 48 capas suaves (PPL 73,07–75,55 frente a 79,71–95,34); Q2_8 destaca solo cuando las capas con outliers deben cuantizarse a 2 bits.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni soporte activo.
- Licencia del modelo base no indicada: no se puede confirmar uso comercial.
- No constan idiomas, longitud de contexto ni sesgos conocidos del modelo base en la model card.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF
- Fork de llama.cpp con los tipos nuevos: https://github.com/Gavin0725/llama.cpp-q3_8
- Informe de benchmarks del autor: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
