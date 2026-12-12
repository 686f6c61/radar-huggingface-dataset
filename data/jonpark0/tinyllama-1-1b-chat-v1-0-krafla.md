# jonpark0/TinyLlama-1.1B-Chat-v1.0-krafla

## Resumen

TinyLlama-1.1B-Chat-v1.0-krafla es una conversión cuantizada del modelo TinyLlama/TinyLlama-1.1B-Chat-v1.0, publicada por jonpark0 en formato propietario `.mlb` para el runtime Krafla, un motor de inferencia escrito en C11 sin dependencias externas y orientado exclusivamente a CPU. El modelo original, desarrollado por el proyecto TinyLlama, es un transformer decoder-only de 1.100 millones de parámetros con una ventana de contexto de 2.048 posiciones, afinado para conversación (chat) y publicado bajo licencia Apache 2.0.

La relevancia de esta ficha no reside en el modelo base, sino en el formato de distribución: ofrece tres variantes cuantizadas (Q4_0 completa, Q4_0 mixta con las matrices `v`, `o` y `down` en Q8_0, y Q8_0 completa) empaquetadas junto al tokenizador en formato `.mlt`. El objetivo es permitir inferencia en CPU sin GPU, con soporte para x86-64 (desde SSE2 hasta AVX-512 VNNI) y ARM (desde ARMv7 NEON hasta i8mm y SVE), lo que habilita despliegues en servidores sin aceleradores, portátiles y placas embebidas.

