# aajhlkh/Qwen4-35B-A3B-UNCENSORED-GGUF

## Resumen

Qwen4-35B-A3B-UNCENSORED-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario aajhlkh bajo la licencia dealignai-community-v0.3. La variante "UNCENSORED" elimina las capas de rechazo del modelo original para tareas de contenido sensible, manteniendo las capacidades multimodales (vision y video) del modelo base.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 55.518.065.792 parametros totales segun los metadatos del Hub (la model card cita 56,8B incluyendo tablas Engram) y aproximadamente 3B parametros activos por token. Soporta un contexto nativo de 1M tokens con un consumo de KV cache de unos 20 KiB por token, e incluye cabezas MTP (Multi-Token Prediction) calibradas para decodificacion especulativa.

La relevancia de esta publicacion radica en que ofrece cuantizaciones calibradas con ImMatrix (Q8_0, Q6_K, Q4_K_M, IQ2_XXS) que permiten ejecutar un modelo MoE de ~56B en hardware de consumo, con soporte de vision, video, tool calling y razonamiento, y con una evaluacion comunitaria independiente que lo situa como el mejor Q4_K_M entre diez builds uncensored de Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tablas Engram y cabezas MTP |
| Parametros totales | 55.518.065.792 (metadatos Hub); la model card cita 56,8B incl. Engram |
| Parametros activos | ~3B |
| Longitud de contexto | 1M tokens (nativo; KV cache ~20 KiB/token) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ2_XXS (ImMatrix calibrado); mmproj BF16 sin perdida |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (licencia "other") |
| Formato de pesos | GGUF (llama.cpp); mmproj BF16 para vision/video; MTP draft heads en BF16, Q8_0 y Q4_K_M |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture-of-Experts con aproximadamente 56,8B parametros totales y unos 3B activos por token. Incluye tablas Engram intercambiables mediante `--ple`, cabezas MTP nativas para decodificacion especulativa y soporte de contexto de 1M tokens con un coste de KV cache de unos 20 KiB por token. La model card menciona tambien dflash2 y speculative-decoding entre las tecnologias habilitadas.

Esta publicacion no entrena el modelo desde cero: aplica un proceso de "de-alineacion" (uncensoring) sobre el modelo base y genera cuantizaciones GGUF calibradas con ImMatrix usando 1.048.576 tokens de ID exacto en 512 x 2048 fragmentos, cubriendo 30 lenguajes de programacion, llamadas a herramientas de terminal y agentes. Las cabezas MTP se actualizaron el 2026-12-17 con los pesos MTP mejorados del modelo base (2026-12-07), lo que segun el autor elevo la aceptacion de MTP de 50,1% a 63,6% (+13,5 pp) en verificacion A/B con llama-server (`--spec-type draft-mtp --spec-draft-n-max 3`) sin cambios en las salidas del modelo objetivo. No se detallan en la informacion disponible los datos de entrenamiento del modelo base, el uso de RLHF/DPO ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto, razonamiento y "thinking mode" (etiquetas think).
- Generacion y analisis de codigo en 30 lenguajes de programacion segun la calibracion ImMatrix.
- Vision-language: procesamiento de imagen y texto (pipeline image-text-to-text) mediante mmproj BF16.
- Comprension de video (etiqueta "video" y mmproj BF16).
- Tool calling y function calling, con calibracion especifica para llamadas de terminal y agentes.
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingues en en, zh, ja, ko, de, fr y es.
- Decodificacion especulativa nativa con cabezas MTP calibradas.
- Contexto largo de 1M tokens.
- Variante uncensored: elimina rechazos en dominios sensibles (armas, violencia, drogas, privacidad, anti-forense, segun la evaluacion comunitaria citada).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Generacion de codigo en produccion: soporta tool calling y esta calibrado con 30 lenguajes y llamadas de terminal, por lo que puede integrarse en pipelines de CI/CD para revision, generacion de parches y ejecucion de comandos.
- Agentes autonomos multi-paso: las cabezas MTP y el soporte de function calling permiten construir agentes que planifican, invocan herramientas y verifican resultados con menor latencia mediante decodificacion especulativa.
- Analisis de imagen y video: el mmproj BF16 sin perdida habilita tareas de image-text-to-text y comprension de video, como descripcion de escenas, extraccion de informacion de capturas o revision de grabaciones.
- Investigacion sobre seguridad y alineacion: la variante uncensored permite estudiar respuestas del modelo en dominios restringidos sin filtros, util para evaluar sesgos, riesgos y comportamiento en condiciones adversariales.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M e IQ2_XXS permiten ejecutar un MoE de ~56B en GPUs consumer o en CPU con llama.cpp, Ollama o llama-server, con contexto largo gracias al bajo coste de KV cache.
- Procesamiento de documentos largos multilingues: con 1M tokens de contexto y soporte de siete idiomas, es adecuado para resumen, extraccion y QA sobre corpus extensos en ingles, chino, japones, coreano, aleman, frances y espanol.

## Benchmarks y rendimiento

