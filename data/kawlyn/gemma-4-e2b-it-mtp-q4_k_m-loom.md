# Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom

## Resumen

Paquete de inferencia para AMD Loom (`hrx-loom v0.3.0`) del modelo Gemma 4 E2B-it en cuantización Q4_K_M, con soporte nativo de MTP (multi-token prediction) en Q8_0 y decodificación especulativa (`draft_depth=3`). Lo publica el usuario Kawlyn y toma los pesos de `unsloth/gemma-4-E2B-it-GGUF` (revisión `0314792d7f1f7e229411f620751375812bb9faf2`), combinando el fichero principal `gemma-4-E2B-it-Q4_K_M.gguf` (3,11 GB) con el borrador `mtp-gemma-4-E2B-it.gguf` (97,8 MB).

El interés del paquete es que exprime GPUs AMD RDNA 4 (RX 9070 XT de 16 GB y RX 9060 de 8 GB, `gfx1201`) mediante `loom-serve` y streaming PLE, alcanzando entre 129 y 357 tok/s de decodificación y hasta 16,1K tok/s de prefill con ventana de contexto de 32K. Incluye presets diferenciados (`chat-16gb` y `chat-8gb`) y comparativas frente a `llama.cpp` ROCm `b12973` con `draft-mtp`.

Se trata de un repositorio recién creado (24 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, por lo que la información disponible procede íntegramente de su model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B-it, transformer; el paquete añade decodificación especulativa MTP) |
| Parámetros totales | no disponible (denominación E2B en el modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (presets `chat-16gb` y `chat-8gb`) |
| Tipos de cuantización | Q4_K_M para los pesos principales; Q8_0 para el módulo MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-E2B-it-Q4_K_M.gguf` de 3,11 GB y `mtp-gemma-4-E2B-it.gguf` de 97,8 MB) |

## Arquitectura y entrenamiento

El paquete empaqueta el modelo base Gemma 4 E2B-it (variante instruct) en GGUF cuantizado a Q4_K_M y le añade un módulo de MTP (multi-token prediction) cuantizado en Q8_0, usado como draft para decodificación especulativa con profundidad `draft_depth=3`. La inferencia corre sobre `hrx-loom v0.3.0` (`loom-serve`), que aplica streaming PLE y presets de memoria específicos por GPU: `chat-16gb` para tarjetas de 16 GB (`memory_bytes=15000000000`) y `chat-8gb` para 8 GB (`memory_bytes=7500000000`, con `ctx=32768, rows=1, pf=512, d=3`).

No se proporcionan detalles en la información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se documenta una innovación arquitectónica propia más allá del esquema de decodificación especulativa con MTP y el streaming PLE descrito.

## Capacidades

- Generación de texto y modo instruct (`-it` en la denominación del modelo base).
- Decodificación especulativa mediante MTP con `draft_depth=3`, que acelera la generación autoregresiva.
- Ventana de contexto de 32K tokens.
- Optimizada para despliegue local en GPUs AMD RDNA 4 (RX 9070 XT y RX 9060) con `loom-serve` o Lemonade Server.
- No se dispone de información sobre tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión, audio ni otras capacidades multilingües.

## Casos de uso

- Inferencia local en escritorio con GPU AMD: el paquete ejecuta el modelo con 32K de contexto sobre una RX 9070 XT de 16 GB o una RX 9060 de 8 GB, usando los presets `chat-16gb` y `chat-8gb` sin ajustes manuales de memoria.
- Asistentes de chat de baja latencia: con TTFT de 11,0 ms en el caso `short` y 11,4 ms en `essay`, resulta adecuado para interfaces conversacionales donde la respuesta inicial debe ser casi inmediata.
- Generación de código asistida: el caso `code` alcanza 357,4 tok/s de decodificación, lo que permite autocompletado y generación de fragmentos de código con retroalimentación interactiva.
- Procesamiento de prompts largos: el prefill llega a 13.691,2 tok/s en `1k_pp` y 16.052,1 tok/s en `8k_dec`, útil para resúmenes y análisis de documentos extensos dentro de la ventana de 32K.
- Servidor local compatible con Lemonade: la instalación con `lemonade pull Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom` integra el modelo en un servidor de inferencia local sin compilar desde cero.
- Prototipado de decodificación especulativa en RDNA 4: el repo sirve como referencia reproducible para medir MTP frente a `llama.cpp` ROCm con `draft-mtp`, con métricas de TTFT, decodificación y prefill.
- Evaluación de memoria en GPUs de 8 GB: el preset `chat-8gb` con `rows=1` y PF 512 sirve para validar despliegues de contexto completo en tarjetas de gama media.

## Benchmarks y rendimiento

Resultados publicados en la model card para RX 9070 XT, comparando Loom MTP (`d=3`) con `llama.cpp` ROCm `b12973` (`draft-mtp`):

| Caso | Loom TTFT (ms) | `llama-mtp` TTFT (ms) | Loom dec (tok/s) | `llama-mtp` dec (tok/s) | Loom pp (tok/s) | `llama-mtp` pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 11,0 | 191,1 | 129,3 | 34,0 | 1908,2 | 109,9 |
| `essay` | 11,4 | 450,9 | 247,0 | 103,1 | 2459,3 | 62,1 |
| `code` | 13,9 | 25,9 | 357,4 | 163,0 | 2442,5 | 1311,1 |
| `1k_pp` | 74,6 | 95,2 | 222,1 | 74,4 | 13691,2 | 10719,8 |
| `2k_dec` | 132,5 | 165,1 | 199,4 | 96,8 | 15338,3 | 12311,9 |
| `8k_pp` | 563,0 | 604,8 | 168,8 | 81,0 | 14245,8 | 13262,6 |
| `8k_dec` | 500,5 | 605,5 | 289,6 | 127,6 | 16052,1 | 13269,1 |

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de benchmarks para la configuración de 8 GB (RX 9060) no se publican en la model card.

## Requisitos de hardware

- GPU AMD RDNA 4: RX 9070 XT (16 GB, `gfx1201`) y RX 9060 (8 GB), con presets `chat-16gb` y `chat-8gb` respectivamente.
- Memoria configurada en el preset: aproximadamente 15 GB para `chat-16gb` y 7,5 GB para `chat-8gb`.
- Tamaño de pesos: 3,11 GB (Q4_K_M) más 97,8 MB (MTP Q8_0), por lo que el fichero cabe sobradamente en tarjetas de 8 GB; el límite real lo marca la ventana de 32K y las estructuras de estado.
- Opciones de despliegue: `loom-serve` con `--device='amdgpu://?completion_spin_ns=4294967295'`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib` y `--workers=8`; o Lemonade Server mediante `lemonade pull`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput medidos en RX 9070 XT: TTFT de 11,0 a 563,0 ms según el caso, decodificación de 129,3 a 357,4 tok/s y prefill de 1908,2 a 16.052,1 tok/s.
- No se han publicado mediciones para la RX 9060 ni requisitos de CPU, RAM del sistema o almacenamiento.

## Comparativa con modelos similares

| Aspecto | Este paquete (Gemma 4 E2B-it Q4_K_M + MTP, Loom) | `llama.cpp` ROCm `b12973` (`draft-mtp`) | Otros modelos de la categoría |
|---|---|---|---|
| Parámetros | No disponible | Mismo modelo base | No disponible |
| Contexto | 32.768 tokens | No especificado en la card | No disponible |
| Decodificación (RX 9070 XT, caso `code`) | 357,4 tok/s | 163,0 tok/s | No disponible |
| TTFT (caso `short`) | 11,0 ms | 191,1 ms | No disponible |
| Licencia | Apache 2.0 | No especificada | No disponible |
| Disponibilidad | Hugging Face, Lemonade y `loom-serve` | Repositorio de llama.cpp | No disponible |

La única comparación documentada es frente a `llama.cpp` ROCm con `draft-mtp`; no se ofrecen referencias a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni indicios de uso en producción.
- No se especifican los idiomas soportados en la ficha; el comportamiento multilingüe no está garantizado.
- No hay datos de benchmarks académicos (MMLU, HumanEval, GSM8K) que permitan comparar calidad frente a otros modelos.
- No se documenta compatibilidad con hardware fuera de GPUs AMD RDNA 4 (RX 9070 XT y RX 9060); utilizarlo en NVIDIA u otras GPUs requeriría otros backends no descritos.
- La inferencia depende de `hrx-loom v0.3.0` y de presets con valores de memoria fijos; un cambio de GPU o de contexto puede exigir reajustar `--memory_bytes`, `--state_slab_bytes` y `--weight_slab_bytes`.
- Las mediciones publicadas corresponden solo a la RX 9070 XT; el rendimiento en la RX 9060 no se ha cuantificado.
- La licencia Apache 2.0 cubre el paquete, pero no se detallan condiciones adicionales del modelo base más allá de la referencia a `unsloth/gemma-4-E2B-it-GGUF`.
- Riesgo de alucinación y sesgos: no hay información específica en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawlyn/gemma-4-e2b-it-mtp-q4_k_m-loom
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF (revisión `0314792d7f1f7e229411f620751375812bb9faf2`)
- Repositorio y panel interactivo: https://kawlyn.github.io/rx9070xt-loom-models/
