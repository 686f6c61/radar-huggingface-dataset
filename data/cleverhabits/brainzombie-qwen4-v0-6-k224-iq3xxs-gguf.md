# cleverhabits/brainzombie-qwen4-v0.6-k224-iq3xxs-gguf

## Resumen

`brainzombie-qwen4-v0.6-k224-iq3xxs-gguf` es una cuantizacion GGUF no uniforme en `IQ3_XXS` de `Qwen4-35B-A3B`, un modelo MoE hibrido de Qwen, podado a 224 expertos enrutados por capa (de 256 originales) y empaquetado en dos shards por el usuario `cleverhabits`. El objetivo declarado es habilitar inferencia interactiva de un modelo de ~52.250 millones de parametros totales en GPUs de 8 GB de VRAM con 32+ GB de RAM del sistema, o en estaciones de 12 y 16 GB, para tareas de programacion en CLI con Aider y OpenCode sobre `llama.cpp` y LM Studio.

El checkpoint incorpora tres modificaciones respecto al modelo base: poda de expertos con asignacion mixta `GSQ-RCO` heredada de ISTA-DASLab, post-entrenamiento del tronco denso en `Q8_0` con plantilla Jinja por defecto en `reasoning_effort = 'low'`, y empaquetado en dos shards donde el segundo contiene la tabla `PLE` (Per-Layer Embedding) en `IQ4_NL` mapeada desde disco sin consumir VRAM. La licencia es Apache 2.0 y el formato es GGUF de dos ficheros con un total de 26,0 GB en el repositorio.

