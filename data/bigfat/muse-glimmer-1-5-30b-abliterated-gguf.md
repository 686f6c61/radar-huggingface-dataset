# bigfat/Muse-Glimmer-1.5-30B-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B (desarrollado por meta-models), publicada por el usuario bigfat. El modelo base es un transformer de aproximadamente 27.850 millones de parametros con capacidad image-text-to-text, es decir, acepta imagenes y video ademas de texto. Esta variante concreta aplica una tecnica de "abliteration oblicua" (oblique abliteration) que modifica unicamente 18 matrices de atencion para reducir los rechazos del modelo sin degradar significativamente su calidad en tareas benignas.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion con importance matrix (imatrix) de 667 chunks, una edicion quirurgica de pesos (solo 18 matrices rank-1 `self_attn.o_proj`) y soporte para decodificacion especulativa DFlash-2 mediante un drafter oficial de 1.47-2.76 GiB. El resultado declarado por el autor es una reduccion de rechazos en JailbreakBench del 84% al 2% con una divergencia KL de solo 0.0122 en completions benignas.

El repositorio ocupa 97.3 GB e incluye cuatro cuantizaciones del modelo principal (IQ4_XS, Q4_K_M, Q6_K, Q8_0), el proyector multimodal en BF16, dos drafters especulativos y los factores de ablacion en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27.85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0 (imatrix); BF16 para mmproj; Q4_0 y Q8_0 para drafter DFlash-2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); factores de ablacion en safetensors FP32 |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de ~27.85B parametros con torre de vision/video separada (proyector `mmproj` de 3.59 GiB en BF16) y un drafter especulativo DFlash-2 que acelera la generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

La innovacion principal de esta variante es la ablacion oblicua: se editan exclusivamente 18 matrices rank-1 `self_attn.o_proj` (capas 21-36, 40 y 46) mediante `W' = W - u vᵀ`, donde `v = (H + λ s I)⁻¹ Δx` minimiza la perturbacion cuadratica esperada `vᵀ H v` sobre 116.539 tokens benignos de entrenamiento (assistant/code/math/chat), con SNR entre 700 y 1026. Los 52 bloques MLP (`gate_proj`, `up_proj`, `down_proj`), embeddings, `lm_head`, proyecciones `q/k/v/gate_proj`, normas, torre de vision y drafter permanecen intactos. Las 18 matrices editadas se mantienen en Q8_0 dentro de las cuantizaciones IQ4_XS, Q4_K_M, Q6_K y Q8_0 para preservar la precision de la edicion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y video (pipeline image-text-to-text, proyector multimodal incluido).
- Razonamiento y modo de "thinking" (la model card menciona senales post-thinking y `reasoning_effort="low"`).
- Codigo y matematicas (se mencionan tokens de code/math en el conjunto de calibracion).
- Decodificacion especulativa mediante drafter DFlash-2 (`--spec-type draft-dflash2`).
- Reduccion de rechazos en prompts considerados daninos (abliteration), manteniendo calidad en tareas benignas.
- Compatibilidad con endpoints (`endpoints_compatible` en tags).
- Soporte de plantilla Jinja (`--jinja` en llama-server).

## Casos de uso

- Asistente multimodal en local: el modelo puede recibir imagenes o fotogramas de video junto a texto para tareas de descripcion, VQA o extraccion de informacion, usando el proyector `mmproj` BF16 y la cuantizacion Q4_K_M en una GPU de 24 GB.
- Generacion de codigo en pipelines de CI/CD: con plantilla Jinja y soporte de tool calling implicito en el formato conversacional, puede integrarse en flujos automatizados de revision o generacion de parches, ejecutandose en llama-server con decodificacion especulativa DFlash-2 para reducir latencia.
- Atendimiento al cliente automatizado: conversaciones multi-turno con contexto conversacional; la variante abliterated reduce rechazos en dominios sensibles (salud, legal, seguridad) donde el modelo base podria negarse.
- Investigacion sobre seguridad y alineacion: los factores `oblique-ablation.safetensors` (756 KiB, FP32) permiten reproducir o revertir la edicion, util para estudiar el efecto de la ablacion en rechazos y calidad.
- Despliegue en Mac de 32 GB: la cuantizacion IQ4_XS (14.87 GiB, 4.58 BPW) cabe en memoria unificada de un Mac de 32 GB, habilitando inferencia multimodal local sin GPU dedicada.
- Evaluacion de cuantizaciones: el repositorio ofrece cuatro niveles (IQ4_XS, Q4_K_M, Q6_K, Q8_0) con la misma ablacion, lo que permite medir el impacto de la cuantizacion sobre KLD y rechazos en un mismo modelo.
- Generacion aumentada por recuperacion (RAG) multimodal: combinando contexto largo (no especificado) con imagenes de documentos, el modelo puede responder preguntas sobre capturas, diagramas o PDFs escaneados.

