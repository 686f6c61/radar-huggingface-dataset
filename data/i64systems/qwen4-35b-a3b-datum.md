# i64systems/Qwen4-35B-A3B-Datum

## Resumen

Datum es un runtime de inferencia determinista de código abierto que ejecuta el modelo Qwen4-35B-A3B (Qwen, arquitectura MoE) a partir de los ficheros GGUF originales de Unsloth. Lo desarrolla i64systems, y su propuesta central es la reproducibilidad bit a bit: un mismo prompt produce exactamente los mismos logits en hardware distinto, verificables mediante un único digest SHA-256. En la prueba de referencia, una CPU x86, un Apple M4 y una RTX 3090 Ti coincidieron bit a bit en los 7.946.240 logits generados.

El modelo base, Qwen4-35B-A3B, es un transformer de mezcla de expertos con 56.376.690.560 parámetros totales (según los safetensors) y, por su nomenclatura A3B, aproximadamente 3.000 millones de parámetros activos por token. El repositorio de Datum pesa 53,8 GB y distribuye los pesos en cuantización UD-IQ4_XS junto con una tabla n-gram Q8_0 específica del runtime.

La relevancia actual reside en el ámbito de la inferencia verificable: permite auditar que una ejecución concreta corresponde a los pesos y al cómputo esperados, algo útil en entornos regulados, reproducción de experimentos y validación de pipelines. La versión 0.1.1 soporta únicamente texto, sin chat multi-turno ni uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS (pesos); tabla n-gram en Q8_0 (Datum) e IQ4_NL (parte 2 del split para cargadores GGUF estandar); KV cache q4_0 o f16 en los benchmarks |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split en dos partes para IQ4_XS; fichero separado .gguf_file para la tabla n-gram Q8_0) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con capas de mezcla de expertos. Datum no reentrena ni modifica los pesos: reutiliza los GGUF de Unsloth byte a byte (los checksums coinciden con los originales) y añade una tabla n-gram Q8_0 de 21,76 GB que el runtime emplea junto con los pesos cuantizados UD-IQ4_XS (20,52 GB la primera parte, 11,52 GB la segunda). El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base y no están incluidos en la información disponible.

La innovación técnica de Datum es el determinismo aritmético: implementa el cómputo con aritmética entera y kernels propios (incluye kernels NVIDIA en PTX), de modo que la ruta de ejecución en CPU (AVX2 en x86-64, NEON en Apple silicon) y en GPU produce resultados idénticos. La verificación se realiza sobre un prompt de cinco tokens seguido de 27 pasos greedy, hasheando los 248.320 logits de cada una de las 32 posiciones (incluidos los tokens no elegidos) y comparando el digest con el valor de referencia. El runtime no usa modelo borrador ni decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy (el script `ask.sh` responde una pregunta cada vez).
- Reproducibilidad bit a bit de los logits entre CPU x86-64, Apple silicon y GPU NVIDIA, verificable con SHA-256.
- Ejecución en CPU sin necesidad de GPU ni de toolkit CUDA (los kernels NVIDIA se incluyen como PTX; el chequeo funciona sin instalar Python ni CUDA).
- Verificación de integridad de ficheros: comprobación de hashes de los GGUF y del tokenizador antes de inferir.
- Generación de recibos JSON por ejecución con compilador, ruta de ejecución, hashes y digests de salida.
- Modo solo CPU (`-c`) o exigencia de GPU (`CARD=1`) en el script de verificación.
- Sin soporte de chat multi-turno, tool calling ni agentes en la versión 0.1.1 (limitación declarada por el autor).
- Capacidades multilingües, de código o matemáticas del modelo base: no documentadas en la información disponible.

## Casos de uso

- Auditoría de inferencia en entornos regulados: ejecutar el modelo y conservar el recibo JSON con el digest de logits permite demostrar qué cómputo exacto se realizó, requisito habitual en validación de modelos financieros o sanitarios.
- Reproducción de experimentos académicos: un investigador puede replicar en su portátil (Apple M4 o CPU x86) los resultados obtenidos en una RTX 3090 Ti y comprobar que coinciden bit a bit, eliminando la variabilidad entre hardware como fuente de discrepancia.
- Validación de pipelines de cuantización: al comparar el digest de referencia con el de una ejecución propia se detecta si un cambio en los ficheros GGUF o en el cargador altera los resultados, útil antes de desplegar una nueva cuantización.
- CI/CD de modelos: integrar `verify.sh` en un pipeline para comprobar, en cada actualización de pesos o del runtime, que la salida sigue siendo idéntica a la referencia versionada.
- Despliegue en hardware sin GPU: el modo CPU (AVX2 o NEON) permite servir el modelo en servidores sin acelerador, con la garantía de que el resultado coincide con el de una GPU verificada.
- Peritaje técnico y forense digital: la combinación de hashes de ficheros, tokenizador y logits permite certificar qué modelo y qué versión produjeron una salida concreta.
- Evaluación comparativa de runtimes: los recibos de velocidad (prefill de 4.566 tokens a 3.470 tokens/s y decodificación de 255 pasos a 136,1 tokens/s en RTX 3090 Ti) sirven de base para comparar Datum con llama.cpp en igualdad de condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos publicados son de rendimiento del runtime, medidos en una NVIDIA GeForce RTX 3090 Ti con los mismos ficheros de modelo, media de cinco ejecuciones (mínimo y máximo entre paréntesis):

