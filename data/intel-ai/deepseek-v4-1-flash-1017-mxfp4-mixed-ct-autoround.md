# intel-ai/DeepSeek-V4.1-Flash-1017-MXFP4-Mixed-CT-AutoRound

## Resumen

DeepSeek-V4.1-Flash-1017-MXFP4-Mixed-CT-AutoRound es una exportación cuantizada en precisión mixta del modelo DeepSeek-V4.1-Flash-1017, publicada por el equipo de Intel AI (intel-ai) mediante la herramienta AutoRound en su modo sin modelo (model-free). El checkpoint resultante ocupa 510,52 GB y contiene 763.205.315.794 parámetros totales, lo que confirma que el modelo base es un transformer de tipo mezcla de expertos (MoE) de gran escala orientado a generación de texto, razonamiento y uso de herramientas.

La relevancia de esta ficha no está en el modelo base, sino en el proceso de compresión: los expertos enrutados se cuantizan a MXFP4 y el resto de capas lineales a MXFP8, ambos con activaciones dinámicas y grupos de 32, mientras que los embeddings Engram conservan su formato FP8 original. El resultado es un artefacto en formato compressed-tensors listo para servirse con vLLM, con un coste de memoria sustancialmente menor que el checkpoint original y una degradación de precisión mínima según la evaluación publicada.

