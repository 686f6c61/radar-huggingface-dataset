# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit es un checkpoint derivado y fusionado (merge) del modelo Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Lo publica el usuario CreeJee en Hugging Face y combina siete modelos base mediante proyeccion ortogonal en FP64, orientado a ciberseguridad ofensiva y defensiva (red-team, blue-team, AppSec, YARA) y a la reduccion de rechazos (abliterated/uncensored).

El modelo esta cuantizado a 4 bits en formato MLX (`oQ4e-mtp`) para ejecucion en Apple Silicon, con un payload de tensores de 35.342.160.506 bytes repartidos en 7 shards (tamano de repo 60,7 GB). Mantiene las 30 capas recurrentes Gated DeltaNet congeladas respecto a las ediciones de ciberseguridad y aplica correcciones multilingues (coreano/CJK) y anti-fuga de idioma. Su relevancia actual radica en ser un ejemplo de merge quirurgico de LoRAs especializados sobre una arquitectura hibrida MoE con atencion lineal, con verificacion estatica de shards y control explicito de interferencias entre subspacios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas recurrentes Gated DeltaNet (GDN) y QSA; 40 capas de expertos enrutados |
| Parametros totales | 35B (segun denominacion del modelo; recuento no verificado por el autor) |
| Parametros activos | ~3B (segun sufijo A3B; no verificado) |
| Longitud de contexto | 1M tokens (mencionado en la model card como "1M-context recurrence") |
| Tipos de cuantizacion | 4 bits (`oQ4e-mtp`), 8-bit en `lm_head`; pesos en BF16 en el merge intermedio |
| Idiomas soportados | Multilingue con correccion especifica para coreano/CJK; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 7 shards, ~33,0 GiB en disco) |

## Arquitectura y entrenamiento

La arquitectura es un MoE hibrido sobre Qwen4: 40 capas de expertos enrutados, 150 modulos recurrentes `linear_attn` (Gated DeltaNet) y 40 modulos QSA. El merge se construye en una sola pasada en FP32/FP64 combinando: el tronco de razonamiento conciso de `ukisai/Swift-Qwen4-35B-A3B`, la eliminacion de rechazos de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (44 escritores 2D BF16 en capas L18..39, con las 6 direcciones SVD principales de Heretic protegidas mediante `(I - Q Q^T)`), las LoRAs de ciberseguridad de `Blackfrost-AI/Cyber-Frost-35B` (escala QSA 0,35, shared_expert 0,25) y `rezraf/Qwen4-35B-A3B-Cyber` (escala 0,80, ancla GRPO anti-bucle), y las correcciones multilingues de `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`.

Las 30 capas Gated DeltaNet recurrentes permanecen congeladas frente a las ediciones de ciberseguridad (16/16 `linear_attn.out_proj` byte-identicas). El merge aplica proyeccion ortogonal en FP64 con residuo maximo de `1,63e-16` sobre los 50 escritores no recurrentes; la near-ortogonalidad medida entre Cyber-Frost y rezraf v3 es de coseno medio `0,007137`. El sobre de norma zero-loop para los 160 modulos Dual-Cyber queda en `rel_L2` minimo 0,091 %, mediana 0,303 % y maximo 0,721 %. La fidelidad tras el parcheo en 8-bit MLX sobre 176 modulos es de coseno minimo `0,999885` y medio `0,999944`. El modelo base final es `mlx-community/Swift-Qwen4-35B-A3B-oQ4e-mtp` (oMLX v0.8.6rc2).

## Capacidades

- Generacion de texto y razonamiento conciso con trazas de pensamiento reducidas (etiquetas think mas cortas segun la model card).
- Razonamiento de ciberseguridad ofensiva y defensiva: reversing, bug-hunting, red-team, blue-team, AppSec y reglas YARA.
- Capacidad multimodal de vision (pipeline `image-text-to-text`, tag `vision`).
- Soporte multilingue con correccion anti-fuga para coreano y CJK.
- Capacidad de tool use / coding (heredada de rezraf v3, con Fable-5 Coding/Tool-Use y Dr. GRPO).
- Modo sin censura (abliterated/Heretic) para investigacion no alineada.
- Soporte de contexto largo (1M tokens) gracias a la recurrencia Gated DeltaNet.
- Soporte de MTP (multi-token prediction) y decodificacion especulativa via `oq4e-mtp` y `dflash2`.

## Casos de uso

