# Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF

## Resumen

`Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF` es un conjunto de checkpoints GGUF pre-cuantizados del modelo Gemma 4 12B Instruct QAT de Google, distribuidos bajo el repositorio base `unsloth/gemma-4-12B-it-qat-GGUF`. El autor aplica una familia propia de cuantización de bloques micro (QK = 256, estructura 2x SoA y alineación de 2 bytes) con cuatro niveles: Q3_8, Q3_16, Q2_8 y Q2_16, empleando la matriz de importancia `imatrix_unsloth.gguf_file`.

El objetivo es permitir la ejecución de un modelo de 11.907.350.576 parámetros en GPUs de consumo con 8 GB de VRAM (por ejemplo, RTX 4060 Laptop) sin degradar la perplejidad de forma catastrófica. Es relevante porque los formatos IQ estándar de `llama.cpp` (IQ3_S, IQ2_M, IQ2_S) colapsan a valores de perplejidad de 10¹⁰–10¹¹ sobre los pesos QAT Q4_0 de Google, mientras que esta familia Q3_8/Q2_8 se mantiene estable con y sin imatrix.

La inferencia requiere un fork específico de `llama.cpp` (`Gavin0725/llama.cpp-q3_8`), ya que upstream `llama.cpp` todavía no soporta estos tipos de tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no detallada en la informacion disponible) |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_8 (3,5625 bpw), Q3_16 (3,3125 bpw), Q2_8 (2,5625 bpw), Q2_16 (2,3125 bpw); referencia Q3_K_M |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B Instruct con cuantización consciente del entrenamiento (QAT), según se indica en la model card, con pesos originales Q4_0 procedentes de `unsloth/gemma-4-12B-it-qat-GGUF`. No se proporcionan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta publicación no está en el modelo base, sino en el esquema de cuantización posterior: una familia de cuatro formatos con bloques micro de QK = 256, diseño 2x SoA y alineación 2 bytes, que el autor denomina cuantización de libro de códigos especular asimétrica sin sesgo. Los pesos QAT Q4_0 son especialmente sensibles a la cuantización agresiva: la model card reporta que los formatos IQ estándar de `llama.cpp` (IQ3_S, IQ2_M, IQ2_S) colapsan a perplejidades de 10¹⁰–10¹¹ con 0,00% de coincidencia Top-1, mientras que los cuatro formatos aquí presentados permanecen estables con y sin imatrix.

## Capacidades

- Generación de texto conversacional (el tag del repo incluye `conversational`).
- Instrucciones (sufijo `it` en el modelo base).
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible en la información proporcionada.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Cuantización QAT de base, lo que en principio reduce la pérdida de precisión frente a cuantizar un modelo post-entrenamiento.

## Casos de uso

- Despliegue en portátiles con GPU de consumo: los ficheros Q3_8 (5,42 GiB) y Q2_16 (3,87 GiB) caben en una RTX 4060 Laptop de 8 GB y ofrecen 32,48–39,37 t/s de decodificación, lo que permite asistentes conversacionales locales con latencia interactiva.
- Evaluación de pipelines de cuantización: el repositorio incluye métricas de PPL, KLD medio, KLD al 99% y coincidencia Top-1 frente a una referencia Q4_K_XL, útil para comparar esquemas de cuantización en modelos QAT.
- Sistemas de chat de baja huella: los formatos Q2_8 (4,14 GiB) y Q2_16 (3,87 GiB) reducen el espacio en disco y la VRAM necesaria para entornos con almacenamiento o memoria limitados, siempre que se acepte el aumento de PPL (45,95 y 52,87 respectivamente frente a 20,53 de la referencia Q4_K_XL).
- Pruebas de integración en CI de motores de inferencia: el fork `llama.cpp-q3_8` y las instrucciones de compilación con CMake y CUDA native permiten automatizar la carga y ejecución de estos GGUF en runners con GPU.
- Generación de texto en servidores sin GPU: al ser GGUF, el modelo puede ejecutarse en CPU con el fork; el autor menciona un PR de upstream orientado a CPU (`PR #35964`), por lo que se puede usar como banco de pruebas en entornos sin aceleración.
- Investigación sobre formatos de compresión de modelos: la familia Q3_8/Q3_16/Q2_8/Q2_16 y sus métricas KLD documentadas sirven como referencia para estudiar el impacto de cuantizaciones sub-4 bits sobre modelos con QAT.

## Benchmarks y rendimiento

Evaluación sobre WikiText-2 con plantilla de chat alineada (30c) en una RTX 4060 de 8 GB. Referencia base: `gemma-4-12B-it-qat-UD-Q4_K_XL.gguf` (6,26 GiB, 329/329 Q4_0, PPL 20,53 ± 0,94).

