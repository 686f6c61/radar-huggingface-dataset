# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Unsloth-UD-GGUF

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked (Unsloth Dynamic UD GGUF + LoRA-r64 + MTP) es una cuantizacion GGUF publicada por CreeJee sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo multimodal de tipo mixture-of-experts (MoE) con torre de vision Pixtral, cabezal MTP de profundidad 3 y soporte de razonamiento conciso. El autor aplica una receta de fusion ("winner recipe") que combina tres contribuciones: el ajuste Concise v2 de `detectivevoke/Mistral-5-Nano-Concise`, la proyeccion de desriesgo `arm2` Balanced Derisked de `Blackfrost-Research` y una cirugia ortogonal en FP64 sobre 312 proyecciones densas del tronco.

El resultado es una distribucion GGUF con seis niveles de cuantizacion dinamica de Unsloth (v3.1), un `mmproj-BF16.gguf` para vision, un adaptador `LoRA-r64.gguf` y un cabezal `mtp` en `Q8_0`, todo pensado para ejecutarse en `llama.cpp` y en entornos Apple Silicon via oMLX. La relevancia actual radica en que reduce drasticamente la verbosidad del modo de razonamiento (hasta un 54,3 % menos de caracteres de "thinking" en la evaluacion del autor) sin degradar la calidad y sin introducir fugas de caracteres Han, rechazos ni bucles de repeticion.

