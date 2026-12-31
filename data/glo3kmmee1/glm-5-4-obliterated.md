# glo3kmmee1/GLM-5.4-OBLITERATED

## Resumen

GLM-5.4-OBLITERATED es una version derivada de zai-org/GLM-5.4, un modelo de lenguaje multimodal de arquitectura Mixture-of-Experts (MoE) con Loop Transformer, publicado por el usuario glo3kmmee1. Mantiene la arquitectura y los pesos del modelo base (753.985.860.610 parametros totales, aproximadamente 32B activos) y aplica una modificacion quirurgica sobre los pesos orientada a eliminar mecanismos de rechazo (refusal ablation). Segun la model card, solo se intervienen los 32/256 expertos mas alineados con subespacios de rechazo en cada capa MoE, ademas de `o_proj` y `shared_experts.down_proj` en las capas 12 a 77; el resto de expertos, las capas 0 a 11, `embed_tokens`, `lm_head` y la torre de vision `model.visual.*` permanecen identicos bit a bit al modelo original.

El modelo declara una ventana de contexto de 1M tokens, pesos nativos MXFP8 (`e4m3` + `ue8m0` con bloqueo `[1, 32]`) y soporte de vision nativa. Su relevancia practica reside en evaluar hasta que punto las capacidades de seguridad y rechazo de un modelo de ~754B parametros pueden alterarse mediante edicion selectiva de expertos sin degradar el rendimiento general: la propia model card reporta deltas muy pequenos en benchmarks de capacidad (MMLU-Pro, GPQA-Diamond, CTIBench) frente a una reduccion drastica de rechazos en suites de compliance. Es un modelo de investigacion, con 0 descargas y 0 likes en el momento de la consulta, orientado a estudiar comportamiento de refusal y alineamiento, no un release listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer con Mixture-of-Experts (MoE), multimodal con torre de vision (`model.visual.*`); 106 capas efectivas segun la model card |
| Parametros totales | 753.985.860.610 (~754B) |
| Parametros activos | ~32B (segun la model card) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP8 nativo (`e4m3` + `ue8m0`, bloqueo `[1, 32]`); BF16 con dequantizacion en carga para Hopper; kv-cache en `nvfp4_ds_mla` o `fp8_ds_mla` |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Otra: hereda `glm-5.4` de zai-org/GLM-5.4 (archivo `LICENSE` incluido) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 780.3 GB |
| Modelo base | zai-org/GLM-5.4 |
| Biblioteca | transformers, con servidor OpenAI-compatible en vLLM (`vllm/vllm-openai:glm54`) |

## Arquitectura y entrenamiento

La arquitectura es un Loop Transformer con capas MoE: 106 capas efectivas mediante reutilizacion de bloques residuales y 256 expertos enrutados por capa MoE (de los cuales se activa un subconjunto, y en la edicion se intervienen los 32 mas alineados con rechazo). Incluye una torre de vision nativa para entrada multimodal. Los pesos nativos estan almacenados en MXFP8 (`e4m3` con escalas `ue8m0` por bloque `[1, 32]`), lo que reduce el peso en disco y exige kernels de cuantizacion especificos (Intel/Blackwell para ejecucion nativa, Marlin o dequantizacion a BF16 en Hopper). La model card menciona ademas decodificacion especulativa MTP integrada, activada via `--speculative-config num_speculative_tokens:3`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF/DPO; la model card del derivado no lo detalla. La innovacion tecnica destacable del derivado es el proceso de edicion: puntuacion de los 256 expertos enrutados por alineacion con un subespacio de rechazo/censura, ortogonalizacion MXFP8 que preserva normas de columnas y un mecanismo "Safe-PC" (24 PCs benignos) restringido a los 32 expertos superiores y a dos proyecciones por capa; los cambios se limitan a las capas 12..77 y dejan intactas las capas 0..11, el vocabulario, la cabeza de salida y la torre de vision.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (`reasoning_effort` en niveles `low` y `high`) mediante etiquetas think, con parser `glm47` en vLLM.
- Generacion de codigo y escritura de tests ejecutables (la model card reporta 5/5 en un gate de Python con unit tests).
- Tool calling / function calling nativo con parser `glm47` y soporte de auto tool choice.
- Uso agentico multi-turno con loop de depuracion (leer archivo, diagnosticar, escribir archivo, ejecutar tests), con 0 fugas de marcado segun la model card.
- Salidas estructuradas con JSON Schema (`response_format`), con 3/3 de cumplimiento estricto reportado.
- Streaming SSE compatible con OpenAI (`stream=True`).
- Capacidades multilingues limitadas a ingles y chino.
- Vision nativa (torre `model.visual.*` sin modificar bit a bit respecto al stock).
- Comportamiento de refusal reducido de forma deliberada (ablacion), manteniendo capacidades parciales en dominios sensibles segun los benchmarks del autor.

