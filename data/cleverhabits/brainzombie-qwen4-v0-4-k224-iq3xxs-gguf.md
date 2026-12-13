# cleverhabits/brainzombie-qwen4-v0.4-k224-iq3xxs-gguf

## Resumen

brainzombie-qwen4-v0.4-k224-iq3xxs-gguf es una cuantización GGUF del modelo Qwen4-35B-A3B, publicada por el usuario cleverhabits. Se trata de un checkpoint derivado de la arquitectura Qwen4-35B-A3B (un modelo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token), que combina la cuantización de 3 bits GSQ-RCO del ISTA-DASLab con una tabla de embeddings por capa (PLE) en IQ4_NL tomada de unsloth. El resultado son dos shards que, en conjunto, ocupan 26 GB en el repositorio.

El objetivo declarado del autor es ofrecer un checkpoint autónomo (sin wrappers ni adaptadores externos) capaz de caber en una GPU de consumo de 16 GB de VRAM, manteniendo la tabla PLE en RAM del sistema mediante mmap. Está afinado para uso interactivo en CLI de programación (Aider, OpenCode), diagnóstico de sistemas y rechazo de premisas falsas, con tiempos de respuesta declarados por debajo de 2 segundos en configuraciones de stock de llama.cpp y LM Studio.

La relevancia de esta ficha radica en que documenta un caso de empaquetado y cuantización agresiva de un modelo MoE grande para hardware de consumo, con decisiones técnicas concretas (separación en dos shards, decodificación especulativa draft-mtp, KV cache en q8_0) que condicionan su despliegue. No obstante, la información disponible proviene exclusivamente de la model card del autor y de los metadatos de Hugging Face; no hay benchmarks independientes ni documentación del modelo base más allá de lo citado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con GatedDeltaNet y Per-Layer Embeddings (PLE); incluye capa MTP (blk.40) para decodificación especulativa |
| Parámetros totales | 52.246.808.448 (dato de safetensors del modelo base); el nombre comercial indica 35B totales / 3B activos |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 8.192 tokens en la configuración de referencia (`-c 8192`); el autor menciona rollouts de hasta 16.384 tokens con `reasoning_effort='high'` |
| Tipos de cuantización | MoE activo en IQ3_XXS (3 bits); tabla PLE en IQ4_NL; KV cache en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token. La model card del checkpoint cuantizado menciona explícitamente una arquitectura híbrida con capas GatedDeltaNet (atención recurrente con estado) y Per-Layer Embeddings (PLE), una tabla de embeddings por capa que en esta cuantización se separa en un shard independiente de 10,73 GiB. Además, incorpora una capa MTP (Multi-Token Prediction) en `blk.40`, utilizada para decodificación especulativa con `--spec-type draft-mtp`.

El proceso de cuantización combina dos fuentes: el MoE activo en IQ3_XXS procede de la cuantización GSQ-RCO de ISTA-DASLab, y el shard PLE en IQ4_NL es idéntico al del repositorio unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL). El autor indica que el checkpoint incluye pesos de parada calibrados y un esfuerzo de razonamiento por defecto en `'low'`, embebido en el GGUF. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base; la model card no lo detalla.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento interno (etiquetas think), configurable mediante `reasoning_effort` (`low` por defecto, `high` para trazas más largas).
- Programación interactiva en CLI: edición quirúrgica de código, generación de git-diffs multiarchivo y bucles de autorreparación con `python3 -I -m unittest`.
- Integración con agentes de código como Aider y OpenCode, según pruebas del autor (3/3 tareas multiarchivo).
- Rechazo de premisas falsas y pushback antisesgo en sesiones de depuración (Linux, asyncio, sysctl), declarado al 100% en las pruebas del autor.
- Salida temprana honesta: detiene la generación y solicita archivos faltantes en lugar de inventar código no visto.
- Verificaciones de sistemas: comprobaciones de RFC, CIDR y suites de tests de algoritmos en Python.
- Soporte de decodificación especulativa mediante la capa MTP integrada.
- Capacidades multilingües: no disponible (la model card no las detalla).
- Tool calling / function calling: no documentado explícitamente en la información disponible.

## Casos de uso

