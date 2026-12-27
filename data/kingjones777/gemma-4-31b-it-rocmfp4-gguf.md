# kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF

## Resumen

Gemma-4-31B-it-ROCmFP4-GGUF es una coleccion de cuantizaciones GGUF del modelo instructivo multimodal Gemma 4 31B de Google, publicada por el usuario kingjones777. El objetivo es ofrecer versiones optimizadas para ejecutarse en el Ryzen AI Max+ 395 con grafica Radeon 8060S y 128 GB de memoria unificada, es decir, la plataforma AMD Strix Halo (gfx1151) bajo ROCm.

El repositorio incluye cuatro variantes de pesos (Q4_0 ROCmFP4 COHERENT, Q6_0 ROCmFPX AGENT y dos Q8_0 ROCmFPX) con tipos de tensor personalizados ROCmFP4 y ROCmFPX, desarrollados especificamente para GPU AMD. Ademas se distribuyen un proyector multimodal BF16 (`mmproj`) y un asistente MTP en Q8_0 para decodificacion especulativa.

Su relevancia radica en que permite ejecutar un modelo denso de aproximadamente 30.700 millones de parametros con capacidades de vision y texto en hardware consumer AMD con memoria unificada, algo poco comun dado que la mayoria de cuantizaciones GGUF estan orientadas a CUDA o CPU. El modelo base es la version instruction-tuned m?id=Gemma 4 31B, con licencia Gemma de Google y arquitectura transformer densa (no MoE segun los metadatos disponibles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: google/gemma-4-31B-it) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (en los ejemplos de servidor se usa -c 4096, -c 10240 y hasta 4K de prompt en benchmarks) |
| Tipos de cuantizacion | ROCmFP4 4-bit (~4,5 bits/peso), ROCmFPX 6-8 bit (6,5-8,25 bits/peso), Q6_K, Q8_0, BF16 para mmproj; metricas de 4,6 a 8,4 bits por peso |
| Idiomas soportados | No disponibles |
| Licencia | Gemma |
| Formato de pesos | GGUF (con tipos de tensor personalizados ROCmFP4 y ROCmFPX) |

Detalle de ficheros y cuantizacion (segun la model card del autor):

| Fichero | Cuantizacion | BPW medio | Tamano |
|---|---:|---:|---:|
| `gemma-4-31B-it-Q4_0_ROCMFP4_COHERENT.gguf` | 4-bit | 4,60 | 16,44 GiB (17,64 GB) |
| `gemma-4-31B-it-Q6_0_ROCMFPX_AGENT.gguf` | Mixto 6/8-bit | 7,45 | 26,63 GiB (28,58 GB) |
| `gemma-4-31B-it-Q8_0_ROCMFPX.gguf` | 8-bit | 8,26 | 29,54 GiB (31,7 GB) |
| `gemma-4-31B-it-Q8_0_ROCMFPX_AGENT.gguf` | 8-bit | 8,40 | 30,04 GiB (32,24 GB) |
| `mmproj-BF16.gguf` (vision) | BF16/FP32 | — | 1,2 GB |
| `mtp-gemma-4-31B-it-Q8_0.gguf` (asistente MTP) | Q8_0 | — | 0,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B instruction-tuned de Google, un transformer denso de aproximadamente 30.697 millones de parametros, con capacidad multimodal de texto e imagen segun los tags (`image-text-to-text`) y el pipeline declarado. Las cuantizaciones del repositorio son conversiones post-entrenamiento del checkpoint IT estandar, no del checkpoint QAT oficial de Google, que usa pesos entrenados aparte. Los ficheros son cuantizaciones posteriores; el autor indica que cada objetivo debe usarse con su asistente MTP correspondiente.

