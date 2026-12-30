# mkurman/nemochonk-nano-35b-a7b-hetero-160-text

## Resumen

NemoChonk-Nano-35B-A7B-Hetero-160-Text es una compresion estructural del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` realizada por el autor independiente mkurman. Reduce el modelo original de 95B parametros totales (con unos 7B activos) a aproximadamente 35,9B parametros totales manteniendo unos 7B activos, mediante poda heterogenea de expertos (`Hetero-REAP`, de 512 a 160 expertos por bloque, suma exacta 4.480 en 28 bloques MoE `Shortcut-Latent-768`) y destilacion KL Top-24 contra el profesor de 95B en precision MXFP4 congelado.

La relevancia de esta ficha reside en el pipeline de compresion: combina `llama-pruning` (`mxfp4_moe_reap`), restauracion sin backpropagation en una sola pasada, asignacion no uniforme de expertos por bloque (`[120..256]`) resuelta mediante programacion dinamica sobre curvas de distorsion empirica, y una cabeza Multi-Token Prediction (MTP) de una capa alineada con el estudiante. Es un ejemplo documentado de hasta donde se puede comprimir un MoE de Mistral sin reentrenar los expertos enrutados (que permanecen congelados en MXFP4).

El modelo es unicamente de texto, solo soporta ingles, tiene una licencia especifica del ecosistema Mistral-5 y se distribuye en safetensors (25,76 GB en BF16/MXFP4 nativo) y en una variante GGUF integrada para `llama.cpp`. El repositorio esta recien publicado (30 de diciembre de 2026) y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 bloques (`M` densos/atencion, `ME` hybrid DeltaNet/GDP, `*E` DSA/MQA), `Shortcut-Latent-768`, 28 bloques MoE; cabeza MTP de 1 capa con 160 expertos |
| Parametros totales | ~35,9B |
| Parametros activos | ~7B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) y BF16 (interfaz MoE, router, shared-expert, hyper-connections, embeddings, head, attention/DeltaNet); GGUF disponible en repo separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (`other`) |
| Formato de pesos | safetensors (25,76 GB); GGUF en `mkurman/nemochonk-nano-35b-a7b-hetero-160-text-GGUF` (19,50 GiB con MTP, 18,92 GiB activa) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `NemoChonk-Nano-95B-A7B-Preview`: 40 bloques con mezcla de bloques densos y MoE de 512 expertos MXFP4, con dos variantes de bloque MoE (`ME` con mixers hybridos DeltaNet/GDP y `*E` con DSA/MQA), un `Shortcut-Latent-768` y una ventana de expertos compartidos. La compresion se ejecuta en tres fases sobre el modelo base:

- **Fase 0 (`stage0-uniform-160`)**: poda uniforme de cada bloque MoE de 512 a 160 expertos (4.480 en total) mediante `REAP` multi-dominio con reserva de especialistas desviada en cuatro dominios (coding, tool calling, razonamiento con etiquetas think, world knowledge) y restauracion sin backpropagation (0 pasos de gradiente, sin recuantizacion de expertos).
- **Fase 1 (`stage1-hetero-160`)**: asignacion no uniforme por bloque (`[120..256]`, suma exacta 4.480) resuelta con `solve_hetero_moe_dp` a partir de curvas de distorsion `REAP` y de la sensibilidad KL en logits finales por bloque; mejora directamente el `Knowledge-4` sin coste adicional en token ni bytes.
- **Fase 2 (`main`)**: destilacion KL Top-24 + masa de cola contra el profesor de 95B congelado en MXFP4 durante 4,21M tokens Tekken v15. Solo se entrenan 850,9M parametros BF16 de interfaz MoE, router, shared-expert y hyper-connections de 3 flujos; los 4.480 expertos enrutados MXFP4, embeddings, head y mixers permanecen congelados. Tras la destilacion se acopla la cabeza MTP podada (512 a 160) alineada con el estudiante, con una aceptacion Top-1 de borrador especulativo del 66,77%.

## Capacidades

- Generacion de texto en ingles con arquitectura MoE de activacion escasa (~7B activos de ~35,9B totales).
- Razonamiento con modo de reflexion explicito (el autor reporta una suite propia de `[THINK]` reasoning con PPL 3,826 y KL 0,2098 frente al profesor).
- Generacion de codigo (suite propia de coding: PPL 3,187, KL 0,2485, Top-1 83,49%).
- Tool calling / function calling (suite propia: PPL 2,322, KL 0,0578, Top-1 92,17%; el dato de PPL es ligeramente inferior al del propio profesor de 95B, 2,384).
- Conocimiento de mundo (suite propia: PPL 2,832, KL 0,1890, Top-1 86,38%).
- Decodificacion especulativa nativa mediante cabeza Multi-Token Prediction (MTP) de 1 capa con 160 expertos y 66,77% de aceptacion Top-1 de borrador.
- No dispone de capacidades multimodales: es la variante text-only (existe un modelo hermano con vision Pixtral 30L ViT).
- No se indica soporte explicito de agentes multi-paso, audio ni vision en la informacion disponible.

## Casos de uso

- **Asistente de razonamiento en ingles de bajo coste**: el modo de reflexion (`[THINK]`) alcanza PPL 3,826, proximo al profesor (3,899), lo que permite usarlo en tareas de deduccion de varios pasos sin pagar el coste de inferencia de un 95B.
- **Automatizacion de llamadas a herramientas**: la suite de tool calling supera al profesor en PPL (2,322 frente a 2,384) y mantiene Top-1 del 92,17%, lo que lo hace adecuado para pipelines de function calling en produccion con reserva de expertos dedicada a ese dominio.
- **Copiloto de codigo asistido**: la suite de coding queda con PPL 3,187 (casi identica al profesor, 3,153) y Top-1 83,49%, suficiente para autocompletado y generacion de funciones en entornos con VRAM inferior a 48 GB.
- **Preguntas y respuestas de conocimiento**: en ARC-Challenge obtiene 87,71% (profesor 94,88%), lo que permite usarlo en bases de conocimiento cerradas en ingles donde un 35B comprimido cabe en un nodo unico.
- **Servicio de chat con decodificacion especulativa**: la cabeza MTP con 66,77% de aceptacion hace viable servir con vLLM o `llama.cpp` con aceleracion especulativa sin un modelo draft separado.
- **Destilacion inversa / investigacion**: el pipeline `llama-pruning` (`mxfp4_moe_reap`), las curvas `REAP` y el script `solve_hetero_moe_dp` son reutilizables para comprimir otros MoE de Mistral y reproducir las tres fases (uniforme, heterogenea, KD).
- **Evaluacion de politicas de poda**: las ramas `stage0-uniform-160`, `stage1-hetero-160` y `main` permiten comparar de forma aislada el efecto de cada fase sobre Knowledge-4 (+5,31% y +6,44% sucesivos) y sobre KL.

## Benchmarks y rendimiento

Todos los datos proceden de la model card del autor y comparan al estudiante con el profesor de 95B:

| Suite / Metrica | Profesor 95B-A7B | `stage0-uniform-160` | `stage1-hetero-160` | `main` (Hetero-160-KD + MTP) |
| --- | ---: | ---: | ---: | ---: |
| ARC-Challenge (293) | 94,88% | 70,31% | 78,84% | 87,71% |
| MMLU (285) | 87,37% | 55,44% | 59,65% | 66,32% |
| MMLU-Pro (280) | 64,64% | 32,86% | 36,43% | 43,93% |
| GPQA-Diamond (198) | 43,43% | 28,28% | 32,83% | 33,84% |
| Knowledge-4 macro (1.056) | 75,19% | 48,48% | 53,79% | 60,23% |
| Coding (PPL / KL / Top-1) | 3,153 / 0 / 100% | 6,058 / 0,8223 / 69,28% | — | 3,187 / 0,2485 / 83,49% |
| Tool Calling (PPL / KL / Top-1) | 2,384 / 0 / 100% | 3,220 / 0,1094 / 89,82% | — | 2,322 / 0,0578 / 92,17% |
| `[THINK]` Reasoning (PPL / KL / Top-1) | 3,899 / 0 / 100% | 5,701 / 0,5492 / 73,21% | — | 3,826 / 0,2098 / 83,98% |
| World Knowledge (PPL / KL / Top-1) | 2,864 / 0 / 100% | 3,970 / 0,4213 / 80,04% | — | 2,832 / 0,1890 / 86,38% |
| Held-Out PPL | — | 5,009 | 4,773 | 3,198 |
| KL vs 95B (global) | — | 0,5571 | 0,5101 | 0,2021 |
| Top-1 vs 95B (global) | — | 75,35% | 76,33% | 85,21% |
| Aceptacion borrador MTP | — | — | — | 66,77% |

Interpretacion: la destilacion de fase 2 reduce el KL global de 0,5571 a 0,2021 y eleva la agreement Top-1 con el profesor de 75,35% a 85,21%. Aun asi, el estudiante queda por debajo del profesor en todas las suites de conocimiento, especialmente MMLU-Pro (43,93% frente a 64,64%) y GPQA-Diamond (33,84% frente a 43,43%). Los resultados no son directamente comparables con benchmarks publicos estandar porque las suites emplean subconjuntos reducidos (198–293 items) y metricas propias (PPL/KL/Top-1) definidas por el autor.

## Requisitos de hardware

- **VRAM estimada en inferencia**: pesos nativos 25,76 GB (MXFP4 + BF16) para el modelo completo; GGUF de 19,50 GiB con MTP integrado y 18,92 GiB activo si se desactiva MTP. Esto exige al menos 24 GB de VRAM en cuantizacion GGUF y no cabe en GPUs de 16 GB sin cuantizacion adicional no publicada.
- **GPUs recomendadas**: cualquier GPU con 24 GB o mas (RTX 3090/4090 en GGUF con contexto corto), y A100 40/80 GB o H100 para servicio en produccion con contexto amplio y batching.
- **Consumer GPU**: si en RTX 4090 (24 GB) con la variante GGUF (19,50 GiB) y contexto moderado; en RTX 3090 igualmente; en GPUs de 16 GB no hay variante publicada que quepa.
- **Opciones de despliegue**: `llama.cpp` y Ollama mediante `mkurman/nemochonk-nano-35b-a7b-hetero-160-text-GGUF`; vLLM y TGI para safetensors siempre que soporten el formato MXFP4 del modelo (no se detalla en la informacion disponible). El modelo tiene cabeza MTP utilizable para especulacion en `llama.cpp` o vLLM.
- **Latencia y throughput**: no disponibles. Solo se publica la aceptacion de borrador MTP (66,77% Top-1), que implicaria reduccion del numero de pasos de decodificacion, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| `mkurman/nemochonk-nano-35b-a7b-hetero-160-text` | ~35,9B / ~7B | no disponible | Knowledge-4 60,23%, ARC-Challenge 87,71%, MMLU 66,32% | `mistral-5-ecosystem-open-weight-license` | Hugging Face (safetensors + GGUF) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (profesor) | 95B / ~7B | no disponible | Knowledge-4 75,19%, ARC-Challenge 94,88%, MMLU 87,37% | `mistral-5-ecosystem-open-weight-license` | Hugging Face |
| `mkurman/nemochonk-nano-35b-a7b-hetero-160` (hermano multimodal) | ~35,9B / ~7B | no disponible | No publicado en esta ficha | `mistral-5-ecosystem-open-weight-license` | Hugging Face (safetensors + GGUF) |
| Otras alternativas MoE del mismo rango (~30-40B totales / ~5-8B activos) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa solo es posible con el modelo base y la variante multimodal del mismo autor, porque las metricas propias del pipeline (Knowledge-4, suites de coding/tool calling/`[THINK]`/world knowledge) no se publican para modelos comparables.

## Limitaciones y advertencias

- Solo ingles: el campo `language` es `en`, no hay evaluacion multilingue y el entrenamiento de destilacion emplea tokens Tekken v15 del corpus del profesor; su uso en castellano no esta validado.
- Perdida notable de conocimiento frente al profesor: Knowledge-4 cae 14,96 puntos (75,19% a 60,23%), MMLU 21,05 puntos y MMLU-Pro 20,71 puntos; en GPQA-Diamond la caida es de 9,59 puntos.
- Degradacion en razonamiento complejo: GPQA-Diamond 33,84% frente a 43,43% del profesor lo hace poco fiable para cuestiones cientificas de nivel avanzado.
- Riesgo de alucinacion en dominios de conocimiento abiertos derivado de la poda de expertos y de la destilacion parcial: los expertos enrutados y los mixers permanecen congelados, solo se ajusta la interfaz MoE de 850,9M parametros.
- La evaluacion del autor usa suites propias y subconjuntos pequenos (198 a 1.056 items), por lo que los porcentajes no son comparables con cifras oficiales de MMLU, GPQA o ARC.
- Longitud de contexto no publicada; no se puede garantizar el rendimiento en contextos largos ni la fiabilidad conversacional multi-turno.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` no es una licencia abierta estandar; debe leerse `LICENSE.md` antes de cualquier uso comercial y verificarse que la herencia del modelo base de Mistral lo permite.
- En uso productivo conviene medir la latencia real, ya que no se publican datos de throughput ni de comportamiento bajo batching.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion independiente por parte de la comunidad.
- La cuantizacion MXFP4 en los expertos enrutados puede implicar requisitos de kernels especificos; el soporte en vLLM/TGI no esta confirmado y la via recomendada es GGUF con `llama.cpp`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-text
- Variante GGUF: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-text-GGUF
- Variante multimodal (Pixtral): https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160
- Variante multimodal GGUF: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de poda `llama-pruning`: https://github.com/MedITSolutionsKurman/llama-pruning
- Rama fase 0: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-text/tree/stage0-uniform-160
- Rama fase 1: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-text/tree/stage1-hetero-160