- Programación interactiva con Aider: el modelo está ajustado para ediciones rápidas (0,7-2,1 s) y bucles de compilación/test, por lo que encaja en flujos de pair-programming en terminal donde la latencia baja importa más que las respuestas largas.
- Agente de código en OpenCode: soporta git-diffs multiarchivo y autorreparación con unittest, adecuado para tareas de refactorización acotadas verificables por tests.
- Diagnóstico de sistemas y troubleshooting: las pruebas del autor incluyen verificación de RFC, CIDR y `sysctl`, lo que lo hace útil para asistencia en configuración de red y depuración de Linux.
- Detección de premisas falsas en soporte técnico: el modelo refuta afirmaciones incorrectas en lugar de aceptarlas, útil en asistentes de depuración donde el usuario parte de una hipótesis errónea.
- Despliegue en GPU de consumo de 16 GB: con los dos shards y mmap del PLE en RAM, permite ejecutar un MoE de 35B en una RTX 5060 Ti, ideal para estaciones de trabajo modestas.
- Edición de código con verificación automática: la combinación de salida temprana honesta y bucles de unittest permite integrarlo en pipelines de CI/CD para parcheo automático con validación.
- Asistente conversacional multi-turno con estado: la arquitectura GatedDeltaNet con `cache_prompt=true` y KV en q8_0 mantiene estabilidad en sesiones de 6 turnos con cambios de restricciones.

## Benchmarks y rendimiento

Los datos disponibles son métricas de usabilidad medidas por el autor, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K no se reportan).

| Métrica | Valor medido | Configuración |
|---|---|---|
| Tiempo mediano hasta respuesta (un turno) | 1,61 s | llama-server stock con draft-mtp, n-max 2 |
| Tiempo mediano hasta respuesta (multiaarchivo, 6 turnos) | 3,56 s | ídem |
| Tasa de salida temprana honesta (<2 s) | 100% (0,74-1,97 s, 76-149 tokens) | ídem |
| Refutación de premisas falsas | 100% | ídem |
| Fiabilidad multiarchivo en Aider/OpenCode | 100% (3/3) | ídem |
| Estabilidad en 6 turnos con cambio de restricciones | 100% (2/2) | cache_prompt=true, KV q8_0 |
| Comprobaciones de sistemas y código | 100% (8/8) | ídem |
| VRAM pico medida | 13.787 MiB | RTX 5060 Ti 16 GB |
| Throughput | 90,0 tok/s | ídem |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13.787 MiB pico en la configuración de referencia (shard 1 en VRAM, shard 2 PLE en RAM del sistema vía mmap).
- GPU verificada: NVIDIA GeForce RTX 5060 Ti 16 GB (compute capability 12.0, 16.311 MiB totales, 2.524 MiB libres).
- Cabe en GPU de consumo de 16 GB; no se documenta su comportamiento en GPUs de 8 o 12 GB.
- RAM del sistema: se recomiendan al menos 24 GiB disponibles más NVMe rápido para el mmap del shard PLE de 10,73 GiB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) y LM Studio de forma nativa con los dos shards separados. No se debe fusionar con `llama-gguf-split --merge` para Ollama en una GPU de 16 GB, ya que impide la colocación externa del PLE en RAM.
- Comando de referencia: `llama-server -m ...-00001-of-00002.gguf -c 8192 -b 2048 -ub 512 -np 1 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 2 --jinja`.
- Restricción técnica: mantener `-ub >= spec_draft_n_max + 2` para evitar el assert `GGML_ASSERT(n_ubatch > n_keep_tail)` en el rollback especulativo de GatedDeltaNet.
- Throughput medido: 90,0 tok/s en la configuración indicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cleverhabits/brainzombie-qwen4-v0.4-k224-iq3xxs-gguf | 35B totales / 3B activos | 8.192 (hasta 16.384 con effort high) | IQ3_XXS + IQ4_NL PLE | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | GSQ-RCO 3 bits | Apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | UD-Q4_K_XL entre otras | Apache-2.0 | Hugging Face |

Los tres modelos comparados son los ancestros directos del checkpoint; no se dispone de datos de benchmarks independientes para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Compatibilidad restringida: pensado para llama.cpp y LM Studio; no fusionar los shards para Ollama en GPU de 16 GB.
- Requiere dos shards y al menos 24 GiB de RAM del sistema más NVMe rápido para el mmap del PLE; sin ello, el rendimiento se degrada por thrashing de disco.
- El modo de razonamiento por defecto es `'low'`, lo que limita las trazas de verificación a unos 20-115 tokens; para matemáticas o rollouts largos hay que pasar `reasoning_effort='high'`.
- Ajustado para ingeniería interactiva, no para competiciones de matemáticas ni monólogos de 40 segundos; su rendimiento en tareas de razonamiento extenso no está documentado.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación independientes; las métricas de la model card son autoinformadas por el autor y no verificadas externamente.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B y de las cuantizaciones de ISTA-DASLab y unsloth.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; sin validación comunitaria.
- No se documenta soporte explícito de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esa interfaz.

## Enlaces

- Hugging Face: https://huggingface.co/cleverhabits/brainzombie-qwen4-v0.4-k224-iq3xxs-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantización unsloth (shard PLE): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Issue de referencia sobre GatedDeltaNet y draft-mtp: unsloth#22984 (citado en la model card; no se proporciona URL directa)
