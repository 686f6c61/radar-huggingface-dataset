# Emansec/Hy4.1-Flash-Horizon-86G-SurgMix-GGUF

## Resumen

Hy4.1-Flash-Horizon-86G-SurgMix-GGUF es una cuantización GGUF quirúrgica del modelo Hy4.1-Flash (en su variante Q4_K_M publicada por AngelSlim), redistribuida por el autor Emansec bajo su sello Emansecia Labs. El modelo original es de arquitectura Mixture of Experts (MoE) con 512 expertos y 20.992 expertos enrutables en total, orientado a generación de texto con ventanas de contexto muy largas (hasta 500K, con operación estable a 256K en una sola GPU de 96 GB). El problema que resuelve esta versión es de despliegue: el shard Q4_K_M original ocupa 97,77 GiB, lo que desborda una GPU de 96 GB y deja poco margen en un Mac Studio de 128 GB.

La aportación técnica de Horizon 86G es un "weight surgery" que reduce el primer shard a 85,87 GiB (11,90 GiB menos) manteniendo las capas densas en Q8_0 y el 84,6 % de los expertos MoE en Q4_K bit-exactos. Además añade un ajuste de sesgo de enrutador de 848 bytes (`PureZero_g050_Err96_A1.00`) que penaliza 116 expertos con tendencia al "overthinking" circular (-0,50) y 96 expertos enriquecidos en errores (-0,35), sin entrenamiento adicional.

