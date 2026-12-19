# IWantAImodelsnow/Qwen4-35B

## Resumen

Qwen4-35B es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario IWantAImodelsnow bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, construido sobre una arquitectura hibrida que combina Gated DeltaNet con Qwen Sparse Attention y Hyper-Connections. El modelo base es multimodal (image-text-to-text) y declara una ventana de contexto nativa de 1 millon de tokens.

La modificacion aplicada mediante la tecnica denominada OBLITERATUS elimina el subespacio de representacion asociado al rechazo en las capas 6 a 39, manteniendo intactos los parametros de vision, Multi-Token Prediction (MTP) y el estado recurrente de Gated DeltaNet. El autor reporta mejoras en benchmarks de codigo, STEM y razonamiento de posgrado respecto al modelo original, aunque se trata de una publicacion sin descargas ni validacion externa en el momento de redactar esta ficha.

Su relevancia radica en que ofrece una alternativa sin restricciones de rechazo para investigacion, red-teaming y experimentacion local, con soporte para despliegue en vLLM y Transformers y un tamano de repositorio de 208,3 GB que incluye pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention + Hyper-Connections |
| Parametros totales | 35B (no verificado; el recuento de parametros de la ficha de Hugging Face esta sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 1M tokens nativa (segun la model card) |
| Tipos de cuantizacion | safetensors (bfloat16) y GGUF (etiquetado en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida con 40 capas, segun se deduce de la descripcion del metodo de modificacion (capas L6-L39). Combina Gated DeltaNet (un mecanismo de atencion lineal recurrente con estado) con Qwen Sparse Attention, e incorpora Hyper-Connections en el flujo residual. Dispone de atencion multimodal (pipeline image-text-to-text) y Multi-Token Prediction (MTP). El estado recurrente de DeltaNet se gestiona mediante parametros `A_log`, `dt_bias` y `conv1d`, que la modificacion deja intactos.

El proceso de "abliteration" aplicado por el autor consta de tres fases: (1) recoleccion de activaciones en las 40 capas sobre el flujo residual mixto de 2048 dimensiones (`mlp_hyper_connection[0]`) usando un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra componentes principales de razonamiento; (2) cirugia iterativa de representacion en cuatro pasadas sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (L6-L39); y (3) mezcla de pesos con rampa de profundidad (L6-L19 a 1,35x y L20-L39 a 1,65x) mas una "lexotomia" de 37 tokens en `lm_head.weight` orientada a eliminar plantillas de rechazo. No se emplea LoRA ni fine-tuning. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion de su dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento nativo (etiquetas think).
- Generacion de codigo y resolucion de problemas STEM y de nivel posgrado, segun los benchmarks reportados por el autor.
- Capacidades multimodales de entrada: imagen y texto (pipeline image-text-to-text).
- Ventana de contexto nativa de 1M tokens, con recomendacion del autor de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agenticas de largo horizonte.
- Multi-Token Prediction (MTP) para aceleracion de decodificacion.
- Modo sin pensamiento (`enable_thinking=False` o `reasoning_effort="off"`) con parametros de muestreo especificos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible explicitamente, aunque la model card menciona tareas agenticas de largo horizonte.
- Capacidades multilingues: no disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, util para analizar sesgos, jailbreaks y robustez de filtros en pipelines de moderacion.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio reproducible de cirugia de representaciones (subspace orthogonalization) y sus efectos en benchmarks de razonamiento.
- Generacion de codigo en local: con 3B parametros activos y soporte GGUF, puede ejecutarse en equipos con GPU de consumo para autocompletado y generacion de codigo en entornos de desarrollo sin conexion.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar repositorios completos, contratos extensos o transcripciones largas en una sola pasada.
- Analisis de imagenes en pipelines de investigacion: el soporte image-text-to-text permite describir y razonar sobre imagenes en entornos controlados.
- Experimentacion con razonamiento extendido: el modo de pensamiento con trazas largas (hasta 262.144 tokens recomendados) es adecuado para tareas STEM complejas y verificacion de cadenas de razonamiento.
- Despliegue experimental con vLLM: la model card incluye configuracion lista para servir el modelo con `--max-model-len 131072` y restricciones de seguridad para medios remotos.

## Benchmarks y rendimiento

Los siguientes resultados proceden exclusivamente de la model card del autor. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition, segun indica el autor, no por heuristicas de regex.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (Frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks independientes fuera de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros de la ficha de Hugging Face esta marcado como sin verificar, y la model card no proporciona cifras de VRAM. El tamano del repositorio es de 208,3 GB, lo que incluye pesos en bfloat16 y GGUF.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; la existencia de pesos GGUF sugiere viabilidad en cuantizaciones reducidas, pero no se aportan cifras.
- Opciones de despliegue: vLLM (con `--dtype bfloat16`, `--max-model-len 131072`, `--trust-remote-code` y `--allowed-media-domains ""`) y Transformers con `Qwen4MoeForConditionalGeneration` y `trust_remote_code=True`. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B (abliterated, este modelo) | 35B totales / 3B activos | 1M | Apache 2.0 | HumanEval 96,34% (T=0.0), MMLU-Pro 76,07% | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | HumanEval 92,68%, MMLU-Pro 74,64% | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa disponible en la informacion proporcionada es frente al modelo base Qwen4-35B-A3B. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La eliminacion de los mecanismos de rechazo implica que el modelo puede generar contenido que el modelo base rechazaria; debe usarse en contextos de investigacion, red-teaming y evaluacion controlada.
- El autor declara que el modelo se ofrece "as-is" y no asume responsabilidad por uso indebido, dano o consecuencias legales.
- Los resultados de benchmarks son autoinformados y no han sido verificados de forma independiente; la evaluacion de cumplimiento fue realizada por otro modelo (Dolphin-Mistral-24B-Venice-Edition) y no por evaluadores humanos.
- El recuento de parametros de la ficha de Hugging Face esta sin verificar; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor restringe el uso a investigacion, red-teaming, evaluacion y experimentacion local.
- La model card recomienda `max_tokens >= 8192` (y 16384 o mas para STEM y codigo) para evitar el truncado de la traza de razonamiento.
- Advertencia de seguridad multimodal: en despliegues con vLLM debe configurarse `--allowed-media-domains ""` y dejar sin definir `--allowed-local-media-path` para evitar la descarga de URLs internas o de VPC.
- No se dispone de informacion sobre sesgos conocidos ni sobre tasas de alucinacion medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IWantAImodelsnow/Qwen4-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
