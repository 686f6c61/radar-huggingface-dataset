# kingjones777/Xing4.0-29B-A4B-ROCmFP4-GGUF

## Resumen

Xing4.0-29B-A4B-ROCmFP4-GGUF es un conjunto de cuantizaciones GGUF en formato ROCmFP4 de 4 bits del modelo Xing4.0-29B-A4B, un MoE de 29B parámetros totales y 4B activos desarrollado por China Telecom AI (heredero de la serie TeleChat). La quantización la publica el usuario kingjones777 y está específicamente optimizada para AMD Ryzen AI Max+ "Strix Halo" (gfx1151), la APU con memoria unificada que permite ejecutar modelos de este tamaño sin GPU discreta.

Su relevancia radica en dos factores. Primero, hace viable un MoE de 29B en hardware consumer de AMD con tan solo 15,5-16,6 GiB por fichero. Segundo, requiere un fork de llama.cpp (ROCmFPX, rama `xing4-port`) porque introduce tipos de tensor ROCmFP4 (≥100 en el enum GGML) y una arquitectura inédita (`xing4`) con mHC (hyper-connections) y MLA con dimensiones de cabeza 192/128 que el llama.cpp estándar no implementa.

El repositorio principal ocupa 51,6 GB y agrupa tres tiers de calidad (COHERENT, STRIX_LEAN y FAST). Además, existe un build alternativo en un repositorio separado (`Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF`). Se publica bajo licencia Apache-2.0, con 1929 descargas y 3 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con mHC (hyper-connections) y MLA; arquitectura GGUF `xing4` |
| Parametros totales | 31.215.031.088 (~29B nominales, 31.2B reales segun metadatos Hub) |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | 32768 tokens recomendado (configuracion del autor; el modelo base no especifica otro) |
| Tipos de cuantizacion | ROCmFP4 4.25-4.5 bits (expertos, atencion, shared experts, feed-forward), Q4_K, Q5_K, Q6_K selectivos (heads de salida/borrador); routers, norms y scales en FP32 |
| Idiomas soportados | no disponible (la model card indica que el razonamiento puede emitirse en chino aunque la respuesta sea en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (contenedor GGUF, tipos ROCmFP4 propietarios de ROCmFPX) |

Ficheros y pesos efectivos:

| Fichero | Bits/peso medio | Tamano | PPL | tg128 | pp512 |
|---|---:|---:|---:|---:|---:|
| `Xing4.0-29B-A4B-Q4_0-ROCmFP4-COHERENT-noimatrix.gguf` | 4.57 | 17,85 GB (16,62 GiB) | 9,0639 ± 0,274 | 29,04 t/s | 829,8 t/s |
| `Xing4.0-29B-A4B-Q4_0-ROCmFP4-STRIX_LEAN-noimatrix.gguf` | 4.37 | 17,05 GB (15,88 GiB) | 9,1095 ± 0,277 | 28,98 t/s | 838,3 t/s |
| `Xing4.0-29B-A4B-Q4_0-ROCmFP4-FAST-noimatrix.gguf` | 4.27 | 16,66 GB (15,51 GiB) | 9,2258 ± 0,282 | 29,67 t/s | 832,0 t/s |

Referencia BF16 del propio port: PPL 8,3608 ± 0,249; `transformers` bf16 upstream sobre los mismos tokens: 8,4252.

## Arquitectura y entrenamiento

El modelo base Xing4.0-29B-A4B es un transformer con mezcla de expertos (MoE) de 29B parámetros nominales y ~4B activos por token, lo que reduce el coste de computo por inferencia. La model card del port destaca dos peculiaridades estructurales: (1) usa mHC (hyper-connections, una generalizacion de las residual connections que permite flujos de informacion multiples y ponderados entre capas) y (2) MLA (Multi-head Latent Attention, la variante de atencion de DeepSeek que comprime las proyecciones K/V a un espacio latente) con `n_embd_head_k=192` y `n_embd_head_v=128`. Esta combinacion es lo que obliga a portar una arquitectura nueva (`xing4`) a llama.cpp.

Los datos de entrenamiento del modelo base no se detallan en la información disponible. La model card sí indica que es un modelo de razonamiento con modo thinking activado por defecto y que dispone de un "built-in draft head" (cabeza de borrador) para decodificación especulativa o MTP (Multi-Token Prediction). Esta cabeza se cuantiza de distinta forma según el tier (Q4_K en FAST, Q6_K en COHERENT/STRIX_LEAN), lo que explica parte de las diferencias de PPL entre los tres ficheros. El port valida su corrección comparando PPL frente a `transformers` en BF16 sobre los mismos tokens, y consigue 0,7% mejor PPL por calcular la proyección de hyper-conexión en FP32 donde HF usa bf16.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento explícito en modo thinking activado por defecto (traza separada como `reasoning_content` en `llama-server`); requiere presupuesto de tokens alto (≥600) porque una respuesta de dos frases puede consumir 569 tokens de finalización.
- Tool calling / function calling verificado (con `--jinja`, `finish_reason: tool_calls`, llamada tipo `get_weather({"city":"Tokyo","unit":"celsius"})`).
- MoE con 4B activos que reduce latencia de decodificación.
- Decodificación especulativa / MTP mediante la cabeza de borrador integrada (`--spec-type draft-mtp --spec-draft-n-max 1`).
- Capacidad multilingüe no documentada; se advierte que el razonamiento puede aparecer en chino aunque la respuesta esté en inglés.
- Sin capacidades de visión ni audio documentadas.
- No hay datos publicados sobre agentes multi-paso, matemáticas o code generation específicos.

## Casos de uso

- Asistente local en equipos AMD Strix Halo: modelo de 29B con 4B activos que cabe en 16 GiB y permite inferencia en la memoria unificada de la APU Ryzen AI Max+ sin necesidad de GPU dedicada.
- Razonamiento con trazas auditables: modo thinking por defecto con traza separada en `reasoning_content`, útil para depurar decisiones del modelo en aplicaciones internas; requiere presupuesto ≥600 tokens.
- Integración en asistentes con tool calling: soporte verificado de function calling con `--jinja`, apto para pipelines que necesiten invocar APIs (consultas de tiempo, bases de datos, etc.).
- Investigación sobre cuantización ROCmFP4: los tres ficheros comparables en PPL y throughput permiten reproducir la evaluación 4-bit frente a BF16 (PPL 9,06 vs 8,36) en un mismo hardware.
- Pruebas de decodificación especulativa MTP: la cabeza de borrador integrada y el modo `--spec-type draft-mtp` permiten medir el efecto de MTP sobre throughput de decodificación (~29 t/s) frente a no usar MTP.
- Servidor compatible con API OpenAI: `llama-server` con `-c 32768 -ngl 99 -fit off --jinja` expone un endpoint compatible con clientes OpenAI para uso interno.
- Evaluación comparativa de arquitecturas híbridas MoE + MLA + mHC: útil para investigadores que quieran medir el comportamiento de esta combinación frente a transformers densos equivalentes en contexto largo (32k).

## Benchmarks y rendimiento

Mediciones del autor sobre Strix Halo (gfx1151), todas las cifras son inferidas por el autor con finalidad comparativa.

| Tarea / metrica | COHERENT | STRIX_LEAN | FAST | BF16 referencia | HF transformers bf16 |
|---|---:|---:|---:|---:|---:|
| Perplejidad (PPL, menor es mejor) | 9,0639 ± 0,274 | 9,1095 ± 0,277 | 9,2258 ± 0,282 | 8,3608 ± 0,249 | 8,4252 |
| Decode (tg128, t/s) | 29,04 | 28,98 | 29,67 | no disponible | no disponible |
| Prompt (pp512, t/s) | 829,8 | 838,3 | 832,0 | no disponible | no disponible |
| Tamano fichero (GB) | 17,85 | 17,05 | 16,66 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos publicados son de perplejidad y throughput de llama.cpp con hardware Strix Halo. La diferencia de PPL entre tiers (1,8% entre COHERENT y FAST) está dentro de las barras de error individuales (±0,27); las mediciones están emparejadas sobre los mismos datos, por lo que el orden es significativo, pero el autor advierte de no sobreinterpretar la magnitud.

## Requisitos de hardware

- VRAM/memoria unificada: los ficheros ocupan entre 15,51 GiB y 16,62 GiB; con contexto 32k y overhead de llama-server, se requiere margen sobre esa cifra (no hay cifra oficial publicada por el autor).
- GPU objetivo: AMD Ryzen AI Max+ "Strix Halo" con gfx1151 y memoria unificada. El port también se compila con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151` y `-DGGML_HIP_GRAPHS=ON -DGGML_HIP_NO_VMM=ON`.
- GPU consumer: en el hardware documentado (Strix Halo) es viable; no hay datos de ejecución en NVIDIA/consumer convencional.
- GPU de centro de datos: no disponibles.
- Opciones de despliegue: llama.cpp mediante el fork ROCmFPX (rama `xing4-port`, commit `cbc2cd5`). El llama.cpp estándar rechaza estos ficheros porque los tipos ROCmFP4 son ≥100 en el enum `GGML_TYPE_COUNT` y la arquitectura `xing4` no está implementada. No hay soporte documentado en vLLM, TGI, Ollama ni LM Studio en la información disponible.
- Throughput medido en gfx1151: ~29 t/s decode (tg128) y ~830 t/s prompt (pp512).
- Latencia estimada no disponible; el autor solo aporta throughput.

## Comparativa con modelos similares

No se han proporcionado comparaciones con modelos de la misma categoría fuera de la comparación interna entre los tres tiers de este repositorio. La model card solo menciona el build alternativo `Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF`. Se indica "no disponible" para modelos comparables externos.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.0-29B-A4B ROCmFP4 (COHERENT) | 31,2B totales / ~4B activos | 32768 | GGUF ROCmFP4 | Apache-2.0 | Hugging Face |
| Xing4.0-29B-A4B ROCmFP4 (STRIX_LEAN) | 31,2B totales / ~4B activos | 32768 | GGUF ROCmFP4 | Apache-2.0 | Hugging Face |
| Xing4.0-29B-A4B ROCmFP4 (FAST) | 31,2B totales / ~4B activos | 32768 | GGUF ROCmFP4 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere el fork ROCmFPX (rama `xing4-port`, commit `cbc2cd5`); el llama.cpp estándar rechaza los ficheros porque los tipos ROCmFP4 superan `GGML_TYPE_COUNT` y la arquitectura `xing4` no está implementada. No es un fichero "drop-in".
- Modelo de razonamiento con thinking activado por defecto: presupuestos de token bajos (por ejemplo `max_tokens: 200`) pueden devolver contenido vacío porque la generación sigue en la traza. Se recomienda ≥600.
- El razonamiento puede aparecer en chino aunque la respuesta sea en inglés; el autor lo señala como comportamiento esperado, no defecto.
- Diferencia de PPL entre tiers (1,8%) dentro de las barras de error individuales; no sobreinterpretar la mejora de FAST frente a COHERENT.
- STRIX_LEAN no está recomendado por el propio autor para este modelo: es el más lento y de peor calidad que COHERENT en Xing (su ventaja original venía de PLE, que Xing no tiene).
- No hay datos publicados de sesgos, tasas de alucinación, evaluaciones por idioma ni de benchmarking estándar (MMLU, HumanEval, GSM8K).
- `-fit off` con `-c` explícito es obligatorio en gfx1151 según el autor, porque auto-fit lee `MemAvailable` y puede recortar el contexto o descargar capas en silencio.
- `llama-perplexity` con `--chunks` solo puntúa la segunda mitad de cada ventana según la nota del autor; las cifras de PPL pueden no ser directamente comparables con mediciones estándar.
- La licencia Apache-2.0 permite uso comercial, pero la cuantización procede de un modelo base de China Telecom AI cuyas condiciones se deben verificar en el repo base.
- Idiomas soportados: no documentados explícitamente.
- No hay soporte documentado en vLLM, TGI, Ollama ni LM Studio en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Xing4.0-29B-A4B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-A4B
- Build FAST con imatrix: https://huggingface.co/kingjones777/Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF
- Fork ROCmFPX: https://github.com/kingjones30/ROCmFPX (rama `xing4-port`, commit `cbc2cd5`)
