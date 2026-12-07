# MJPansa/Qwen4-35B-A3B-NVFP4-QAD

## Resumen

Qwen4-35B-A3B-NVFP4-QAD es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario MJPansa. Se trata de una cuantización de precisión mixta que combina expertos MoE en W4A4 NVFP4 (pesos y activaciones en 4 bits nativos) con proyecciones de atención en W8A8 MXFP8, refinada mediante destilación consciente de cuantización (QAD) para recuperar la pérdida de precisión del PTQ estándar. El objetivo es reducir drásticamente el footprint de inferencia manteniendo la calidad del modelo original en razonamiento, instrucciones y contexto largo.

El modelo base es un MoE de 35B parámetros totales con 3B activos por token, contexto nativo de 1M tokens y capacidad Texto/Imagen/Vídeo → Texto. La cuantización reduce el peso en disco a 40,99 GiB y el uso de VRAM en vLLM a unos 21,99 GiB, gracias a que la tabla PLE FP8 de 19 GiB se descarga a RAM del host por defecto. Esto permite ejecutarlo en una GPU consumer de 32 GB como la RTX 5090 con más de 400K de contexto.

Es relevante ahora porque demuestra que la cuantización W4A4 nativa en arquitecturas MoE dispersas puede ser viable en producción sin sacrificar de forma significativa el rendimiento en benchmarks de razonamiento y código, un punto históricamente problemático en cuantizaciones agresivas de modelos MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet (GDN) y Qwen Sparse Attention (QSA); clase `Qwen4MoeForConditionalGeneration` |
| Parametros totales | 56.017.955.475 (según safetensors); 35B declarados en el modelo base |
| Parametros activos | 3B (MoE, 256 expertos por capa, 40 capas) |
| Longitud de contexto | 1M tokens nativo (evaluado con `max_model_len=69.632` en vLLM) |
| Tipos de cuantizacion | W4A4 NVFP4 en expertos enrutados; W8A8 MXFP8 en atención; FP8 en KV cache y tablas PLE; formato `modelopt_mixed` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato ModelOpt `MIXED_PRECISION`, con `hf_quant_config.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa (30.720 proyecciones en total), de los cuales se activan 3B parámetros por token. Incorpora dos innovaciones de atención: Gated DeltaNet (GDN), una atención lineal con compuertas, y Qwen Sparse Attention (QSA), que reduce el coste computacional en contexto largo. El modelo es nativamente multimodal, aceptando texto, imagen y vídeo como entrada.

La cuantización se realizó en dos fases. Primero, un PTQ a W4A4 NVFP4 en los expertos y W8A8 MXFP8 en las proyecciones de atención, con escalado por bloques de 16 (E4M3 local + FP32 global). Después, se aplicó Quantization-Aware Distillation (QAD) contra el profesor de alta precisión para recuperar la deriva de logits introducida por el PTQ. El resultado se exportó en formato `MIXED_PRECISION` de NVIDIA Model Optimizer. No se dispone de información sobre el dataset de destilación ni sobre el proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking nativo (etiquetas think) y parser de razonamiento `qwen4`.
- Razonamiento matemático avanzado: GSM8K Platinum, MATH-500, AIME 2025 y GPQA Diamond evaluados con resultados altos.
- Generación de código: LiveCodeBench v6 con 77,35 en pass@1 sobre respuestas completas.
- Capacidades multimodales imagen-texto-a-texto verificadas en `/v1/chat/completions`; el modelo base acepta también vídeo.
- Tool calling nativo verificado con `--tool-call-parser qwen4 --enable-auto-tool-choice`.
- Soporte de contexto largo: 1M tokens nativo, con más de 400K en RTX 5090 según el autor.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático y científico asistido: el modelo mantiene 94,00 en MATH-500 y 85,35 en GPQA Diamond tras la cuantización, por lo que es adecuado para asistentes de investigación que necesitan cadenas de razonamiento largas con verificación.
- Generación de código en producción: con tool calling nativo y 77,35 en LiveCodeBench v6, puede integrarse en pipelines de CI/CD como agente que consulta repositorios, ejecuta tests y propone parches.
- Análisis de documentos largos con imágenes: el contexto de 1M tokens y la entrada multimodal permiten procesar informes extensos con figuras, tablas y capturas en una sola pasada.
- Atención al cliente multimodal: gestiona conversaciones multi-turno con contexto largo y puede recibir capturas de pantalla o fotos del producto para diagnosticar incidencias.
- Agentes autónomos multi-paso: el soporte de tool calling y reasoning parser permite construir agentes que planifican, invocan APIs y razonan sobre resultados intermedios dentro del mismo turno.
- Despliegue en hardware consumer: con 21,99 GiB de VRAM en vLLM cabe en una RTX 5090 de 32 GB, lo que habilita prototipado local de aplicaciones de razonamiento y visión sin clúster.
- Evaluación de calidad de cuantización: útil como referencia para investigadores que comparan PTQ frente a QAD en arquitecturas MoE, gracias a la tabla de fidelidad de destilación publicada.

## Benchmarks y rendimiento

Resultados del checkpoint cuantizado con thinking mode activado, según la model card:

| Categoria | Benchmark | Harness | Runs | Resultado |
|---|---|---|---|---|
| Instrucciones | IFEval (0-shot, prompt-level strict) | lm-eval | avg@3 | 81,08 |
| Instrucciones | IFEval (0-shot, inst-level strict) | lm-eval | avg@3 | 87,37 |
| Razonamiento y matemáticas | GSM8K Platinum (0-shot, strict-match) | lm-eval | avg@3 | 95,56 |
| Razonamiento y matemáticas | MATH-500 (0-shot, pass@1) | lighteval | avg@3 | 94,00 |
| Razonamiento y matemáticas | GPQA Diamond (0-shot, pass@1) | lighteval | avg@3 | 85,35 |
| Razonamiento y matemáticas | AIME 2025 (0-shot, pass@1) | lighteval | avg@8 | 91,67 |
| Código | LiveCodeBench v6 (Feb–May 2025, 175 probs) | lighteval | avg@3 | 77,35 |

El autor indica que GPQA Diamond recupera el 98,2% del BF16 de referencia (86,9%). En LiveCodeBench v6, el 77,35 corresponde a respuestas completas dentro del límite de 65K tokens; incluyendo respuestas truncadas el resultado global es 61,14%.

Fidelidad de destilación frente a PTQ de la misma precisión, sobre un conjunto de validación multi-dominio retenido:

| Checkpoint | KL Divergence | Top-1 Agreement | Top-5 Agreement | Teacher-Aligned NLL |
|---|---|---|---|---|
| PTQ misma precisión | 66,93e-3 | 91,82% | 99,52% | 0,6305 |
| NVFP4-QAD (este) | 61,18e-3 | 91,89% | 99,54% | 0,6223 |

No se han publicado resultados de benchmarks del modelo base BF16 completos en la información disponible, más allá de la referencia de GPQA Diamond (86,9%).

## Requisitos de hardware

- VRAM estimada en vLLM: 21,99 GiB, ya que la tabla PLE FP8 de 19 GiB se descarga a RAM del host por defecto.
- Peso en disco: 40,99 GiB.
- GPU recomendadas: RTX 5090 (32 GB) para despliegue local con más de 400K de contexto; A100 40/80 GB y H100 para producción con contexto completo de 1M.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB con la configuración por defecto. En GPUs de 24 GB requeriría ajustar la descarga de PLE y reducir contexto.
- Opciones de despliegue: vLLM con imagen `vllm/vllm-openai:qwen4`, flags `--quantization modelopt_mixed`, `--kv-cache-dtype fp8`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice`. No se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Cuantización | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-QAD | 35B (56B safetensors) | 3B | 1M | Apache-2.0 | W4A4 NVFP4 + W8A8 MXFP8 | Hugging Face, vLLM |
| Qwen4-35B-A3B (BF16) | 35B | 3B | 1M | Apache-2.0 | BF16 | Hugging Face |
| PTQ W4A4 NVFP4 equivalente | 35B | 3B | 1M | Apache-2.0 | W4A4 NVFP4 | No publicado como checkpoint independiente |

