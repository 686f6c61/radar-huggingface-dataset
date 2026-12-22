# dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K.gguf

## Resumen

`dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K.gguf` es una cuantización GGUF de tipo mixto Q6_K del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos y 256 expertos enrutados, desarrollado por Qwen y publicado bajo licencia Apache-2.0. La arquitectura combina capas híbridas Gated DeltaNet con atención dispersa y soporta un contexto de hasta 1 millón de tokens, además de entrada de imagen y texto (pipeline `image-text-to-text`).

El autor, dkappe, no ha entrenado ni reentrenado el modelo: ha construido una cuantización de precisión mixta a partir de los pesos BF16 de `unsloth/Qwen4-35B-A3B-GGUF`, usando como manifiesto de asignación por tensor la tabla de tipos de la release GSQ-RCO de IST-DASLab en `Q4_K_S`, desplazando cada tipo dos niveles de cuantización hacia arriba. El resultado es un shard de 28 GiB (30.323.933.536 bytes) con 911 tensores del LLM, más un capa de borrador MTP (`blk.40.*`) en Q6_K.

La relevancia de esta ficha radica en que la release está incompleta: solo se publica el shard 1 de 2 y falta la tabla n-gram (`per_layer_token_embd.weight`), indispensable para ejecutar el modelo. Sin ese segundo shard, el modelo no arranca. Es un caso útil para ilustrar cómo evaluar cuantizaciones derivadas y detectar dependencias de archivos antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + atención dispersa), arquitectura GGUF `qwen4exp` |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (según model card) |
| Tipos de cuantizacion | Q6_K (tipo global `ftype`), con precisión mixta por tensor: Q8_0, F32, Q6_K, BF16, Q5_K, Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split en 2 shards; solo se incluye el shard 1) |

Datos adicionales del repositorio: tamaño del repo 30,3 GB, 975 descargas, 0 likes, creado el 2026-12-16 y actualizado el 2026-12-20.

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un MoE con 256 expertos enrutados, 35B parámetros totales y 3B activos por token. Combina capas Gated DeltaNet (atención lineal con estado recurrente) con capas de atención dispersa, lo que permite sostener un contexto de 1 millón de tokens con coste sublineal. La model card menciona además una capa de borrador MTP (`blk.40.*`) incluida en el shard 1 en Q6_K, orientada a decodificación especulativa.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento más allá de la arquitectura híbrida y la tabla n-gram (Engram) que el modelo requiere en tiempo de ejecución.

Respecto a esta cuantización concreta: se generó con `llama-quantize` (build 12973, commit `59b716523`) a partir de los pesos BF16, aplicando un manifiesto de 912 entradas de tipos por tensor derivado del `Q4_K_S` de IST-DASLab y desplazado dos niveles (Q2→Q4_K, Q3_K→Q5_K, IQ4_XS/Q4_K→Q6_K, Q6_K→Q8_0, Q8_0 sin cambios, BF16/F32/F16 sin cambios). No se usó imatrix ni se reoptimizó la asignación con RCO a 6,5 bpw: es una heurística, no un óptimo nuevo. El embedding de tokens (`token_embd.weight`, 1,02 GB) se mantiene en BF16 dentro del shard 1. El tiempo de cuantización fue de unos 9,7 minutos con mmap y 32 GB de RAM.

Histograma de tipos del shard 1 (911 tensores): Q8_0 (361), F32 (335), Q6_K (127), BF16 (78), Q5_K (8), Q4_K (2).

## Capacidades

