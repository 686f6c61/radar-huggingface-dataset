# JMNI-Labs/Hy4.1-Flash-220B-Sinter-v4-Superalloy

## Resumen

Hy4.1-Flash-220B-Sinter-v4-Superalloy es un empaquetado ("ingot") de producción publicado por JMNI-Labs para el modelo Hy4.1-Flash de Tencent, con 220B de parámetros totales y 11,3B activos mediante arquitectura MoE (mixture of experts). El paquete combina los expertos MoE ruteados en formato Sinter v4 a 4,00 bpw con el tronco (spine) no-MoE del modelo tencent/Hy4.1-flash-INT4, un encoder de visión SigLIP2 de 27 capas y decodificación especulativa nativa, todo firmado y compilado para Metal 4 en Apple Silicon.

El objetivo del paquete no es solo la cuantización: introduce tablas Engram en BF16 sin pérdida de 118,02 GiB que se transmiten desde SSD NVMe, de modo que el modelo puede mantener contexto largo (hasta 1.000.448 tokens de KV en FP8) y visión siempre activa dentro de los 96 GB de memoria unificada de un Mac Studio M5 Ultra. Según las mediciones del autor, reduce la perplejidad retenida un 3,8% frente a la línea base INT4 y eleva el rendimiento hasta un 42,6% en decodificación concurrente (C=16).

Es relevante ahora para desarrolladores y equipos de investigación que quieran ejecutar un MoE de 220B con capacidades multimodales y contexto de un millón de tokens en hardware consumer de Apple, sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con attention MLA (multi-head latent attention), encoder de vision SigLIP2 27L y decodificacion especulativa nativa (MTP) |
| Parametros totales | 220B (220B total / 11,3B activos) |
| Parametros activos | 11,3B |
| Longitud de contexto | Hasta 1.000.448 tokens en KV FP8 (1M+); evaluado en prefill frio hasta 128K |
| Tipos de cuantizacion | Sinter v4 a 4,00 bpw (expertos MoE), spine INT4, KV en FP8, pesos en 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (otra) |
| Formato de pesos | safetensors, paquete nativo Metal 4 (Superalloy); tamano del repo 209,8 GB |

## Arquitectura y entrenamiento

El modelo es un MoE de 220B parámetros con 11,3B activos, donde los expertos ruteados se almacenan en formato Sinter v4 a 4,00 bpw y el tronco no-MoE proviene de tencent/Hy4.1-flash-INT4. Emplea attention MLA y decodificación especulativa nativa (MTP) con verificación adaptativa, un mecanismo de drafts que el autor puede desactivar en tiempo de ejecución con `--mtp-draft-tokens 0` (lo que reduce el rendimiento a unos 57 tok/s). El modelo base Sinter v4 (4.00 bpw) es un fine-tune sobre una cuantización de 4,00 bpw del modelo original.

Además de los pesos, el paquete incorpora un módulo Engram en BF16 de 118,02 GiB en SSD NVMe que se abstrae sin pérdida y sobresale del límite de memoria unificada: el modelo carga 77,27 GiB de pesos residentes (1,15 GiB menos que la línea base INT4), arranca en 9,9 s y mantiene 0,00 MB de crecimiento de swap durante la operación. La componente de visión es un SigLIP2 ViT de 27 capas con hasta 4.096 patches. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M+ tokens.
- Capacidades matemáticas y de código, evaluadas por el autor con pruebas sin unidades (`needle-checksum`, `math`, `code`, 12/12).
- Visión imagen-texto (image-text-to-text) mediante SigLIP2 27L, hasta 4.096 patches.
- Tool calling, function calling y salida estructurada con JSON Schema.
- Compatibilidad con APIs de tipo OpenAI (Chat, Completions), Anthropic Messages y Responses API.
- Modo de razonamiento controlable: soporte de `reasoning_effort: "none"` (o `"no_think"`) para respuestas directas sin tokens de pensamiento.
- Decodificación especulativa nativa (MTP) con verificación adaptativa.
- Recuperación y cancelación de KV cache funcionales (según smoke tests del autor).

## Casos de uso

- Atención al cliente automatizada multi-turno: el modelo puede mantener conversaciones largas y complejas gracias a la ventana de 1M+ tokens en KV FP8, lo que permite incluir historial completo de cliente y documentación sin pérdida de contexto.
- Generación de código en producción: el soporte de tool calling y JSON Schema permite integrarlo en pipelines de CI/CD para autocompletar, generar tests o aplicar patches con salida estructurada.
- Análisis de documentos muy largos con búsqueda en contexto: prefill evaluado con agujas hasta 128K (18/18 PASS) y ventana de 1M permiten resumir contratos, libros técnicos o expedientes extensos.
- Asistentes multimodales en escritorio Apple: al incluir SigLIP2 27L y ejecutarse en Metal 4 sobre Mac Studio M5 Ultra, se puede construir un asistente local que analiza capturas, diagramas o documentos escaneados sin subir datos a la nube.
- Servicio multi-usuario de baja/media concurrencia: hasta 399,3 tok/s en C=16 con 0,00 MB de swap permite atender a varios usuarios concurrentes en un único Mac Studio con 96 GB.
- Agentes con razonamiento multi-paso: la combinación de tool calling, contexto largo y modo `reasoning_effort` configurable encaja en flujos agente que alternan fases de planificación y ejecución.
- Evaluación de inferencia en Apple Silicon: como paquete firmado y reproducible, sirve para benchmarking de inferencia Metal 4 frente a cuantizaciones INT4.

## Benchmarks y rendimiento

Datos publicados por el autor (Mac Studio M5 Ultra, GPU de 80 cores, `--memory-limit 87G`, 0,00 MB de swap):

