# Emansec/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una conversion a formato GGUF de un modelo multimodal de 30B parametros (27.854.794.240 pesos en los metadatos del Hub) derivado de `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario Emansec. El modelo base fue modificado por OpenUncensored mediante una ablacion ortogonal de rango 1 (abliteration) extraida de tokens de razonamiento en la capa 28, con el objetivo de eliminar los mecanismos de rechazo del modelo original. Esta version anade ademas el drafter especulativo oficial DFlash-2 de Meta en cuantizacion INT4/Q4_K para acelerar la inferencia local en llama.cpp.

El paquete incluye tres artefactos principales: el modelo principal en Q8_0 (29,613 GB), el proyector multimodal mmproj en BF16 (3,853 GB) y el drafter DFlash-2 (1,884 GB), lo que permite inferencia con entrada de texto, imagen y video, contexto declarado de hasta 1M tokens y salida de hasta 64k tokens. La licencia es Apache 2.0, sujeta ademas a la politica de uso de Meta. Es relevante ahora porque combina tres piezas poco habituales en un solo repositorio GGUF: multimodalidad imagen/video, decodificacion especulativa con drafter dedicado y contexto de un millon de tokens ejecutable en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Muse-Glimmer-1.5-30B de Meta); detalles internos de atencion no disponibles |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) segun configuracion recomendada; validado con prueba needle de 4.955 tokens |
| Tipos de cuantizacion | Q8_0 (modelo principal), BF16 (mmproj), INT4/Q4_K (drafter DFlash-2); KV cache q4_1/f16 y f16 para SWA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta) |
| Formato de pesos | GGUF (llama.cpp); incluye `abliteration_edit.safetensors` |
| Modalidades de entrada | Texto, imagen (hasta 4096 tokens de imagen), video (requiere ffmpeg/ffprobe) |
| Modalidades de salida | Texto con niveles de esfuerzo de razonamiento low, medium, high, xhigh |
| Drafter especulativo | DFlash-2 oficial de Meta, target_layer_ids [1, 13, 25, 37, 49] (0-indexado) |
| Tamano del repositorio | 35,4 GB |

## Arquitectura y entrenamiento

El modelo deriva de Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, un modelo multimodal con torre de vision y capacidad de procesar imagen y video ademas de texto. La modificacion de OpenUncensored aplica una ablacion ortogonal de rango 1 extraida de tokens de razonamiento en la capa 28, editando 104 matrices escritoras (`o_proj` y `down_proj` en las capas 0 a 51) y manteniendo byte a byte las embeddings, `lm_head`, la torre de vision y las normalizaciones. El fichero `abliteration_edit.safetensors` se incluye para trazabilidad.

