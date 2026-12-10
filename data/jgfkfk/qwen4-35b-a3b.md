# jgfkfk/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario `jgfkfk` en Hugging Face, construido sobre la arquitectura Qwen4 de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, a los que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP). El repositorio declara 56.823.261.843 parametros reales en los tensores safetensors, lo que refleja la suma del modelo base, los embeddings n-gram y el MTP.

El modelo resuelve el problema de la inferencia eficiente en contextos largos y cargas agenticas sostenidas. Su arquitectura hibrida combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Incorpora ademas un encoder de vision, por lo que acepta entradas image-text-to-text.

Es relevante ahora porque representa la generacion Qwen4 orientada a despliegue local y autoalojado, con licencia Apache 2.0 y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. No obstante, el repositorio es de un tercero (`jgfkfk`), no del equipo oficial de Qwen, y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 35B en el modelo de lenguaje (3B activos) + 20B en embeddings n-gram + 2B en MTP; 56.823.261.843 en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La dimension oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding). Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. Incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (bigramas y trigramas, 10 millones de entradas) se aplican en la capa 2 y mejoran la calidad sin coste adicional de computo ni memoria de acelerador. El modulo MTP consta de 1 capa entrenada con multiples pasos y se actualizo el 2026/12/07 para mejorar la velocidad de generacion sin alterar los pesos principales. El modelo paso por preentrenamiento y postentrenamiento; la model card no detalla el volumen de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con encoder de vision integrado.
- Capacidades agenticas de horizonte largo: la model card destaca el rendimiento en tareas sostenidas de entrega a lo largo de multiples interacciones.
- Codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso en todos los niveles de esfuerzo, con niveles claramente separados.
- Prediccion multi-token (MTP) para acelerar la generacion.
- Compatibilidad con motores de servicio de produccion (vLLM, SGLang, TokenSpeed) y con la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque la model card menciona herramientas integradas en la API oficial.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir bases de codigo enteras y responder preguntas de arquitectura o refactorizacion sin trocear el codigo.
- Agentes de flujo de trabajo prolongado: tareas que requieren decenas de pasos con estado persistente se benefician del contexto nativo largo y de la reduccion de rondas de interaccion descrita en la model card.
- Desarrollo frontend asistido: generacion de componentes y maquetacion a partir de capturas o mockups, gracias al encoder de vision y a las capacidades de codigo visual.
- Modelado 3D y desarrollo de videojuegos: el modelo declara mejoras en entregables creativos con software profesional, adecuado para generar scripts y configuraciones de herramientas.
- Procesamiento de documentos extensos con imagenes: informes, contratos o manuales escaneados, combinando OCR visual y razonamiento sobre el texto completo en una sola ventana.
- Despliegue autoalojado en produccion: con solo 3B parametros activos y cuantizacion (no documentada), es candidato para servir en infraestructura propia con vLLM o SGLang reduciendo coste por token frente a modelos densos de tamano similar.
- Asistente de investigacion multimodal: extraccion de conclusiones de papers con figuras y tablas, manteniendo el contexto de multiples documentos a la vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen con resultados (`score.png`) que referencia Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero los valores numericos no estan accesibles en el texto proporcionado y no deben inferirse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia, 56.823 millones de parametros en safetensors implican unos 113,7 GB en precision de 16 bits; con cuantizacion a 8 bits rondaria los 57 GB y a 4 bits unos 28-30 GB, aunque el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: para pesos completos en FP16/BF16 se requiere un nodo multi-GPU (varias A100 80 GB o H100 80 GB). Con cuantizacion agresiva podria caber en una unica GPU de 48-80 GB.
- GPU de consumo: no confirmado. Solo 3B parametros activos reducen el coste de computo por token, pero la memoria total de pesos sigue siendo elevada; una RTX 4090 de 24 GB probablemente no aloja el modelo completo sin cuantizacion muy agresiva no documentada.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed; la model card recomienda SGLang, vLLM y TokenSpeed para produccion y alta concurrencia.
- Latencia y throughput: no disponibles. La model card afirma mejoras de velocidad por la actualizacion del MTP y por la reduccion de la cache KV, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face (repo de tercero) |
| Alternativas de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos MoE de ~30-40B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; la model card menciona Qwen3.8-Flash-Next y Qwen4-Max como referencias de la misma familia, pero sin especificaciones detalladas.

## Limitaciones y advertencias

- El repositorio pertenece al usuario `jgfkfk`, no a la organizacion oficial de Qwen; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion externa.
- No se documentan los idiomas soportados; el rendimiento multilingue es desconocido, incluido el castellano.
- No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF/DPO, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad factual en este repositorio.
- Los benchmarks citados en la model card no estan accesibles como numeros; no deben citarse valores sin consultar la fuente original.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un espejo de tercero la responsabilidad sobre los pesos recae en quien los despliega.
- El contexto de 1M tokens exige planificacion de memoria: aunque la atencion dispersa reduce la cache KV, el coste de prefill en secuencias muy largas sigue siendo significativo.
- No hay informacion sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/jgfkfk/Qwen4-35B-A3B
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
