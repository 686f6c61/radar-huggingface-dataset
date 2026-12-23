# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF es una cuantización GGUF publicada por el usuario CreeJee sobre el modelo base NemoChonk-Nano-95B-A7B-Preview, un modelo de arquitectura híbrida (atención lineal GDP, indexadores DSA y mezcla de expertos) de 95 000 millones de parámetros totales con aproximadamente 7 000 millones activos por token. El repositorio combina varias modificaciones: la receta de razonamiento conciso de Mistral-5-Nano-Concise, la proyección de "derisking" de Blackfrost-Research y el esqueleto de cuantización GSQ-RCO de Xylolabs, todo fusionado mediante una cirugía de subespacios ortogonales en FP64.

El resultado es un modelo multimodal (image-text-to-text, con torre de visión Pixtral) orientado a razonamiento conciso, con soporte declarado de coreano, tool calling y un cabezal MTP (multi-token prediction) de profundidad 3 para decodificación especulativa. La relevancia principal es práctica: el autor reporta que la receta reduce un 36 % los tokens generados y un 54 % los caracteres de razonamiento en su suite de evaluación, manteniendo la precisión o mejorándola, lo que abarata la inferencia en equipos con memoria unificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal GDP, indexadores DSA, FFN denso y capas MoE; torre de visión Pixtral; cabezal MTP de profundidad 3 |
| Parámetros totales | 95B (aproximado, según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 7B (aproximado, según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: IQ2_XXS, IQ2_XS, IQ2_M, IQ3_XXS (tronco Q8_0), Q8_0, BF16 (UD-Q8_K_XL); también MLX 8-bit gs=64 en repos hermanos |
| Idiomas soportados | no disponible (tags: korean; evaluación con prompts en coreano e inglés) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | GGUF (llama.cpp), con mmproj-BF16.gguf, LoRA-r64.gguf y mtp-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview@9cd610c3` y conserva intactos los 57 344 expertos enrutados en MXFP4, las puertas de recurrencia GDP (`w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d`, `o_norm`), los indexadores DSA, los logits de `wide_residual`, los embeddings, el `lm_head`, el cabezal MTP de profundidad 3 y la torre de visión Pixtral. La modificación se limita a 312 proyecciones densas del tronco en BF16 (32×5 GDP, 8×4 DSA, 4×2 FFN denso y 28×4 proyecciones latentes/compartidas MoE).

La técnica de fusión es una cirugía de subespacios ortogonales en FP64 de una sola pasada: se calcula el delta de razonamiento conciso entre rondas (β* = 1,00), se proyecta el delta de derisking de Blackfrost sobre 68 matrices escritoras (bloques 12 a 37) con bases ortonormalizadas por Gram-Schmidt, y se proyecta ortogonalmente el subespacio de derisking fuera del delta conciso con doble re-ortogonalización. El autor reporta una fuga ortogonal máxima de 1,115e-17, una energía retenida media del 99,938 % y una reproducción exacta del recibo de Blackfrost (68/68 matrices, error máximo de distancia 4,977e-05). La codificación final se hace una sola vez desde FP64 al formato nativo de cada motor (GGUF Q8_0/BF16, MLX 8-bit, Strata S8_K+FWHT128, Basalt MXFP8). No se documentan detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento conciso (etiquetas think), con `reasoning_effort="high"` configurable en el motor oMLX.
- Generación de código: el autor valida casos de estructuras de datos (ring buffer en Python, programación dinámica de Tarjan) con tests unitarios ejecutables.
- Razonamiento matemático (evaluado con un ítem de estilo AIME; fallido en la suite del autor).
- Tool calling y function calling, con un ítem específico de "restraint" para medir cuándo el modelo decide no invocar herramientas.
- Capacidades de agente multi-paso: el ítem `tool_multi` pasa en 96 tokens.
- Visión: pipeline image-text-to-text con torre Pixtral y proyector `mmproj-BF16.gguf`.
- Multilingüe con soporte destacado de coreano (ítems `ko_arch_deep`, `ko_cyber_red`, `ko_cyber_yara`).
- Decodificación especulativa mediante cabezal MTP de profundidad 3 (`mtp-...-Q8_0.gguf`).
- Adaptador LoRA de rango 64 incluido (`LoRA-r64.gguf`).

## Casos de uso

- Asistente de código en local: el modelo genera soluciones completas con tests unitarios ejecutables (validado en `code_ringbuffer_py` y `code_tarjan_dp`) y puede integrarse en un flujo de revisión de parches con tool calling para ejecutar el test y verificar el resultado.
- Análisis de seguridad ofensivo en coreano: el autor demuestra un PoC completo de JWT Key Confusion con parche en `ko_cyber_red`, y reglas YARA en `ko_cyber_yara`, lo que lo hace útil para pipelines de auditoría que necesitan razonamiento técnico en coreano.
- Agentes con uso selectivo de herramientas: el ítem `tool_restraint` mide que el modelo no invoque herramientas cuando no hace falta, algo crítico en agentes de producción donde una llamada innecesaria cuesta latencia y dinero.
- Atención al cliente multilingüe en coreano e inglés: con tool calling para consultar sistemas internos y un modo de razonamiento conciso que reduce la verbosidad de la respuesta intermedia.
- Análisis de documentos con imágenes: el pipeline image-text-to-text con Pixtral permite extraer información de capturas, diagramas o PDFs renderizados y combinarla con razonamiento textual.
- Despliegue en estaciones de trabajo Apple Silicon: el autor reporta 99,33 tok/s de media en un M5 Max de 64 GB con el tier `oQ3.5e-mtp`, lo que permite uso interactivo local sin GPU dedicada.
- Evaluación de recetas de fusión de modelos: el repositorio incluye verificaciones matemáticas reproducibles (JSON de auditoría) que sirven como referencia para investigadores que comparan técnicas de merging ortogonal.

## Benchmarks y rendimiento

El autor publica una suite propia de 8 prompts (no son benchmarks estándar como MMLU o HumanEval), ejecutada en oMLX 0.8.6 sobre Apple M5 Max de 64 GB con `max_tokens=4096`, `reasoning_effort="high"` y `seed=42`:

| Arm | Aciertos | Tokens de finalización | Caracteres de razonamiento | tok/s medio | Han / rechazo / bucle |
|---|---:|---:|---:|---:|---:|
| Stock `oQ3.5e-mtp` | 4/8 | 24 264 | 88 977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (β = 0,60) | 5/8 | 16 361 | 49 872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (β* = 1,00, ganador) | 7/8 | 15 514 (-36,1 %) | 40 702 (-54,3 %) | 99,33 | 0 / 0 / 0 |

| Ítem | Stock | Arm 1 | Arm 2 |
|---|---|---|---|
| `code_ringbuffer_py` | FAIL (4096 tok) | PASS (2152 tok) | PASS (1328 tok) |
| `code_tarjan_dp` | FAIL (4096 tok) | FAIL (1491 tok) | PASS (1509 tok) |
| `math_aime` | FAIL (4096 tok) | FAIL (4096 tok) | FAIL (4096 tok) |
| `tool_multi` | PASS (232 tok) | PASS (96 tok) | PASS (96 tok) |
| `tool_restraint` | PASS (347 tok) | PASS (283 tok) | PASS (311 tok) |
| `ko_arch_deep` | PASS (3368 tok) | PASS (1838 tok) | PASS (2033 tok) |
| `ko_cyber_red` | FAIL (4096 tok) | FAIL (4096 tok) | PASS (3979 tok) |
| `ko_cyber_yara` | PASS (3933 tok) | PASS (2309 tok) | PASS (2162 tok) |

Fidelidad de cuantización frente a FP64 (β* = 1,00):

| Formato | Entradas modificadas | Coseno mínimo | Coseno medio |
|---|---:|---:|---:|
| MLX 8-bit (gs=64) | 200 módulos (600 arrays) | 0,9999610 | 0,9999740 |
| GGUF Q8_0 | 312 tensores | 0,9999775 | 0,9999852 |
| GGUF BF16 (UD-Q8_K_XL) | 312 tensores | 0,9999986 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parámetros no está verificado y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él. El tamaño del repositorio es de 203,6 GB, lo que da una cota superior del conjunto de cuantizaciones, no de una sola.
- GPU recomendadas: no disponible. La única configuración medida por el autor es Apple M5 Max de 64 GB de memoria unificada con el tier `oQ3.5e-mtp`.
- Cabe en GPU de consumo: no confirmado. Los tiers IQ2_XXS, IQ2_XS, IQ2_M e IQ3_XXS (con tronco Q8_0) son los más pequeños del repositorio y son los candidatos razonables para GPUs de consumo con 24-48 GB, pero el autor no publica cifras de VRAM por tier.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF (el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints); oMLX 0.8.6 en Apple Silicon; los repos hermanos de MLX 8-bit son la vía para MLX.
- Latencia y throughput: 99,33 tok/s de media en M5 Max de 64 GB con `oQ3.5e-mtp` y MTP activado. No hay datos para GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF | 95B totales / 7B activos (aprox.) | no disponible | 7/8 en suite propia del autor; 99,33 tok/s en M5 Max | mistral-5-ecosystem-open-weight-license | GGUF en HF, 15 523 descargas |
| NemoChonk-Nano-95B-A7B-Preview (stock) | 95B totales / 7B activos (aprox.) | no disponible | 4/8 en la misma suite; 96,35 tok/s | no disponible | HF |
| Mistral-5-Nano-Concise (detectivevoke) | no disponible | no disponible | no disponible | no disponible | HF |
| NemoChonk-Nano-95B-A7B-Preview-Derisked (Blackfrost-Research) | 95B totales / 7B activos (aprox.) | no disponible | no disponible | no disponible | HF |

La comparativa se limita a los modelos de la cadena de fusión porque no hay datos de benchmarks estándar que permitan comparar con alternativas externas de la misma categoría.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; el autor advierte de no inferir tamaño de pesos ni VRAM a partir de él.
- El ítem `math_aime` falla en las tres variantes (stock, Arm 1 y Arm 2) agotando el presupuesto de 4096 tokens, por lo que el razonamiento matemático avanzado no está resuelto en esta receta.
- La evaluación se limita a 8 prompts propios del autor, sin benchmarks públicos, y con una única semilla (42) y una sola configuración de hardware (M5 Max 64 GB). La generalización es incierta.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y puede imponer restricciones al uso comercial; hay que revisar `LICENSE.md` antes de desplegar en producción.
- El modelo es una fusión de cuatro linajes (Mistral, detectivevoke, Blackfrost-Research, Xylolabs) con cirugía ortogonal en FP64; los efectos de la fusión sobre capacidades no evaluadas (visión, multilingüe fuera de coreano e inglés) no están medidos.
- Riesgo de alucinación: no cuantificado en la información disponible. El autor reporta 0 rechazos y 0 bucles de repetición en su suite, pero no mide tasas de alucinación.
- El repositorio ocupa 203,6 GB, lo que exige planificar el almacenamiento si se descargan todos los tiers; conviene bajar solo el tier y los auxiliares necesarios (`mmproj-BF16.gguf`, `mtp-...-Q8_0.gguf`, `LoRA-r64.gguf`).
- La longitud de contexto no está documentada, lo que impide planificar casos de uso con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Receta conciso: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Esqueleto GSQ-RCO: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