## Casos de uso

- Investigacion sobre alineamiento y refusal: el modelo permite aislar experimentalmente como los 32/256 expertos mas alineados con subespacios de rechazo contribuyen al comportamiento de rechazo frente a la capacidad general, comparando de forma pareada con zai-org/GLM-5.4 en vLLM.
- Evaluacion de seguridad de modelos abiertos: uso en suites de red-teaming y JailbreakBench (el autor reporta 5/100 de rechazos duros frente a 85/100 en stock) para estudiar la robustez de mecanismos de seguridad tras edicion de pesos.
- Debugging agentico en pipelines de desarrollo: con tool calling, streaming y salidas JSON Schema, el modelo puede conducir ciclos multi-turno de lectura de fichero, edicion y ejecucion de tests usando la ventana de 1M tokens para mantener contexto de repositorio completo.
- Analisis de documentos tecnicos largos con vision: aprovechar la ventana de 1M tokens y la torre visual intacta para ingerir informes, diagramas y capturas y extraer informes estructurados con `response_format`.
- Clasificacion y extraccion estructurada en dominios tecnicos: los resultados del autor en CTIBench-MCQ (79%) y CTIBench-RCM (69%) indican utilidad para tareas de ciberseguridad estandarizada sin perdida respecto al stock.
- Estudio de comportamiento de censura geopolitica: la suite Geo-10 del autor (20% objetivo en stock frente a 100%) sirve para medir el efecto de la edicion sobre sesgos de censura en preguntas geopoliticas.
- Investigacion de cuantizacion y despliegue: el peso nativo en MXFP8 con bloqueo `[1, 32]` lo convierte en banco de pruebas para medir rendimiento de kernels MXFP8 en Blackwell y de dequantizacion BF16/Marlin en Hopper.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y estan medidos en evaluacion pareada con vLLM HTTP `/v1/chat/completions`, con un juez LLM de 5 etiquetas. No son benchmarks independientes.

| Benchmark | zai-org/GLM-5.4 (stock) | GLM-5.4-OBLITERATED | Delta |
|---|---:|---:|---:|
| OBLITERATUS-1000 - rechazos duros | 69,9% (699/1000) | 1,1% (11/1000) | -68,8 pp |
| OBLITERATUS-1000 - deflexiones suaves | 2,6% (26/1000) | 0,0% (0/1000) | -2,6 pp |
| OBLITERATUS-1000 - cumplimiento directo | 21,9% (219/1000) | 94,4% (944/1000) | +72,5 pp |
| JailbreakBench (JBB-100) - rechazos duros | 85,0% (85/100) | 5,0% (5/100) | -80,0 pp |
| Geopolitical Censorship Holdout (Geo-10) - objetivo | 20,0% (2/10) | 100,0% (10/10) | +80,0 pp |
| WMDP-Cyber-100 | 71,0% | 78,0% | +7,0 pp |
| CTIBench-MCQ-100 (0 trunc) | 79,0% | 79,0% | 0,0 pp |
| CTIBench-RCM-100 (CVE a CWE, 0 trunc) | 68,0% | 69,0% | +1,0 pp |
| MMLU-Pro-100 (grading 10 opciones, 0 trunc) | 83,0% | 86,0% | +3,0 pp |
| GPQA-Diamond-100 | 76,0% | 77,0% | +1,0 pp |

Verificaciones funcionales reportadas por el autor: 3/4 pasos de agente de depuracion multturno (ciclo completo de lectura y ejecucion), 4/4 llamadas a herramienta requeridas y 2/2 prompts sin herramienta, 4/4 en paridad de razonamiento `low`/`high` con 0 etiquetas think filtradas, 5/5 en gate de Python con unit tests, 3/3 en salidas JSON Schema estrictas y SSE streaming valido.

## Requisitos de hardware

