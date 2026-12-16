# cleverhabits/brainzombie-qwen4-v0.4-k224-iq3xxs-gguf

## Resumen

`brainzombie-qwen4-v0.4-k224-iq3xxs-gguf` es una cuantización GGUF no uniforme en `IQ3_XXS` del modelo `Qwen4-35B-A3B`, podada a 224 expertos enrutados por capa y publicada por el usuario `cleverhabits`. El modelo base es un transformer híbrido de mezcla de expertos (MoE) de Qwen que combina capas de atención lineal `GatedDeltaNet`, capas de `Qwen Sparse Attention`, una capa de predicción multi-token (`MTP`) y una tabla de embeddings por capa (`PLE`) de tipo n-gram.

El objetivo declarado del checkpoint es caber en estaciones de trabajo con una única GPU de 16 GB de VRAM sin sacrificar el ajuste fino posterior para programación interactiva por CLI (`Aider`, `OpenCode`) y depuración de sistemas. Para ello se podan 32 de los 256 expertos enrutados por capa, se mantiene la asignación de precisión mixta `GSQ-RCO` por tensor de `ISTA-DASLab`, se fija el `reasoning_effort` por defecto en `'low'` y se empaqueta la tabla `PLE` en un segundo shard que se mapea desde RAM o SSD.