| Fichero | Formato | Tamano | PPL 30c | KLD medio vs base | KLD 99% | Top-1 igual | pp512 / tg128 (CUDA) |
|---|---|---:|---:|---:|---:|---:|---:|
| `gemma-4-12B-it-qat-Q3_8.gguf` | Q3_8 (3,5625 bpw) | 5,42 GiB | 22,69 | 0,2617 | 2,402 | 80,28% | 1185,8 / 32,48 t/s |
| `gemma-4-12B-it-qat-Q3_16.gguf` | Q3_16 (3,3125 bpw) | 5,02 GiB | 25,31 | 0,3640 | 3,086 | 77,03% | 1191,8 / 34,66 t/s |
| `gemma-4-12B-it-qat-Q2_8.gguf` | Q2_8 (2,5625 bpw) | 4,14 GiB | 45,95 | 1,0913 | 7,399 | 59,62% | 1260,3 / 37,02 t/s |
| `gemma-4-12B-it-qat-Q2_16.gguf` | Q2_16 (2,3125 bpw) | 3,87 GiB | 52,87 | 1,2453 | 7,271 | 57,20% | 1307,2 / 39,37 t/s |
| (referencia) Q3_K_M | Q3_K_M | 5,67 GiB | 22,21 | 0,2365 | 2,209 | 82,05% | 1109,5 / 29,88 t/s |
| (referencia) IQ3_S / IQ2_M / IQ2_S | IQ upstream | 3,80–5,15 GiB | 10⁹–10¹¹ (colapso) | 20,4–25,3 | — | 0,00% | 1155–1169 / 28,0–32,8 t/s |

Comparado con el modelo no-QAT, la model card indica que Q2_16 reduce la PPL en -22,07 y el KLD medio en un -32,7% (de 74,94 a 52,87 y de 1,8517 a 1,2453).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,8 GB en total, pero cada fichero individual pesa entre 3,87 GiB (Q2_16) y 5,42 GiB (Q3_8), más la memoria de contexto y buffers de KV.
- GPU recomendadas: RTX 4060 (8 GB) es la plataforma de referencia del autor; cualquier GPU NVIDIA con 8 GB o más debería poder con los formatos Q2 y Q3_8.
- ¿Cabe en GPU de consumo? Sí: los cuatro formatos principales caben en GPUs consumer de 8 GB según las pruebas del autor.
- Opciones de despliegue: `llama.cpp` mediante el fork `Gavin0725/llama.cpp-q3_8` (con `-ngl 99 -cnv`), compilado con CMake y `-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=native -DGGML_NATIVE=ON`. Upstream `llama.cpp`, Ollama, vLLM o TGI no pueden cargar Q3_8/Q3_16/Q2_8/Q2_16 según la model card.
- Latencia y throughput: en RTX 4060 CUDA, pp512 entre 1185,8 y 1307,2 t/s y tg128 entre 32,48 y 39,37 t/s según el formato; el valor más alto corresponde a Q2_16.

## Comparativa con modelos similares

| Modelo / formato | Parametros | Tamano | Contexto | Licencia | Rendimiento PPL (30c) | Disponibilidad |
|---|---|---:|---|---|---:|---|
| `Q3_8` (este repo) | 11,9 B | 5,42 GiB | no disponible | Gemma | 22,69 | Hugging Face + fork llama.cpp |
| `Q3_16` (este repo) | 11,9 B | 5,02 GiB | no disponible | Gemma | 25,31 | Hugging Face + fork llama.cpp |
| `Q2_8` (este repo) | 11,9 B | 4,14 GiB | no disponible | Gemma | 45,95 | Hugging Face + fork llama.cpp |
| `Q2_16` (este repo) | 11,9 B | 3,87 GiB | no disponible | Gemma | 52,87 | Hugging Face + fork llama.cpp |
| `Q3_K_M` (upstream) | 11,9 B | 5,67 GiB | no disponible | Gemma | 22,21 | Hugging Face + llama.cpp estandar |
| `Q4_K_XL` (UD, referencia) | 11,9 B | 6,26 GiB | no disponible | Gemma | 20,53 | Hugging Face + llama.cpp estandar |
| `IQ3_S` / `IQ2_M` / `IQ2_S` | 11,9 B | 3,80–5,15 GiB | no disponible | Gemma | 10⁹–10¹¹ (colapso) | Hugging Face + llama.cpp estandar |

## Limitaciones y advertencias

- Requiere un fork específico de `llama.cpp` (`Gavin0725/llama.cpp-q3_8`); estos GGUFs no cargan en `llama.cpp` estándar, Ollama, vLLM ni TGI.
- Rendimiento degradado: incluso Q3_8 (PPL 22,69) está por debajo de la referencia Q4_K_XL (20,53) y Q2_8/Q2_16 elevan la PPL a 45,95–52,87, con Top-1 igual de 57–60% frente a 77–80% de Q3_16/Q3_8.
- En la model card se señala que los formatos IQ estándar colapsan sobre este checkpoint QAT; conviene verificar la salida con prompts reales antes de desplegar en producción.
- Licencia Gemma: no se detallan en la información disponible las restricciones concretas de uso comercial; hay que consultar los términos de la licencia Gemma.
- Idiomas soportados y longitud de contexto no están documentados en la ficha del repo.
- Riesgo de alucinación no cuantificado en la información proporcionada; la degradación de PPL en Q2_8/Q2_16 sugiere mayor probabilidad de errores que en cuantizaciones de 4 bits.
- Los benchmarks se han medido con una RTX 4060 Laptop y 30c WikiText-2 con plantilla de chat alineada; los resultados no son extrapolables a otras arquitecturas GPU ni configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-4-12B-it-qat-GGUF
- Fork llama.cpp: https://github.com/Gavin0725/llama.cpp-q3_8
- Informe de benchmarks: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
- RFC/discusión upstream: https://github.com/ggml-org/llama.cpp/discussions/35883
- PR upstream: https://github.com/ggml-org/llama.cpp/pull/35964
- Otro modelo del mismo autor (LFM2.5-230M): https://huggingface.co/Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF
- Otro modelo del mismo autor (Qwen3.5-9B): https://huggingface.co/Gavin-chen/Qwen3.5-9B-Q3_8-Q2_8-GGUF
