# dakeldani/muse-glimmer-1.5-30b-flibustero-legacy-NVFP4

## Resumen

`muse-glimmer-1.5-30b-flibustero-legacy-NVFP4` es un fine-tune cuantizado en NVFP4 del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicado por el usuario dakeldani. Su propósito específico es la generación y asistencia en documentación COBOL para entornos mainframe, partiendo de un pipeline de ajuste que combina una proyección head-isolated (CHiPS V3) con un LoRA SFT sobre el corpus `sft-mix` de 360 filas (324 de documentación y 36 de replay). El resultado se exporta en formato NVFP4 de 5 shards (17,7 GB) compatible con el layout de referencia `meta-models/Muse-Glimmer-1.5-30B-NVFP4`.

El modelo se distribuye con pipeline `image-text-to-text`, por lo que conserva capacidad multimodal del modelo base, aunque la model card no detalla las capacidades de visión más allá de la etiqueta. La cuantización NVFP4 reduce el peso en disco a 17,4 GB y está pensada para servirse en una NVIDIA GB10 (sm_121) con contexto de 1.048.576 tokens y KV en FP8 mediante el motor Hyperflare. La licencia es Apache-2.0, heredada del modelo base.

Es relevante ahora porque demuestra un flujo completo de adaptación de un modelo de 30B a un dominio altamente especializado (COBOL legacy) con puertas de calidad explícitas (coseno de anclaje 0,9934 y KL 0,0316 frente al base) y un formato de cuantización de cuarta generación para GPUs Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia `muse_glimmer`, derivada de Muse-Glimmer-1.5-30B); detalles de atención no disponibles |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (según la receta de serving con Hyperflare) |
| Tipos de cuantizacion | NVFP4 (export publicado); el repositorio GGUF hermano ofrece Q4_K_M (4,86 bpw, 16 GB), Q8_0 (28 GB) y BF16 (52 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards NVFP4: `model-00001-of-00005.safetensors` … `model-00005-of-00005.safetensors`, 17,7 GB total), más `model.safetensors.index.json`, `config.json`, `hf_quant_config.json` y `qat_quantization_spec.json` |

## Arquitectura y entrenamiento

El modelo parte del árbol BF16 fusionado de `Muse-Glimmer-1.5-30B` de Meta Superintelligence Labs. El proceso de construcción tiene tres etapas documentadas: primero, una proyección head-isolated de CHiPS V3 transferida como delta BF16 de 36 tensores (15 `self_attn.o_proj` y 21 `mlp.down_proj`, capas 8–34); segundo, un LoRA SFT M4 sobre los 36 sitios `o_proj` y las 52 capas `mlp.down_proj` con r16/α32/0,05, lr 5e-5, 1 epoch, seq 512 y 83 pasos, con ancla de coseno de activación en los 36 sitios escritores y KL frente al base CHiPS V3, sobre un corpus `sft-mix` de 360 filas (324 de documentación y 36 de replay); y tercero, cuantización NVFP4 mediante `NVFP4QTensor.quantize(w.float(), 16)` sobre los 36 pesos BF16 escritores, parcheada en el layout de referencia de 5 shards.

Solo los 36 triples `(weight, weight_scale, weight_scale_2)` difieren de la exportación de referencia; el resto de shards es byte-idéntico. El drafter DFlash-2 se reutiliza byte-idéntico de `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`, lo que habilita decodificación especulativa en el serving. El round-trip a GGUF del árbol fusionado no presenta diferencias en los 731 tensores. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base ni la composición completa del dataset original.

## Capacidades

- Generación de texto y documentación técnica, con especialización en documentación COBOL para mainframe.
- Capacidad multimodal image-text-to-text (etiqueta de pipeline); el alcance concreto de visión no está detallado.
- Conversación multi-turno (etiqueta `conversational`).
- Contexto largo de hasta 1.048.576 tokens en la receta de serving.
- Decodificación especulativa mediante el drafter DFlash-2 de la referencia NVFP4.
- Fine-tune con reducción de rechazos (refusal-reduced) según la model card.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Documentación automática de programas COBOL legacy: el fine-tune está entrenado sobre 324 filas de documentación COBOL, por lo que puede generar descripciones de párrafos, programas y flujos mainframe a partir del código fuente.
- Asistencia a equipos de mantenimiento mainframe: con 1.048.576 tokens de contexto puede ingerir programas extensos y producir resúmenes o mapas de llamadas dentro de una misma ventana.
- Generación de documentación de soporte ejecutable: la evaluación held-out del base incluye células de "executable doc-support" (12/20), lo que indica que el modelo se orienta a documentación verificable frente a texto libre.
- Servicio local en estación de trabajo con GB10: la receta Hyperflare con NVFP4 y KV en FP8 permite servir el modelo en una única GPU GB10 con API compatible con `/v1/chat/completions`.
- Análisis de repositorios mixtos con imágenes: al mantener el pipeline image-text-to-text, puede procesar capturas de pantallas de terminal, diagramas de flujo o documentación escaneada junto con código.
- Evaluación comparativa de fine-tunes: el repositorio expone puertas de calidad reproducibles (coseno de anclaje, KL frente al base, LCB 200) que sirven como referencia para validar otras adaptaciones de dominio.
- Revisión de documentación existente: el modelo puede contrastar documentación COBOL generada o heredada con el código y señalar discrepancias, siempre con verificación humana posterior.

