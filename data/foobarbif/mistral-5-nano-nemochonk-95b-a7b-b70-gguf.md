# foobarbif/Mistral-5-Nano-NemoChonk-95B-A7B-B70-GGUF

## Resumen

Mistral 5 Nano NemoChonk-95B-A7B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral, publicado en fase preview y cuantizado en formato GGUF por el usuario foobarbif. El modelo combina una arquitectura híbrida GDP (recurrente) con atención dispersa DSA (sparse attention) y un cabezal MTP (multi-token prediction) para decodificación especulativa. Con 95,2B parámetros totales y 6,7B activos por token, está diseñado para ofrecer capacidad de razonamiento y generación de código con un coste computacional de inferencia reducido.

La versión publicada en este repositorio es una cuantización nativa MXFP4_MOE generada el día de lanzamiento (day-0), que preserva los expertos enrutados en MXFP4 sin recuantización con pérdida y mantiene los pesos densos en Q8_0. El contexto declarado es de 1.048.576 tokens con DSA, verificado empíricamente hasta 65.589 tokens en la model card. La relevancia de esta ficha radica en que documenta una build específica optimizada para GPU Intel Arc Pro B70 con Vulkan, así como el comportamiento medido de la decodificación especulativa MTP-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida GDP recurrente + DSA sparse attention + MTP |
| Parametros totales | 95,2B (98.492.739.727 segun metadatos del Hub) |
| Parametros activos | 6,7B (A7B) |
| Longitud de contexto | 1.048.576 tokens (verificado hasta 65.589 tokens) |
| Tipos de cuantizacion | MXFP4_MOE (expertos) + Q8_0 (densos) + F32 (normas/scales) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (2 shards, 51,39 GiB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE híbrida que combina capas recurrentes GDP (recurrent replay) con atención dispersa DSA (indexer_top_k = 2048) para gestionar contextos largos sin degradación cuadrática. El checkpoint base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que esta cuantización conserva 58 tensores de expertos apilados en MXFP4 nativo (46,22 GiB), 405 tensores densos en Q8_0 (4,98 GiB) y 612 tensores de normas, escalas y sesgos del router en F32 (0,18 GiB). Los pesos densos se redondearon con la rejilla FP8 de Mistral antes de la cuantización.

Incluye un cabezal MTP integrado (`blk.40`, `nextn_predict_layers = 1`) que habilita decodificación especulativa de profundidad 3 mediante `--spec-type draft-mtp --spec-draft-n-max 3`. El tokenizador Tekken v15 y la plantilla de chat NemoChonk están embebidos en el GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat embebida (`--jinja`).
- Razonamiento con niveles configurables (`--reasoning-effort low/high/max`).
- Generación de código (verificado en la model card con una implementación de LRU en Python y pruebas).
- Razonamiento matemático básico (verificado con la generación de primos menores que 100).
- Recuperación en contexto largo mediante DSA sparse attention (needle-in-a-haystack superado hasta 65.589 tokens).
- Decodificación especulativa MTP-3 integrada con tasas de aceptación del 40-67 %.
- Capacidad de visión Pixtral: el `mmproj` convierte y carga, pero la model card indica que el soporte multimodal `mtmd` de NemoChonk está en desarrollo y no se incluye en esta build.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia de contexto largo en documentación técnica: con 1.048.576 tokens de ventana y DSA sparse attention, el modelo puede analizar repositorios completos o contratos extensos en una sola pasada; la model card verifica 65.589 tokens con 49 tok/s de decodificación en 3× Arc Pro B70.
- Generación de código asistida en local: la build GGUF con MTP-3 permite ejecutar un modelo de 95B en hardware consumer/prosumer (2-3 GPU Arc Pro B70) con 45-73 tok/s de decodificación, adecuado para autocompletado y generación de funciones en entornos sin acceso a la nube.
- Razonamiento con esfuerzo configurable: los niveles `low/high/max` permiten ajustar la latencia y profundidad de razonamiento según la tarea, útil en pipelines donde algunas consultas requieren análisis extenso y otras respuestas rápidas.
- Despliegue en servidor local con `llama-server`: la build incluye binarios Vulkan para Windows x64 y parámetros de muestreo recomendados (`temperature=1.0`, `top_p=1.0`, `min_p=0.005`), lo que facilita montar una API compatible con endpoints en estaciones de trabajo con GPU Intel.
- Evaluación de cuantizaciones MXFP4 en producción: al preservar los expertos en MXFP4 nativo sin recuantización con pérdida, sirve como referencia para medir el impacto de la cuantización frente al checkpoint original de Mistral.
- Investigación sobre decodificación especulativa MTP: la model card reporta tasas de aceptación medibles (40-67 %), lo que permite estudiar el rendimiento de MTP-3 en distintos tipos de tarea (razonamiento, código, needle-in-a-haystack).

## Benchmarks y rendimiento

La model card reporta mediciones en Intel Arc Pro B70 (32 GB cada una, Windows 10, Vulkan). No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

| Test | Contexto | Prompt (tok/s) | Decode (tok/s) | Aceptación MTP-3 | Resultado |
|---|---:|---:|---:|---:|---|
| Razonamiento corto (primos < 100) | 32K | 160,1 | 73,68 | 64,5 % | Exacto |
| Needle DSA 8K (8.257t) | 32K | 1.363,2 | 70,78 | 66,7 % | PASS |
| Needle DSA 16K (16.441t) | 32K | 1.401,8 | 68,58 | 66,7 % | PASS |
| Generación de código (768t) | 32K | 106,2 | 55,99 | 40,3 % | Limpio |
| Needle DSA 32K (32.831t) | 96K | 1.019,3 | 62,71 | 66,7 % | PASS |
| Needle DSA 64K (65.589t) | 96K | 880,9 | 49,00 | 59,5 % | PASS |
| Decode plano (baseline) | 8K/32K | 691,3 / 1.115,2 | 48,8-52,0 | off | PASS |

## Requisitos de hardware

- VRAM estimada: 51,39 GiB para los pesos GGUF (2 shards) más overhead de contexto KV en Q8_0; la model card reporta 52,82 GB usados en 2× Arc Pro B70 a 32K y 61,13 GB en 3× Arc Pro B70 a 96K con MTP y mmproj.
- GPU recomendadas: Intel Arc Pro B70 (32 GB); la build está optimizada para Vulkan en Windows x64.
- Configuración mínima verificada: 2× Arc Pro B70 (64 GB VRAM) para hasta 32K de contexto; 3× Arc Pro B70 (96 GB VRAM) para 64K-256K+.
- No cabe en GPU consumer de gama alta (RTX 4090 24 GB) por el tamaño de los pesos (51,39 GiB).
- Opciones de despliegue: `llama-server` con binarios Vulkan incluidos en el repo (`llama-cpp-nemochonk-vulkan-win64.zip`, 14,54 MB, MIT), construidos desde `llama.cpp` commit `f069d3a` con PR #35025 y PR #35028. Soporte para vLLM, Ollama o TGI no disponible en la información.
- Throughput observado: prefill hasta 1.401,8 tok/s (16K, 2× B70); decode 45-73 tok/s con MTP-3 y 48,8-52,0 tok/s en modo plano.
- Latencia: la primera petición tras arrancar incluye compilación de pipeline Vulkan; las cifras reportadas son en caliente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el propio checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview` comparte arquitectura y parámetros (95,2B totales / 6,7B activos) pero se distribuye en formato original de Mistral, no en GGUF MXFP4. No hay información sobre alternativas MoE de tamaño comparable (por ejemplo, familias tipo Mixtral o Qwen-MoE) en la documentación disponible para esta ficha.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Mistral 5 Nano NemoChonk-95B-A7B (esta build) | 95,2B / 6,7B activos | 1.048.576 | GGUF MXFP4_MOE | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B activos | no disponible | checkpoint original | mistral-5-ecosystem-open-weight-license |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Visión no operativa: el `mmproj` Pixtral carga pero produce salida vacía o degenerada con 0 % de aceptación MTP según la model card; el soporte `mtmd` upstream está en desarrollo.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe más allá del inglés sin verificación.
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" con términos específicos que deben revisarse en `LICENSE.md` antes de uso comercial; no es una licencia permisiva estándar.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad ni evaluaciones de hallucination en la información disponible.
- Sesgos conocidos: no disponible.
- Contexto verificado empíricamente hasta 65.589 tokens, muy por debajo de los 1.048.576 tokens declarados; el rendimiento más allá de esa cifra no está validado en la model card.
- Dependencia de hardware específico: las cifras de rendimiento son para Intel Arc Pro B70 con Vulkan en Windows 10; el comportamiento en otras GPU o backends no está documentado.
- La primera petición tras arrancar el servidor incluye compilación de pipeline Vulkan, lo que añade latencia inicial.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; es una build de terceros (foobarbif), no oficial de Mistral.

## Enlaces

- Hugging Face: https://huggingface.co/foobarbif/Mistral-5-Nano-NemoChonk-95B-A7B-B70-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR llama.cpp #35025: https://github.com/ggml-org/llama.cpp/pull/35025
- PR llama.cpp #35028: https://github.com/ggml-org/llama.cpp/pull/35028
- Licencia: LICENSE.md en el repositorio del modelo
