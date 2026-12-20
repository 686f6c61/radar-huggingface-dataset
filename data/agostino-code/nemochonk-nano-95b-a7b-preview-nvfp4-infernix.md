# agostino-code/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Infernix

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4-Infernix es un artefacto preconvertido en formato Infernix v3 (`.infernix`) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (identificado en la model card como Mistral 5 Nano 95B-A7B), publicado por el usuario agostino-code. Se trata de una cuantizacion mixta de precision reducida disenada especificamente para ejecutarse en NVIDIA DGX Spark (GB10, arquitectura `sm_121a`) con 128 GiB de memoria unificada.

El modelo base es un Mixture-of-Experts de 95.000 millones de parametros totales con 7.000 millones activos por token (ratio A7B), lo que permite una ventana de contexto de hasta 1.048.576 tokens en un unico DGX Spark con aproximadamente 36,3 GiB de margen libre. La receta de cuantizacion combina MXFP4 g32 en los expertos enrutados, NVFP4 en las proyecciones densas del tronco, FP8 en la cabeza de salida y BF16 en las proyecciones pequenas y embeddings, dando un artefacto de unos 54 GiB (53,5 GiB residentes en GPU).

Su relevancia radica en que demuestra que un MoE de casi 100.000 millones de parametros puede servirse en hardware de escritorio con memoria unificada manteniendo decodificacion de ~50-59 tok/s y prefill por encima de 2.000 tok/s, algo impensable en un formato BF16 convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Mistral 5 Nano 95B-A7B |
| Parametros totales | ~95B (segun nombre del modelo base) |
| Parametros activos | ~7B (segun nombre del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 g32 (expertos), NVFP4 (tronco denso), FP8 (cabeza de salida), BF16 (proyecciones pequenas y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.infernix` (Infernix v3) |
| Tamano del artefacto | ~54 GiB (53,5 GiB residentes en GPU) |
| Hardware objetivo | NVIDIA DGX Spark (GB10, `sm_121a`), 128 GiB memoria unificada |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 95B parametros totales y 7B activos por token. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO, por lo que esos datos figuran como no disponibles.

La innovacion tecnica destacable reside en la receta de cuantizacion `nemochonk_nanonvfp4`, que aplica precisiones distintas segun el tipo de tensor: los expertos enrutados se importan verbatim en MXFP4 con granularidad de grupo 32, las proyecciones densas del tronco se cuantizan en NVFP4 con soporte de prefill A4×W4 mediante Tensor Cores TMA+MMA en las dimensiones K ∈ {768, 1536, 3072, 12288}, la cabeza de salida se almacena en FP8 y las proyecciones pequenas y embeddings permanecen en BF16. El motor Infernix v3 incluye ademas decodificacion especulativa con Multi-Token Prediction (MTP) configurado con K=4.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 1M tokens.
- Razonamiento y generacion de codigo heredados del modelo base Mistral 5 Nano 95B-A7B (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa via MTP K=4 en el motor Infernix.
- Prefill acelerado con NVFP4 A4×W4 sobre Tensor Cores en dimensiones K especificas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la model card.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Servicio de inferencia local en DGX Spark: el artefacto esta optimizado para `infernix-serve` sobre GB10 con `sm_121a`, permitiendo desplegar un MoE de 95B en un unico nodo con 128 GiB unificados y ~36 GiB de margen para el contexto.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros completos, bases de codigo o expedientes largos en una sola pasada sin chunking, con TTFR de ~845 ms en `d=0` y ~2,5 s en `d=4096`.
- Generacion de codigo asistida con contexto de repositorio: el modelo puede ingerir repositorios completos en un unico prompt gracias al millon de tokens de contexto, manteniendo ~52-59 tok/s de decodificacion.
- Prototipado de agentes multi-paso: el motor soporta MTP para decodificacion especulativa, lo que reduce la latencia por token en flujos de razonamiento encadenado.
- Evaluacion de cuantizacion NVFP4/MXFP4: el artefacto sirve como referencia reproducible para investigar el impacto de precisiones reducidas en MoE de gran escala sobre hardware Blackwell.
- Despliegue en entornos de borde con memoria unificada: al residir en 53,5 GiB, deja espacio para KV cache de contexto largo en un unico dispositivo sin necesidad de sharding multi-GPU.
- Benchmarking de motores de inferencia: la model card publica resultados de `llama-benchy` con `--exact-tg`, util como baseline para comparar motores alternativos en GB10.

## Benchmarks y rendimiento

Resultados publicados en la model card con `infernix-serve`, prefill NVFP4-A4, limite de 1M de contexto, MTP K=4, 3 ejecuciones, `--exact-tg` y coherencia `PASSED`:

| Profundidad | Carga | Prefill (`pp2048`) | Decode (`tg128`) | TTFR |
|---|---|---:|---:|---:|
| `d=0` | `pp2048+tg128` | 2.199,8 ± 16,5 tok/s | 58,96 ± 2,18 tok/s | 844,9 ms |
| `d=4096` | `pp2048+tg128` | 2.207,3 ± 3,2 tok/s | 51,85 ± 2,29 tok/s | 2.527,8 ms |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio residente: 53,5 GiB de pesos en GPU; el artefacto completo ocupa ~54 GiB.
- Memoria total recomendada: 128 GiB de memoria unificada (DGX Spark GB10), con ~36,3 GiB libres para KV cache tras cargar los pesos con contexto de 1M.
- GPU objetivo: NVIDIA DGX Spark (GB10, `sm_121a`). No se garantiza compatibilidad con otras arquitecturas porque el formato `.infernix` y las instrucciones NVFP4 A4×W4 dependen de Tensor Cores Blackwell.
- Cabe en GPU consumer: no disponible; el tamano de 53,5 GiB excede cualquier GPU consumer actual (RTX 4090 24 GiB, RTX 5090 32 GiB).
- Opciones de despliegue: `infernix-serve` (motor del autor, repositorio Infernix-dgx-spark-gb10). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill ~2.200 tok/s y decode ~52-59 tok/s segun los datos de la model card en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NVFP4-Infernix | 95B totales / 7B activos | 1M tokens | Apache-2.0 | DGX Spark GB10 (`sm_121a`) | Hugging Face, formato `.infernix` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible en esta ficha | Apache-2.0 | Generico (formato original del modelo base) | Hugging Face |
| Otros MoE ~100B con 7B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa documentada es con el modelo base sin cuantizar, del que este artefacto deriva. No se dispone de datos de rendimiento del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato `.infernix` y las instrucciones NVFP4 A4×W4 requieren GPU Blackwell (`sm_121a`); no es portable a CUDA anterior ni a CPU.
- Dependencia de un motor propio: solo se documenta `infernix-serve`; no hay soporte conocido en vLLM, llama.cpp, Ollama o TGI.
- Cuantizacion agresiva: MXFP4 y NVFP4 pueden degradar la calidad respecto al modelo base en tareas sensibles a precision numerica; no se publican evaluaciones de calidad mas alla de la comprobacion de coherencia.
- Sin datos de idiomas: no se especifica que idiomas soporta el modelo base, lo que impide garantizar rendimiento en castellano u otros idiomas.
- Sin datos de sesgos ni de alucinacion: la model card no documenta evaluaciones de sesgo, toxicidad o tasas de alucinacion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Mistral subyacente antes de produccion.
- El autor agostino-code es un publicador individual, no Mistral AI; la calidad del proceso de conversion no esta auditada externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agostino-code/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Infernix
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor Infernix para DGX Spark GB10: https://github.com/agostino-code/Infernix-dgx-spark-gb10
