# kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF

## Resumen

Kataguru Qwen4-35B-A3B Finnish-Kotus (APEX GGUF) es una cuantización GGUF de precisión mixta del modelo base Qwen/Qwen4-35B-A3B, un transformer disperso de tipo mixture-of-experts (MoE) con capacidades de visión y lenguaje. La desarrolla Jari Katajisto, investigador independiente de Kataguru Research, y publica el resultado bajo licencia Apache 2.0. El modelo parte de un Qwen4 de 35B parámetros nominales con aproximadamente 3B parámetros activos por token, y incorpora un ajuste fino quirúrgico orientado a mejorar la calidad en finés mediante el corpus Kotus.

El objetivo del proyecto es doble: por un lado, ofrecer perfiles GGUF verificados en hardware real que quepan en GPUs de consumo (desde 16 GB de VRAM) manteniendo un contexto amplio; por otro, aplicar un "desensibilizado selectivo" (selective uncensoring) que preserva las negativas ante daño severo pero relaja restricciones en otros ámbitos. El modelo conserva la arquitectura, el proyector de visión y la cabeza MTP del modelo original, y añade decodificación especulativa integrada.

La relevancia actual radica en que demuestra que un MoE con visión y contexto largo puede desplegarse localmente con decodificación especulativa nativa (MTP) que aporta ganancias de velocidad de 1,60x a 1,66x, y con perfiles de cuantización que caben en GPUs de 16, 24 y 32 GB. La model card reporta métricas concretas de calidad en finés sobre un conjunto de evaluación propio (Kotus-Unseen-200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con visión (ViT), capa PLE de n-gramas y cabeza MTP especulativa; base Qwen4 |
| Parametros totales | 56.376.690.560 (según safetensors del repo); nominal 35B con ~3B activos por token |
| Parametros activos | ~3B por token (MoE A3B) |
| Longitud de contexto | Hasta 128K en el perfil APEX-16GB con KV q4_0 + MTP; 32K verificado en el resto de perfiles |
| Tipos de cuantizacion | GGUF de precisión mixta, tope <= Q6_K; perfiles APEX-16GB, APEX-Small, APEX-Medium, APEX-Good; PLE en IQ4_NL; mmproj en f16 y Q8_0 |
| Idiomas soportados | Inglés (en), finés (fi) y multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama); repo de 124,8 GB con múltiples perfiles y mmproj |

## Arquitectura y entrenamiento

El modelo es un transformer MoE disperso con componentes adicionales: una torre de visión ViT (333 tensores, bit-idénticos al upstream), una capa PLE (per-layer embedding) de n-gramas en la capa 1 cuantizada a IQ4_NL y ejecutada en CPU vía mmap, conexiones residuales Gated de 4 flujos preservadas en BF16, y una cabeza MTP (multi-token prediction) en la capa 40 que actúa como borrador especulativo. El ajuste de Kataguru incluye una fase de "Protective-SOMA" (capas L08–L33) que preserva las negativas ante daño severo, y un SFT quirúrgico sobre 384 expertos finlandeses/Kotus disjuntos en las capas L06–L35, sin colisiones con los circuitos protegidos (0 de 2.444).

La cuantización se realizó directamente desde el BF16 nativo con una matriz de importancia bilingüe (inglés, finés y código) generada con `--nextn --process-output` sobre 100 fragmentos. Se verificó integridad de cadena de suministro: 0 bytes sobrantes, SHA-256 exacto del `chat_template.jinja` upstream y 0 violaciones de la restricción anti-destilación <= Q6_K. El autor publica dos papers en Zenodo sobre el desensibilizado selectivo y la hipótesis de "deep-thinking localizado" en MoE dispersos.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj.
- Generación de código, con matriz de importancia que incluye código.
- Soporte de tool calling / function calling (verificado como PASS en los perfiles).
- Decodificación especulativa MTP integrada con ganancia de 1,60x–1,66x en velocidad.
- Capacidades multilingües con foco en inglés y finés.
- Modo de razonamiento con etiquetas think (según la model card del base).
- Desensibilizado selectivo: relaja restricciones en ámbitos no críticos preservando negativas ante daño severo.

## Casos de uso