| Carga de trabajo | Datum | llama.cpp |
|---|---:|---:|
| Prefill · 4.566 tokens (tokens/s) | 3.470 (3.409–3.571) | 3.355 (3.237–3.495) |
| Decode · 255 pasos (tokens/s) | 136,1 (135,2–136,7) | 127,2 (126,6–128,3) |

Condiciones: todas las capas en GPU, tabla n-gram en memoria del sistema, llama.cpp build 13104 (`60caf033b`) con flash attention, KV cache `q4_0` y decodificación greedy, sin modelo borrador. Tres ejecuciones adicionales de llama.cpp con KV cache `f16` y carga diferida desactivada promediaron 1.546 tokens/s en prefill y 100,1 tokens/s en decode.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con cuantización UD-IQ4_XS los pesos ocupan 32,04 GB (20,52 + 11,52 GB) y la tabla n-gram Q8_0 de Datum añade 21,76 GB, que el autor mantiene en memoria del sistema en los benchmarks.
- GPU verificada: NVIDIA GeForce RTX 3090 Ti (24 GB), la única GPU con recibo de verificación completo publicado. Otras GPU NVIDIA pueden verificarse ejecutando `CARD=1 sh verify.sh`.
- CPU verificadas: x86-64 con AVX2 (Linux sobre WSL) y Apple M4 con NEON (macOS y Linux arm64).
- Cabe en GPU de consumo: la RTX 3090 Ti completa la verificación con todas las capas en GPU y la tabla n-gram en RAM del sistema; no hay datos publicados para GPU con menos VRAM.
- Opciones de despliegue: runtime Datum (Linux, macOS o WSL, con Git, GCC o Clang y curl; sin Python ni CUDA toolkit); los ficheros GGUF también cargan en cargadores GGUF estándar, aunque estos usan su propia aritmética y no reproducen el digest.
- Latencia y throughput: 3.470 tokens/s de prefill y 136,1 tokens/s de decode en RTX 3090 Ti con Datum; 1.546 y 100,1 tokens/s respectivamente en llama.cpp con KV cache f16. No hay cifras publicadas para CPU.

## Comparativa con modelos similares

| Criterio | Qwen4-35B-A3B-Datum | llama.cpp (mismo modelo) | Qwen4-35B-A3B original (Unsloth GGUF) |
|---|---|---|---|
| Parámetros totales | 56.376.690.560 | 56.376.690.560 | 56.376.690.560 |
| Contexto | no disponible | no disponible | no disponible |
| Determinismo bit a bit entre hardware | Sí (CPU x86, Apple M4, RTX 3090 Ti) | No documentado | No aplica (son pesos, no runtime) |
| Prefill en RTX 3090 Ti | 3.470 tokens/s | 3.355 tokens/s | no disponible |
| Decode en RTX 3090 Ti | 136,1 tokens/s | 127,2 tokens/s | no disponible |
| Licencia | Apache-2.0 | según build de llama.cpp | Apache-2.0 (modelo base) |
| Disponibilidad | Hugging Face (i64systems) y GitHub | repositorio público de llama.cpp | Hugging Face (unsloth) |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo con otros modelos de tamaño similar.

## Limitaciones y advertencias

- La versión 0.1.1 solo soporta texto: no hay chat multi-turno, tool calling ni razonamiento multi-paso.
- La verificación confirma la reproducción de los logits de referencia, pero no evalúa la calidad de las respuestas ni compara con otros runtimes.
- La única GPU verificada es la RTX 3090 Ti; en otras GPU NVIDIA el determinismo no está garantizado hasta ejecutar la verificación.
- Las integraciones GGUF estándar del Hub usan su propia aritmética y no reproducen el digest de Datum.
- El repositorio no documenta sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base; esa información debe consultarse en la model card de Qwen4-35B-A3B.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los ficheros GGUF de Unsloth.
- El modelo tiene cero descargas y un like en el momento de la consulta, por lo que la validación por parte de la comunidad es mínima.
- El tamaño del repositorio (53,8 GB) y de la descarga de verificación (unos 42,28 GB) exigen espacio en disco y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/i64systems/Qwen4-35B-A3B-Datum
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF originales de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio GitHub de Datum (v0.1.1): https://github.com/pennyleans/datum-qwen4-35b-a3b/tree/v0.1.1
- Recibos de verificación: https://huggingface.co/i64systems/Qwen4-35B-A3B-Datum/tree/main/receipts
- Recibo de velocidad en RTX 3090 Ti: https://huggingface.co/i64systems/Qwen4-35B-A3B-Datum/blob/main/receipts/speed-3090ti.json
- Digests de referencia: https://huggingface.co/i64systems/Qwen4-35B-A3B-Datum/blob/main/DIGESTS
- Checksums de ficheros: https://huggingface.co/i64systems/Qwen4-35B-A3B-Datum/blob/main/SHA256SUMS