## Benchmarks y rendimiento

| Gate | Umbral | Resultado |
|---|---|---|
| G3 coseno en sitios de anclaje (36 sitios escritores) | ≥ 0,985 | 0,993436 (cumple) |
| KL frente al base CHiPS V3 (100 prompts) | ≤ 0,20 | 0,031580 (cumple) |
| LCB 200 mean / passed | > base / ≥ base | 86,05 / 183 (base: 88,22 / 187) |
| Held-out interno de 8 programas | > base | pendiente |

Línea base (lane A, solo CHiPS V3, sin SFT): LCB 200 con `mean_lcb=88,22`, `mean_sc=98,22`, `mean_dq=73,34`, `mean_bf=94,53`, `passed=187/200`; held-out de 46/60 estático más 12/20 de soporte documental ejecutable (58/80). El fine-tune no supera al base en LCB 200 (86,05 frente a 88,22), lo que la model card reconoce implícitamente al marcar la puerta como no cumplida.

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 17,4 GB en NVFP4, por lo que la inferencia requiere al menos ~18 GB de VRAM más overhead de KV; con KV en FP8 y contexto de 1.048.576 tokens el consumo de KV crece de forma significativa y no está cuantificado en la información disponible.
- GPU recomendadas: NVIDIA GB10 (sm_121) es la plataforma validada en la receta de serving; también son candidatas GPUs Blackwell con soporte NVFP4. No se documentan pruebas en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? El peso en NVFP4 (17,4 GB) es compatible en tamaño con GPUs de 24 GB, pero la información disponible no confirma soporte NVFP4 en RTX 4090 (Ada, sin NVFP4 nativo); para consumo, la vía documentada es el GGUF Q4_K_M de 16 GB en el repositorio hermano.
- Opciones de despliegue: Hyperflare (`flare` v0.8.0) mediante la receta `dakeldani/muse-ember-1.5-filibustero-legacy-NVFP4`; el repositorio GGUF hermano permite llama.cpp/Ollama con Q4_K_M, Q8_0 o BF16. No se mencionan vLLM ni TGI.
- Prerrequisitos de host de la receta Hyperflare: `uv`, `libssl-dev`, `protobuf-compiler`, `liburing-dev`, `ninja-build` y CUDA 13.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| `dakeldani/muse-glimmer-1.5-30b-flibustero-legacy-NVFP4` | 30B (no verificado) | 1.048.576 tokens (serving) | NVFP4 (17,7 GB) | Apache-2.0 | Publicado, 0 descargas, 0 likes |
| `dakeldani/muse-glimmer-1.5-30b-flibustero-legacy-GGUF` | 30B | No disponible | Q4_K_M (16 GB), Q8_0 (28 GB), BF16 (52 GB) | Apache-2.0 | Publicado |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 30B | No disponible | BF16 | No disponible | Referencia base |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | 30B | No disponible | NVFP4 | No disponible | Export de referencia usado para el layout |

No se conocen en la información disponible modelos comparables de otros autores especializados en documentación COBOL.

## Limitaciones y advertencias

- La model card indica explícitamente que las salidas son documentación "best-effort", no respuestas verificadas, y deben comprobarse antes de actuar sobre ellas.
- Uso restringido a sistemas para los que el usuario tenga autorización.
- No debe usarse para conversión de COBOL a lenguajes modernos (restricción explícita de la model card).
- El fine-tune no supera al modelo base en LCB 200 (86,05 / 183 frente a 88,22 / 187), por lo que puede degradar ligeramente tareas generales de código.
- La puerta de held-out interno de 8 programas está pendiente de medición, por lo que la validación de dominio no está completa.
- La cuantización NVFP4 puede introducir pérdida de precisión respecto al BF16 fusionado; no se publica una comparación directa de calidad NVFP4 frente a BF16 en tareas generales.
- El repositorio tiene 0 descargas y 0 likes y se publicó el 2026-12-30, sin validación comunitaria.
- El alcance del recuento de parámetros (30B) no está verificado, y la VRAM real necesaria con contexto de 1M no está cuantificada.
- Idiomas soportados no disponibles; no se garantiza calidad fuera del inglés/documentación técnica.
- Riesgo de alucinación en documentación generada: la propia model card advierte que las salidas son "best-effort".
- La licencia Apache-2.0 aplica sin concesiones adicionales; el autor no añade permisos extra de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dakeldani/muse-glimmer-1.5-30b-flibustero-legacy-NVFP4
- Repositorio GGUF hermano: https://huggingface.co/dakeldani/muse-glimmer-1.5-30b-flibustero-legacy-GGUF
- Receta de serving (Hyperflare): https://github.com/dakeldani/muse-ember-1.5-filibustero-legacy-NVFP4
- Recetas upstream Blackwell: `local-inference-lab/hyperflare-blackwell-recipes` @ `d26b37a`
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B`
- Export NVFP4 de referencia: `meta-models/Muse-Glimmer-1.5-30B-NVFP4`
- Drafter DFlash-2: `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`
- Núcleo publicado GB10: `sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE`
- Atribución CHiPS V3: Kujirachan
- Atribución motor: Hyperflare y `flare` v0.8.0
- Atribución receta empaquetada: `dakeldani/muse-ember-1.5-filibustero-legacy-NVFP4`