El modelo está pensado para despliegues de inferencia en hardware de centro de datos (validado en 2 × NVIDIA B200 con vLLM 0.33.0, CUDA 13, tensor-parallel de 2 y offload de Engram a CPU). La licencia es MIT, heredada del modelo base, lo que facilita su uso comercial. No obstante, su tamaño y los requisitos de memoria lo alejan de cualquier escenario de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador `deepseek_v41`), con componentes Engram, compressor e indexer |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | 196.608 tokens (configurado en el ejemplo de servicio con `--max-model-len`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (resto de capas lineales), FP8 (embeddings Engram); activaciones dinámicas con grupos de 32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato compressed-tensors (AutoRound) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 emplea una arquitectura de mezcla de expertos con atención y capas lineales estándar, complementada por módulos específicos que aparecen en el recetario de cuantización: `compressor`, `indexer` (con submódulos `weights_proj` y `wk`), `engram.embed`, `vision` y `aligner`. La presencia de `vision` y `aligner` sugiere componentes multimodales en el checkpoint original, aunque esta exportación se sirve con `--language-model-only`, es decir, solo la torre de lenguaje.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Lo que sí se documenta es el proceso de cuantización: AutoRound en modo model-free, esquema MXFP8 por defecto, con `--layer_config "{ffn.experts:{bits:4,data_type:mx_fp}}"` para rebajar los expertos a 4 bits y una lista de capas ignoradas que preserva compressor, indexer, engram y módulos de visión en sus formatos originales. Los embeddings Engram mantienen su FP8 de origen. La innovación técnica destacable es la exportación mixta MXFP4/MXFP8 con grupos de 32 y activaciones dinámicas, empaquetada en compressed-tensors para su carga directa en vLLM.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 196.608 tokens.
- Razonamiento en modo thinking, activable mediante `--default-chat-template-kwargs '{"thinking":true,"enable_thinking":true}'` y con parser de razonamiento `deepseek_v41`.
- Tool calling y function calling nativos, con parser `deepseek_v41` y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso en agentes, validado en SWE-bench Verified Mini con tool calling nativo a lo largo de siete rondas.
- Capacidades matemáticas y de resolución de problemas cuantitativa (AIME26, MATH-500, GSM8K).
- Generación y edición de código en entornos de ingeniería de software (SWE-bench).
- Soporte multilingüe: no disponible en la información proporcionada.
- Capacidades de visión: el checkpoint base incluye módulos `vision` y `aligner`, pero esta exportación se ha validado únicamente en modo solo lenguaje.

## Casos de uso

- Agentes de ingeniería de software: el modelo resuelve incidencias en repositorios reales con tool calling nativo; su rendimiento en SWE-bench Verified Mini (71,14 % de resolución media en siete rondas de 50 instancias) lo hace adecuado para pipelines de parcheo automático y revisión de código en CI/CD.
- Razonamiento matemático y científico de alta exigencia: con puntuaciones de 99,00 % en AIME26 y 91,62 % en GPQA Diamond, encaja en sistemas de tutoría avanzada, verificación de demostraciones y generación de problemas con solución comprobada.
- Asistencia conversacional de contexto largo: la ventana de 196.608 tokens permite mantener conversaciones con documentación extensa adjunta, útil en atención al cliente técnica o soporte legal con expedientes completos.
- Análisis de bases de código completas: la combinación de contexto largo y tool calling permite indexar, consultar y modificar repositorios de gran tamaño en una sola sesión, con llamadas a herramientas de búsqueda y ejecución de tests.
- Automatización de tareas de investigación: el modo thinking con hasta 131.072 tokens de salida posibilita cadenas de razonamiento prolongadas para síntesis de literatura, extracción estructurada y contraste de fuentes.
- Evaluación y generación de datos sintéticos: el modelo puede producir trazas de razonamiento y soluciones verificables para entrenar o evaluar otros sistemas, aprovechando su modo thinking y su alta precisión en benchmarks de matemáticas y código.
- Despliegue en clústeres con memoria limitada por GPU: gracias a la cuantización MXFP4/MXFP8 y al offload de Engram a CPU (unos 189 GiB de memoria host fijada), permite servir un modelo de 763.000 millones de parámetros en 2 × B200 en lugar de requerir un número mayor de aceleradores.

## Benchmarks y rendimiento

| Benchmark | Original | Mixed MXFP4 |
|---|---:|---:|
| AIME26 (10 repeticiones) | 99,67 % | 99,00 % |
| GPQA Diamond (5 repeticiones) | 92,22 % | 91,62 % |
| MATH-500 | 95,40 % | 95,20 % |
| PIQA | 95,43 % | 96,14 % |
| HellaSwag | 90,74 % | 90,79 % |
| MMLU | 93,17 % | 93,24 % |
| GSM8K | 96,97 % | 97,04 % |
| SWE-bench Verified Mini (7 rondas) | 70,00 % | 71,14 % |

Las evaluaciones de texto se realizaron en modo thinking con hasta 131.072 tokens de salida. La puntuación cuantizada de AIME26 incluye 32 predicciones de la ejecución eager inicial. Las puntuaciones de SWE-bench son la tasa media de resolución en siete rondas de 50 instancias con tool calling nativo; cuatro instancias Sphinx con errores de test en todas las rondas se contabilizaron como no resueltas en ambos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 510,52 GB; con tensor-parallel de 2 sobre B200 (192 GB por GPU) el reparto de pesos deja margen para caché KV y activaciones. No se dispone de cifras de VRAM exactas por configuración.
- GPU recomendadas: NVIDIA B200 en configuración 2 × B200 con TP=2, validada oficialmente con vLLM 0.33.0 y CUDA 13. Por el tamaño, no cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB sin offload masivo.
- Memoria host: Engram requiere aproximadamente 189 GiB de memoria fijada (pinned) para el offload a CPU, además del almacenamiento del checkpoint.
- Opciones de despliegue: vLLM 0.33.0 con soporte compressed-tensors y el hook de compatibilidad `sitecustomize.py` para la proyección MXFP8 agrupada; no se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-MXFP4-Mixed-CT-AutoRound (este) | 763.205.315.794 | 196.608 | MIT | safetensors compressed-tensors | Hugging Face, 91 descargas |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | MIT | safetensors | Hugging Face |
| DeepSeek-V4.1-Flash-MXFP4-Mixed-CT-AutoRound (receta Intel previa) | no disponible | no disponible | MIT | safetensors compressed-tensors | Hugging Face |

La comparación con alternativas de otros fabricantes de la misma categoría (modelos MoE de varios cientos de miles de millones de parámetros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 en los expertos introduce una degradación medible aunque pequeña: AIME26 baja de 99,67 % a 99,00 % y GPQA Diamond de 92,22 % a 91,62 %. En tareas de razonamiento de altísima precisión conviene validar contra el modelo original.
- El despliegue requiere un hook de compatibilidad específico (`sitecustomize.py`) y una versión concreta de vLLM (0.33.0); no es un artefacto plug-and-play en otros motores de inferencia.
- El offload de Engram a CPU exige unos 189 GiB de memoria host fijada, lo que condiciona la planificación de recursos del nodo.
- La validación oficial cubre solo texto y tool calling; las capacidades de visión del modelo base no se han verificado en esta exportación y se sirve con `--language-model-only`.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación en la documentación disponible; debe evaluarse en el dominio concreto de despliegue.
- La licencia MIT permite uso comercial, pero se hereda del modelo base y conviene revisar las condiciones del checkpoint original de DeepSeek por si imponen restricciones adicionales sobre los datos o el uso aceptable.
- El tamaño del repositorio (510,5 GB) y la necesidad de hardware B200 implican costes de almacenamiento y cómputo elevados; no es viable en entornos de desarrollo convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/DeepSeek-V4.1-Flash-1017-MXFP4-Mixed-CT-AutoRound
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Receta Intel previa: https://huggingface.co/intel-ai/DeepSeek-V4.1-Flash-MXFP4-Mixed-CT-AutoRound
- Paper de AutoRound: https://arxiv.org/abs/2309.05516
- Repositorio de AutoRound: https://github.com/intel/auto-round
- Revisión de AutoRound usada en la exportación: https://github.com/intel/auto-round/tree/cfd4f7338a855e8132d982e4657ef149e243e853
- Snapshot del modelo base usado: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/08c8657f02291e11b6f6b63e0e16014f8e748518
- Parche BMM de Intel para MXFP8: https://huggingface.co/intel-ai/Qwen3.8-Flash-Next-MXFP4-BF16Attn-MXFP8MTP-PLEMXFP8-CT-AutoRound/blob/b7f252e9bae7b6039566593b887d41c623052d1f/patches/v41-ct-mxfp8-is-bmm.patch
- EvalScope: https://github.com/modelscope/evalscope
- Runner de evaluación SWE-bench: https://github.com/intel/neural-compressor/blob/3abc49108350b4c440e9c043650c26bf97bf2ad7/benchmark/agent_benchmarks/run_swe_verified.sh
- Licencia: https://huggingface.co/intel-ai/DeepSeek-V4.1-Flash-1017-MXFP4-Mixed-CT-AutoRound/blob/main/LICENSE