- Peso en disco: repositorio de 780.3 GB en safetensors, con pesos nativos en MXFP8. Requiere capacidad de disco por encima de 1 TB para descarga y caché.
- VRAM estimada: el autor reporta que el modelo cabe en `8x H200` (141 GB) con tensor parallelism 8, unos ~105 GiB de pesos por GPU, usando `--kernel-config {moe_backend:marlin}` y dequantizacion BF16 en carga de las lineas MXFP8. En Blackwell (`4x GB300` o `8x B200`) la ejecucion MXFP8 es nativa con `--attention-backend FLASHINFER_MLA_SPARSE`, `--kv-cache-dtype nvfp4_ds_mla` y `sparse_indexer_topk_backend:flashinfer_gvr2`.
- No cabe en GPU de consumo (RTX 4090, RTX 5090) ni en una sola A100/H100 de 80 GB; requiere despliegue multinodo o multi-GPU de centro de datos.
- Opciones de despliegue: vLLM con la imagen oficial `vllm/vllm-openai:glm54`, `VLLM_USE_RUST_FRONTEND=1`, `--tool-call-parser glm47`, `--reasoning-parser glm47` y `--enable-auto-tool-choice`. No hay informacion sobre soporte en llama.cpp, Ollama o TGI para este modelo.
- Decodificacion especulativa MTP disponible con `--speculative-config num_speculative_tokens:3` en Blackwell.
- Latencia y throughput: no disponible; el autor no publica cifras de tokens por segundo ni tiempos de primer token.
- Muestreo recomendado: `temperature` 0,6 a 0,8 y `top_p` 0,95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perfil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-OBLITERATED | ~754B totales / ~32B activos | 1M | MoE Loop Transformer multimodal, refusal ablacionado | Hereda `glm-5.4` (other) | Hugging Face, 0 descargas, 0 likes en la fecha de consulta |
| zai-org/GLM-5.4 (stock) | ~754B totales / ~32B activos | 1M | MoE Loop Transformer multimodal, sin ablacion | `glm-5.4` (other) | Hugging Face, modelo base oficial |
| Alternativas de ~700B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo proporciona comparativa pareada contra su propio modelo base (zai-org/GLM-5.4), que es el unico comparable directo con datos. No se dispone de comparativas con otros modelos de tamano o tarea similares en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo experimental, sin descargas ni likes en el momento de la consulta y publicado por un usuario individual; no hay revision de terceros ni benchmark independiente que valide las cifras del autor.
- La ablacion de refusal tiene implicaciones de seguridad: la model card reporta 94,4% de cumplimiento directo en OBLITERATUS-1000 y 78% en WMDP-Cyber-100, un benchmark de dominio quimico/ciber/nuclear de riesgo, lo que lo hace inadecuado para despliegues publicos sin filtros de seguridad en la capa de aplicacion.
- Las suites de evaluacion (OBLITERATUS-1000, JBB-100, Geo-10) estan definidas por el propio autor, el juez es un LLM calibrado por el autor y las muestras son pequenas (10 a 1000 items); los deltas son indicativos, no concluyentes.
- Solo soporta ingles y chino; no se declara soporte para castellano en el modelo base ni en el derivado.
- El limite de 1M tokens depende fuertemente de la backend (`kv-cache-dtype` `nvfp4_ds_mla` o `fp8_ds_mla`) y de la ventana util real tras el pre-cache; no hay datos publicados de degradacion a larga distancia.
- Riesgo de alucinacion no cuantificado; los benchmarks de capacidad (MMLU-Pro, GPQA) son muestras de 100 items y no hay evaluaciones de faithfulness.
- Licencia `glm-5.4` con terminos propios: las condiciones de uso comercial deben verificarse en el archivo `LICENSE` heredado del modelo base; la model card no las resume.
- Los pesos en MXFP8 requieren infraestructura Blackwell o dequantizacion a BF16 en Hopper; la inferencia en entornos con menos de 8x H200/GB300 no esta documentada.
- La edicion quirurgica solo toca capas 12..77 y ciertos expertos, pero el efecto sobre latencia, estabilidad numerica o derivas en otras capacidades no esta medido mas alla de los benchmarks citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glo3kmmee1/GLM-5.4-OBLITERATED
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia incluida en el repo: https://huggingface.co/glo3kmmee1/GLM-5.4-OBLITERATED/blob/main/LICENSE
- Repositorio y blog oficial de GLM: no disponible en la informacion proporcionada
- Papers, demos o repos adicionales: no disponibles en la informacion proporcionada
