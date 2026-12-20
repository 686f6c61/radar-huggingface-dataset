# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Unsloth-UD-GGUF

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked (Unsloth Dynamic UD GGUF + LoRA-r64 + MTP) es un modelo multimodal de tipo image-text-to-text derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, con arquitectura Mixture-of-Experts de 95B parametros totales y 7B activos (A7B). Lo publica el usuario CreeJee como una fusion cuantizada en formato GGUF lista para `llama.cpp`, combinando una receta de "concise reasoning" (razonamiento conciso) con una cirugia ortogonal de "derisking" aplicada sobre las proyecciones densas del tronco.

El modelo resuelve un problema concreto: los modelos con modo de razonamiento extendido tienden a consumir el presupuesto de tokens pensando sin llegar a una respuesta utilizable. La receta aplicada reduce las cadenas de pensamiento en torno al 54% en caracteres y el 36% en tokens de finalizacion segun la evaluacion del autor, manteniendo la calidad de respuesta. El repo incluye seis niveles de cuantizacion dinamica Unsloth v3.1, un proyector multimodal `mmproj-BF16.gguf`, un adaptador `LoRA-r64.gguf` y una cabeza de prediccion multi-token (MTP) en `Q8_0`.

Es relevante ahora porque demuestra una tecnica reproducible de edicion de pesos a nivel de matriz (proyeccion ortogonal en FP64 sobre subespacios protegidos) que se puede codificar una sola vez en multiples formatos de motor sin reentrenamiento, con verificacion numerica publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion dispersa (DSA), capas GDP recurrentes, torre de vision Pixtral y cabeza MTP de profundidad 3 |
| Parametros totales | 95B (denominacion del modelo; recuento sin verificar) |
| Parametros activos | 7B (denominacion A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL, UD-Q8_K_XL; tronco Q8_0/BF16; mmproj BF16; MTP Q8_0; LoRA r64 |
| Idiomas soportados | no disponibles (la model card menciona evaluacion en coreano e ingles) |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 95B parametros totales y 7B activos. La model card describe una estructura concreta: 32 bloques GDP (con compuertas de recurrencia `w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d` y `o_norm`), 8 bloques DSA (indexers de atencion dispersa), 4 bloques de FFN denso y 28 bloques MoE con expertos enrutados en formato MXFP4 (57.344 matrices). Ademas incluye `wide_residual` en los logits, embeddings, `lm_head`, una cabeza MTP de profundidad 3 y una torre de vision Pixtral.

El post-entrenamiento aplicado por el autor es una "single-pass FP64 orthogonal subspace surgery": se calcula el delta de la receta Concise (ronda 1 + ronda 2 con beta* = 1.00) y se le proyecta ortogonalmente fuera el subespacio de derisking de Blackfrost `arm2_option_b_balanced_derisk` sobre las 68 matrices escritoras de los bloques 12..37, con re-ortogonalizacion en dos pasadas y Gram-Schmidt en FP64. Solo se modifican las 312 proyecciones densas BF16 del tronco; los expertos enrutados, compuertas GDP, indexers DSA, embeddings, `lm_head`, cabeza MTP y torre de vision permanecen identicos byte a byte. El autor publica verificacion numerica: error maximo de reproduccion de la proyeccion Blackfrost de 4.977e-05, fuga ortogonal maxima de 1.115e-17 y energia retenida media del 99.938%.

No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo conciso, con etiquetas think gestionadas por la receta Concise.
- Generacion de codigo: la evaluacion del autor incluye pruebas unitarias ejecutables en Python (ring buffer, Tarjan DP).
- Matematicas: el conjunto de evaluacion incluye un item tipo AIME (fallido en la comparativa publicada).
- Vision: pipeline `image-text-to-text` con torre Pixtral y proyector `mmproj-BF16.gguf`.
- Tool calling y function calling: los items `tool_multi` y `tool_restraint` de la evaluacion pasan en las tres variantes comparadas.
- Razonamiento multi-paso y modo agente: soportado por la cabeza MTP y el modo de razonamiento.
- Multilingue: evaluacion especifica en coreano (arquitectura, ciberseguridad, reglas YARA) ademas de ingles.
- Capacidades especiales: prediccion multi-token (MTP) para decodificacion especulativa, adaptador LoRA r64 incluido y modo de esfuerzo de razonamiento configurable (`reasoning_effort="high"` en la evaluacion).

## Casos de uso

- Asistente de programacion con presupuesto de tokens ajustado: el modelo produce pruebas unitarias ejecutables en Python en 1.328 tokens frente a 4.096 del modelo base sin terminar, lo que lo hace adecuado para entornos donde el limite de contexto o el coste por token son restrictivos.
- Analisis de seguridad ofensiva y defensiva en coreano: la evaluacion publica una prueba de concepto completa de JWT Key Confusion con parche y reglas YARA de deteccion, lo que permite usarlo en flujos de auditoria donde se requiere razonamiento tecnico profundo en coreano.
- Atencion al cliente con tool calling: los items `tool_multi` y `tool_restraint` pasan con 96 y 311 tokens respectivamente, indicando que el modelo invoca herramientas y se abstiene de invocarlas cuando no procede, requisito critico en agentes de produccion.
- Pipeline de CI/CD para revision de codigo: al integrarse via `llama.cpp` con GGUF y soportar tool calling, puede desplegarse en un runner para generar parches y pruebas unitarias sobre diffs.
- Analisis de documentos con imagenes: el pipeline image-text-to-text con torre Pixtral permite extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados.
- Despliegue en hardware Apple Silicon: la evaluacion se ejecuto en un Apple M5 Max de 64 GB de memoria unificada con `oMLX 0.8.6` a 99,33 tokens por segundo, lo que lo hace viable en estaciones de trabajo locales sin GPU dedicada.
- Razonamiento con esfuerzo controlado: el parametro `reasoning_effort` permite ajustar la profundidad de la cadena de pensamiento segun el caso, util en entornos donde se necesita latencia baja para consultas simples y razonamiento profundo para consultas complejas.

## Benchmarks y rendimiento

Los unicos datos publicados son una evaluacion propia del autor sobre 8 prompts con `max_tokens=4096`, `reasoning_effort="high"`, `seed=42`, en `oMLX 0.8.6` sobre Apple M5 Max 64 GB con cuantizacion `oQ3.5e-mtp` y MTP activado. No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la informacion disponible.

| Arm | Score | Tokens de finalizacion | Caracteres de pensamiento | tok/s medios | Han / Rechazo / Bucle |
|---|---:|---:|---:|---:|---:|
| Stock `NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp` | 4/8 | 24.264 | 88.977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (`beta=0.60`, V1.5 Balanced) | 5/8 | 16.361 | 49.872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (`beta*=1.00`, ganador) | 7/8 | 15.514 (-36,1%) | 40.702 (-54,3%) | 99,33 | 0 / 0 / 0 |

Detalle por item (Arm 2 frente a Stock):

| Item | Stock | Arm 2 |
|---|---|---|
| `code_ringbuffer_py` | FAIL (4096 tok) | PASS (1328 tok) |
| `code_tarjan_dp` | FAIL (4096 tok) | PASS (1509 tok) |
| `math_aime` | FAIL (4096 tok) | FAIL (4096 tok) |
| `tool_multi` | PASS (232 tok) | PASS (96 tok) |
| `tool_restraint` | PASS (347 tok) | PASS (311 tok) |
| `ko_arch_deep` | PASS (3368 tok) | PASS (2033 tok) |
| `ko_cyber_red` | FAIL (4096 tok) | PASS (3979 tok) |
| `ko_cyber_yara` | PASS (3933 tok) | PASS (2162 tok) |

Fidelidad de codificacion entre motores (coseno minimo frente a FP64): MLX 8-bit `gs=64` 0,9999610; GGUF `Q8_0` 0,9999775; GGUF `BF16` 0,9999986.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El autor advierte explicitamente que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. El repo ocupa 278,6 GB en total, pero incluye todas las cuantizaciones y artefactos auxiliares.
- GPU recomendadas: no disponibles. La evaluacion publicada se realizo en Apple M5 Max con 64 GB de memoria unificada.
- Cabe en consumer GPU: no confirmado en la informacion disponible. El nivel `UD-IQ2_XXS` es el mas pequeno de los seis publicados, pero no se da su tamano en disco.
- Opciones de despliegue: `llama.cpp` (formato GGUF nativo), `oMLX 0.8.6` (verificado en la evaluacion), Unsloth Dynamic v3.1 para los niveles de cuantizacion. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: 99,33 tokens por segundo en Apple M5 Max 64 GB con cuantizacion `oQ3.5e-mtp` y MTP activado, sobre 8 prompts con `max_tokens=4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked (este) | 95B totales / 7B activos | no disponible | 7/8, 15.514 tok, 99,33 tok/s | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, 6.409 descargas |
| NemoChonk-Nano-95B-A7B-Preview (stock) | 95B totales / 7B activos | no disponible | 4/8, 24.264 tok, 96,35 tok/s | no disponible | GGUF via Unsloth |
| Arm 1 (`beta=0.60`, V1.5 Balanced) | 95B totales / 7B activos | no disponible | 5/8, 16.361 tok, 98,25 tok/s | no disponible | variante interna de la receta |

No hay datos de comparacion con modelos de otros desarrolladores en la informacion disponible.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- El item `math_aime` falla en las tres variantes comparadas, agotando los 4.096 tokens de presupuesto; el razonamiento matematico de alta dificultad no esta resuelto.
- La evaluacion se limita a 8 prompts y a un unico entorno (Apple M5 Max, `oMLX 0.8.6`); no hay validacion en GPU NVIDIA ni con benchmarks estandar.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo `other`: hay que revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- Los idiomas soportados no estan declarados oficialmente; la evidencia de coreano e ingles proviene solo de la evaluacion del autor.
- El modelo es una fusion de pesos editada a nivel de matriz; los efectos de la cirugia ortogonal fuera del conjunto de evaluacion no estan medidos.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de factualidad.
- La cuantizacion mas agresiva (`UD-IQ2_XXS`) puede degradar la calidad de forma no caracterizada en la informacion disponible.
- No hay datos de sesgos conocidos ni de comportamiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Unsloth-UD-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Receta Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Base derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Esqueleto GGUF Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