Como innovacion tecnica, el autor emplea formatos personalizados ROCmFP4 (4-bit, 4,5 bits por peso con dos escalas por cada 32 pesos) y ROCmFPX (6 y 8 bits) disenados para GPU AMD. Las capas de feed-forward y atencion se guardan en estos formatos, mientras que las normas y escalas permanecen en FP32. El embedding de entrada se guarda en Q6_K o Q8_0 segun variante. Se incluye un asistente MTP en Q8_0 que habilita decodificacion especulativa multi-token prediction con el motor Super Roc o llama.cpp (parametros `--spec-type draft-mtp`). No se dispone de informacion sobre composicion del dataset, numero de tokens de entrenamiento ni procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional instructivo (pipeline `conversational`).
- Capacidad multimodal de texto e imagen (`image-text-to-text`), habilitada mediante el proyector `mmproj-BF16.gguf`.
- Decodificacion especulativa mediante asistente MTP Q8_0 incluido, que en pruebas del autor acelera la generacion (hasta 2,33x en tests ROCmFPX).
- Ejecucion de tareas de codigo (Python, SQL) y prosa; el autor reporta ejemplos de generacion de codigo Python y consultas SQL.
- Compatibilidad con endpoints tipo OpenAI (`/v1/chat/completions`) al servirse con Super Roc.
- Modo thinking y tool calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Asistencia de codigo en desarrollo local: utilizar la variante Q4_0 COHERENT (16,44 GiB) en un Strix Halo con memoria unificada para autocompletado y generacion de scripts Python o SQL; el autor reporta 53,10 tok/s en generacion Python y 38,93 tok/s en SQL en peticiones cortas.
- Servidor local de chat multimodal: desplegar con `superroc serve llm` y el `mmproj-BF16.gguf` para procesar imagenes y preguntas en texto, por ejemplo clasificacion de capturas o descripcion de imagenes, aprovechando el pipeline image-text-to-text.
- Agente conversacional de baja latencia: activar el asistente MTP Q8_0 para decodificacion especulativa y obtener hasta 2,33x de aceleracion en generacion, util para sistemas con requisitos de latencia estrictos en una sola maquina.
- Prototipado y evaluacion de LLM en AMD sin CUDA: infraccion de pruebas de prompts instructivos en entornos ROCm/gfx1151 donde no hay acceso a GPUs NVIDIA.
- Generacion de texto en streaming para aplicaciones de escritorio: el modelo Q4 corre en 16,44 GiB, dejando margen en los 128 GB de memoria unificada para otros procesos, con 10,88-18,41 tok/s segun MTP.
- Integracion en pipelines CI/CD para tareas de resumen o transformacion de codigo: usar la variante Q8_0 ROCmFPX (29,54 GiB) cuando la precision importe mas que la velocidad, con 14,86 tok/s con MTP.

## Benchmarks y rendimiento

Rendimiento propio reportado por el autor (Super Roc, diciembre de 2026, Q4 COHERENT, un solo GPU, una peticion a la vez, tok/s):

| Tokens de entrada | Prefill (warm) | Generacion sin MTP | Generacion con MTP |
|---:|---:|---:|---:|
| 2.048 | 316,3 | 10,88 | 15,33 |
| 8.192 | 290,8 | 10,57 | 18,41 |

Resultados de desarrollo con los mismos ficheros (medias de dos ejecuciones):

| Tarea | Tokens entrada | Tokens salida | Prefill (tok/s) | Generacion (tok/s) |
|---|---:|---:|---:|---:|
| Prosa | 2.038 | 128 | 456,22 | 20,27 |
| Prosa | 2.030 | 128 | 451,37 | 20,81 |
| Prosa | 3.575 | 96 | 460,55 | 19,91 |
| Python | 67 | 108 | 129,21 | 53,10 |
| SQL | 79 | 50 | 120,18 | 38,93 |

Comparativa de cuantizaciones (mediciones antiguas en llama.cpp con ROCmFPX, ROCm 7.2.4, decodificacion de 300 tokens):

