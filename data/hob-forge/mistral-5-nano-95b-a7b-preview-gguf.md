# Hob-forge/Mistral-5-Nano-95B-A7B-Preview-GGUF

## Resumen

Mistral-5-Nano-95B-A7B-Preview es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Mistral AI, publicado en el Hub como `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Cuenta con 95.192.439.439 parametros totales (unos 95,2B) y 6,7B parametros activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. Emplea una arquitectura hibrida que combina capas recurrentes Gated Delta-Product con atencion dispersa DSA (sparse attention), y una ventana de contexto nativa de 1.048.576 tokens (1M).

La pieza publicada por Hob-forge es una conversion a GGUF del checkpoint base, conservando los pesos de expertos enrutados en MXFP4 originales de Mistral, con matrices compartidas en Q8_0 y normas/recurrentes en F32. Incluye dos artefactos adicionales: un proyector de vision Pixtral (`mmproj`, en F16) para entrada multimodal de imagenes, y una cabeza de prediccion multi-token (`mtp`) que permite decodificacion especulativa. Todo ello funciona sobre `llama.cpp` upstream sin parches personalizados.

Su relevancia practica ahora es notable: permite ejecutar un modelo de ~95B con contexto largo (verificado hasta 512K) en GPUs de consumo de 12 GB si se descargan a RAM los expertos MoE y el encoder de vision (con 64+ GB de RAM del sistema), y ofrece full offload en GPUs de 64+ GB. Es una conversion "clean", sin requantizacion con imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated Delta-Product (recurrente) + DSA sparse attention (transformer disperso), multimodal |
| Parametros totales | 95.192.439.439 (~95,2B) |
| Parametros activos | ~6,7B por token |
| Longitud de contexto | 1.048.576 tokens (1M) nativo; verificado en vivo hasta 512K en llama.cpp |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados), Q8_0 (matrices compartidas), F32 (normas/recurrentes); mmproj en F16; MTP en MXFP4/Q8_0/F32 |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (definida como `other`) |
| Formato de pesos | GGUF dividido en dos shards (`00001-of-00002`, `00002-of-00002`), mmproj GGUF y MTP GGUF |

## Arquitectura y entrenamiento

El modelo combina capas de atencion lineal / recurrente (Gated Delta-Product) con atencion dispersa DSA (DeepSeek-style sparse attention), lo que permite gestionar contextos de hasta un millon de tokens sin el coste cuadratico clasico de atencion densa. La parte MoE enruta cada token a un subconjunto de expertos (~6,7B activos de 95,2B totales). Adicionalmente incluye un proyector de vision Pixtral para entrada de imagenes intercaladas en prompts, y una cabeza MTP (Multi-Token Prediction) entrenada para decodificacion especulativa.

La model card del GGUF no detalla numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o instruccion tuning; esos datos no estan disponibles en la informacion proporcionada. La conversion GGUF realizada por Hob-forge documenta el flujo exacto con `convert_hf_to_gguf.py` (`--mistral-format`), conservando los tensores `indexer_*` y el `nemochonk.context_length = 1048576` necesarios para la atencion dispersa DSA en `llama.cpp` mainline (PR #35028, commit `c6a808e`; verificado en `3c13a6e`). No hay requantizacion con imatrix; el empaquetado reutiliza directamente los pesos MXFP4 originales de Mistral.

## Capacidades

- Generacion de texto en modo conversacional (etiqueta `conversational` y `--jinja` para plantillas).
- Razonamiento de multi-step sobre ventanas muy largas (hasta 1M nativo, 512K verificado).
- Capacidades multimodales via proyector Pixtral (`--mmproj`): entrada de imagenes junto con texto.
- Decodificacion especulativa nativa con la cabeza MTP (`--spec-type draft-mtp`), acelerando la generacion.
- Razonamiento con atencion dispersa DSA para ahorrar memoria KV en contextos largos.
- Tool calling y function calling: no se confirma explicitamente en la model card; disponible el soporte estandar de chat/templating de llama.cpp (`--jinja`).
- Agentic workflows: no documentados explicitamente, pero la ventana larga y multimodal lo habilitan tecnica­mente.
- Idiomas soportados: no disponible.
- Etiquetas think: no se menciona modo thinking explicito en la model card.

## Casos de uso

- Analisis de documentos extensos: summarizacion, extraccion y Q&A sobre libros tecnicos, expedientes legales o repositorios de literatura completos, aprovechando la ventana nativa de 1M y los 512K verificados en llama.cpp.
- Revision de codigo en repositorios grandes: el modelo puede procesar conjuntos de varios miles de lineas en una sola pasada, reduciendo la necesidad de trocear archivos y perdiendo menos dependencias entre modulos.
- Asistente multimodal en escritorio: con `--mmproj`, se puede usar para describir capturas de pantalla, extraer texto de imagenes y responder preguntas sobre diagramas en un entorno local con GPU de 12 GB.
- Servicio de chat de bajo coste por token: por sus 6,7B activos, un despliegue con `--cpu-moe` puede servir multiples sesiones concurrentes con 256K de contexto en una sola RTX 5070 de 12 GB (respetando el limite de RAM del host).
- Analisis de logs y telemetria de incidentes: ventanas de 256K–512K permiten volcar horas de trazas y pedir al modelo correlacion de errores, con `--kv-offload-dir` para desbordar K/V a RAM.
- Generacion de codigo con decodificacion especulativa: activando `--spec-type draft-mtp` con `--spec-draft-n-max 3` se reduce la latencia por token en despliegues locales, util para completar funciones o tests en IDE.
- Extraccion de informacion de PDFs escaneados: preprocesado via vision (imagenes) seguido de razonamiento en una sola conversacion multi-turno de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del GGUF unicamente menciona una verificacion cualitativa de recuperacion ("3-needle recall") hasta 512K de contexto, sin cifras de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada con `--cpu-moe` (expertos MoE en RAM): ~10,1–11,0 GiB de VRAM y ~52–54 GiB de RAM del host para 256K de contexto + vision + MTP. Con `--kv-offload-dir` para 512K, ~10,9–11,2 GiB de VRAM en RTX 5070 12 GB.
- Full GPU offload (sin `--cpu-moe`): pensado para GPUs de 64+ GB o sistemas con 96+ GB de memoria unificada.
- GPU consumer: cabe en RTX 5070 12 GB con descarga de expertos a RAM; tambien en modelos superiores de 16–24 GB con mas holgura.
- Opciones de despliegue: `llama.cpp` upstream (`llama-server`) con soporte de DSA sparse attention, cache KV FP8 (`f8_e4m3`), `--kv-offload-dir`, `--mmproj` (Pixtral) y `--spec-type draft-mtp` (commit `3c13a6e`, sin parches). Compilacion con `-DGGML_CUDA=ON`, Metal en Apple Silicon, `-DGGML_HIP=ON` para ROCm, `-DGGML_VULKAN=ON` para Vulkan.
- Latencia y throughput: no se publican cifras numericas; la model card indica aceleracion mediante MTP (`--spec-draft-n-max 3`) y un aumento efectivo de contexto con FP8 KV cache.
- Tamano en disco: repo completo de 60,3 GB (shards 34,20 GB + 19,10 GB, mmproj 3,34 GB, MTP 3,51 GB).
- Checksums SHA-256 disponibles en `SHA256SUMS.txt` para verificacion local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Preview (GGUF, Hob-forge) | 95,2B totales / ~6,7B activos | 1M nativo (512K verificado) | mistral-5-ecosystem-open-weight-license | HF, llama.cpp |
| NemoChonk-Nano-95B-A7B-Preview (base, safetensors) | 95,2B / ~6,7B activos | 1M | misma licencia | HF |
| Otros MoE de ~100B/7B activos | no disponible en la informacion | no disponible | no disponible | no disponible |
| Otros GGUF de modelos Mistral grandes | no disponible en la informacion | no disponible | no disponible | no disponible |

No se dispone de cifras de benchmark que permitan una comparativa cuantitativa con alternativas como DeepSeek-V3, Qwen3-MoE u otros modelos de tamano comparable; la comparacion cuantitativa queda pendiente de datos oficiales de Mistral AI.

## Limitaciones y advertencias

- Sesgos y alucinaciones: no hay evaluaciones publicadas en la model card; al ser una preview, el comportamiento en dominios sensibles (medico, legal) no esta validado.
- Convertido con `llama.cpp` de rama de desarrollo: la model card referencia PRs y commits concretos (`xsn/nemochonk`, `3c13a6e`); pueden requerirse actualizaciones si se cambia de version.
- Requiere compilacion especifica: el soporte de DSA sparse attention, FP8 KV, `--kv-offload-dir`, `--mmproj` y `--spec-type draft-mtp` debe estar presente en la build; builds antiguos de llama.cpp no cargaran el modelo o lo haran con resultados degradados.
- Licencia propietaria: `mistral-5-ecosystem-open-weight-license` (categoria `other` en HF), no es Apache 2.0 ni MIT. Antes de uso comercial conviene leer `LICENSE.md` del repo y, en su caso, el del modelo base; existe la posibilidad de restricciones de uso (por ejemplo, residual/ecosystem prod).
- Idiomas: la model card no declara los idiomas soportados; no se garantiza cobertura mas alla de los idiomas de entrenamiento de Mistral.
- Memoria: el modo 256K/512K requiere 64+ GB de RAM en el host; configuraciones por debajo de ese umbral fallaran o caeran por OOM.
- Es una preview: la version final puede cambiar arquitectura, tokenizador (`tekken.json`) o dimensiones de contexto.
- No se menciona soporte explicito de tool calling en la model card; quemar esta capacidad en produccion requiere validacion manual con el templating de `llama.cpp`.
- Etiquetas think: no consta en la documentacion que el modelo exponga modo thinking; no presuponerlo.

## Enlaces

- Hugging Face del GGUF: https://huggingface.co/Hob-forge/Mistral-5-Nano-95B-A7B-Preview-GGUF
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pull request de llama.cpp para soporte NemoChonk: https://github.com/ggml-org/llama.cpp/pull/35028
- Repositorio llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Licencia: archivo `LICENSE.md` en el repo del GGUF (Mistral 5 Ecosystem Open-Weight License)