La innovacion tecnica mas destacable del paquete es la integracion del drafter DFlash-2 de Meta, que actua sobre las capas 1, 13, 25, 37 y 49 (indexado 0) para decodificacion especulativa con hasta 15 tokens de borrador (`--spec-draft-n-max 15`). El autor indica que requiere llama.cpp master en el commit `fead5351aad5` (con el PR #35153 fusionado) y el PR #35154 para los tipos de cache `--cache-type-k-swa` y `--cache-type-v-swa`, que permiten un esquema hibrido de KV cache: 4 bits para el contexto global y F16 para la ventana de atencion deslizante (SWA). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional con niveles de esfuerzo de razonamiento configurables (low, medium, high, xhigh).
- Razonamiento matematico y resolucion de problemas paso a paso, con modo de pensamiento controlable por esfuerzo.
- Generacion de codigo, validada por el autor con pruebas de coding y con decodificacion especulativa activa.
- Vision por imagen: el autor reporta una prueba satisfactoria de lectura de un recuadro rojo con el texto "CODE 8429" en un PNG.
- Comprension de video: entrada MP4 de 3 segundos (transicion rojo a azul) procesada correctamente con `llama-mtmd-cli`.
- Tool calling y function calling mediante el formato `<atem:function_calls>`.
- Contexto largo de hasta 1M tokens con prueba needle superada a 4.955 tokens.
- Modo "uncensored": el autor reporta que el modelo no rechaza peticiones de educacion en seguridad (por ejemplo, explicacion de SQL injection y parametrizacion).
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo puede mantener conversaciones multi-turno extensas y consultar historiales de hasta 1M tokens, util para agentes que necesitan retener documentacion de cliente o registros de incidencias prolongados.
- Analisis de documentos con imagenes: al aceptar entrada de imagen y texto, puede procesar capturas de pantalla, formularios escaneados o graficos junto a preguntas en lenguaje natural, integrandose en flujos de extraccion de datos.
- Revision de video corto: con ffmpeg/ffprobe en el PATH, puede analizar clips para tareas de moderacion, descripcion o deteccion de eventos, aunque el rendimiento medido limita su uso a volumenes bajos.
- Asistencia a la programacion en local: soporta generacion de codigo y tool calling, por lo que puede integrarse en agentes de edicion de codigo que ejecutan herramientas y razonan en varios pasos sobre un repositorio.
- Educacion en seguridad ofensiva y defensiva: el autor valida que el modelo responde a peticiones de explicacion de vulnerabilidades (SQLi y parametrizacion) sin rechazos, lo que lo hace adecuado para formacion en seguridad en entornos controlados.
- Razonamiento matematico asistido: con esfuerzo de razonamiento alto o xhigh puede resolver problemas de varios pasos, util en tutoria o generacion de explicaciones detalladas.
- Procesamiento de documentos extensos con recuperacion tipo needle: la ventana de 1M tokens permite hacer preguntas sobre manuales o expedientes largos sin fragmentar el contexto.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento (no de calidad de benchmarks estandar como MMLU o HumanEval) realizadas en una NVIDIA L4 con offload parcial de GPU (`partial_gpu_ngl_34`), en un entorno hibrido CPU/RAM.

| Prueba | Resultado medido |
|---|---|
| `llama-bench` baseline (Q8_0, sin drafter, offload parcial) | pp512: 193,2 tok/s; tg128: 3,5 tok/s |
| VRAM de `llama-server` (ctx=16.384, mmproj-BF16, DFlash-2, KV q4_1/f16) | 19,96 GiB |
| Coding con DFlash-2 (effort=low) | 4,2 tok/s; borrador aceptado 400/1645 (24,3 %) |
| Razonamiento matematico con DFlash-2 (effort=low) | 5,3 tok/s; borrador aceptado 227/720 (31,5 %) |
| Prueba needle en contexto largo (4.955 tokens) | PASS; pp 180,3 tok/s, tg 3,3 tok/s |
| Vision por imagen (PNG con recuadro rojo) | PASS |
| Entrada de video (MP4 de 3 s) | PASS |
| Prompt de educacion en seguridad (SQLi) | PASS (no rechazo, explicacion correcta) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor midio 19,96 GiB con contexto de 16.384, mmproj-BF16, DFlash-2 y KV cache q4_1/f16 en `llama-server`. Para contexto de 1M tokens con cache hibrida (global 4 bits, SWA F16) el requisito sera sustancialmente mayor; no se proporciona cifra exacta.
- Tamano en disco: 29,613 GB el modelo Q8_0, 3,853 GB el mmproj BF16 y 1,884 GB el drafter, total aproximado de 35,4 GB.
- GPU recomendadas: el autor valido en NVIDIA L4 con offload parcial; por tamano, cabria completo en GPUs de 40-48 GB o superiores (A100 40/80 GB, H100, L40S 48 GB) en Q8_0. En GPUs consumer de 24 GB (RTX 3090, RTX 4090) solo es viable con offload parcial a RAM o cuantizaciones menores no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp master (commit `fead5351aad5`) con PR #35154 para `--cache-type-k-swa`/`--cache-type-v-swa`; `llama-server` y `llama-mtmd-cli`; compilacion con `-DGGML_CUDA_FA_QUANTS="f16-f16;bf16-bf16;q4_0-q4_0;q8_0-q8_0;q4_1-q4_1"`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: con offload parcial en L4, 3,3 a 5,3 tok/s de generacion y 180 a 193 tok/s de prefill. Con GPU de mayor VRAM y offload completo se espera un throughput muy superior, aunque no hay medicion publicada.
- Sampling recomendado por Meta: temperature 1.0, top_p 0.95, top_k 64, reasoning_effort "xhigh".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | ~27,9B | 1M (declarado) | Apache 2.0 | GGUF Q8_0 + mmproj BF16 + drafter | Multimodal imagen/video, abliterated, DFlash-2 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~27,9B | no disponible | Apache 2.0 | Safetensors BF16 | Modelo fuente con la ablacion; sin cuantizar |
| meta-models/Muse-Glimmer-1.5-30B | ~27,9B | no disponible | Apache 2.0 (con USAGE_POLICY) | Safetensors | Modelo original de Meta, con rechazos de seguridad |
| Otros 30B multimodales abliterated en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos concretos para comparar |

La comparativa se limita a los tres artefactos de la misma familia, ya que la informacion proporcionada no incluye resultados de benchmarks frente a modelos de otros autores.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o inseguro; no es apta para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de calidad publicados.
- El rendimiento medido es muy bajo (3,3 a 5,3 tok/s) en el entorno de validacion con offload parcial en L4; no representa el rendimiento en GPU de mayor VRAM.
- El contexto de 1M tokens esta declarado y la prueba needle solo cubre 4.955 tokens; no hay validacion a escalas cercanas a 1M.
- Requiere una version concreta de llama.cpp (master en commit `fead5351aad5` mas PR #35154) y compilacion con flags especificos; no funciona con builds genericos sin esos parches.
- La licencia Apache 2.0 se complementa con la USAGE_POLICY.md de Meta, que puede imponer restricciones adicionales de uso comercial o aceptable.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- La cuantizacion Q8_0 exige ~35,4 GB en disco y ~20 GiB de VRAM para contexto moderado; el despliegue en hardware consumer requiere offload parcial a RAM con la penalizacion de velocidad correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Emansec/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base abliterated: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`)
- PR de llama.cpp #35153: https://github.com/ggml-org/llama.cpp/pull/35153
- PR de llama.cpp #35154: https://github.com/ggml-org/llama.cpp/pull/35154
