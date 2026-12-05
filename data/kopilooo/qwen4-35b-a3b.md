# KopilOOO/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo el identificador KopilOOO/Qwen4-35B-A3B en Hugging Face. Segun la model card, se corresponde con la serie abierta Qwen4 y emplea una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), ademas de un esquema de mezcla de expertos (MoE) y embeddings de n-gramas. El modelo declara 35.000 millones de parametros con 3.000 millones activos, mas 20.000 millones en embeddings de n-gramas y 2.000 millones en un modulo MTP (multi-token prediction).

La propuesta principal es la eficiencia en inferencia sobre secuencias muy largas: la ventana de contexto nativa alcanza 1.048.576 tokens, con una huella de cache reducida gracias a la atencion lineal. El modelo esta orientado a tareas agenticas de largo horizonte, generacion de codigo para entregables visuales y flujos de trabajo profesionales, y se distribuye con licencia Apache 2.0.

El repositorio ocupa 113,7 GB y el recuento real de parametros en safetensors es de 56.823.261.843, cifra que incluye los embeddings de n-gramas y el modulo MTP ademas del cuerpo de 35B. La model card no incluye la tabla de benchmarks en texto, solo una imagen referenciada, por lo que los resultados numericos no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con embeddings de n-gramas y MTP |
| Parametros totales | 56.823.261.843 (safetensors, incluye 35B del LM + 20B de n-gram embedding + 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido, sobre 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La dimension oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding). Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. Incluye ademas un residual con compuerta de 4 ramas y rango de cuello de botella 256.

La innovacion destacada es la incorporacion de 10 millones de embeddings de bigramas y trigramas en la capa 2, que mejoran la calidad sin coste adicional de computo ni memoria de acelerador, junto con un modulo MTP de una capa entrenado con multiples pasos. El entrenamiento consta de fases de pre-entrenamiento y post-entrenamiento; la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El pipeline declarado es image-text-to-text, lo que implica la presencia de un codificador de vision, aunque sus especificaciones no se detallan.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, con ventana nativa de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision integrado.
- Generacion de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas multi-paso orientadas a flujos de trabajo profesionales y entregables sostenidos en el tiempo.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo, segun la model card.
- Compatibilidad con motores de servicio de produccion: vLLM, SGLang, TokenSpeed y transformers.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Analisis de repositorios completos: con un millon de tokens de contexto, el modelo puede ingerir bases de codigo enteras y responder preguntas de arquitectura o refactorizacion sin trocear el contenido.
- Desarrollo frontend asistido: generacion de componentes y maquetas a partir de capturas o disenos de imagen, aprovechando el codificador de vision y el pipeline image-text-to-text.
- Agentes de automatizacion de oficina: ejecucion de tareas multi-paso sobre documentos largos (informes, contratos) donde el coste por token y la ventana extendida son determinantes.
- Modelado 3D y prototipado de videojuegos: generacion de scripts y assets descritos en la model card como caso de uso prioritario para herramientas profesionales.
- Asistentes de investigacion documental: resumen y extraccion de relaciones sobre corpus de cientos de miles de tokens en una sola pasada, gracias a la atencion lineal y a la cache reducida.
- Despliegue self-hosted en produccion: al activar solo 3B parametros, encaja en infraestructuras con GPUs de gama alta mediante vLLM o SGLang, con throughput superior al de un modelo denso de 35B.
- Procesamiento multimodal por lotes: clasificacion y descripcion de imagenes combinadas con texto en pipelines de documentacion tecnica.

## Benchmarks y rendimiento

La model card referencia una imagen con resultados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan incluidos en la informacion proporcionada.

No se han publicado resultados de benchmarks en texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el repositorio completo pesa 113,7 GB en safetensors; con cuantizacion a 8 bits el peso del LM de 35B rondaria los 35-40 GB, y a 4 bits los 18-22 GB, sin contar los embeddings de n-gramas ni el codificador de vision.
- GPUs recomendadas: no especificadas por el autor. Por tamano, un despliegue en precision completa requiere multiples A100/H100 de 80 GB; con cuantizacion podria caber en una H100 o A100 unica.
- GPU de consumo: no confirmado. Un modelo MoE con 3B activos es candidato a ejecutarse en RTX 4090 (24 GB) con cuantizacion agresiva, pero la model card no lo valida y el peso total de 56.823 millones de parametros complica el ajuste.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card afirma mejoras de eficiencia en secuencias largas y menor huella de cache, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formatos |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (con n-gram y MTP) | 3B | 1.048.576 | Apache 2.0 | safetensors |
| Qwen3-30B-A3B (generacion anterior) | ~30B | ~3B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona Qwen3.8-Flash-Next y Qwen4-Max como referencias de la familia, pero no aporta especificaciones comparables de parametros, contexto ni rendimiento. Los datos de la fila de Qwen3-30B-A3B no provienen de la informacion proporcionada y deben verificarse en su propia ficha.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, comportamiento multilingue ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado: no se publican resultados de benchmarks de fidelidad ni de tasas de error en texto.
- La ventana de 1.048.576 tokens es nativa, pero el rendimiento efectivo en el extremo de la ventana no esta documentado con cifras.
- El recuento real de parametros (56,8B) triplica la cifra nominal de 35B por los embeddings de n-gramas y el MTP; esto afecta al calculo de memoria y al almacenamiento, y puede confundir en el dimensionamiento de infraestructura.
- El identificador del repositorio (KopilOOO) no coincide con una organizacion oficial de Qwen; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- No hay informacion sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni sobre soporte en llama.cpp u Ollama.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan terminos adicionales de la familia Qwen ni condiciones de atribucion mas alla de la licencia.
- El repositorio registra 0 descargas y 0 likes, sin historial de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/KopilOOO/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Receta de vLLM: https://vllm.ai/
- SGLang: https://www.sglang.io/
- Artificial Analysis (fuente de benchmarks citada): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
