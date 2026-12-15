# intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound

## Resumen

DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound es una version cuantizada del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por intel-ai mediante la herramienta AutoRound (Intel Neural Compressor). La cuantizacion combina MXFP4 para los expertos enrutados y MXFP8 para las proyecciones de atencion, expertos compartidos, indexer, engram y proyecciones MTP, con group_size 32 y cuantizacion RTN (round-to-nearest). El resultado es un checkpoint de aproximadamente 484.600 millones de parametros en pesos completos que reduce el espacio de almacenamiento a 510,5 GB en el repositorio de Hugging Face.

El modelo base es de tipo MoE multimodal (pipeline image-text-to-text), con torre de vision y aligner conservados en BF16, y con innovaciones como indexer disperso para atencion MLA y un modulo engram con offload a CPU. La relevancia de esta publicacion radica en que permite desplegar un modelo de casi 500.000 millones de parametros en infraestructura con memoria reducida usando vLLM con un build especifico y una serie de parches de compressed-tensors.

La licencia es MIT, heredada del modelo original, y el checkpoint esta orientado a inferencia en produccion con vLLM, no a entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41) con atencion MLA dispersa e indexer |
| Parametros totales | 484.619.644.114 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, group_size 32), MXFP8 (proyecciones de atencion, expertos compartidos, indexer, engram, MTP), BF16 (router, embeddings, lm_head, normalizacion, torre de vision, aligner) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 8-bit |
| Tamano del repositorio | 510,5 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Metodo de cuantizacion | AutoRound RTN (mixed MXFP4/MXFP8) |
| Libreria | transformers, vLLM (build fijado) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE multimodal con torre de vision y aligner. La model card de esta version cuantizada menciona componentes especificos: expertos enrutados (main model y MTP), expertos compartidos, proyecciones de atencion, indexer, proyecciones engram, proyecciones MTP, router, embeddings, lm_head, normalizacion, parametros de hyper-connection, proyecciones de clave y peso del indexer, compressor, embeddings engram, torre de vision y aligner. La atencion utiliza un backend denominado FLASHINFER_MLA_SPARSE_DSV41 con indexer disperso y kv-cache en FP8, lo que indica atencion multi-head latente (MLA) con mecanismo de indexado disperso.

La cuantizacion se ha realizado con AutoRound en modo `--model_free` y esquema MXFP8, con `--layer_config` que fuerza MXFP4 en `ffn.experts`. Las capas excluidas de la cuantizacion (mantenidas en BF16) son vision, aligner, compressor, indexer.weights_proj, indexer.wk, markov_head, confidence_head, ffn.gate, head, embed y norm. El formato de salida es `llm_compressor` con compressed-tensors. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): la torre de vision y el aligner se conservan en BF16.
- Razonamiento matematico avanzado: los benchmarks reportados (AIME 2026, MATH-500) muestran rendimiento muy alto.
- Razonamiento cientifico y de dominio: GPQA Diamond con medias superiores al 90%.
- Soporte de modo thinking y decodificacion con MTP (multi-token prediction), segun los componentes MTP mencionados en la model card.
- Capacidades de agente y razonamiento multi-paso: el modelo base incluye componentes como markov_head y confidence_head, orientados a planificacion y control de confianza.
- Soporte de atencion dispersa mediante indexer, lo que permite contextos largos con coste reducido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en entornos educativos o de investigacion: el modelo obtiene 100,00 en AIME 2026 y 96,27 en MATH-500, por lo que es adecuado para resolver problemas de competicion y generar explicaciones paso a paso.
- Analisis cientifico y QA de dominio experto: con 91,41 de media en GPQA Diamond, puede emplearse en asistencia a investigadores para preguntas de fisica, quimica y biologia de nivel avanzado.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, facturas o documentos, con la torre de vision en BF16 para preservar calidad.
- Generacion y revision de codigo en pipelines de CI/CD: el modelo base de la familia DeepSeek-V4.1 esta orientado a codigo; esta version cuantizada permite servir el modelo en vLLM con kv-cache FP8 y atencion dispersa, reduciendo el coste por token en produccion.
- Agentes autonomos con razonamiento multi-paso: los componentes markov_head, confidence_head y MTP facilitan la planificacion y la generacion especulativa, utiles en orquestacion de tareas con tool calling.
- Despliegue en infraestructura con VRAM limitada: al reducir los expertos a MXFP4 y las proyecciones a MXFP8, el checkpoint de 510,5 GB puede servirse en nodos con menos memoria que el modelo original en BF16, usando el offload a CPU del modulo engram.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de MXFP4/MXFP8 frente a BF16 en tareas de razonamiento, dado que la model card reporta tres ejecuciones por benchmark.

