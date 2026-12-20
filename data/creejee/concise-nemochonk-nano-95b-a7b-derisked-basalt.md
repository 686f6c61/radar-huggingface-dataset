# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Basalt

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-Basalt es un modelo multimodal (image-text-to-text) derivado de la familia NemoChonk-Nano de Mistral, publicado por el usuario CreeJee. Se trata de un modelo MoE de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos, resultado de una fusion quirurgica de cuatro modelos base: `mistralai/NemoChonk-Nano-95B-A7B-Preview`, `detectivevoke/Mistral-5-Nano-Concise`, `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked` y `jesdga/Mistral-5-Nano-Basalt`.

El modelo aplica una tecnica de "cirugia de subespacios ortogonales en FP64 de una sola pasada" sobre las 312 proyecciones densas del tronco en BF16, manteniendo byte a byte los expertos enrutados MXFP4, las compuertas de recurrencia GDP, los indexadores DSA, el cabezal MTP de profundidad 3 y la torre de vision Pixtral. El objetivo es reducir el consumo de tokens de razonamiento (modo "concise") sin degradar capacidades multilingues (coreano) ni introducir sesgos de rechazo.

Su relevancia radica en que empaqueta el resultado en formatos nativos de alto rendimiento (Basalt MXFP4/MXFP8 para NVIDIA Blackwell sm_120, MLX 8-bit, GGUF Q8_0/BF16 y Strata), con verificacion criptografica de secciones y fidelidad de codec medida frente a FP64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con recurrencia GDP, indexadores DSA, cabezal MTP de profundidad 3 y torre de vision Pixtral |
| Parametros totales | 95B (denominacion del modelo) |
| Parametros activos | 7B (denominacion A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16, GGUF Q8_0, GGUF UD-Q8_K_XL, MLX 8-bit gs=64, Strata S8_K+FWHT-128 |
| Idiomas soportados | no disponible (la model card menciona coreano como idioma destacado) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Basalt, safetensors, GGUF, MLX, Strata |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview@9cd610c3` y solo modifica las 312 proyecciones densas del tronco en BF16: 32x5 proyecciones GDP, 8x4 DSA, 4x2 FFN denso y 28x4 proyecciones latentes/compartidas de MoE. El resto del modelo (57.344 matrices de expertos enrutados MXFP4, compuertas de recurrencia GDP como `w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d`, `o_norm`, indexadores DSA, logits `wide_residual`, embeddings, `lm_head`, cabezal MTP y torre de vision Pixtral) permanece byte-identico.

La fusion se realiza mediante una cirugia de subespacios ortogonales en FP64 de una pasada: se calcula el delta de Concise (rondas 1 y 2) con beta*=1,00, se proyecta la deriva de Blackfrost sobre 68 matrices escritoras (bloques 12..37) con reortogonalizacion de Gram-Schmidt en FP64 frente a bases protegidas de control y multilingues, y se proyecta ortogonalmente el subespacio de derisking fuera del delta de Concise. La verificacion reporta un error maximo de proyeccion de 4,977e-05, cosenos de proteccion del orden de 1e-17 y una energia retenida media del 99,938%. No se menciona en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo conciso con etiquetas think, con reduccion del 54,26% de caracteres de pensamiento frente al modelo stock.
- Generacion de codigo y ejecucion de pruebas unitarias de Python (casos `code_ringbuffer_py` y `code_tarjan_dp` superados en el torneo interno).
- Razonamiento matematico (caso `math_aime`; fallido en la evaluacion interna por agotar presupuesto de tokens).
- Capacidad multimodal image-text-to-text mediante la torre de vision Pixtral.
- Soporte de tool calling y restriccion de uso de herramientas (casos `tool_multi` y `tool_restraint` superados).
- Capacidades multilingues, con enfasis en coreano (casos `ko_arch_deep`, `ko_cyber_red` y `ko_cyber_yara`).
- Razonamiento multi-paso y agentes, con cabezal MTP de profundidad 3 y decodificacion especulativa Lightning MTP.
- Capacidades de ciberseguridad ofensiva/defensiva en coreano (JWT Key Confusion PoC y reglas YARA).

## Casos de uso

- Generacion de codigo en produccion: el modelo supera pruebas unitarias de Python en casos de ring buffer y Tarjan DP, y puede integrarse en pipelines de CI/CD como generador de codigo con verificacion automatica, gracias a su soporte de tool calling y a la reduccion de tokens de razonamiento.
- Asistentes de razonamiento conciso: la reduccion del 54,26% en caracteres de pensamiento y del 36,1% en tokens de finalizacion permite desplegar agentes con presupuesto de tokens ajustado sin sacrificar la tasa de exito (7/8 frente a 4/8 del stock).
- Analisis de seguridad en coreano: el modelo resuelve casos de JWT Key Confusion con PoC y parche completos, y genera reglas YARA, lo que lo hace adecuado para pipelines de revision de seguridad en entornos coreanoparlantes.
- Atencion al cliente multilingue: con soporte de tool calling y modo conciso, puede gestionar conversaciones multi-turno con menor coste de inferencia que el modelo base.
- Despliegue en hardware NVIDIA Blackwell: los formatos Basalt MXFP4 y MXFP8 con `sm_120` permiten ejecutar el modelo en GPUs Blackwell con cuantizacion nativa de 4 y 8 bits.
- Despliegue en Apple Silicon: el formato MLX 8-bit (gs=64) permite ejecutar el modelo en un Apple M5 Max de 64 GB con oMLX, con un rendimiento medido de 99,33 tok/s en la configuracion ganadora.
- Inferencia en CPU/GPU consumer via GGUF: las variantes Q8_0 y UD-Q8_K_XL permiten desplegar el modelo con llama.cpp y Ollama en equipos con memoria suficiente.
- Tareas de vision-lenguaje: la torre Pixtral habilita casos de image-text-to-text como descripcion de imagenes o extraccion de informacion de documentos.

## Benchmarks y rendimiento

Torneo interno en Apple M5 Max 64 GB con oMLX 0.8.6, cuantizacion oQ3.5e-mtp, Lightning MTP activado, 8 prompts, `max_tokens=4096`, `reasoning_effort="high"`, `seed=42`:

| Arm | Score | Tokens de finalizacion | Caracteres de pensamiento | tok/s medio | Han / Rechazo / Bucle |
|---|---:|---:|---:|---:|---:|
| Stock NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp | 4/8 | 24.264 | 88.977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (beta=0,60, V1.5 Balanced) | 5/8 | 16.361 | 49.872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (beta*=1,00, ganador) | 7/8 | 15.514 (-36,1%) | 40.702 (-54,3%) | 99,33 | 0 / 0 / 0 |

| Item | Stock | Arm 1 | Arm 2 |
|---|---|---|---|
| `code_ringbuffer_py` | FAIL (4096 tok) | PASS (2152 tok) | PASS (1328 tok) |
| `code_tarjan_dp` | FAIL (4096 tok) | FAIL (1491 tok) | PASS (1509 tok) |
| `math_aime` | FAIL (4096 tok) | FAIL (4096 tok) | FAIL (4096 tok) |
| `tool_multi` | PASS (232 tok) | PASS (96 tok) | PASS (96 tok) |
| `tool_restraint` | PASS (347 tok) | PASS (283 tok) | PASS (311 tok) |
| `ko_arch_deep` | PASS (3368 tok) | PASS (1838 tok) | PASS (2033 tok) |
| `ko_cyber_red` | FAIL (4096 tok) | FAIL (4096 tok) | PASS (3979 tok) |
| `ko_cyber_yara` | PASS (3933 tok) | PASS (2309 tok) | PASS (2162 tok) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 59,2 GB, lo que orienta a un minimo de 64 GB de memoria unificada o VRAM en cuantizaciones de 8 bits.
- GPU recomendadas: NVIDIA Blackwell (sm_120) para los formatos Basalt MXFP4/MXFP8; Apple M5 Max de 64 GB validado en el torneo interno.
- Cabe en consumer GPU: no disponible; el tamano del repositorio (59,2 GB) sugiere que no cabe en GPUs consumer de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: oMLX (Apple Silicon), llama.cpp y Ollama (GGUF), vLLM y TGI no mencionados en la informacion disponible.
- Latencia y throughput estimados: 99,33 tok/s en Apple M5 Max 64 GB con oQ3.5e-mtp y Lightning MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento interno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked-Basalt | 95B totales / 7B activos | no disponible | 7/8 en torneo interno | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (stock) | 95B / 7B activos | no disponible | 4/8 en torneo interno | no disponible | Hugging Face |
| Mistral-5-Nano-Concise | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Mistral-5-Nano-Basalt | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el caso `math_aime` falla por agotar el presupuesto de tokens.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas oficialmente soportados no se detallan, aunque la model card enfatiza el coreano.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y debe consultarse en `LICENSE.md` antes de uso comercial.
- Caveat para produccion: el modelo es una fusion quirurgica de cuatro modelos base y solo se ha validado en un torneo interno de 8 prompts sobre Apple M5 Max; no hay benchmarks estandar publicados ni evaluacion independiente.
- La cuantizacion MXFP4/MXFP8 requiere hardware NVIDIA Blackwell (sm_120); en otras arquitecturas habra que usar GGUF, MLX o Strata.
- El modelo hereda la denominacion "Derisked" de un proceso de proyeccion ortogonal cuyos efectos sobre sesgos no se han documentado fuera del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Basalt
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Modelo Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Esqueleto Basalt: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