- Asistente local en finés para atención al cliente: el ajuste Kotus y las métricas reportadas (68,50% en APEX-Medium sobre Kotus-Unseen-200) lo hacen adecuado para conversaciones multi-turno en finés con contexto de hasta 32K–128K tokens.
- Análisis de documentos con imagen y texto: el pipeline image-text-to-text permite procesar capturas, formularios o diagramas junto con texto en un mismo flujo.
- Generación de código en pipelines locales: el soporte de tool calling y la matriz de importancia con código permiten integrarlo en asistentes de desarrollo desplegados en estación de trabajo.
- Agentes multi-paso con decodificación especulativa: la cabeza MTP reduce la latencia de generación (hasta 315,8 tok/s en RTX 5090 con APEX-Medium), lo que mejora la viabilidad de bucles agénticos.
- Despliegue en GPU de consumo de 16 GB: el perfil APEX-16GB (13,75 GiB de VRAM a 32K con MTP, hasta 128K en 15,26 GiB) permite usar el modelo en RTX 5070 Ti, 5060 Ti 16 GB o 4080.
- Investigación sobre alineación y desensibilizado selectivo: los papers y auditorías publicadas permiten reproducir y evaluar el efecto del ajuste Protective-SOMA.
- Procesamiento de corpus finlandeses a gran escala: el PLE en CPU vía mmap libera VRAM y permite ejecutar el modelo con presupuesto de GPU ajustado.

## Benchmarks y rendimiento

Datos reportados en la model card (verificación en RTX 5090, llama.cpp b13029, FlashAttention ON, `--spec-type draft-mtp`):

| Perfil | Disco | VRAM @ 32K (+MTP) | pp512 | tg128 | Sin MTP -> con MTP | Ganancia MTP | Kotus-Unseen-200 (off) | Tool call |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| APEX-16GB | 23,49 GiB | 13,75 GiB (14,33 GiB) | 5.532 tok/s | 198,7 tok/s | 193,9 -> 309,5 tok/s | 1,60x | 64,50% (129/200) | PASS |
| APEX-Small | 26,37 GiB | 16,53 GiB (17,15 GiB) | 7.223 tok/s | 201,7 tok/s | 193,8 -> 311,5 tok/s | 1,61x | 66,00% (132/200) | PASS |
| APEX-Medium | 30,09 GiB | 20,08 GiB (20,81 GiB) | 5.529 tok/s | 194,9 tok/s | 190,0 -> 315,8 tok/s | 1,66x | 68,50% (137/200) | PASS |
| APEX-Good | 34,46 GiB | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | 67,00% | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,75 GiB (APEX-16GB a 32K con MTP), 16,53 GiB (APEX-Small), 20,08 GiB (APEX-Medium); hasta 15,26 GiB para 128K de contexto en APEX-16GB con KV q4_0.
- GPU recomendadas: RTX 5070 Ti, RTX 5060 Ti 16 GB o RTX 4080 para APEX-16GB; RTX 3090 o RTX 4090 para APEX-Small; RTX 4090 o RTX 5090 para APEX-Medium.
- Cabe en GPU de consumo: sí, desde 16 GB de VRAM con el perfil APEX-16GB.
- Opciones de despliegue: llama.cpp (b13029 o superior, `llama-server`), LM Studio y Ollama, con `-ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on`.
- Latencia y throughput: 309,5–315,8 tok/s de generación con MTP en RTX 5090; 5.529–7.223 tok/s de prefill (pp512). El PLE en IQ4_NL se ejecuta en CPU vía mmap y no consume VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kataguru Qwen4-35B-A3B Finnish-Kotus (este) | 56,4B totales / ~3B activos | hasta 128K (APEX-16GB) | Apache 2.0 | GGUF en HF | Visión, MTP, ajuste finés, desensibilizado selectivo |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | no disponible | Apache 2.0 | BF16 en HF | Sin ajuste finés ni perfiles GGUF verificados |
| kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4 | mismo base | no disponible | Apache 2.0 | NVFP4 para SGLang | Companion Blackwell, Sigma_15 = 71,02% |
| kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF | mismo base | no disponible | Apache 2.0 | GGUF | Predecesor Step 1A; 53,00% en Kotus-Unseen-200 |

## Limitaciones y advertencias

- El desensibilizado selectivo modifica el comportamiento de rechazo del modelo base; aunque preserva negativas ante daño severo, el filtrado es menos estricto en otros ámbitos y requiere evaluación propia antes de producción.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de factualidad en la información disponible.
- Las métricas de calidad en finés proceden de un conjunto propio (Kotus-Unseen-200) y no son directamente comparables con benchmarks estándar.
- El contexto máximo de 128K solo está verificado en el perfil APEX-16GB con KV q4_0 y MTP; el resto de perfiles se verificaron a 32K.
- El perfil APEX-Good no tiene telemetría completa en el extracto disponible.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones de desensibilizado y el ajuste finés son responsabilidad del usuario en cuanto a cumplimiento normativo.
- El repo es muy grande (124,8 GB) por incluir múltiples perfiles y mmproj; conviene descargar solo el perfil necesario.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validación por la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Companion NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4
- Predecesor Protective-ATLAS: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF
- Paper I (Zenodo, concepto): https://doi.org/10.5281/zenodo.24850888
- Paper I (Zenodo, v1.1.0): https://doi.org/10.5281/zenodo.24964375
- Paper II (Zenodo, concepto): https://doi.org/10.5281/zenodo.24967282
- Paper II (Zenodo, v1.0.1): https://doi.org/10.5281/zenodo.24967532
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