## Benchmarks y rendimiento

Resultados reportados en la model card (tres ejecuciones por benchmark):

| Benchmark | Run 1 | Run 2 | Run 3 | Media |
|---|---:|---:|---:|---:|
| aime26 | 100,00 | 100,00 | 100,00 | 100,00 |
| math_500 | 96,60 | 95,80 | 96,40 | 96,27 |
| gpqa_diamond | 90,91 | 92,42 | 90,91 | 91,41 |
| Overall | 95,84 | 96,07 | 95,77 | 95,89 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos frente al modelo base en BF16 ni frente a otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 510,5 GB, por lo que el checkpoint completo en MXFP4/MXFP8 requiere al menos esa cantidad de memoria si se carga entero en GPU; con el offload a CPU del modulo engram (`--engram-config '{"cpu_offload":true}'`) parte de la memoria se traslada a RAM del host.
- GPU recomendadas: no disponibles en la informacion proporcionada. El backend FLASHINFER_MLA_SPARSE_DSV41 y el uso de kv-cache FP8 sugieren GPUs de centro de datos con soporte de FP8 (serie H100/H200 o equivalente), aunque no se especifica.
- Compatibilidad con GPU de consumo: no disponible. El tamano del checkpoint (510,5 GB) hace inviable la carga completa en GPUs de consumo individuales.
- Opciones de despliegue: vLLM con un build fijado (commit a38ff116244ef03dc16a587be963ceb41fe836b9) y tres parches de compressed-tensors (v41-ct-ignore-prefix, v41-ct-mxfp8-is-bmm, v41-ct-mxfp4-moe-roundup). No se mencionan llama.cpp, Ollama ni TGI.
- Parametros de servicio recomendados: `--language-model-only`, `--dtype bfloat16`, `--kv-cache-dtype fp8`, atencion FLASHINFER_MLA_SPARSE_DSV41 con `indexer_kv_dtype` mxfp4 e `indexer_sparse_logits` activado, y `VLLM_WORKER_MULTIPROC_METHOD=spawn`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound (este) | 484,6 B (pesos completos) | no disponible | MXFP4/MXFP8 mixta, BF16 en capas criticas | MIT | Hugging Face (intel-ai) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | BF16 | MIT | Hugging Face (deepseek-ai) |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa posible con la informacion disponible es frente al modelo base: esta version reduce el espacio de almacenamiento mediante cuantizacion MXFP4/MXFP8 manteniendo en BF16 las capas sensibles (router, embeddings, lm_head, normalizacion, torre de vision y aligner). No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion precisa.
- Sesgos y contenido ofensivo: la model card indica que, por las limitaciones del modelo preentrenado y de los datasets de ajuste, pueden generarse salidas obscenas, sesgadas u ofensivas. Se recomienda realizar pruebas de seguridad antes de desplegar.
- Restricciones de licencia: licencia MIT, pero la model card incluye un disclaimer que senala que la licencia no constituye asesoramiento legal y recomienda consultar a un abogado antes de uso comercial.
- Dependencia de un build especifico de vLLM y de tres parches: el despliegue requiere aplicar parches de compressed-tensors sobre el codigo de vLLM, lo que anade complejidad operativa y riesgo de incompatibilidad con versiones futuras.
- Idiomas soportados no documentados: no se especifica cobertura multilingue, por lo que no se recomienda asumir buen rendimiento fuera de los idiomas del modelo base sin evaluacion previa.
- Contexto maximo no documentado: no se indica la longitud de contexto soportada, dato critico para planificar casos de uso con documentos largos.
- Tamano del checkpoint: 510,5 GB en disco y en memoria, lo que limita el despliegue a infraestructura de centro de datos.
- La cuantizacion RTN (round-to-nearest) es mas rapida que metodos con calibracion, pero puede introducir mayor degradacion que tecnicas como GPTQ o AWQ; no se han publicado comparativas frente al modelo base en BF16 para cuantificar la perdida.
- El numero de descargas (7) y likes (1) es muy bajo, lo que sugiere que el checkpoint es reciente y no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper AutoRound (arXiv): https://arxiv.org/abs/2309.05516
- Build de vLLM referenciado: https://github.com/vllm-project/vllm