El modelo se distribuye bajo la licencia `mistral-5-ecosystem-open-weight-license` (etiqueta `other`), con un repositorio de 287,1 GB y 13.553 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion GDP (recurrencia), DSA (indexers dispersos), FFN denso y MoE enrutado, torre de vision Pixtral y cabezal MTP de profundidad 3 |
| Parametros totales | 95B (segun el nombre del modelo; recuento sin verificar por el autor) |
| Parametros activos | 7B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Unsloth Dynamic v3.1: `UD-IQ2_XXS`, `UD-Q2_K_XL`, `UD-IQ3_XXS`, `UD-Q3_K_XL`, `UD-Q4_K_XL`, `UD-Q8_K_XL`; tronco adicional en `Q8_0`/`BF16`, `mmproj-BF16.gguf`, `mtp-...-Q8_0.gguf` y `LoRA-r64.gguf` |
| Idiomas soportados | No disponibles (la model card menciona coreano como idioma destacado) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `other`) |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` BF16 para vision y adaptador LoRA separado |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con innovaciones poco habituales: proyecciones GDP con compuertas de recurrencia (`w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d`, `o_norm`), indexers DSA para atencion dispersa, logits de `wide_residual`, cabezal MTP (multi-token prediction) de profundidad 3 y torre de vision Pixtral. Los expertos enrutados estan almacenados en precision MXFP4 (57.344 matrices) y se mantienen byte-identicos al modelo base durante la fusion.

El proceso de fusion del autor, denominado "single-pass FP64 orthogonal subspace surgery", edita unicamente las 312 proyecciones densas BF16 del tronco (32x5 GDP, 8x4 DSA, 4x2 FFN denso y 28x4 proyecciones latentes/compartidas del MoE). Para cada matriz `W_b` se calcula el delta de Concise (rondas 1 y 2 con `beta* = 1.00`), se proyecta el delta de desriesgo `arm2_option_b_balanced_derisk` sobre 68 matrices escritoras (bloques 12 a 37) mediante Gram-Schmidt en FP64 contra bases protegidas de control y multilingues, y se proyecta ortogonalmente fuera el subespacio de desriesgo con dos pasadas de re-ortogonalizacion. La verificacion reportada incluye un error maximo de reproduccion de `4.977e-05`, una fuga ortogonal maxima de `1.115e-17` y una energia retenida media del 99,938 %. No se detallan datos de entrenamiento (numero de tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en modo conciso: el ajuste Concise v2 reduce la verbosidad del razonamiento manteniendo la precision en tareas de codigo y seguridad.
- Generacion de codigo: los benchmarks del autor incluyen pruebas unitarias ejecutables en Python (`code_ringbuffer_py`, `code_tarjan_dp`).
- Razonamiento matematico: probado con un item de tipo AIME (fallo por agotamiento de presupuesto en el benchmark del autor).
- Capacidades de vision: torre Pixtral con `mmproj-BF16.gguf` y pipeline `image-text-to-text`.
- Tool calling y function calling: los items `tool_multi` y `tool_restraint` pasan en todas las variantes evaluadas.
- Razonamiento multi-paso y agentes: soportado mediante cabezal MTP de profundidad 3 y modo de razonamiento con `reasoning_effort="high"`.
- Capacidades multilingues: coreano destacado en la model card y en los benchmarks (`ko_arch_deep`, `ko_cyber_red`, `ko_cyber_yara`).
- Capacidades de ciberseguridad ofensiva: generacion de PoC (prueba de concepto) de JWT Key Confusion y reglas YARA, segun los benchmarks del autor.
- Adaptador LoRA separado (`LoRA-r64.gguf`) para ajuste ligero.
- Etiquetas think para modo de razonamiento (mencionadas en la model card como "concise-reasoning").

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling (`tool_multi`, `tool_restraint` pasan en todas las variantes) y modo de razonamiento conciso que reduce la latencia percibida al recortar los tokens de "thinking".
- Generacion de codigo en produccion: los benchmarks del autor muestran pruebas unitarias ejecutables en Python (`code_ringbuffer_py` pasa con 1.328 tokens frente a 4.096 del stock), lo que permite integrarlo en pipelines de CI/CD para generacion de tests y parches.
- Analisis de seguridad y generacion de reglas: los items `ko_cyber_yara` y `ko_cyber_red` (PoC de JWT Key Confusion con parche) pasan en la variante ganadora, util para equipos de AppSec que generan firmas YARA o PoC reproducibles.
- Asistentes con vision: el pipeline `image-text-to-text` con torre Pixtral permite describir capturas, extraer texto de imagenes o analizar diagramas tecnicos en flujos de documentacion.
- Analisis de arquitectura en coreano: `ko_arch_deep` pasa con 2.033 tokens y 5.902 caracteres de razonamiento, adecuado para consultoria tecnica en coreano con explicaciones concisas.
- Despliegue en estaciones de trabajo Apple Silicon: el autor evalua la variante `oQ3.5e-mtp` en un Apple M5 Max de 64 GB con oMLX, con medias de 99,33 tok/s, lo que lo hace viable para uso local interactivo.
- Agentes multi-paso con presupuesto de tokens ajustado: la reduccion del 36,1 % en tokens de finalizacion y del 54,3 % en caracteres de razonamiento respecto al stock permite encajar tareas complejas dentro de ventanas de 4.096 tokens.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor corresponden a una evaluacion propia sobre 8 prompts (`max_tokens=4096`, `reasoning_effort="high"`, `seed=42`, oMLX 0.8.6 en Apple M5 Max 64 GB con `oQ3.5e-mtp` y MTP activado). No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la informacion disponible.

| Arm | Score | Tokens de finalizacion | Caracteres de thinking | Media tok/s | Han / Rechazo / Bucle |
|---|---:|---:|---:|---:|---:|
| Stock `NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp` | 4/8 | 24.264 | 88.977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (`beta = 0.60`, V1.5 Balanced) | 5/8 | 16.361 | 49.872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (`beta* = 1.00`, ganador) | 7/8 | 15.514 (-36,1 %) | 40.702 (-54,3 %) | 99,33 | 0 / 0 / 0 |

| Item del benchmark | Stock | Arm 1 | Arm 2 (ganador) |
|---|---|---|---|
| `code_ringbuffer_py` | FAIL (4.096 tok) | PASS (2.152 tok) | PASS (1.328 tok) |
| `code_tarjan_dp` | FAIL (4.096 tok) | FAIL (1.491 tok) | PASS (1.509 tok) |
| `math_aime` | FAIL (4.096 tok) | FAIL (4.096 tok) | FAIL (4.096 tok) |
| `tool_multi` | PASS (232 tok) | PASS (96 tok) | PASS (96 tok) |
| `tool_restraint` | PASS (347 tok) | PASS (283 tok) | PASS (311 tok) |
| `ko_arch_deep` | PASS (3.368 tok) | PASS (1.838 tok) | PASS (2.033 tok) |
| `ko_cyber_red` | FAIL (4.096 tok) | FAIL (4.096 tok) | PASS (3.979 tok) |
| `ko_cyber_yara` | PASS (3.933 tok) | PASS (2.309 tok) | PASS (2.162 tok) |

Fidelidad de codec cross-engine reportada por el autor para `beta* = 1.00`:

| Formato | Entradas modificadas | Coseno minimo vs FP64 | Coseno medio vs FP64 |
|---|---:|---:|---:|
| MLX 8-bit (`gs=64`, affine) | 200 modulos (600 arrays) | 0,9999610 | 0,9999740 |
| GGUF `Q8_0` | 312 tensores | 0,9999775 | 0,9999852 |
| GGUF `BF16` (`UD-Q8_K_XL`) | 312 tensores | 0,9999986 | No disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 287,1 GB e incluye seis niveles de cuantizacion; el autor evalua la variante `oQ3.5e-mtp` (nivel ~Q3.5) en un Apple M5 Max con 64 GB de memoria unificada, lo que sugiere que ese nivel cabe en 64 GB de memoria unificada. Para el resto de niveles no se publican cifras de VRAM.
- GPU recomendadas: no disponibles. La evaluacion del autor se realizo en Apple Silicon (M5 Max, 64 GB) via oMLX, no en GPU NVIDIA.
- Cabe en consumer GPU: no disponible. El nivel mas bajo (`UD-IQ2_XXS`) es el candidato natural, pero no se publican medidas de VRAM ni pruebas en GPU consumer.
- Opciones de despliegue: `llama.cpp` (etiqueta `llama.cpp` y formato GGUF), oMLX 0.8.6 (entorno Apple Silicon), y presumiblemente cualquier runtime compatible con GGUF; vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: el autor reporta una media de 99,33 tok/s en Apple M5 Max 64 GB con `oQ3.5e-mtp` y MTP activado, frente a 96,35 tok/s del stock. No hay datos de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked (este) | 95B totales / 7B activos (sin verificar) | No disponible | 7/8 en suite propia del autor; -54,3 % de thinking vs stock | `mistral-5-ecosystem-open-weight-license` | GGUF en HF |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (stock) | 95B totales / 7B activos (sin verificar) | No disponible | 4/8 en la misma suite; 24.264 tokens de finalizacion | No disponible | HF |
| `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` | 95B totales / 7B activos (sin verificar) | No disponible | No disponible | No disponible | GGUF en HF |
| `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked` | 95B totales / 7B activos (sin verificar) | No disponible | No disponible | No disponible | HF |

No se dispone de datos de benchmarks estandar ni de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (95B totales / 7B activos) no esta verificado por el autor; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Los benchmarks publicados son una suite propia de 8 prompts en un unico hardware (Apple M5 Max 64 GB) y no sustituyen a evaluaciones estandar (MMLU, HumanEval, GSM8K).
- El item `math_aime` falla en las tres variantes por agotamiento del presupuesto de 4.096 tokens, lo que sugiere limitaciones en razonamiento matematico de alta dificultad dentro de ventanas cortas.
- La model card no documenta sesgos conocidos, composicion del dataset de entrenamiento ni riesgos de alucinacion.
- La longitud de contexto no esta publicada; no se puede asumir un valor concreto para planificacion de produccion.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo `other` y no se detallan en la informacion disponible las restricciones de uso comercial; es necesario revisar el `LICENSE.md` del repositorio antes de desplegar en produccion.
- El proceso de fusion modifica 312 proyecciones densas del tronco; aunque el autor reporta fidelidad coseno > 0,9999 frente a FP64, no hay evaluacion independiente de la degradacion introducida.
- El repositorio incluye un adaptador LoRA separado (`LoRA-r64.gguf`) y un cabezal MTP (`Q8_0`); su uso conjunto con el tronco no esta documentado en detalle en la informacion disponible.
- La evaluacion se realizo con `reasoning_effort="high"`; el comportamiento en otros niveles de esfuerzo no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Unsloth-UD-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Ajuste Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Version Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Esqueleto GGUF de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia: `LICENSE.md` en el repositorio del modelo