La comparación principal disponible es frente al modelo base BF16 y frente al PTQ de la misma precisión. Frente al BF16, el autor reporta una recuperación del 98,2% en GPQA Diamond. Frente al PTQ, la QAD mejora la KL divergence de 66,93e-3 a 61,18e-3 y el NLL alineado con el profesor de 0,6305 a 0,6223. No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: presente como en cualquier LLM; el modo thinking y el contexto largo pueden aumentar la confianza en respuestas incorrectas si no se valida la salida.
- La cuantización W4A4 puede introducir deriva de logits en cadenas de razonamiento muy largas, aunque la QAD la mitiga; el autor reconoce que el PTQ estándar degrada el rendimiento en MoE disperso.
- El límite de 65K tokens en las evaluaciones de LiveCodeBench hace que respuestas truncadas reduzcan el resultado global al 61,14%, lo que sugiere que en tareas de código muy extensas puede agotar el presupuesto de generación.
- Idiomas soportados no documentados en esta ficha; verificar en la model card del modelo base antes de desplegar en producción multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de las dependencias (ModelOpt, vLLM) para cumplimiento.
- Solo 2 descargas y 0 likes en el momento de la ficha: es un checkpoint reciente y poco validado por la comunidad, por lo que se recomienda reproducir los benchmarks antes de adoptarlo en producción.
- Requiere vLLM con soporte de `modelopt_mixed`; no se documenta compatibilidad con otros runtimes, lo que limita las opciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/MJPansa/Qwen4-35B-A3B-NVFP4-QAD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- lighteval: https://github.com/huggingface/lighteval
- Licencia Apache-2.0: https://huggingface.co/MJPansa/Qwen4-35B-A3B-NVFP4-QAD/blob/main/LICENSE
