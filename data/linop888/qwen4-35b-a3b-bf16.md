# LinOP888/Qwen4-35B-A3B-BF16

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de arquitectura Mixture of Experts (MoE) desarrollado dentro de la familia Qwen4. Segun la model card, combina 35.000 millones de parametros totales con solo 3.000 millones activos por token, a los que se suman unos 20.000 millones de parametros de embeddings n-gram y 2.000 millones correspondientes al modulo de Multi-Token Prediction (MTP). La arquitectura hibrida alterna capas de atencion lineal (Gated DeltaNet) con capas de atencion dispersa (Qwen Sparse Attention), lo que reduce el coste de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens.

El modelo esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo y tareas profesionales que requieren muchas interacciones encadenadas. Su interes actual radica en que lleva a un modelo abierto de tamano medio (35B totales, 3B activos) tecnicas propias de modelos frontera: atencion hibrida, embeddings n-gram, MTP para decodificacion especulativa y un presupuesto de atencion dispersa de 2.048 tokens. La licencia Apache 2.0 facilita su uso comercial y su despliegue autoalojado.

El repositorio analizado, `LinOP888/Qwen4-35B-A3B-BF16`, es una copia comunitaria en formato Transformers (safetensors, BF16) con 113,7 GB de tamano y 56.823.261.843 parametros registrados en los metadatos del Hub. No presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), MoE, embeddings n-gram y modulo MTP; incluye codificador de vision |
| Parametros totales | 35B en el LM (3B activos) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 parametros registrados en los metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos publicados estan en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado como 10 bloques de `3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)`. La dimension oculta es 2048, con un vocabulario de 248.320 tokens (padded) tanto en entrada como en salida. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas de query y 2 de KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimension 128); el presupuesto de atencion es de 512 bloques o 2.048 tokens. El bloque MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. Ademas incorpora un Gated Residual de 4 ramas con rango de cuello de botella 256 y un modulo MTP de 1 capa entrenado con multi-steps.

Los embeddings n-gram (10.000.000 de bigramas y trigramas insertados en la capa 2) mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador, segun la model card. La combinacion de atencion lineal y dispersa reduce drasticamente la huella de cache KV en secuencias largas. El modelo se distribuye tras preentrenamiento y postentrenamiento; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Una actualizacion del 7 de diciembre de 2026 modifico el modulo MTP para acelerar la generacion sin alterar los pesos principales.

## Capacidades

- Generacion de texto y razonamiento en contextos muy largos (hasta 1.048.576 tokens).
- Comprension de imagenes y texto (pipeline `image-text-to-text`) mediante codificador de vision.
- Generacion de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion de tareas multi-paso sostenidas en el tiempo.
- Soporte de tool calling y function calling a traves de frameworks de servicio (vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo (segun la model card).
- Decodificacion especulativa mediante el modulo MTP integrado.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: la ventana nativa de 1.048.576 tokens permite mantener historiales de conversacion muy extensos y documentacion de producto en el mismo contexto sin truncar, con un coste de cache KV reducido gracias a la atencion lineal.
- Agentes autonomos de largo horizonte: el modelo esta disenado para tareas que requieren decenas de pasos encadenados (investigacion, gestion de incidencias, automatizacion de flujos), donde la eficiencia de tokens y el soporte de tool calling reducen el numero de rondas necesarias.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD y asistentes de IDE mediante vLLM o SGLang, aprovechando el soporte de function calling para invocar herramientas de build, test y despliegue.
- Desarrollo frontend y de videojuegos asistido: la model card destaca mejoras en entregables visuales y creativos, por lo que encaja en flujos donde se generan componentes de interfaz, scripts de motor o assets descritos en texto.
- Analisis de documentos extensos con imagenes: al combinar codificador de vision y contexto de un millon de tokens, es adecuado para revisar informes, contratos o documentacion tecnica con figuras y tablas.
- Procesamiento batch de alto rendimiento: con solo 3B parametros activos por token y decodificacion especulativa via MTP, resulta viable para servir muchas peticiones concurrentes en un solo nodo con SGLang o vLLM.
- Asistente de conocimiento profesional: la model card menciona el benchmark interno Work360 orientado a flujos industriales y profesionales, lo que sugiere uso en tareas de conocimiento especializado con verificacion humana.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numericos no estan disponibles en la informacion proporcionada. Los benchmarks mencionados son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis); APEX-Agents v1.1 (leaderboard de Mercor); Work360 (benchmark interno); y ChartoGraphy (con `min_pixels` fijado a 4096x32x32).

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB solo para pesos (tamano del repo), por lo que requiere al menos 2 GPU de 80 GB (A100/H100) o 4 GPU de 48 GB para cargar el modelo completo.
- En cuantizacion de 8 bits o 4 bits la huella de pesos se reduciria teoricamente a unos 57 GB o 28 GB respectivamente, aunque la informacion proporcionada no incluye checkpoints cuantizados oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para despliegue en BF16; configuraciones multi-GPU con tensor parallelism.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16 sin cuantizacion agresiva y offloading, no documentada en la informacion disponible.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed; la model card recomienda SGLang, vLLM y TokenSpeed para produccion y alto throughput.
- Latencia y throughput estimados: no disponibles. La model card advierte que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Atencion hibrida lineal + dispersa, vision, MTP |
| Qwen4-Max | No disponible | No disponible | No disponible | Modelo insignia ultra-disperso de la serie Qwen4, orientado a agentes de largo horizonte |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Modelo previo de la familia citado en la model card |

No se dispone de datos numericos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los datos citados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; como todo modelo entrenado con datos web, es previsible que herede sesgos, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas agenticas de largo horizonte conviene anadir verificacion y limites de pasos.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el contexto maximo nativo es de 1.048.576 tokens, pero el rendimiento mas alla de ese limite no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se han documentado restricciones adicionales.
- El repositorio `LinOP888/Qwen4-35B-A3B-BF16` es una copia comunitaria con 0 descargas y 0 likes; conviene verificar la integridad de los pesos frente al repositorio oficial antes de usarlo en produccion.
- La model card advierte de que la eficiencia de inferencia varia mucho entre frameworks; usar versiones desactualizadas de vLLM, SGLang o TokenSpeed puede degradar el rendimiento.
- El modulo MTP se actualizo el 7 de diciembre de 2026; mezclar versiones antiguas del MTP con los pesos nuevos puede afectar a la velocidad de generacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LinOP888/Qwen4-35B-A3B-BF16
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la informacion proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