- Generación de texto y razonamiento multi-paso con contexto de hasta 1 millón de tokens.
- Procesamiento de imagen y texto (`image-text-to-text`), según el pipeline declarado.
- Soporte de 256 expertos enrutados con solo 3B parámetros activos, lo que reduce el coste de inferencia frente a un denso de 35B.
- Decodificación especulativa mediante la capa de borrador MTP incluida en el shard 1.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluación de cuantizaciones de precisión mixta: el repositorio sirve como referencia para estudiar cómo un manifiesto de asignación por tensor desplazado dos niveles afecta al tamaño final (28 GiB para 911 tensores) y a la distribución de tipos, antes de decidir si merece la pena reproducir el pipeline.
- Despliegue de un MoE de 35B en una sola GPU de 48 GB: con 28 GiB de pesos en Q6_K y 3B parámetros activos, el modelo puede caber en una A6000 o L40S siempre que se aporte el shard n-gram por separado y se mapee desde SSD.
- Procesamiento de documentos largos con entrada de imagen: el contexto de 1M tokens y el pipeline image-text-to-text permiten analizar informes extensos con figuras, siempre que la tabla n-gram esté disponible.
- Generación de código asistida con decodificación especulativa: la capa MTP en Q6_K permite acelerar la generación en llama.cpp, útil en entornos de desarrollo con GPU consumer de gama alta.
- Investigación sobre cuantización GGUF: el histograma de tipos y el script `gen_q6k_tensor_types.py` documentado en la model card son un caso práctico para entender el orden de resolución de regex en `llama-quantize --tensor-type`.
- Integración en pipelines de CI para validar artefactos GGUF: el caso ilustra la necesidad de comprobar `split.count=2`, `split.no=1` y la presencia de `per_layer_token_embd.weight` antes de dar por bueno un modelo.
- Atención al cliente multi-turno: no recomendable con esta release concreta por la ausencia del shard 2; sería viable con el modelo base completo o con una release que incluya ambos shards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ejecutaron benchmarks de tarea y que las cifras de DASLab se midieron con la tabla BF16, no con esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 28 GiB para los pesos del shard 1 en Q6_K, más overhead de KV cache y activaciones. La tabla n-gram se mapea desde SSD y no ocupa VRAM según la model card.
- GPU recomendadas: A6000 (48 GB), L40S (48 GB), A100 (40/80 GB) o H100 (80 GB) para margen holgado. En consumer, una RTX 4090 (24 GB) no es suficiente para los 28 GiB del shard 1 sin offload a RAM.
- Cabe en consumer GPU: no con los 28 GiB en Q6_K; requeriría offload parcial o una cuantización inferior (por ejemplo, UD-IQ4_NL del repo de unsloth).
- Opciones de despliegue: llama.cpp con soporte Qwen4 (PR `ggml-org/llama.cpp#33626`, verificado con build 12973, commit `59b716523`). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card solo menciona un smoke test con la tabla `UD-Q5_K_M` de 15,36 GB, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K.gguf` | 35B totales / 3B activos | 1M | Apache-2.0 | Shard 1 de 2 (falta n-gram) | Cuantización Q6_K mixta derivada de manifiesto Q4_K_S desplazado |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` | 35B / 3B | 1M | Apache-2.0 (base) | Incluye tabla n-gram (BF16 40,96 GB o Q8_0 21,76 GB) | Release original con pesos GSQ aprendidos y RCO a 4,4970 bpw |
| `unsloth/Qwen4-35B-A3B-GGUF` | 35B / 3B | 1M | Apache-2.0 (base) | Builds UD (p. ej. UD-Q5_K_M 15,36 GB, UD-IQ4_NL 11,52 GB) | Alternativa completa con shard n-gram incluido |
| `Qwen/Qwen4-35B-A3B` | 35B / 3B | 1M | Apache-2.0 | Modelo base BF16 | Punto de partida sin cuantizar |

## Limitaciones y advertencias

- La release está incompleta: falta el shard 2 (`per_layer_token_embd.weight`, la tabla n-gram). El modelo no puede ejecutarse sin aportar ese archivo con el nombre `Qwen4-35B-A3B-GSQ-RCO-Q6_K-00002-of-00002.gguf` o mediante `--ple`.
- La asignación de tipos por tensor es una heurística (manifiesto Q4_K_S desplazado dos niveles), no un óptimo RCO recalculado a 6,5 bpw. No hay garantía de que sea la mejor distribución de precisión para este presupuesto.
- No se utilizó imatrix, lo que puede penalizar la calidad en capas sensibles frente a cuantizaciones con calibración.
- No se han publicado benchmarks de tarea para esta cuantización; no hay evidencia empírica de su degradación respecto al BF16.
- Requiere una versión de llama.cpp con soporte Qwen4 (build 12973 o superior); versiones anteriores no cargarán la arquitectura `qwen4exp`.
- El tamaño de 28 GiB del shard 1 impide su ejecución íntegra en GPU consumer de 24 GB sin offload.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de la tabla n-gram que se aporte.
- Riesgo de alucinación, sesgos e idiomas soportados: no disponibles en la información proporcionada.
- La model card no documenta el comportamiento del modelo con la tabla n-gram cuantizada a Q8_0 o UD-Q5_K_M; el smoke test solo confirma que arranca.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GSQ-RCO de IST-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Builds UD de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Organización DASLab: https://github.com/IST-DASLab
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