Es relevante porque permite ejecutar un MoE de gran tamaño con contexto de 256K–500K íntegramente en VRAM de una GPU de 80–96 GB, reutilizando el segundo shard (Engram, 59,01 GiB) por streaming desde NVMe o RAM sin coste de VRAM. El repo ocupa 277,0 GB y acumula 1.723 descargas y 1 like desde su creación el 24 de diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con 512 expertos y 20.992 expertos enrutables; segundo shard Engram |
| Parametros totales | no disponible (no se indica el conteo exacto de parámetros en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K en GPU de 96 GB (verificado); 500K en A100/H100 de 80 GB (verificado); hasta 512K–1M en H200; ventana nativa citada de 500K/256K en las etiquetas |
| Tipos de cuantizacion | GGUF mixto: capas densas en Q8_0, 84,6 % de expertos MoE en Q4_K; shard 2 (Engram) en Q4_K_M; KV cache Q8 |
| Idiomas soportados | inglés, chino, portugués (en, zh, pt) |
| Licencia | other (licencia personalizada; condiciones no detalladas en la información disponible) |
| Formato de pesos | GGUF, en dos shards (Shard 1: 85,87 GiB; Shard 2: 59,01 GiB) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-Flash es un Mixture of Experts con 512 expertos y 20.992 expertos enrutables, del que no se especifican en la información disponible el número total de parámetros ni los parámetros activos por token. Esta variante Horizon 86G introduce una "weight surgery" sin entrenamiento: se recorta el primer shard de 97,77 GiB a 85,87 GiB, se mantienen bit-exactos los expertos MoE en Q4_K para el 84,6 % de ellos y se conservan las capas densas en Q8_0. El segundo shard (Engram, 59,01 GiB) se reutiliza bit a bit desde el modelo original de AngelSlim y se puede servir por streaming desde NVMe o memoria del sistema sin consumir VRAM.

La innovación más destacada es el ajuste del sesgo del enrutador `exp_probs_b.bias`, en el que se aplican penalizaciones de -0,50 a 116 expertos con tendencia al overthinking circular y de -0,35 a 96 expertos enriquecidos en errores. Este cambio de 848 bytes en 0,46 % de los expertos mejora la perplejidad de 5,4464 a 5,4352 en OpenFrontier-10K, eleva el gate A/B de Python DP de 3/10 a 4/10 y aumenta la aceptación media de MTP en 1,3 puntos porcentuales (73,4 % → 74,7 %). No se detallan en la información disponible los datos de entrenamiento del modelo base (tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto en inglés, chino y portugués.
- Razonamiento de múltiples pasos con "thinking mode" (etiquetas think): el modelo emite razonamiento interno cerrado con una etiqueta de cierre y admite presupuesto de tokens de pensamiento (`think_budget`) y control de esfuerzo (`effort:high`, `reasoning_effort: "low"`).
- Generación de código de gran calidad: la tarjeta muestra tres aplicaciones Three.js generadas en una sola pasada (35,5–47,2 KB de código, 0 errores JS en dos de ellas y 2 correcciones menores de inicialización en la tercera), con temperatura 0,6–0,9 y `indexer.top_k = 2048`.
- Ventana de contexto muy larga: 256K con la caché KV en Q8 cabe en una GPU de 96 GB y la KV de 512K en Q8 ocupa solo 5,07 GB.
- Decodificación especulativa nativa mediante MTP (Multi-Token Prediction) con aceptación media del 74–77 %.
- Soporte de "anti-overthinking" mediante cirugía de enrutador, que penaliza expertos propensos a bucles de razonamiento.
- Capacidad de servir el shard 2 del modelo base por streaming (Engram) sin coste de VRAM.
- No se mencionan en la información disponible capacidades de visión, audio ni function calling/tool calling.

## Casos de uso

- Generación de aplicaciones web en una sola pasada: con 256K de contexto y decodificación MTP, el modelo produce aplicaciones Three.js autocontenidas (35–47 KB, 0 errores JS) en un prompt, útil para prototipado rápido en frontend y demo técnica.
- Servicio de inferencia de largo contexto en una sola GPU: para RAG o análisis de codebases extensos, una GPU A100/H100 de 80 GB sostiene 512K de contexto con 91–96 % de aciertos de caché caliente y 43–67,7 tok/s.
- Edición asistida de código y diffs en producción: con `reasoning_effort: "low"` y temperatura 0,0–0,2, el modelo responde de forma rápida y determinista para extracción y parcheado de código.
- Investigación de razonamiento: la variante con cirugía de expertos (anti-overthinking) es adecuada para experimentos que necesitan reducir bucles de razonamiento en tareas de matemáticas y lógica.
- Despliegue en Mac Studio M3/M4 Ultra de 128 GB: el shard 1 (85,87 GiB) cabe en memoria unificada y el shard 2 (59,01 GiB) se transmite desde NVMe, permitiendo 256K de contexto en una máquina de escritorio.
- Evaluación de arquitecturas MoE: el ajuste de 848 bytes en el enrutador y los datos de perplejidad (OpenFrontier-10K: 5,4464 → 5,4352; CODE PPL: 2,1405 → 1,9370) sirven como estudio de caso de cirugía de pesos sin entrenamiento.
- Aplicaciones de atención al cliente multi-turno: con el presupuesto de pensamiento configurable y la ventana de 256K–500K, el modelo puede gestionar conversaciones largas con historial extenso y mantener coherencia.

## Benchmarks y rendimiento

| Metrica | Hy4.1-Flash-Horizon-86G (v1.2) | Hy4.1-flash Q4_K_M (stock) | Unidad / contexto |
|---|---|---|---|
| Perplejidad OpenFrontier-10K | 5.4352 | 5.4464 | v1.1 → v1.2; v1.2 reduce 0,011 |
| Perplejidad CODE | 1.9370 | 2.1405 | 96,47 % de acuerdo top-1 |
| Gate A/B Python DP | 4/10 (v1.2) | 3/10 (v1.1) | 10 tareas deterministas |
| Aceptacion media MTP | 74,7 % (v1.2) | 73,4 % (v1.1) | Decodificación especulativa |
| Perplejidad v1.1 vs v1.2 | 5.4464 → 5.4352 | — | OpenFrontier-10K |
| Carga en frío | 16,2 s | 56,1 s | Tiempo de carga |
| Contexto 500K | 4/4 Pass | — | Prueba de contexto largo |
| Throughput en G4 (96 GB) | 72–165 tok/s | — | 256K Q8, 100 % expertos en VRAM |
| Throughput en A100/H100 (80 GB) | 43–67,7 tok/s | — | 512K Q8, 71 % VRAM, 91–96 % hit rate |
| Showcase Three.js | 48,8–64,5 tok/s | — | 35,5–47,2 KB, 0 errores JS (2 de 3) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima necesaria: el shard 1 requiere 85,87 GiB íntegramente en GPU o memoria unificada; el shard 2 (59,01 GiB) se transmite desde NVMe/RAM a 0 GB de VRAM.
- GPU recomendadas verificadas: Blackwell G4 / RTX PRO 6000 de 96 GB (256K Q8, 72–165 tok/s, 100 % de expertos en VRAM) y A100/H100 de 80 GB (512K Q8, 43–67,7 tok/s, 71 % de VRAM y 91–96 % de hit rate en caché caliente).
- H200 de 141 GB: permite 512K–1M completamente en VRAM con unos 55 GiB libres.
- Mac Studio M3/M4 Ultra con 128 GB de memoria unificada: shard 1 caben en memoria; el shard 2 se lee por streaming.
- GPUs de consumo (RTX 4090 de 24 GB, etc.): no cabe con el formato actual de dos shards de 85,87 + 59,01 GiB; no se menciona ninguna cuantización más agresiva (Q2/Q3) en la información disponible.
- Opciones de despliegue: servidor `maya-hy4` (empaquetado con `pack_gguf.py`), con flags `--serve`, `--max-context 262144`, `--kv q8`, `--mtp`, `--eos 120025` y `--room-report`; descarga de pesos vía `hf download` (soporta delta Xet para actualizaciones).
- KV cache: 5,07 GB para 512K en Q8.
- Latencia/throughput: 72–165 tok/s (G4 96 GB, 256K Q8), 43–67,7 tok/s (A100/H100 80 GB, 512K Q8); carga en frío de 16,2 s frente a 56,1 s del Q4_K_M original.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano | Contexto | Rendimiento / PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-Flash-Horizon-86G-SurgMix-GGUF (v1.2) | GGUF mixto (Q8_0 + Q4_K) | 85,87 GiB shard 1 + 59,01 GiB shard 2 | 256K–500K | PPL 5,4352; CODE 1,9370; 4/4 a 500K | other | Hugging Face (Emansec), 1.723 descargas, 1 like |
| Hy4.1-flash-GGUF (stock, AngelSlim) | GGUF Q4_K_M | 97,77 GiB shard 1 + 59,01 GiB shard 2 | 256K–500K | PPL 5,4464; CODE 2,1405 | other | Hugging Face (AngelSlim) |
| Otros MoE de contexto largo de 80–96 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (MoE con 512 expertos y contexto de 256K–500K) para completar la comparativa.

## Limitaciones y advertencias

- Licencia "other": no se detallan en la información disponible las condiciones de uso comercial, por lo que conviene revisar el texto de licencia del modelo base `AngelSlim/Hy4.1-flash-GGUF` antes de desplegarlo en producción.
- El modelo solo cubre inglés, chino y portugués; no se mencionan otros idiomas.
- Riesgo de bucles de razonamiento: el propio autor documenta "circular overthinking" en ciertos expertos y recomienda `effort:high` con 32K–64K de `max_tokens` para que la etiqueta think se cierre correctamente; con presupuestos de pensamiento ajustados pueden aparecer repeticiones si no se aplica la cirugía v1.2.
- La cirugía del enrutador modifica el comportamiento del modelo sin reentrenamiento, por lo que puede degradar tareas que dependían de los 116 expertos penalizados; no se aportan métricas de cobertura general más allá de OpenFrontier-10K y del gate A/B de 10 tareas.
- El modelo requiere hardware de gama alta (80–96 GB de GPU o Mac Studio de 128 GB); no está disponible en cuantizaciones más pequeñas para GPUs de consumo.
- El segundo shard (59,01 GiB) depende del modelo base de AngelSlim: hay que descargarlo por separado o crear un enlace simbólico; un empaquetado incorrecto puede provocar errores de carga.
- La mayor parte de la documentación procede de una tarjeta de autor no auditada por un tercero; las cifras (72–165 tok/s, PPL, aceptación MTP) son declaraciones del autor y no se acompañan de código de evaluación reproducible.
- La información disponible no detalla el tamaño total de parámetros ni los parámetros activos, lo que dificulta estimar el coste computacional por token.
- La fecha de creación (24 de diciembre de 2026) y actualización (26 de diciembre de 2026) es muy reciente; pueden aparecer cambios de shard que requieran resincronizar la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Emansec/Hy4.1-Flash-Horizon-86G-SurgMix-GGUF
- Modelo base (AngelSlim): https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios ni demos adicionales.