| Workload | Sinter v4 (4,00 bpw) | INT4 baseline | Delta |
|---|---:|---:|---:|
| Adaptive C=1 peak (4 dominios) | 102,6 tok/s (80,1 avg) | 80,3 tok/s | +27,8% |
| Coding directo (reasoning_effort="none") | 112,2 avg · 133,9 peak | 123,6 avg · 139,7 peak | — |
| C=1 no especulativo | 57,0 avg · 57,4 peak | 59,8 tok/s | -4,0% |
| C=2 sostenido | 130,5 tok/s (125,0 avg) | 130,4 tok/s | +0,1% |
| C=4 sostenido | 195,8 tok/s (179,7 avg) | 165,5 tok/s | +18,3% |
| C=8 sostenido | 277,9 tok/s (261,6 avg) | 217,8 tok/s | +27,6% |
| C=16 sostenido | 399,3 tok/s (383,5 avg) | 280,0 tok/s | +42,6% |
| Perplejidad retenida (806 tok) | 4,71 | 4,90 | -3,8% |

| Contexto | Prefill frio | TTFT | Decode profundidad (C=1) |
|---|---:|---:|---:|
| 4K | 3.630 tok/s | 1,13 s (warm prefix 124,3 ms) | — |
| 8K | 2.976 tok/s | 2,76 s | 97,6 tok/s (+30,7% vs INT4) |
| 16K | 4.162 tok/s | 3,92 s | — |
| 32K | 4.115 tok/s | 7,97 s | 114,0 tok/s (+51,2% vs INT4) |
| 64K | 3.982 tok/s | 16,49 s | 77,6 tok/s |
| 128K | 3.734 tok/s | 35,11 s | 66,8 tok/s |

Calidad y memoria: perplejidad 4,71 frente a 4,90 (-3,8%), con JSON -19,9%, prosa -11,1% y Python -1,6%. Los smoke tests de API y protocolo pasan 20/20; needles 18/18; evaluación de razonamiento 12/12; visión 2/2; y 0,00 MB de crecimiento de swap. No hay datos publicados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: 77,27 GiB de pesos residentes, más 118,02 GiB de tablas Engram en SSD NVMe; el autor recomienda elevar el límite wired a 88 GiB en macOS (`sudo sysctl iogpu.wired_limit_mb=90112`) y ejecutar con `--memory-limit 87G`.
- Hardware recomendado: Apple Silicon M5 Ultra con 96 GB o más de memoria unificada y macOS 27.x; es el único entorno validado por el autor ("apple10-metal4-tp1").
- GPU consumer compatibles: no disponible fuera de Apple Silicon. El paquete es nativo de Metal 4 y no está pensado para GPUs NVIDIA o AMD.
- Despliegue: runtime Superalloy (`superalloy run`) con `--memory-limit`, `--kv-cache-limit memory`, `--max-concurrency 16`, `--embedding-table-cache-size 448M/512M`, `--embedding-table-workers 32`, `--mtp-draft-tokens 7` y `--mtp-adaptive-verification`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 1,13 s en 4K (124,3 ms con prefijo en caliente) y 35,11 s en 128K; decodificación de 57 a 133,9 tok/s según modo y carga; hasta 399,3 tok/s en C=16.

## Comparativa con modelos similares

| Modelo | Params totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-220B-Sinter-v4-Superalloy | 220B / 11,3B | 1M+ KV FP8 | 102,6 tok/s C=1; 399,3 tok/s C=16; ppl 4,71 | Tencent Hy License 1.0 | HF (JMNI-Labs), formato Metal 4 |
| JMNI-Labs/Hy4.1-Flash-Sinter-v4-4.00bpw | 220B / 11,3B | no disponible | no disponible | Tencent Hy License 1.0 (según derivado) | HF |
| tencent/Hy4.1-flash-INT4 | 220B / 11,3B | no disponible | 80,3 tok/s C=1; 280,0 tok/s C=16; ppl 4,90 | Tencent Hy License 1.0 | HF |

## Limitaciones y advertencias

- Entorno muy restringido: el paquete solo está validado en Apple Silicon M5 Ultra (96 GB+) con macOS 27.x y runtime Superalloy; no hay garantías para otras GPUs ni runtimes convencionales (vLLM, llama.cpp, Ollama, TGI).
- Dependencia de SSD: 118,02 GiB de tablas Engram se transmiten desde NVMe, por lo que un SSD lento degradará el rendimiento y la latencia.
- Licencia Tencent Hy License 1.0 (otra): hay que revisar `LICENSE.md` antes de uso comercial; no es una licencia permisiva estándar.
- Riesgo de alucinación propio de un modelo de lenguaje de 220B, agravado en contextos largos si el KV cache no se recupera correctamente tras cancelaciones.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe, por lo que conviene validar en los idiomas de producción.
- Datos de benchmarks limitados: el autor publica métricas de rendimiento y perplejidad, pero no benchmarks estándar (MMLU, HumanEval, GSM8K); las cifras de calidad son autoinformadas y no verificadas por terceros.
- Perplejidad medida en una ventana corta (806 tokens con Engram): no equivale a una evaluación en 128K o 1M.
- El décodage sin especulación pierde rendimiento (-4,0%): si se desactiva MTP, hay que reajustar expectativas de throughput.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Hy4.1-Flash-220B-Sinter-v4-Superalloy
- Modelo base Sinter v4 (4.00 bpw): https://huggingface.co/JMNI-Labs/Hy4.1-Flash-Sinter-v4-4.00bpw
- Modelo base INT4 de Tencent: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Superalloy: https://superalloy.dev
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
