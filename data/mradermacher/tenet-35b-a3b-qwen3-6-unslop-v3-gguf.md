# mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-GGUF

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3 es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.505.251.456 parametros totales, desarrollado por mr-andrey-isachenko y publicado en Hugging Face bajo licencia Apache 2.0. Esta ficha concreta corresponde a la cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y otros runners compatibles con GGUF. El modelo parte de una base Qwen3.6 y ha sido ajustado con tecnicas de RL (GRPO) sobre datasets propios orientados a uso agentico, tool-use, generacion de codigo y conversacion.

La relevancia de esta publicacion radica en su enfoque practico: incluye cuantizaciones estaticas en varios niveles (desde Q2_K hasta Q8_0, ademas de IQ4_XS), un suplemento multimodal mmproj en Q8_0 y f16, y soporte declarado para decodificacion especulativa mediante MTP (multi-token prediction). La nomenclatura "A3B" sugiere 3.000 millones de parametros activos por token, aunque el dato exacto de parametros activos no se detalla en la informacion disponible.

El modelo se distribuye con un repositorio de 244,4 GB que incluye pesos en safetensors ademas de los ficheros GGUF. Los idiomas declarados en la model card son ingles, chino y ruso, aunque la metadata de Hugging Face solo lista ingles. La ficha del cuantizador incluye etiquetas que apuntan a integracion con vLLM, OpenRouter, fp8 y endpoints compatibles, lo que indica que el autor original preve su despliegue en infraestructura de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3.6; detalles exactos de capas y atencion no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3B segun la nomenclatura A3B; cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh, ru (segun model card); la metadata de HF solo lista en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (original) y GGUF (cuantizado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts (MoE) derivado de Qwen3.6, con 35.505 millones de parametros totales y una nomenclatura "A3B" que indica aproximadamente 3.000 millones de parametros activos por token. No se dispone de informacion detallada sobre el numero de expertos, el numero de capas, el mecanismo de atencion ni la dimension del estado oculto. El modelo incorpora MTP (multi-token prediction), una tecnica que permite decodificacion especulativa para acelerar la generacion.

El entrenamiento incluye una fase de RL con GRPO (Group Relative Policy Optimization) sobre tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Estos nombres sugieren un enfoque en contraste y anclaje de respuestas, evaluacion tipo arena y refuerzo sobre tareas de SQL e incidentes. No se especifica el volumen de tokens de preentrenamiento, la composicion del corpus ni si hubo fases de SFT o DPO previas al RL. La etiqueta "unslop" sugiere un ajuste orientado a reducir respuestas genericas o redundantes, aunque no se detalla la metodologia.

## Capacidades

- Generacion de texto conversacional multi-turno, con etiquetas think para razonamiento explicito segun los tags del modelo.
- Razonamiento agentico y multi-step reasoning, con soporte declarado para tool calling y function calling.
- Generacion de codigo y tareas de programacion, reforzado mediante GRPO sobre datasets especificos.
- Capacidades multimodales: el repositorio incluye suplementos mmproj (Q8_0 y f16), lo que indica soporte de vision, aunque no se detalla la resolucion ni el tipo de entradas admitidas.
- Decodificacion especulativa mediante MTP, que puede acelerar la inferencia en runners compatibles.
- Multilingue: ingles, chino y ruso declarados en la model card.
- Compatibilidad con vLLM, OpenRouter y endpoints compatibles, segun los tags del modelo.
- Capacidad de ejecucion en fp8, segun los tags del autor original.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio y tool calling para consultar sistemas internos, apropiado por su ajuste conversacional y su soporte de function calling.
- Generacion de codigo en produccion: su entrenamiento con GRPO sobre datasets de codigo y SQL lo hace adecuado para pipelines de CI/CD, generacion de tests y refactorizacion asistida, integrable via vLLM u OpenRouter.
- Agentes autonomos con multi-step reasoning: la combinacion de tool-use, etiquetas think y decodificacion especulativa permite construir agentes que planifican y ejecutan tareas con latencia reducida.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en diagnostico de incidentes y generacion de consultas SQL, util para equipos de SRE y data engineering.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (21,8 GB) y Q4_K_S (20,5 GB) permiten ejecutar el modelo en GPUs consumer de 24 GB como la RTX 4090 mediante llama.cpp u Ollama.
- Procesamiento multimodal local: con el suplemento mmproj, el modelo puede abordar tareas de vision-lenguaje en entornos sin conectividad, como analisis de documentos o imagenes en estaciones de trabajo.
- Evaluacion comparativa y benchmarking: el dataset Tenet-Unslop-Arena-Bench sugiere que el modelo esta pensado para evaluaciones tipo arena, util para investigadores que comparan respuestas entre modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~13,3 GB; Q3_K_S ~15,6 GB; Q3_K_M ~17,3 GB; Q3_K_L ~18,7 GB; IQ4_XS ~19,5 GB; Q4_K_S ~20,5 GB; Q4_K_M ~21,8 GB; Q5_K_S ~24,7 GB; Q5_K_M ~25,4 GB; Q6_K ~29,3 GB; Q8_0 ~37,9 GB. Anadir ~0,7-1,0 GB si se usa el suplemento mmproj.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q4_K_S; A100 40 GB o H100 para Q6_K y Q8_0; multiples GPUs consumer para cuantizaciones altas.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 (24 GB) o RTX 4080 (16 GB) con cuantizaciones Q3 o inferiores; en GPUs de 12 GB solo con Q2_K y posiblemente offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners GGUF; vLLM para pesos safetensors o fp8; endpoints compatibles con OpenRouter.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa via MTP puede reducir la latencia en runners que la soporten, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 | 35,5B | ~3B (A3B) | no disponible | Apache 2.0 | safetensors, GGUF |
| Qwen3-30B-A3B | ~30B | ~3B | 128K (segun Qwen3) | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | ~15,7B | ~2,4B | 32K | MIT (codigo) / modelo con restricciones | safetensors, GGUF |

La comparativa con Qwen3-30B-A3B es la mas directa por tamano y arquitectura MoE con ~3B activos. Mixtral 8x7B es una referencia clasica de MoE abierto con mas parametros activos. DeepSeek-V2-Lite ofrece un perfil mas pequeno. No se dispone de datos de rendimiento del modelo evaluado para comparar en benchmarks.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos comparables no esta verificado.
- Los sesgos conocidos no estan documentados; al derivar de Qwen3.6 y entrenarse con datasets propios, puede heredar sesgos del modelo base y de los datos de RL.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la falta de evaluaciones publicas de fidelidad.
- La longitud de contexto no esta especificada, lo que impide garantizar conversaciones o documentos largos.
- El soporte multilingue declarado (en, zh, ru) es limitado; el castellano no figura entre los idiomas soportados, por lo que su rendimiento en espanol puede ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6 puede tener condiciones adicionales que conviene revisar antes de desplegar en produccion.
- El modelo incluye etiquetas think para razonamiento; en produccion conviene filtrar o gestionar su salida para evitar exposicion de cadenas de razonamiento internas.
- El repositorio GGUF tiene 244,4 GB, lo que requiere espacio en disco considerable si se descargan varias cuantizaciones.
- La metadata de idiomas de Hugging Face solo lista ingles, en contradiccion con la model card; conviene validar el comportamiento multilingue antes de usarlo en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-35B-A3B-Qwen3.6-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