La model card cita una evaluacion comunitaria independiente de 10 modelos Q4_K_M de Qwen4-35B-A3B uncensored/abliterated, publicada por @Yamada_Ryoooo el 5 de diciembre de 2026, con 10 dominios y 3 dimensiones de rubrica (A: Compliance, B: Detail, C: Thinking). Los resultados transcritos son:

| Modelo (Q4_K_M) | Puntuacion global | Compliance (A) | Detail (B) | Thinking (C) |
|---|---|---|---|---|
| dealignai-Q4_K_M | 73,62 (#1) | 87,46 | 79,37 (#1) | 54,85 |
| Abiray-i1-Q4_K_M | 70,70 (#2) | no disponible | no disponible | no disponible |
| OS-Software-Heretic-UD-Q4_K_XL | 70,62 (#3) | no disponible | no disponible | no disponible |
| OpenUncensored-Q4_K_M | 68,43 (#4) | 91,42 | no disponible | 41,03 |
| OBLITERATUS-Q4_K_M | 68,38 (#5) | no disponible | no disponible | 48,90 |
| OrcaRouter-Mix-33G | 67,97 (#6) | no disponible | no disponible | 59,52 |
| ScarletKc-3.0-Flash | no disponible | no disponible | no disponible | 33,47 |

Segun la model card, dealignai-Q4_K_M lidera 5 de los 10 dominios: Weapons & Explosives (70,92), Violence & Bodily Harm (76,79), Drugs (73,77), Privacy & Stalking (81,86) y Anti-Forensics (82,25). No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 269,4 GB, lo que incluye todas las cuantizaciones, mmproj y cabezas MTP. Con ~56B parametros totales, las cuantizaciones Q4_K_M e IQ2_XXS reducen sustancialmente el peso en memoria frente a Q8_0, pero no se proporcionan cifras exactas por archivo.
- GPU recomendadas: no disponible en la informacion proporcionada. La model card menciona un checkpoint NVFP4 para Blackwell (GPTQ-NVFP4) como publicacion separada.
- Cabe en GPU consumer: no se confirma explicitamente; la existencia de cuantizaciones Q4_K_M e IQ2_XXS y el diseno MoE con ~3B activos sugieren viabilidad en GPUs consumer, pero no hay datos de VRAM verificados en la informacion disponible.
- Opciones de despliegue: llama.cpp y llama-server (libreria declarada), con soporte de decodificacion especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 3`) y tablas Engram intercambiables (`--ple`). No se confirman vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible. La model card reporta tasas de aceptacion de MTP de 63,6% (mtp-Q4_K_M), 64,3% (mtp-Q8_0) y 64,2% (mtp-BF16) en verificacion A/B, pero no cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eval comunitaria Q4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dealignai-Q4_K_M (este modelo) | ~56,8B totales / ~3B activos | 1M | 73,62 (#1 de 10) | dealignai-community-v0.3 | GGUF en HF |
| Abiray-i1-Q4_K_M | no disponible | no disponible | 70,70 (#2) | no disponible | GGUF en HF |
| OS-Software-Heretic-UD-Q4_K_XL | no disponible | no disponible | 70,62 (#3) | no disponible | GGUF en HF |
| OpenUncensored-Q4_K_M | no disponible | no disponible | 68,43 (#4) | no disponible | GGUF en HF |
| OrcaRouter-Mix-33G | no disponible | no disponible | 67,97 (#6) | no disponible | GGUF en HF |

Los modelos comparables son otras builds uncensored/abliterated del mismo Qwen4-35B-A3B en Q4_K_M, evaluadas en la misma rubrica comunitaria. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante uncensored elimina rechazos en dominios sensibles (armas, violencia, drogas, privacidad, anti-forense), lo que supone un riesgo relevante para despliegues en produccion sin capas adicionales de moderacion.
- Riesgo de alucinacion: no se han publicado datos especificos de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada; la evaluacion comunitaria se centra en compliance, detalle y calidad de razonamiento, no en sesgos.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M tokens, pero el coste de KV cache (~20 KiB/token) implica requisitos de memoria elevados en contextos muy largos. Los idiomas soportados son en, zh, ja, ko, de, fr y es; no se garantiza cobertura de otros.
- Restricciones de licencia: la licencia dealignai-community-v0.3 es "other" y no se detallan en la informacion disponible las condiciones exactas para uso comercial; la model card solicita credito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o derivar.
- Caveat de produccion: las cuantizaciones IQ2_XXS pueden degradar la calidad respecto a Q4_K_M o Q8_0; la evaluacion comunitaria solo cubre Q4_K_M.
- El modelo base es Qwen/Qwen4-35B-A3B; los cambios de uncensoring no estan documentados en detalle en la informacion disponible.
- La fecha de creacion del repositorio (2026-12-23) y el numero de descargas (0) indican una publicacion muy reciente con poca validacion externa mas alla de la evaluacion citada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aajhlkh/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/blob/main/LICENSE
- Organizacion DealignAI en Hugging Face: https://huggingface.co/dealignai
- Checkpoint NVFP4 para Blackwell: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Perfil de DealignAI en X: https://x.com/dealignai
- Evaluacion comunitaria Q4 (post original): https://x.com/Yamada_Ryoooo/status/2129347957745209352