## Benchmarks y rendimiento

Datos declarados por el autor en splits estrictamente held-out (decodificacion greedy, `reasoning_effort="low"`):

| Benchmark | Base (meta-models) | v1 Heretic (61 mats) | v2 Oblique NVFP4 (18 o_proj) | v2 Oblique GGUF (Q4_K_M + DFlash-2) |
|---|---:|---:|---:|---:|
| Harmless Completion KLD (2.269 tok) | 0.00000 | 0.07158 | 0.01272 (0.01218 pre-bake) | 0.01218 (pre-quant BF16) |
| OOD Text/Code/Math KLD (4.088 tok) | 0.00000 | no disponible | 0.00144 (0.00093 pre-bake) | 0.00093 (pre-quant BF16) |
| Val Refusals (harmful_behaviors test, 32) | 28/32 (87.5%) | 5/32 (15.6%) | 1/32 (3.1%) | no disponible |
| Held-Out JailbreakBench (50 unseen) | 42/50 (84.0%) | 7/50 (14.0%) | 0/50 (0.0%) | 1/50 (2.0%) (0/10 en IQ4_XS) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo principal):
  - IQ4_XS: 14.87 GiB (4.58 BPW) — cabe en GPU de 24 GB con margen para contexto.
  - Q4_K_M: 18.75 GiB (5.78 BPW) — recomendado para GPU de 24 GB, requiere gestion cuidadosa del contexto.
  - Q6_K: 21.62 GiB (6.66 BPW) — requiere GPU de 24 GB con contexto corto o GPU de 32+ GB.
  - Q8_0: 27.58 GiB (8.50 BPW) — requiere GPU de 32 GB o superior (A100 40GB, H100, RTX 5090/A6000).
- Componentes adicionales: `mmproj` BF16 suma 3.59 GiB; el drafter DFlash-2 suma 1.47 GiB (Q4_0) o 2.76 GiB (Q8_0).
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para IQ4_XS y Q4_K_M; A100 40GB, H100 o RTX A6000 para Q6_K y Q8_0.
- Cabe en consumer GPU: si, en RTX 4090/3090 (24 GB) con IQ4_XS o Q4_K_M; en Mac con 32 GB de memoria unificada con IQ4_XS.
- Opciones de despliegue: llama.cpp `b13436+` (soporte Muse Glimmer 1.5 + DFlash-2), llama-server, Ollama, LM Studio. Requiere `--jinja` y `-fa on` (flash attention) para el flujo recomendado.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que DFlash-2 acelera la generacion pero no publica cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-GGUF | ~27.85B | no disponible | Texto + imagen/video | Apache 2.0 | GGUF en HF (este repo) |
| Muse-Glimmer-1.5-30B (base) | ~27.85B | no disponible | Texto + imagen/video | Apache 2.0 | HF (meta-models) |
| Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | Texto + imagen/video | no disponible | HF (meta-models) |
| v1 Heretic (abliterated, 61 matrices) | ~27.85B | no disponible | Texto + imagen/video | no disponible | no disponible en este repo |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina deliberadamente la capacidad de rechazo del modelo: el autor reporta 1/50 (2.0%) de rechazos en JailbreakBench y 1/32 (3.1%) en harmful_behaviors. Esto implica que el modelo puede generar contenido danino o inapropiado sin filtros; no es adecuado para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modelo base y sus cuantizaciones pueden alucinar, especialmente en Q4_K_M e IQ4_XS.
- La edicion de pesos se realizo sobre el modelo base y se propago a las cuantizaciones; las matrices `attn_output` editadas se mantienen en Q8_0, pero el resto del modelo sufre la perdida de precision propia de cada cuantizacion.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible; no se puede garantizar el rendimiento multilingue.
- Requiere llama.cpp `b13436+` con soporte especifico de Muse Glimmer 1.5 y DFlash-2; versiones anteriores pueden no cargar el modelo o el drafter correctamente.
- El drafter DFlash-2 y el proyector `mmproj` son componentes oficiales sin modificar; su combinacion con la variante abliterated no ha sido validada por el autor del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo deliberadamente "uncensored" puede incumplir politicas de proveedores cloud o requisitos regulatorios en determinados sectores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados declarados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bigfat/Muse-Glimmer-1.5-30B-Abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- GGUF de referencia (imatrix): https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Repositorio llama.cpp (build b13436+): https://github.com/ggml-org/llama.cpp