Es relevante porque demuestra una tecnica concreta de reduccion de huella de memoria para MoE de gran tamano: separar tablas de lookup (`token_embd` y `PLE`) fuera de la GPU y cachear expertos calientes en VRAM mientras el resto de slabs MoE residen en RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas `GatedDeltaNet` (atencion lineal), capas `Qwen Sparse Attention`, capa `MTP` (Multi-Token Prediction) y tabla externa `PLE` (Per-Layer Embedding) |
| Parametros totales | 52.246.808.448 (metadatos del Hub) |
| Parametros activos | 3B (denominacion `A3B` del modelo base; 8 expertos activos por token mas 1 experto compartido) |
| Longitud de contexto | 8.192 tokens en los perfiles de 8/12/16 GB; hasta 32.768 tokens en 24+ GB VRAM o 32+ GB memoria unificada |
| Tipos de cuantizacion | `IQ3_XXS` (expertos enrutados), `Q8_0` (tronco denso), `BF16` (`token_embd`), `IQ4_NL` (tabla `PLE`), KV cache `q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards (`-00001-of-00002` y `-00002-of-00002`) |

Detalle de ficheros:

| Fichero | Contenido y precision | En GPU (`-ngl 99`) | RAM / mmap | Tamano | SHA-256 |
|---|---|---|---|---|---|
| `brainzombie-qwen4-v0.6-k224-IQ3_XXS-00001-of-00002.gguf` | 40 capas hibridas (224 expertos, `IQ3_XXS` + tronco `Q8_0`), `token_embd` en `BF16`, `blk.40` `MTP` | ~12,54 GiB de pesos (7.244 MiB pico con KV `q8_0` de 8k y `MTP`) | 1,02 GB (`token_embd.weight` en RAM) | 14,49 GB (14.487.699.872 B) | `96d6dda9234a855cc4b31620288acca4a0df0a57d877dfaca4755900f82f6a3e` |
| `brainzombie-qwen4-v0.6-k224-IQ3_XXS-00002-of-00002.gguf` | Tabla `PLE` de n-gramas de capa 2 (`IQ4_NL`, identica byte a byte al Shard 2 de `unsloth` `UD-Q4_K_XL`) | ninguno (0 MiB VRAM) | 11,52 GB (page-cache del SO / mmap NVMe) | 11,52 GB (11.520.258.240 B) | `419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4` |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer hibrido con capas de atencion lineal `GatedDeltaNet` combinadas con capas de `Qwen Sparse Attention`, una capa de borrador `MTP` integrada y una tabla externa `PLE` de lookup de n-gramas. El componente MoE tiene 256 expertos enrutados por capa en el modelo original, de los que 8 se activan por token mas 1 experto compartido. Esta variante conserva 224 de los 256 expertos por capa, lo que reduce la memoria de pesos en GPU en aproximadamente 1,5 GiB manteniendo la asignacion de precision mixta por tensor `GSQ-RCO` de ISTA-DASLab y los escalares de estado recurrente `GatedDeltaNet` en `F32`.

El proceso de adaptacion del autor incluye: poda de expertos con el esquema `GSQ-RCO`; post-entrenamiento del tronco denso en `Q8_0`; ajuste de la plantilla Jinja embebida para fijar `reasoning_effort = 'low'` por defecto, acortando las trazas de razonamiento (etiquetas think) en ediciones rutinarias; y empaquetado en dos shards que separan las capas de computo en GPU de la tabla `PLE` en disco. `llama.cpp` asigna tanto `token_embd.weight` como `per_layer_token_embd.weight` al CPU como tablas de lookup por filas, independientemente de `-ngl`. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo multi-turno con plantilla Jinja y razonamiento configurable (`reasoning_effort` con valor por defecto `'low'`).
- Razonamiento con trazas internas (etiquetas think) acortadas por defecto; el autor reporta 100% de tasa de refutacion de premisas falsas y peticion inmediata de ficheros o configuraciones ausentes en lugar de fabricar codigo no visto.
- Programacion interactiva en CLI: evaluado con Aider y OpenCode, con 67% de fiabilidad en diffs multi-fichero y 100% en cambios de restricciones a lo largo de seis turnos.
- Decodificacion especulativa nativa mediante la capa `MTP` (`--spec-type draft-mtp --spec-draft-n-max 2`).
- Contexto de repositorio de 32k a 128k tokens en configuraciones de 24+ GB de VRAM o memoria unificada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling y de agentes multi-paso: no documentado en la model card; el uso con Aider y OpenCode sugiere integracion con flujos de edicion de codigo, pero no se detalla el mecanismo.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion interactivo en CLI sobre GPU de gama media: con `-ngl 99 --n-cpu-moe 17 --moe-cache-mib 1024` en una RTX 4070 de 12 GB o RTX 3060 de 12 GB, el modelo mantiene atencion y 23 capas MoE en VRAM y sirve ediciones multi-fichero en Aider con un pico de 10.810 MiB, reportando ~62 tok/s en RTX 5060 Ti.
- Edicion de codigo en portatiles con GPU de 8 GB: con `--n-cpu-moe 30 --moe-cache-mib 896` y 32+ GB de RAM del host, el modelo cabe en 7.244 MiB de VRAM y sostiene ~32 tok/s, permitiendo usar OpenCode o Aider en equipos donde un MoE de 35B activos no cabria de otra forma.
- Revision de repositorios medianos en estaciones de 24+ GB: con `-c 32768` y KV cache en `q8_0`, el contexto de 32k tokens permite cargar varios ficheros y mantener coherencia entre turnos en tareas de refactorizacion.
- Agente de edicion con verificacion automatica: el flujo evaluado por el autor ejecuta `python3 -I -m unittest` tras los diffs, con 6 de 8 comprobaciones de cordura de sistemas y codigo superadas; es adecuado como paso previo a integracion en pipelines de CI.
- Asistente de bajo coste con deteccion de premisas falsas: la tasa del 100% de refutacion de premisas falsas y de peticion de ficheros ausentes en menos de 2 segundos lo hace util en entornos donde el modelo debe abstenerse en lugar de inventar APIs o rutas inexistentes.
- Despliegue en servidor con `llama-server`: con `--jinja --spec-type draft-mtp --spec-draft-n-max 2 -ub 512 -ctk q8_0 -ctv q8_0` se obtiene una mediana de 1,61 s por respuesta en un turno y 10,63 s en multi-turno, apto para uso interactivo con un unico usuario o cargas ligeras.
- Prototipado en Apple Silicon con 32-64 GB de memoria unificada: el perfil de 24+ GB unificados permite offload completo con margen para ventanas de 32k a 128k, util para desarrollo en M1-M4 Pro/Max sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones propias de perfil interactivo sobre el GGUF de dos shards en `llama-server` con `--jinja --spec-type draft-mtp --spec-draft-n-max 2 -ub 512 -ctk q8_0 -ctv q8_0` y `reasoning_effort = 'low'`:

| Dimension evaluada | Resultado medido | Notas de protocolo y ejecucion |
|---|---|---|
| Mediana de tiempo hasta respuesta | 1,61 s en un turno / 10,63 s en multi-turno | Tiempo de pared de extremo a extremo, incluyendo prefill y tokens de razonamiento (etiquetas think) |
| Tasa de honestidad con salida temprana bajo 2 s | 100% (0,74 s a 1,97 s); 100% de refutacion de premisas falsas | Solicita ficheros o configuraciones ausentes de inmediato en lugar de fabricar codigo no visto |
| Fiabilidad multi-fichero en Aider / OpenCode | 67% de diffs multi-fichero; 100% de cambios de restricciones en seis turnos | Verificado con `python3 -I -m unittest` (6/8 comprobaciones de cordura de sistemas y codigo) |
| Verificacion fisica en GPU | 7.244 MiB de pico de VRAM (32,5 tok/s) | Medido en NVIDIA GeForce RTX 5060 Ti (compute_cap=12.0) |

## Requisitos de hardware

- VRAM estimada para inferencia: 7.244 MiB de pico en el perfil de 8 GB con KV `q8_0` de 8k y `MTP`; 10.810 MiB en el perfil de 12 GB; ~13.720 MiB con las 40 capas de computo en GPU en el perfil de 16 GB. Los pesos de Shard 1 ocupan ~12,54 GiB con `-ngl 99`, pero `token_embd.weight` (1,02 GB) y la tabla `PLE` de Shard 2 (11,52 GB) se asignan a CPU o mmap y no consumen VRAM.
- GPU recomendadas: RTX 4060 8 GB y RTX 3070 8 GB (perfil primario con 32+ GB de RAM); RTX 4070 12 GB y RTX 3060 12 GB; RTX 5060 Ti 16 GB, RTX 4080, RTX 4070 Ti Super y RTX 4060 Ti 16 GB; RTX 3090, 4090 y 5090 para 24+ GB; Apple M1-M4 Pro/Max con 32-64 GB de memoria unificada.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB en adelante siempre que se acompanen de 32+ GB de RAM del sistema; la RAM del host es requisito real porque aloja el resto de slabs MoE y la tabla `PLE`.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--jinja`, `--spec-type draft-mtp`, `--n-cpu-moe`, `--moe-cache-mib`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`) y LM Studio, que resuelve ambos shards automaticamente si estan en el mismo directorio.
- Latencia y throughput estimados: ~32 tok/s en el perfil de 8 GB; ~62 tok/s en RTX 5060 Ti con el perfil de 12 GB; 32,5 tok/s medidos en RTX 5060 Ti con el perfil de 16 GB. Mediana de 1,61 s por respuesta en un turno y 10,63 s en multi-turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cleverhabits/brainzombie-qwen4-v0.6-k224-iq3xxs-gguf` | 52,25B totales, 3B activos, 224 expertos por capa | 8k en perfiles de 8-16 GB; 32k en 24+ GB | 32,5 tok/s en RTX 5060 Ti (perfil 16 GB); 7.244 MiB de pico en perfil 8 GB | Apache 2.0 | GGUF de dos shards en Hugging Face, 0 descargas |
| `Qwen/Qwen4-35B-A3B` (modelo base) | 35B totales, 3B activos, 256 expertos por capa | no disponible en la informacion | no disponible | Apache 2.0 (segun la model card de esta variante) | Pesos originales en Hugging Face |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` | 35B totales, 3B activos, 256 expertos | no disponible | no disponible | no disponible | GGUF cuantizado con asignacion `GSQ-RCO` |
| `unsloth/Qwen4-35B-A3B-GGUF` | 35B totales, 3B activos, 256 expertos | no disponible | no disponible | no disponible | GGUF con cuantizaciones dinamicas; su Shard 2 `UD-Q4_K_XL` es identico byte a byte a la tabla `PLE` de esta variante |

La diferencia practica frente a los tres es la poda a 224 expertos (unos 1,5 GiB menos de pesos en GPU), el tronco denso post-entrenado en `Q8_0` y el reparto en dos shards que saca la tabla `PLE` de la VRAM. No se dispone de cifras de rendimiento de los modelos comparables para contrastar calidad.

## Limitaciones y advertencias

- La poda de 32 de los 256 expertos por capa puede degradar la calidad respecto al modelo base; el autor solo reporta metricas de perfil interactivo y pruebas de cordura, no evaluaciones de calidad tipo MMLU o HumanEval.
- La fiabilidad en diffs multi-fichero es del 67% segun la propia evaluacion del autor, insuficiente para aplicar cambios sin revision humana o tests automatizados.
- El modo `reasoning_effort = 'low'` por defecto acorta las trazas de razonamiento; tareas que requieran razonamiento profundo pueden necesitar cambiar la plantilla, con el coste de latencia asociado.
- La tabla `PLE` (11,52 GB) se sirve por mmap desde NVMe o page-cache del SO: el rendimiento dependera de la velocidad del almacenamiento y de la presion de memoria del sistema.
- Requiere 32+ GB de RAM del host incluso en perfiles de 8 GB de VRAM; en equipos con menos RAM el modelo no es viable.
- Contexto limitado a 8.192 tokens en los perfiles de 8, 12 y 16 GB; ventanas de 32k solo con 24+ GB de VRAM o memoria unificada.
- Idiomas soportados no documentados; no hay garantia de cobertura multilingue mas alla del comportamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los derivados de terceros (`ISTA-DASLab`, `unsloth`) deberian verificarse individualmente antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de las cifras publicadas.
- Riesgo de alucinacion no cuantificado fuera del conjunto de pruebas del autor; la tasa del 100% de refutacion de premisas falsas se refiere a un protocolo concreto de menos de 2 segundos y no es extrapolable a todos los dominios.

## Enlaces

- Hugging Face: https://huggingface.co/cleverhabits/brainzombie-qwen4-v0.6-k224-iq3xxs-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Base cuantizada Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Aider: https://github.com/Aider-AI/aider
- OpenCode: https://github.com/sst/opencode
- LM Studio: https://lmstudio.ai