El autor reporta métricas de velocidad y perplejidad medidas con el propio runtime: la variante Q4_0 alcanza 192 tok/s en prefill y 52,4 tok/s en decodificación sobre un AMD EPYC 9V74 con 4 hilos, con una perplejidad de 10,56 en wikitext-2. La licencia Apache 2.0 del modelo original se mantiene, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base TinyLlama) |
| Parametros totales | 1.100 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 posiciones |
| Tipos de cuantizacion | Q4_0 (4,5 bits/peso), Q4_0 mixta (v, o, down en Q8_0), Q8_0 (8,5 bits/peso) |
| Idiomas soportados | No disponible (el modelo base se entrenó principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlb` (formato propietario de Krafla) y `.mlt` para el tokenizador |
| Tamano de los ficheros | 590 MiB (Q4_0), 761 MiB (Q4_0 mixta), 1.115 MiB (Q8_0) |
| Runtime | Krafla 0.9.1 o superior (C11, sin dependencias) |
| Plataformas | Linux x86-64, AArch64, ARMv7; Windows x86-64 |
| Extensiones SIMD | SSE2, AVX2, AVX-512 VNNI, ARM NEON, i8mm, SVE |

## Arquitectura y entrenamiento

El modelo subyacente es TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1.100 millones de parámetros derivado de la familia Llama. La model card de esta conversión no aporta detalles sobre el entrenamiento original (número de tokens, composición del dataset, procesos de RLHF o DPO); esa información corresponde a la model card del modelo base y no se incluye en la información proporcionada. Lo que sí documenta esta ficha es el proceso de cuantización.

La conversión se realizó con Krafla 0.9.1 (commit `767d005`) el 9 de noviembre de 2026, partiendo de los safetensors del modelo original. Se generaron tres variantes mediante `tools/convert.py`: Q4_0 con todas las matrices en 4 bits, Q4_0 mixta donde las matrices de proyección `v`, `o` y `down` se mantienen en Q8_0, y Q8_0 completa. Los formatos Q4_0 y Q8_0 emplean una escala f16 por bloque de 32 pesos, lo que resulta en 4,5 y 8,5 bits por peso respectivamente. El tokenizador se convirtió por separado con `convert_tokenizer.py` al formato `.mlt`. La innovación técnica destacable es el runtime Krafla: inferencia en CPU pura con selección automática de la build más capaz soportada por el procesador, y servidor compatible con la API de OpenAI mediante `ml_server`.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste chat de TinyLlama.
- Razonamiento básico y respuesta a preguntas factuales simples (el ejemplo de la model card responde correctamente a la capital de Francia).
- Generación de código y matemáticas a nivel básico, limitado por el tamaño de 1.1B parámetros del modelo base.
- Soporte de plantilla de chat Zephyr, invocable con el flag `--chat zephyr`.
- Servido mediante API compatible con OpenAI (`/v1`) a través de `ml_server`.
- Inferencia exclusiva en CPU, sin requisito de GPU ni de bibliotecas externas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Despliegue en servidores sin GPU: el runtime Krafla en C11 permite ejecutar el modelo en máquinas x86-64 o ARM sin CUDA ni ROCm, útil en entornos con restricciones de hardware o de dependencias.
- Prototipado rápido de asistentes conversacionales: con 590 MiB en Q4_0 y arranque inmediato mediante `ml_run`, sirve para validar flujos de chat antes de escalar a modelos mayores.
- Inferencia en dispositivos de borde: las builds ARMv7 NEON e i8mm/SVE permiten ejecutar el modelo en placas ARM y sistemas embebidos con memoria limitada.
- Servicio local compatible con OpenAI: `ml_server` expone `/v1`, de modo que herramientas que ya hablan la API de OpenAI pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de código.
- Evaluación comparativa de cuantizaciones: las tres variantes publicadas (Q4_0, Q4_0 mixta, Q8_0) permiten medir el compromiso entre tamaño, perplejidad y velocidad en un mismo hardware.
- Generación de texto de bajo coste en pipelines por lotes: con 192 tok/s de prefill en un EPYC de 4 hilos, es adecuado para tareas de resumen o clasificación a pequeña escala donde la latencia no es crítica.
- Reproducibilidad y auditoría: los ficheros incluyen hashes SHA-256 en `SHA256SUMS` y comandos exactos de conversión, lo que facilita verificar la integridad de los pesos desplegados.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos en un GitHub runner (AMD EPYC 9V74, 4 hilos) con la build `avx2` de Krafla. La perplejidad se midió en wikitext-2 (4 fragmentos de 512 tokens); la velocidad con `ml_bench -n 128` (128 tokens de prompt y 128 de decodificación).

| Fichero | Pesos | Tamano | Perplejidad | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|---:|---:|
| Q4_0 | 4 bits en todas las matrices | 590 MiB | 10,56 | 192 | 52,4 |
| Q4_0 mixta | Q4_0 con v, o, down en Q8_0 | 761 MiB | 10,36 | 157 | 44,8 |
| Q8_0 | 8 bits en todas las matrices | 1.115 MiB | 10,31 | 117 | 31,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU. La memoria RAM necesaria ronda el tamaño del fichero más el overhead del runtime: aproximadamente 0,6 GB para Q4_0, 0,8 GB para Q4_0 mixta y 1,1 GB para Q8_0.
- GPU: no se requiere ni se soporta GPU en la información disponible.
- CPU x86-64: desde SSE2 hasta AVX-512 VNNI; el binario `ml_run` selecciona automáticamente la build más capaz del procesador.
- CPU ARM: ARMv7 con NEON, AArch64 con i8mm y SVE.
- Sistemas operativos: Linux x86-64, AArch64 y ARMv7; Windows x86-64.
- Despliegue: binarios `ml_run` (CLI interactivo) y `ml_server` (API compatible con OpenAI) de las releases de Krafla 0.9.1 o superior. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.mlb` es propietario del runtime.
- Throughput de referencia: 192 tok/s de prefill y 52,4 tok/s de decodificación con Q4_0 en un EPYC 9V74 con 4 hilos y build AVX2. El rendimiento en otras CPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Runtime | Licencia |
|---|---|---:|---|---|---|
| TinyLlama-1.1B-Chat-v1.0-krafla | 1,1B | 2.048 | Q4_0, Q4_0 mixta, Q8_0 (`.mlb`) | Krafla (CPU) | Apache 2.0 |
| TinyLlama-1.1B-Chat-v1.0 (original) | 1,1B | 2.048 | safetensors fp16/bf16 | PyTorch, transformers | Apache 2.0 |
| TinyLlama-1.1B-Chat en GGUF (llama.cpp) | 1,1B | 2.048 | Q4_0, Q4_K_M, Q8_0, etc. | llama.cpp (CPU/GPU) | Apache 2.0 |

La diferencia principal frente a las alternativas es el formato y el runtime: esta conversión solo es consumible por Krafla, mientras que el original requiere PyTorch y las versiones GGUF se ejecutan en llama.cpp u Ollama. No se dispone de datos de benchmarks estándar para comparar la calidad entre las tres opciones; solo la perplejidad en wikitext-2 reportada por el autor para las variantes de esta ficha.

## Limitaciones y advertencias

- El modelo base tiene 1,1B parámetros: la calidad de razonamiento, código y matemáticas es limitada y no es comparable a modelos de 7B o superiores.
- Riesgo de alucinación inherente a modelos pequeños; el ejemplo de la model card es una pregunta factual trivial y no constituye una evaluación de fiabilidad.
- El contexto está limitado a 2.048 posiciones, insuficiente para documentos largos o conversaciones extensas.
- Los idiomas soportados no están documentados en esta ficha; el modelo base se entrenó mayoritariamente en inglés, por lo que el rendimiento en castellano no está garantizado.
- El formato `.mlb` es propietario de Krafla: no es compatible con transformers, llama.cpp, vLLM, Ollama ni TGI. Migrar a otro runtime requiere reconvertir desde los safetensors originales.
- Solo se soporta inferencia en CPU; no hay aceleración por GPU documentada.
- Las métricas de velocidad se midieron en un EPYC 9V74 con 4 hilos y build AVX2; el rendimiento en CPU de consumo, ARM o con otras extensiones SIMD no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero se aplica la del modelo original; no hay restricciones adicionales documentadas por el autor de la conversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonpark0/TinyLlama-1.1B-Chat-v1.0-krafla
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio de Krafla: https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Guía de usuario de Krafla: https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md#q8-q4-or-mixed
- Comparativa con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
- Commit de conversión: https://github.com/JonPark0/krafla/commit/767d005e821ff916776f0bda540ebcd4a2f53152
