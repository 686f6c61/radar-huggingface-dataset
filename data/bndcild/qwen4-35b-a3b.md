# Bndcild/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Segun la model card, combina una arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), lo que le permite operar con una ventana de contexto nativa de 1.048.576 tokens y un coste de cache reducido.

El modelo cuenta con 35.000 millones de parametros totales, de los cuales solo 3.000 millones se activan por token, a los que se suman 20.000 millones de parametros en un modulo de embeddings de n-gramas y 2.000 millones en un modulo de Multi-Token Prediction (MTP). Esta esparsidad extrema esta disenada para despliegues locales y autoalojados con alta eficiencia de inferencia.

Su relevancia actual radica en que la serie abierta Qwen4 traslada las tecnicas de la arquitectura Qwen4 (usada en el modelo insignia Qwen4-Max) a un modelo abierto bajo licencia Apache 2.0, con enfasis en tareas agenticas de largo horizonte, programacion de entregables visuales y eficiencia de tokens. Nota: la ficha se elabora a partir de la informacion disponible en el repositorio de Hugging Face y la model card; el modelo aparece publicado por el usuario Bndcild.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con embeddings de n-gramas y MTP |
| Parametros totales | 35B en el LM (3B activados) + 20B en embeddings de n-gramas + 2B en MTP; 56.823.261.843 en metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con un patron de layout de 10 repeticiones de (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256, dimension de RoPE de 64 y un indexador MQA (4 cabezas de query y 1 de key compartida, dimension 128) con un presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido. Incluye un Gated Residual de 4 ramas con rango de cuello de botella 256, embeddings de n-gramas (bigramas/trigramas en la capa 2) con 10.000.000 de entradas, y una capa MTP entrenada con multiples pasos para acelerar la generacion. La dimension oculta es 2048 y el vocabulario de tokens es 248.320 (con padding).

El modelo se entrena en dos fases (pre-entrenamiento y post-entrenamiento). La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, ni confirma el uso de RLHF o DPO. Como innovaciones destacables, la arquitectura hibrida de atencion lineal y dispersa reduce el footprint de cache y acelera la inferencia en secuencias largas, mientras que los embeddings de n-gramas mejoran la calidad sin coste computacional adicional. El modulo MTP se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin cambios en los pesos principales.

## Capacidades

- Generacion de texto y razonamiento en tareas de conocimiento general.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, con vision encoder).
- Programacion y desarrollo de entregables visuales: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte con razonamiento multi-paso y ejecucion sostenida de tareas.
- Soporte de tool calling y function calling (integrado en el servicio Qwen Cloud con herramientas oficiales).
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo.
- Modo de razonamiento con etiquetas think (mencionado en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refinar componentes de interfaz de usuario en ciclos iterativos, aprovechando su contexto de 1M de tokens para mantener el estado completo de un proyecto y su capacidad de programacion de entregables visuales.
- Automatizacion de flujos de trabajo agenticos: con soporte de tool calling y razonamiento multi-paso, puede encadenar llamadas a herramientas en tareas de conocimiento de largo horizonte (analisis, redaccion, revision) con menos rondas de interaccion.
- Analisis de documentos extensos con imagenes: su ventana nativa de 1.048.576 tokens y su encoder de vision permiten procesar informes, manuales o contratos con graficos y tablas en una sola pasada.
- Asistencia a la programacion en pipelines de CI/CD: integrado via vLLM o SGLang, puede revisar pull requests, generar pruebas y corregir codigo con latencia reducida gracias a la activacion de solo 3B parametros.
- Prototipado de videojuegos y modelado 3D: la model card destaca su rendimiento en desarrollo de juegos y modelado 3D con software profesional, util para generar scripts y assets en fases de prototipado.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y coste de inferencia bajo por token activado, desplegable en infraestructura propia.
- Servicio de inferencia gestionada: mediante Qwen Cloud (modelo `qwen4-35b-a3b`) para equipos que quieren evitar el mantenimiento de infraestructura.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en el texto proporcionado.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35B parametros totales y 3B activos, el peso completo en safetensors ocupa 113,7 GB en el repositorio, por lo que la inferencia en precision completa requiere multiples GPU. Con cuantizacion (no especificada) el requisito se reduce, pero no se dispone de cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card recomienda motores de servicio como SGLang, vLLM y TokenSpeed para cargas de produccion.
- Cabe en GPU consumer: no disponible; el tamano del repositorio (113,7 GB) sugiere que no cabe en una unica GPU consumer en precision completa.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed; la model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram +2B MTP) | 1.048.576 tokens | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen (insignia de la serie) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen |

La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como el modelo que introdujo la arquitectura Qwen4 en la comunidad, pero no proporciona sus especificaciones completas. No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo generativo, presenta el riesgo habitual y requiere validacion en produccion.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto nativo es de 1.048.576 tokens, pero no se detalla el rendimiento efectivo en el limite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio esta publicado por el usuario Bndcild, no por la organizacion oficial Qwen, por lo que conviene verificar la procedencia y autenticidad de los pesos antes de un uso en produccion.
- El repositorio tiene 0 descargas y 0 likes, y el autor no es la organizacion oficial, lo que supone un caveat importante sobre su fiabilidad.
- Los resultados de benchmarks solo aparecen como imagen sin valores numericos en el texto, lo que impide una evaluacion cuantitativa directa.
- La cuantizacion y los formatos alternativos (GGUF, etc.) no estan documentados.
- El modulo MTP se actualizo tras la publicacion inicial; la model card afirma que la calidad de salida no se ve afectada, pero no se aportan mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/Bndcild/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- SGLang Cookbook Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX Agents Leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
