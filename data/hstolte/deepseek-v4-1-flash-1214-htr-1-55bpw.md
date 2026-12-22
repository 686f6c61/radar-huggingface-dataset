# hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW

## Resumen

DeepSeek-V4.1-Flash-1214-HTR-1.55BPW es una cuantizacion mixta de precision de un modelo MoE de gran escala (549B parametros totales, 384 expertos enrutados con top-6 mas un experto compartido) derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El checkpoint ha sido producido por el usuario `hstolte` mediante el esquema de cuantizacion HTR-W1.1 (`generator="rdna24"`), que asigna bits fraccionarios (1.00, 1.25, 1.50, 2.00 y 2.50 bits por experto) mediante un problema de mochila global guiado por estadisticas de Fisher sobre los 15.360 expertos enrutados.

Su relevancia radica en que consigue que el modelo completo, incluyendo el backbone denso K5/K4 y el borrador especulativo DSpark-5 de 3 capas, quepa en memoria unificada de una unica placa AMD Strix Halo de 128 GB (108,55 GiB residentes, con 103 GiB de tablas Engram en NVMe). No es un formato estandar: requiere un runtime propio en C++20 (`HTR-Loom-Serve-DeepSeek`) y no se carga con llama.cpp, vLLM ni Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1 Flash), 40 capas, 384 expertos enrutados (top-6 + 1 compartido) + Engram de 196,6B |
| Parametros totales | 549B (MoE) + 196,6B Engram |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-W1.1 mixta (~1,55 bpw): 1.00 / 1.25 / 1.50 / 2.00 / 2.50 bits por experto; backbone denso y cabeza en K5/K4; DSpark-5 en K2.00 |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados HTR-W1.1 (no GGUF, no BF16/FP8 estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 549B parametros con 40 capas y 384 expertos enrutados por capa, seleccionando top-6 mas un experto compartido. El checkpoint incorpora ademas un modulo Engram de 196,6B parametros basado en tablas de n-gramas, que en esta cuantizacion reside en NVMe (103 GiB en formato `lm4`) y se sirve mediante `io_uring` con cache LRU. El backbone denso (K5/K4) y la cabeza de salida se mantienen en mayor precision que los expertos.

La cuantizacion HTR-W1.1 asigna bits fraccionarios por experto con un knapsack global guiado por estadisticas de Fisher bilaterales, lo que permite concentrar precision en los expertos mas sensibles. El checkpoint incluye un borrador especulativo DSpark-5 de 3 capas (K2.00) que se ejecuta junto al modelo principal. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`).
- Razonamiento y codigo, segun los benchmarks de fidelidad reportados por el autor sobre dominios de codigo y edicion de codigo.
- Soporte de tool calling mediante llamadas DSML (DeepSeek Markup Language) en el runtime HTR-Loom-Serve-DeepSeek.
- Decodificacion especulativa en tres niveles: FSM `|DSML|`, matcher de sufijos Deep-SAM (hasta K=47) y DSpark-5 (K=5) con Adaptive PAV y DICE 0-TV.
- Capacidades multilingues limitadas a ingles, chino y multilingue generico.
- Servidor compatible con OpenAI HTTP/SSE (`/v1/chat/completions`) con cache de prefijos.
- Opcion de usar el NPU XDNA2 de forma opcional junto a la GPU RDNA 4 (`gfx1151`).

## Casos de uso

- Inferencia local de un MoE de 549B en hardware de consumo profesional: el checkpoint permite ejecutar el modelo completo en una placa AMD Strix Halo de 128 GB sin offload de expertos, algo inviable con cuantizaciones de 4 bits o superiores.
- Edicion de codigo asistida en local: el autor reporta 59,47 tok/s en un workload de edicion de codigo con B=1 sobre HTTP, adecuado para asistentes de codigo de baja latencia en entornos sin acceso a la nube.
- Servidor OpenAI-compatible para integracion en pipelines existentes: el runtime expone `/v1/chat/completions` con tool calls DSML, por lo que puede conectarse a clientes que ya hablan el protocolo OpenAI.
- Evaluacion de tecnicas de cuantizacion mixta: el checkpoint y su repo de analisis (`Deepseek-1214-HTR-vs-EXL3`) sirven como referencia reproducible para comparar HTR-W1.1 frente a EXL3 a 1,55 bpw con metrica KL en fp64 sobre 196.608 tokens y 6 dominios.
- Despliegue con memoria restringida y almacenamiento NVMe: las tablas Engram en NVMe con `io_uring` y cache LRU permiten servir el modelo cuando la memoria unificada no puede albergar los 196,6B de Engram.
- Investigacion en decodificacion especulativa: el stack de tres niveles (FSM, Deep-SAM, DSpark-5) es un caso de estudio para medir aceleracion especulativa en modelos MoE cuantizados.
- Prefill de prompts largos: el autor reporta 1.091 tok/s de prefill a 4K de prompt, util para tareas de resumen o analisis de documentos extensos.

## Benchmarks y rendimiento

El autor reporta metricas de fidelidad y rendimiento en la model card, pero no benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Valor | Condiciones |
|---|---|---|
| KL full-vocabulary (fp64) | -27,5 % frente al mejor EXL3 comunitario a 1,55 bpw | 196.608 tokens, 6 dominios, profesor oficial FP8/FP4 |
| Throughput de generacion | 59,47 tok/s | HTTP, workload de edicion de codigo, B=1 |
| Throughput de prefill | 1.091 tok/s | Prompt de 4K |
| Peso residente | 108,55 GiB (105,00 GiB pesos + DSpark-5) | Memoria unificada de 128 GB |
| Engram en NVMe | 103,00 GiB (`lm4`) | `io_uring` + cache LRU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 108,55 GiB residentes (105,00 GiB de pesos objetivo mas el borrador DSpark-5), mas ~1,3 GiB de RSS en host; 103 GiB adicionales de Engram en NVMe.
- GPU recomendada: AMD Strix Halo (`gfx1151`, Radeon 8060S) con 128 GB de memoria unificada. Es el unico hardware soportado por el runtime.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) ni en A100/H100 de 80 GB sin offload, que el runtime no contempla.
- Opciones de despliegue: exclusivamente `HTR-Loom-Serve-DeepSeek` (C++20, `libhrx.so`, ROCm/hrx-system, `loom-compile`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 59,47 tok/s en generacion y 1.091 tok/s en prefill a 4K, segun el autor, con B=1.
- Requiere Linux, `g++` C++20 y `hipcc`/`clang-offload-bundler` en tiempo de compilacion para dos modulos HIP `.hsaco`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HTR-1.55BPW | 549B MoE + 196,6B Engram | no disponible | -27,5 % KL vs EXL3 a 1,55 bpw; 59,47 tok/s | MIT | Hugging Face, runtime propio |
| DeepSeek-V4.1-Flash-1214-HTR-1.65BPW | 549B MoE | no disponible | 14 capas Fisher-hot reforzadas | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-HTR-3.125BPW (K3Plus) | 549B MoE | no disponible | near-lossless segun el autor | MIT | Hugging Face |
| EXL3 comunitario a 1,55 bpw | 549B MoE | no disponible | referencia base de la comparativa KL | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint solo carga con `HTR-Loom-Serve-DeepSeek`; no funciona con llama.cpp, vLLM, Transformers ni Ollama.
- Requiere hardware muy especifico: AMD Strix Halo (`gfx1151`) con 128 GB de memoria unificada y Linux; no hay soporte para NVIDIA ni para GPUs de consumo estandar.
- La cuantizacion a 1,55 bpw implica perdida de fidelidad frente al modelo FP8/FP4 oficial; el autor reporta -27,5 % de KL frente a EXL3, pero no hay evaluaciones independientes.
- El modulo Engram reside en NVMe, por lo que el rendimiento depende de la latencia y el ancho de banda del almacenamiento y de la eficacia de la cache LRU.
- No se han publicado datos de sesgos, alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El soporte multilingue se limita a ingles, chino y multilingue generico; no hay datos de calidad por idioma.
- La licencia MIT del checkpoint no exime de verificar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` para uso comercial.
- El runtime es un proyecto de autor unico (`HawgAuto`) con 103 descargas y 0 likes en el momento de la consulta; no hay evidencia de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.55BPW
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime: https://github.com/HawgAuto/HTR-Loom-Serve-DeepSeek
- Benchmarks HTR vs EXL3: https://github.com/HawgAuto/Deepseek-1214-HTR-vs-EXL3
- Checkpoint hermano 1.65 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-1.65BPW
- Checkpoint hermano K3Plus 3.125 bpw: https://huggingface.co/hstolte/DeepSeek-V4.1-Flash-1214-HTR-3.125BPW
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
