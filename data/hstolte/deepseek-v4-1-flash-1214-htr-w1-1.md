# hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-W1.1 es una cuantizacion de precision mixta del modelo DeepSeek-V4.1-Flash-1214, un MoE de 549.000 millones de parametros con 384 expertos enrutados (top-6 mas 1 compartido) y un backbone denso K5/K4, publicado por el usuario hstolte. El problema que resuelve es hacer que el modelo completo, incluido el componente Engram de 196.600 millones de parametros y el borrador especulativo DSpark-5 de 3 capas, quepa integramente en los 128 GB de memoria unificada de un AMD Strix Halo (Radeon 8060S, gfx1151).

La cuantizacion usa el esquema HTR-W1.1 (`generator="rdna24"`), que asigna entre 1,00 y 2,50 bits por experto mediante un problema de mochila global sobre los 15.360 expertos enrutados, guiado por estadisticas de Fisher de dos caras, con una media declarada de 1,55 bpw. El checkpoint ocupa 269,7 GB en el repositorio (108,55 GiB residentes en GPU mas 103 GiB de tablas Engram en NVMe) y es relevante porque demuestra inferencia de un MoE de casi 550B en hardware de consumo tiene exigencias especiales, pero es un experimento de cuantizacion extremo con su propio runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE: 40 capas x 384 expertos enrutados (top-6 + 1 compartido) + backbone denso K5/K4 + Engram n-gram (196,6B) + borrador MTP DSpark-5 de 3 capas |
| Parametros totales | 549B (modelo base); Engram anadido de 196,6B |
| Parametros activos | no disponible (top-6 enrutados + 1 compartido, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-W1.1 mixed-precision trellis, 1,00/1,25/1,50/2,00/2,50 bits por experto (media 1,55 bpw); denso y cabeza K5/K4; Engram en lm4; DSpark-5 a K2.00 |
| Idiomas soportados | en, zh, multilingue (segun model card) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados propietarios (packed HTR-W1.1), no compatibles con GGUF ni con BF16/FP8 estandar |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, no un entrenamiento nuevo. La arquitectura original combina un tronco MoE de 40 capas con 384 expertos enrutados por capa, seleccion top-6 mas un experto compartido, con un backbone denso K5/K4 y un modulo Engram de tablas de n-gramas de 196,6B. Sobre esa base se anade el borrador de decodificacion especulativa DSpark-5 (3 capas de prediccion multi-token) y un emparejador de sufijos Dual-SAM.

La innovacion tecnica principal es el formato HTR-W1.1: una cuantizacion trellis de bits fraccionarios que reparte el presupuesto de bits entre los 15.360 expertos de las 40 capas resolviendo una mochila global guiada por estadisticas de Fisher de dos caras, de modo que los expertos mas sensibles reciben 2,50 bits y los menos relevantes 1,00 bits. No hay datos publicados de tokens de entrenamiento, composicion del dataset ni de la fase de alineacion (RLHF o DPO) del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y codigo, con el modelo base DeepSeek-V4.1-Flash-1214 como origen.
- Tool calling mediante el formato DSML que implementa el runtime HTR-Loom-Serve-DeepSeek.
- Decodificacion especulativa con DSpark-5 y emparejador de sufijos Dual-SAM para acelerar la generacion.
- Soporte multilingue segun tags (en, zh, multilingue).
- Funcionamiento integro en memoria unificada de AMD Strix Halo con streaming de tablas Engram por `io_uring`.
- Capacidades de vision, audio, modo thinking explicito o agentes multi-paso: no declaradas en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de 549B en un Strix Halo de 128 GB: el checkpoint permite ejecutar la totalidad de los 384 expertos de las 40 capas sin offloading, con solo las tablas Engram en NVMe, para desarrollo o evaluacion de modelos de frontera en hardware de escritorio.
- Evaluacion de cuantizacion extremadamente baja (1,55 bpw): util para investigadores que quieran reproducir la comparativa HTR frente a EXL3 (repositorio de benchmarks del autor) y medir la perdida de fidelidad con KL sobre un conjunto fijo de 196.608 tokens y 6 dominios.
- Serving mediante OpenAI-compatible HTTP/SSE: el runtime expone `/v1/chat/completions`, tool calls DSML y cache de prefijo, por lo que puede actuar como backend local de una aplicacion de chat o de un agente.
- Analisis de arquitecturas hibridas MoE + Engram: sirve como estudio de caso para validar el diseno de tablas de n-gramas en NVMe con cache W-TinyLFU y streaming `io_uring`.
- Pruebas de throughput en `gfx1151`: el autor reporta 48,6 tok/s de decode en vivo (hasta 67,6 en edicion de codigo) a B=1 y 1.091 tok/s de prefill a 4K, utiles para dimensionar latencias de servicios locales.
- Escenarios de codificacion y edicion asistida: el pico de 67,6 tok/s en tareas de edicion de codigo lo hace apto para asistentes locales que no pueden depender de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los datos numericos disponibles son metricas operativas del propio autor, no evaluaciones academicas:

| Metrica | Valor |
|---|---|
| Peso residente (con DSpark-5) | 108,55 GiB |
| Peso objetivo sin borrador | 105,00 GiB |
| Engram en NVMe | 103,00 GiB |
| Sleeping interpretado por el autor (decode B=1) | 48,6 tok/s (hasta 67,6 en edicion de codigo) |
| Prefill a 4K prompt | 1.091 tok/s |
| Reduccion de KL declarada | -27,5 % frente al mejor EXL3 comunitario a 1,55 bpw |

## Requisitos de hardware

- Memoria: ~108,55 GiB de memoria unificada GPU-visible para los pesos residentes (105,00 GiB sin DSpark-5) mas 103 GiB de tablas Engram en NVMe.
- GPU: AMD Strix Halo / Radeon 8060S (`gfx1151`) con 128 GB de memoria unificada; el entorno de ejecucion esta construido especificamente para esa arquitectura (modulos HIP y Loom Low-IR).
- No cabe en ninguna GPU consumer convencional (RTX 4090 de 24 GB, etc.); tampoco en A100 de 80 GB ni H100 de 80 GB sin fragmentar el modelo.
- Motor de despliegue: exclusivamente HTR-Loom-Serve-DeepSeek (C++20, `libhrx.so`); no es compatible con llama.cpp, vLLM, TGI, Ollama ni Transformers.
- Latencia y throughput declarados: 48,6 tok/s decode B=1 (hasta 67,6 en edicion de codigo) y 1.091 tok/s de prefill a 4K, sobre `v0.0.1` del runtime.
- Requisitos adicionales: Linux, ROCm/hrx-system, `g++` C++20, `hipcc`/`clang-offload-bundler` en tiempo de compilacion, y opcionalmente NPU XDNA2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-W1.1 (este) | 549B MoE + 196,6B Engram, 1,55 bpw | no disponible | 48,6 tok/s decode, 1.091 tok/s prefill en Strix Halo | MIT | safetensors empaquetado HTR, runtime propio |
| DeepSeek-V4.1-Flash-1214-HTR-1.65BPW | misma base, 1,65 bpw (14 capas Fisher-hot reforzadas) | no disponible | no disponible | MIT | checkpoint hermano del mismo autor |
| DeepSeek-V4.1-Flash-1214-HTR-3.125BPW (K3Plus) | misma base, 3,125 bpw, casi sin perdida | no disponible | no disponible | MIT | checkpoint hermano del mismo autor |
| Releases publicos EXL3 a 1,55 bpw | misma base, cuantizacion EXL3 | no disponible | peor KL que HTR segun el autor (-27,5 % relativo) | no disponible | accesibles via runtime EXL |

## Limitaciones y advertencias

- Requiere un entorno de ejecucion no estandar: solo funciona con HTR-Loom-Serve-DeepSeek; llama.cpp, vLLM y Transformers no cargan estos pesos.
- Hardware muy especifico: Linux sobre AMD Strix Halo (`gfx1151`) con 128 GB de memoria unificada; el flujo de despliegue no esta soportado en otras GPUs.
- Cuantizacion extrema (media 1,55 bpw): aunque el autor reporta -27,5 % de KL frente a EXL3, a esta tasa de bits se espera degradacion en tareas sensibles; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados para cuantificar la perdida.
- Los datos de rendimiento (48,6 tok/s, 1.091 tok/s de prefill) proceden del autor y de la version v0.0.1 del runtime, sin verificacion independiente.
- El modelo base declara idiomas en, zh y multilingue; la calidad en otros idiomas, y en castellano en particular, no esta evaluada.
- Riesgo de alucinacion no cuantificado en la informacion disponible; conviene validacion en produccion.
- 103 GiB de tablas Engram viven en NVMe y se sirven mediante `io_uring` y cache W-TinyLFU (2 GiB, 12,30M filas), por lo que el rendimiento depende de la latencia y el ancho de banda del disco.
- Licencia MIT en este checkpoint, pero verificacion adicional recomendada sobre los terminos del modelo base DeepSeek-V4.1-Flash-1214 para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-W1.1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime / servidor OpenAI: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Release v0.0.1 del runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek/releases/tag/v0.0.1
- Benchmarks y analisis de calidad HTR frente a EXL3: https://github.com/HawgAuto/Deepseek-1214-HTR-vs-EXL3
- Checkpoint hermano 1,65 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Checkpoint hermano K3Plus 3,125 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