- Analisis de vulnerabilidades en laboratorio autorizado: el modelo puede razonar sobre codigo fuente y binarios para identificar fallos, combinando la LoRA de reversing de Cyber-Frost con el ancla GRPO anti-bucle de rezraf.
- Generacion de reglas YARA y firmas de deteccion: la rama blue-team/AppSec produce detecciones a partir de muestras o descripciones, util en pipelines de SOC.
- Red-team y CTF: escenarios de explotacion controlada donde la reduccion de rechazos (Heretic) evita bloqueos en tareas ofensivas legitimas.
- Asistente de codigo seguro en CI/CD: con tool calling y contexto de 1M tokens puede revisar repositorios completos y proponer parches, integrable en revisiones automatizadas.
- Analisis de logs de seguridad a gran escala: la ventana de 1M tokens permite correlacionar eventos de multiples fuentes sin trocear, con soporte de la rama SecLog-Bench.
- Investigacion academica sobre alineacion y seguridad: el checkpoint permite estudiar el efecto de merges ortogonales sobre la supresion de rechazos y la retencion de capacidades.
- Procesamiento multimodal local en Apple Silicon: con vision y cuantizacion 4-bit MLX, se puede usar para triaje de capturas o diagramas en un Mac con memoria unificada.
- Aplicaciones multilingues en coreano/CJK: la correccion anti-fuga evita contaminacion de idioma en respuestas tecnicas.

## Benchmarks y rendimiento

Los datos publicados corresponden a la LoRA upstream `rezraf/Qwen4-35B-A3B-Cyber` v3, no a una evaluacion directa de este merge completo:

| Benchmark | Resultado | Contexto |
|---|---|---|
| SecBench EN (Q4) | 83,0 % | Upstream rezraf v3 |
| SecBench EN (BF16) | 78,0 % | Upstream rezraf v3 |
| Rook-SecOps | 96,1 % | Upstream rezraf v3 |
| SecLog-Bench | 36,1 % | Upstream rezraf v3 |
| Bucles (loops) | 0 | Upstream rezraf v3 |

No se han publicado resultados de benchmarks directos (MMLU, HumanEval, GSM8K) sobre este checkpoint fusionado en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: ~20,9 GiB residentes con PLE SSD Offload; ~33,0 GiB en disco para los 7 shards.
- GPU recomendadas: Apple Silicon con memoria unificada (formato MLX); para GPUs NVIDIA seria necesario reconvertir a GGUF o safetensors estandar, no disponible en el repo.
- Cabe en consumer GPU: en Mac con 32 GB o mas de memoria unificada; en NVIDIA no se ha verificado.
- Despliegue: libreria MLX (oMLX v0.8.6rc2); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit | 35B MoE (~3B activos) | 1M | Ciberseguridad + uncensored + multilingue, 4-bit MLX | Apache 2.0 |
| rezraf/Qwen4-35B-A3B-Cyber | 35B MoE | no disponible | Ciberseguridad blue-team/AppSec | no disponible |
| Blackfrost-AI/Cyber-Frost-35B | 35B MoE | no disponible | Red-team/reversing | no disponible |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B MoE | no disponible | Eliminacion de rechazos | no disponible |

La ventaja diferencial de este checkpoint es la fusion verificada de tres lineas (uncensored, cyber ofensivo y defensivo, multilingue) con congelacion de capas recurrentes y cuantizacion 4-bit para Apple Silicon. Los modelos base individuales no ofrecen esa combinacion ni el formato MLX listo para usar.

## Limitaciones y advertencias

- Modelo sin censura (abliterated/Heretic): puede generar contenido ofensivo o peligroso; la model card advierte explicitamente de no exponerlo sin filtros a usuarios finales no confiables.
- Orientado a ciberseguridad ofensiva: uso restringido a investigacion autorizada, laboratorios CTF y red-team; riesgo legal si se emplea sin autorizacion.
- Riesgo de alucinacion: como cualquier LLM, puede inventar vulnerabilidades, reglas YARA o referencias; requiere validacion humana en produccion.
- Recuento de parametros no verificado por el autor; no se debe inferir tamano de pesos ni VRAM a partir del mismo.
- Idiomas: lista completa no disponible; la correccion se centra en coreano/CJK, sin garantias para otros idiomas.
- Formato MLX: no es directamente portable a GPUs NVIDIA sin reconversion; no se documenta soporte para vLLM, llama.cpp u Ollama.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones eticas del autor sobre uso ofensivo no son juridicamente vinculantes y deben respetarse como advertencia.
- Benchmarks publicados corresponden a la LoRA upstream, no al merge final; el rendimiento real del checkpoint fusionado no esta medido.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-4bit
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic uncensored: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Skeleton MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ4e-mtp
- langleak-fix LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Multilingual-Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Version anterior relacionada: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