| Fichero | BPW | Decode + MTP (tok/s) | Decode solo (tok/s) | Aceleracion |
|---|---:|---:|---:|---:|
| Q4_0_ROCMFP4_COHERENT | 4,60 | 21,68 | 11,77 | 1,84x |
| Q6_0_ROCMFPX_AGENT | 7,45 | 14,82 | 7,33 | 2,02x |
| Q8_0_ROCMFPX | 8,26 | 14,86 | 6,71 | 2,21x |
| Q8_0_ROCMFPX_AGENT | 8,40 | 15,34 | 6,57 | 2,33x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo del autor: Ryzen AI Max+ 395 con Radeon 8060S y 128 GB de memoria unificada (Strix Halo, gfx1151) bajo ROCm.
- VRAM/memoria necesaria segun variante: 16,44 GiB (Q4 COHERENT), 26,63 GiB (Q6 AGENT), 29,54 GiB (Q8), 30,04 GiB (Q8 AGENT); sumar ~1,2 GB del mmproj y ~0,5 GB del asistente MTP.
- Cabe en GPU consumer AMD con memoria unificada (Strix Halo). No se proporciona informacion sobre compatibilidad con RTX 4090, A100 o H100, ya que los tipos ROCmFP4/ROCmFPX son especificos de AMD.
- Motores de ejecucion: Super Roc (builds con soporte Gemma 4 31B) y llama.cpp/llama-server con flags `--spec-type draft-mtp`, `-ngl 999`, `-fa on`, `-fit off`. Otros motores GGUF genericos pueden rechazar los tipos de tensor personalizados.
- Latencia y throughput: prefill de hasta ~460 tok/s en prompts de ~2K-3.5K; generacion de 10,57-20,81 tok/s sin MTP y hasta 53,10 tok/s en generacion de codigo corta; con MTP, 15,33-18,41 tok/s en contexts de 2K-8K. El release reporta 399 tok/s de prefill en 4K y 30,6 tok/s en una prueba de generacion de codigo con MTP y ruta F16.
- Nota: los resultados experimentales se obtuvieron con builds de desarrollo; los releases pueden comportarse distinto.

## Comparativa con modelos similares

| Aspecto | Gemma-4-31B-it-ROCmFP4-GGUF | google/gemma-4-31B-it | google/gemma-4-31B-it-qat-q4_0-gguf |
|---|---|---|---|
| Parametros | ~30,7 B (dense) | ~30,7 B (dense) | ~30,7 B (dense) |
| Cuantizacion | ROCmFP4/ROCmFPX personalizados (4-8 bit) | Pesos completos | QAT Q4_0 (pesos entrenados para cuantizar) |
| Contexto | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |
| Licencia | Gemma | Gemma | Gemma |
| Plataforma | Optimizado AMD Strix Halo/ROCm | Generico | Generico; requiere runtime estandar GGUF |
| Rendimiento | Tok/s reportados por el autor (ver seccion) | No disponible | No disponible |

Existen otras cuantizaciones GGUF de Gemma 4 31B en la comunidad, pero no se dispone de datos comparativos concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Los tipos de tensor ROCmFP4 y ROCmFPX son personalizados y especificos de AMD; los cargadores GGUF genericos pueden rechazarlos. La etiqueta propia de Hugging Face puede mostrar una cuantizacion distinta a la real.
- Solo se ha validado en Ryzen AI Max+ 395 con Radeon 8060S (gfx1151). No hay datos de compatibilidad con otras GPUs AMD ni con CUDA.
- Son cuantizaciones post-entrenamiento del checkpoint IT estandar, no del checkpoint QAT oficial de Google; las metricas de calidad del base no garantizan la misma calidad tras cuantizar a 4-bit.
- Los datos de rendimiento proceden de builds de desarrollo de Super Roc y llama.cpp con ROCm 7.2.4, con cargas y pruebas especificas; no son extrapolables a otros contextos.
- Riesgo de alucinacion y sesgos del modelo base: no disponibles en la informacion proporcionada, aplican los del base google/gemma-4-31B-it.
- La licencia Gemma impone restricciones de uso comercial y condiciones especificas; es necesario revisar los terminos de la licencia Gemma de Google.
- Idiomas soportados no disponibles; no se confirma cobertura multilingue concreta.
- El modo thinking y el soporte de tool calling no estan documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Release QAT oficial de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Super Roc (releases): https://github.com/kingjones30/superroc/releases
- Super Roc CHANGELOG (benchmark de release 0.26.3): https://github.com/kingjones30/superroc/blob/v0.26.9/CHANGELOG.md#0263---2026-12-19
- Fichero Q4 COHERENT directo: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF/resolve/main/gemma-4-31B-it-Q4_0_ROCMFP4_COHERENT.gguf
- Asistente MTP Q8_0: https://huggingface.co/kingjones777/Gemma-4-31B-it-ROCmFP4-GGUF/resolve/main/mtp-gemma-4-31B-it-Q8_0.gguf