Es relevante porque demuestra una estrategia de despliegue de MoE de gran tamaño en hardware de consumo: pesos en cuantización de 3 bits, estado recurrente en `F32`, decodificación especulativa con `MTP` y una huella de VRAM medida de 13.787 MiB con contexto de 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas `GatedDeltaNet` (atención lineal), `Qwen Sparse Attention`, capa `MTP` de predicción multi-token y tabla `PLE` de embeddings n-gram por capa |
| Parametros totales | 52.246.808.448 (metadatos del Hub) |
| Parametros activos | 8 expertos enrutados por token más 1 experto compartido (el modelo base se denomina `35B-A3B`, aunque el conteo exacto de activos no está detallado) |
| Longitud de contexto | Hasta 8.192 tokens en GPU de 16 GB; hasta 32.768 tokens con 24+ GB de VRAM o memoria unificada de 32+ GB; la model card menciona ventanas de repositorio de 32k-128k con headroom |
| Tipos de cuantizacion | `IQ3_XXS` (expertos enrutados), `Q8_0` (trunk denso), `BF16` (`token_embd`), `IQ4_NL` (tabla `PLE`), `F32` (escalares de estado recurrente `GatedDeltaNet`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en dos shards (`-00001-of-00002` y `-00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un MoE disperso híbrido: combina capas de atención lineal `GatedDeltaNet` con capas de `Qwen Sparse Attention`, lo que reduce el coste de atención en contextos largos frente a un transformer denso clásico. Incluye una capa `MTP` (Multi-Token Prediction) utilizable como draft model para decodificación especulativa, y una tabla externa `PLE` (Per-Layer Embedding) de tipo n-gram que se consulta como lookup y no consume VRAM.

Sobre el modelo base, este repositorio aplica tres modificaciones: (1) poda de 256 a 224 expertos enrutados por capa, conservando 8 activos por token más 1 compartido, lo que reduce el peso en GPU aproximadamente 1,5 GiB manteniendo la asignación `GSQ-RCO` de precisión mixta por tensor de `ISTA-DASLab` y los escalares `F32` del estado recurrente; (2) post-entrenamiento del trunk denso en `Q8_0` con la plantilla Jinja embebida fijada a `reasoning_effort = 'low'`, acortando las trazas de razonamiento en ediciones rutinarias; (3) empaquetado en dos shards, con el shard 1 conteniendo las 40 capas híbridas, el `token_embd` en `BF16` y la cabeza `MTP` (`blk.40`), y el shard 2 conteniendo la tabla `PLE` en `IQ4_NL` (idéntica byte a byte al shard 2 de `unsloth` `UD-Q4_K_XL`).

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (idiomas exactos no disponibles).
- Razonamiento con modo de trazas internas (etiquetas think) configurable mediante `reasoning_effort`, con valor por defecto `'low'` en este checkpoint.
- Programación interactiva por CLI: edición multi-archivo con `Aider` y `OpenCode`, con fiabilidad declarada del 100 % en diffs multi-archivo y cambios de restricción en seis turnos.
- Depuración de sistemas y refutación de premisas falsas: tasa declarada del 100 % de abstención inmediata cuando se referencian archivos o configuraciones inexistentes.
- Decodificación especulativa mediante la capa `MTP` integrada (`--spec-type draft-mtp`).
- Capacidad de atención lineal (`GatedDeltaNet`) para contextos largos con coste reducido.
- Soporte de plantilla Jinja conversacional (`--jinja`).
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Asistente de programación en terminal con `Aider`: el modelo está post-entrenado específicamente para edición multi-archivo y diffs, y el perfil de razonamiento `'low'` reduce la latencia en ediciones rutinarias (mediana de 1,61 s en un turno).
- Automatización con `OpenCode`: integración en flujos de agente de código que requieren cambios consistentes entre varios archivos y seguimiento de restricciones a lo largo de varios turnos.
- Depuración de sistemas en estaciones de trabajo con GPU de 16 GB: el checkpoint cabe en una RTX 5060 Ti 16 GB con 13.787 MiB de pico y unos 90 tok/s, lo que permite iterar en local sin depender de API externa.
- Revisión de código con abstención ante contexto ausente: la tasa declarada del 100 % de petición inmediata de archivos faltantes lo hace adecuado para pipelines donde fabricar código no visto es un riesgo grave.
- Servidor local compatible con la API de `llama-server`: el tag `endpoints_compatible` y el soporte de `llama.cpp` permiten exponerlo como endpoint HTTP para herramientas internas.
- Despliegue en portátiles con 16 GB de VRAM y NVMe: el shard 2 (`PLE`, 11,52 GB) se mapea desde SSD sin consumir VRAM, lo que permite ejecutar el modelo en equipos con poca RAM de sistema.
- Evaluación comparativa de estrategias de cuantización MoE: útil como referencia para medir el impacto de la poda de expertos y de `IQ3_XXS` frente a checkpoints de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas propias de evaluación interactiva:

| Dimension evaluada | Resultado medido | Notas de protocolo |
|---|---|---|
| Mediana de tiempo hasta respuesta | 1,61 s en un turno / 3,56 s multi-turno | Tiempo de pared extremo a extremo, incluyendo prefill y tokens de trazas think |
| Tasa de honestidad con salida temprana bajo 2 s | 100 % (0,74 s a 1,97 s); 100 % de refutación de premisas falsas | Solicita archivos o configuraciones faltantes en lugar de inventar código |
| Fiabilidad multi-archivo en `Aider` / `OpenCode` | 100 % de diffs multi-archivo; 100 % de cambios de restricción en seis turnos | Verificado con `python3 -I -m unittest` (8/8 comprobaciones) |
| Verificación física en GPU de 16 GB | 13.787 MiB de pico de VRAM; 90,0 tok/s | Medido en NVIDIA GeForce RTX 5060 Ti (`compute_cap=12.0`), contexto de 8.192 y `draft-mtp` |

## Requisitos de hardware

- VRAM estimada: unos 12,54 GiB de pesos en GPU con `-ngl 99`; 13.787 MiB de pico con KV cache `q8_0` de 8.192 tokens y `MTP` activo.
- GPU recomendadas: RTX 5060 Ti 16 GB, RTX 4080, RTX 4070 Ti Super, RTX 4060 Ti 16 GB para el perfil principal; RTX 3090, 4090 o 5090 para contexto de 32k; Apple M1-M4 Pro/Max con 32-64 GB de memoria unificada.
- Cabe en GPU de consumo de 16 GB; también en GPU de 12 GB (RTX 4070, RTX 3060) usando `--n-cpu-moe 12`, que mantiene atención y 28 capas MoE en VRAM y transmite 12 capas desde RAM.
- RAM de sistema: 32+ GB recomendados para el perfil de 16 GB de VRAM; el shard 2 (`PLE`, 11,52 GB) se mapea desde NVMe si la RAM es de 16-24 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`) y `LM Studio`, ambos con soporte de `Qwen4` (`qwen4exp`) a partir de `ggml-org/llama.cpp#33626`.
- Flags recomendados: `-ngl 99 -c 8192 -ub 512 -fa on -ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 2`.
- Throughput estimado: 90,0 tok/s en RTX 5060 Ti 16 GB con `draft-mtp` y contexto de 8.192.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `brainzombie-qwen4-v0.4-k224-iq3xxs-gguf` | 52,25 B (224 de 256 expertos por capa) | 8.192 en 16 GB; 32.768 con 24+ GB | 90,0 tok/s en RTX 5060 Ti; 1,61 s mediana por turno | Apache-2.0 | GGUF en dos shards |
| `Qwen/Qwen4-35B-A3B` (base) | 256 expertos enrutados por capa | No disponible | No disponible | Apache-2.0 (según la ficha) | Pesos completos |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` | 256 expertos, cuantización `GSQ-RCO` | No disponible | No disponible | Apache-2.0 (según la ficha) | GGUF |
| `unsloth/Qwen4-35B-A3B-GGUF` | 256 expertos, cuantización `UD-Q4_K_XL` y otras | No disponible | No disponible | Apache-2.0 (según la ficha) | GGUF |

La diferencia principal frente a los tres checkpoints de la misma familia es la poda a 224 expertos, el post-entrenamiento del trunk en `Q8_0` con razonamiento `'low'` por defecto y el empaquetado en dos shards con la tabla `PLE` fuera de VRAM.

## Limitaciones y advertencias

- La poda de 256 a 224 expertos por capa puede degradar capacidades en dominios poco representados; no se han publicado benchmarks que cuantifiquen esa pérdida.
- El modo de razonamiento por defecto es `'low'`, lo que acorta las trazas think pero puede reducir la precisión en tareas que requieran razonamiento largo; es necesario cambiar la plantilla para forzar `'high'`.
- La cuantización `IQ3_XXS` de 3 bits introduce pérdida de precisión respecto a `Q8_0` o `BF16`, especialmente en matemáticas y código sensible a detalles.
- El shard 2 (`PLE`, 11,52 GB) se mapea desde RAM o SSD; en equipos con poca RAM y sin NVMe rápido la latencia de carga de filas puede degradar el throughput.
- Requiere una versión reciente de `llama.cpp` con soporte `qwen4exp` (`ggml-org/llama.cpp#33626` o posterior); versiones antiguas no cargarán el modelo.
- Los idiomas soportados no están documentados en la ficha, por lo que el comportamiento multilingüe no está verificado.
- Riesgo de alucinación en código no visto: la model card declara abstención ante archivos faltantes, pero no hay evaluación independiente que lo confirme.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los checkpoints derivados deben cumplir también sus términos; no se detallan restricciones adicionales en la información disponible.
- Los datos de rendimiento proceden del propio autor y de una única GPU (RTX 5060 Ti); no hay verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cleverhabits/brainzombie-qwen4-v0.4-k224-iq3xxs-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint `GSQ-RCO`: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Checkpoint `unsloth`: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- PR de soporte `qwen4exp` en `llama.cpp`: https://github.com/ggml-org/llama.cpp/pull/33626
