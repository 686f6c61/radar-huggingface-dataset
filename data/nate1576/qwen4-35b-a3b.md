# nate1576/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en el repositorio de Hugging Face `nate1576/Qwen4-35B-A3B`, con licencia Apache 2.0. Segun la model card, se trata de un modelo de la familia Qwen4 con arquitectura de mezcla de expertos (MoE) dispersa: 35.000 millones de parametros totales con 3.000 millones activos, mas 20.000 millones de parametros en embeddings de n-gramas y 2.000 millones en un modulo de prediccion multi-token (MTP). El pipeline declarado en el Hub es `image-text-to-text`, lo que indica soporte de entrada de imagen y texto.

La relevancia tecnica del modelo reside en su arquitectura hibrida de atencion lineal (Gated DeltaNet) combinada con atencion dispersa (Qwen Sparse Attention), disenada para reducir la huella de cache KV y acelerar la inferencia en secuencias largas. La model card declara una ventana de contexto nativa de 1.048.576 tokens (1M). El modelo se presenta como orientado a cargas de trabajo agenticas de largo horizonte, codigo y flujos de trabajo profesionales.

Conviene senalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion 2026-12-15, y que el autor del repositorio (`nate1576`) no coincide con el organizador oficial de la familia Qwen. Los metadatos del Hub indican 56.823.261.843 parametros de pesos completos y un tamano de repositorio de 113,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con embeddings de n-gramas, Gated Residual y modulo MTP |
| Parametros totales | 35B en el LM (3B activados) + 20B de embeddings de n-gramas + 2B de MTP; 56.823.261.843 segun metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo emplea una disposicion de 40 capas con el patron `10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE))`, es decir, tres bloques de atencion lineal seguidos de un bloque de atencion dispersa, repetido diez veces. La dimension oculta es 2048. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, dimension de RoPE 64, y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128), con un presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimension intermedia 512. El Gated Residual tiene 4 ramas con rango de cuello de botella 256. El vocabulario y la salida LM son de 248.320 tokens (con padding). Los embeddings de n-gramas son 10.000.000 (bigramas y trigramas en la capa 2). El modulo MTP tiene 1 capa entrenada con multiples pasos.

La model card indica que el modelo paso por pre-entrenamiento y post-entrenamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Tampoco se especifican los datos del codificador de vision mas alla de que existe un vision encoder. La model card menciona una actualizacion del 2026/12/07 en la que se actualizo el modulo MTP para mejorar la velocidad de generacion sin cambiar los pesos principales.

## Capacidades

- Generacion de texto y razonamiento en modo causal.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con un vision encoder integrado.
- Capacidades de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun la model card.
- Capacidades agenticas de largo horizonte y tareas multi-paso sostenidas.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo, segun la model card.
- Compatibilidad con motores de servicio de produccion: vLLM, SGLang y TokenSpeed.
- Modulo MTP para decodificacion especulativa y aceleracion de generacion.
- No se detalla en la informacion disponible el soporte explicito de tool calling o function calling, ni de etiquetas think, ni de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.048.576 tokens, manteniendo el historial completo de la interaccion sin truncamiento.
- Agentes autonomos de largo horizonte: la arquitectura dispersa y el MTP reducen el coste por paso, lo que lo hace adecuado para tareas que requieren muchas iteraciones de planificacion y ejecucion, como las que la model card cita (Terminal Bench, APEX-Agents).
- Generacion de codigo en produccion: su soporte de codigo y su integracion con vLLM y SGLang permiten desplegarlo en pipelines de CI/CD para revision, generacion y refactorizacion de codigo con latencia controlada.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto, util para extraccion de informacion y resumen de informes.
- Desarrollo frontend y creativo asistido: la model card destaca rendimiento en frontend, 3D y videojuegos con herramientas profesionales, lo que lo hace util como asistente de generacion de interfaces y activos.
- Procesamiento de codigo base extenso: con 1M de contexto, puede indexar y razonar sobre repositorios completos o grandes volúmenes de documentacion tecnica en una sola pasada.
- Inferencia autoalojada de bajo coste: al activar solo 3B de parametros por token, es viable desplegarlo en infraestructura propia con GPUs de gama media-alta, reduciendo el coste frente a modelos densos de tamano equivalente.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y cita fuentes externas (Artificial Analysis, leaderboard de Mercor, benchmark propio Work360 y ChartoGraphy), pero no presenta los valores numericos en texto en la informacion disponible. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible en forma de tabla numerica.

Los benchmarks mencionados por nombre en la model card son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 35B de parametros en el LM mas 20B de embeddings de n-gramas y 2B de MTP, el peso total en precision completa ronda los 113,7 GB (tamano del repositorio), por lo que la inferencia en BF16 requiere multiples GPUs. Con cuantizacion a 8 bits o 4 bits el requisito se reduce sustancialmente, pero no se especifican formatos de cuantizacion soportados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repositorio, el despliegue en BF16 requiere GPUs de centro de datos (A100, H100 o equivalentes) en configuracion multi-GPU.
- Cabe en consumer GPU: no disponible. El tamano del repositorio (113,7 GB) supera la VRAM de cualquier GPU de consumo individual en precision completa.
- Opciones de despliegue: vLLM, SGLang, TokenSpeed y Hugging Face Transformers, segun la model card. No se menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible. La model card afirma mejoras de velocidad por el MTP y por la arquitectura de atencion lineal, pero no aporta cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numericos ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural, la model card menciona dentro de la misma familia Qwen4 a Qwen4-Max (modelo ultra-disperso para aplicaciones agenticas de largo horizonte) y a Qwen3.8-Flash-Next (generacion anterior de la arquitectura Qwen4), pero no se aportan tablas comparativas con parametros, contexto, rendimiento ni licencia de esos modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face (`nate1576/Qwen4-35B-A3B`) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el autor (`nate1576`) no coincide con el organizador oficial de Qwen; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en produccion.
- La model card no especifica los idiomas soportados, por lo que no se puede garantizar el rendimiento multilingue.
- No se detallan los datos de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos.
- Riesgo de alucinacion: no se aportan datos especificos; como modelo generativo de lenguaje, es susceptible de alucinar, especialmente en tareas de conocimiento factual.
- No se especifican los formatos de cuantizacion soportados ni los requisitos de hardware detallados, lo que dificulta planificar el despliegue.
- El tamano del repositorio (113,7 GB) y los 20B de parametros en embeddings de n-gramas implican un coste de memoria considerable en inferencia.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del autor del repositorio y la documentacion oficial de Qwen.
- La model card menciona una actualizacion del modulo MTP (2026/12/07) que afirma no afectar a la calidad de salida; no se aportan datos que lo verifiquen.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/nate1576/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
