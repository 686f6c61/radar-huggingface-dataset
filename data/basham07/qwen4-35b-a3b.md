# basham07/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo el identificador `basham07/Qwen4-35B-A3B` en Hugging Face, con licencia Apache 2.0. Segun la model card, se presenta como parte de la serie abierta Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. Combina un encoder de vision con un transformer de mezcla de expertos (MoE) muy disperso: 35B de parametros del lenguaje con solo 3B activados, mas 20B de embeddings n-gram y 2B de MTP, lo que arroja los 56.823.261.843 parametros totales registrados en los safetensors del repositorio.

La innovacion central es la arquitectura hibrida de atencion: intercala capas de atencion lineal (Gated DeltaNet) con capas de atencion dispersa (Qwen Sparse Attention) en un patron de 10 bloques de 4 capas, lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. A esto se suman embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de computo ni memoria.

El modelo esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y eficiencia de tokens. El repositorio ocupa 113,7 GB e incluye pesos en formato safetensors compatibles con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Gated DeltaNet + Qwen Sparse Attention) con MoE y encoder de vision; MTP de 1 capa |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | no disponible (la model card no lista cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Otros datos de la model card: dimension oculta 2048, 40 capas, token embedding de 248.320 (padded), n-gram embedding de 10.000.000, layout oculto 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimension 128), Qwen Sparse Attention con 16 cabezas Q y 2 KV (dimension 256, RoPE de 64), indexer MQA con 4 cabezas de consulta y 1 compartida (dimension 128, presupuesto de 512 bloques o 2048 tokens), expertos con dimension intermedia 512, Gated Residual con 4 ramas y rango de cuello de botella 256.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido con encoder de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). El bloque de lenguaje combina dos mecanismos de atencion: Gated DeltaNet, una atencion lineal con estado recurrente que evita el crecimiento cuadratico de la cache KV, y Qwen Sparse Attention, una atencion dispersa con indexer MQA que selecciona un presupuesto de 2048 tokens (512 bloques) por consulta. El patron de 10 repeticiones de tres capas DeltaNet seguidas de una capa de atencion dispersa reparte el coste y permite sostener secuencias de un millon de tokens con una cache mucho menor que un transformer denso equivalente.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512, lo que explica que solo 3B de los 35B parametros del LM esten activos por token. Los embeddings n-gram (10 millones de bigramas y trigramas inyectados en la capa 2) mejoran la calidad sin coste adicional de computo ni memoria, y la capa MTP (multi-token prediction) de 1 capa entrenada con multiples pasos habilita decodificacion especulativa. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO; solo indica que el modelo esta post-entrenado y menciona niveles de esfuerzo de razonamiento ("effort levels") claramente separados.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo de pensamiento configurables y mas concisos que en generaciones anteriores.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el encoder de vision.
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas multipaso y uso de herramientas.
- Eficiencia de tokens: menos rondas de interaccion y razonamiento mas breve por ronda.
- Contexto ultralargo de 1.048.576 tokens para documentos y trayectorias de agente extensas.
- Compatibilidad con tool calling y function calling a traves de los frameworks de servicio (la model card menciona herramientas integradas en la API oficial Qwen Cloud).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo de largo horizonte: el modelo puede mantener una tarea de refactorizacion o desarrollo de funcionalidad durante muchas iteraciones gracias al contexto de 1M tokens y a su entrenamiento orientado a tareas sostenidas, reduciendo el numero de rondas necesarias.
- Desarrollo de frontend y entregables visuales: al combinar vision y generacion de codigo, puede interpretar mockups o capturas y producir componentes HTML/CSS/JS o codigo de motor de juego en un solo flujo.
- Asistencia documental sobre corpus extensos: con 1.048.576 tokens de contexto puede ingerir manuales tecnicos, expedientes o bases de codigo completas y responder preguntas sin fragmentacion por recuperacion.
- Automatizacion de flujos de trabajo profesionales: la model card cita el benchmark Work360 orientado a flujos industriales y profesionales, por lo que encaja en asistentes que ejecutan procesos de negocio multipaso con tool calling.
- Despliegue local autoalojado: al activar solo 3B parametros por token, es apto para inferencia en hardware propio con vLLM, SGLang o TokenSpeed, con menor coste de cache KV que un denso de tamano comparable.
- Analisis de imagenes en pipelines de datos: el pipeline image-text-to-text permite extraer descripciones, transcribir graficos (la model card menciona ChartoGraphy) o clasificar documentos escaneados dentro de un ETL.
- Razonamiento con presupuesto controlado: los niveles de esfuerzo permiten ajustar la profundidad de pensamiento segun la latencia objetivo en aplicaciones interactivas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no presenta los valores numericos en texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy. No se han publicado los valores numericos en la informacion disponible, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM en BF16: los 56,8B parametros totales implican aproximadamente 114 GB de pesos, por lo que se necesita al menos una GPU de 141 GB (H200) o varias A100/H100 de 80 GB.
- VRAM en cuantizacion de 8 bits: en torno a 57 GB, viable en una H100 de 80 GB o A100 de 80 GB.
- VRAM en cuantizacion de 4 bits: en torno a 29-32 GB, lo que lo situa en el limite de una RTX 5090 (32 GB) o requiere dos RTX 4090.
- GPU recomendadas: H200, H100 80 GB, A100 80 GB para produccion; RTX 4090/5090 solo con cuantizacion agresiva y posiblemente offload.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits en tarjetas de 32 GB o mediante offload a RAM, a costa de latencia.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados por el autor para produccion); llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La activacion de solo 3B parametros por token y la cache KV reducida por la atencion lineal deberian mejorar el throughput frente a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B / 3B | 1.048.576 | Apache 2.0 | Hibrido DeltaNet + atencion dispersa, vision, n-gram embeddings |
| Qwen4-Max | no disponible | no disponible | no disponible | Modelo insignia de la serie, ultra-disperso, orientado a agentes de largo horizonte |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos MoE de ~35B con vision y contexto de 1M en la informacion proporcionada |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con modelos de la competencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composicion del dataset ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos publicados de tasas de factualidad.
- Idiomas soportados no declarados: no se puede garantizar calidad fuera de los idiomas vistos en entrenamiento.
- El contexto de 1M tokens es nativo, pero el rendimiento efectivo en el extremo de la ventana no esta cuantificado en la informacion disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se distribuye como artefacto de la comunidad (`basham07`) con 0 descargas en el momento de la consulta; conviene verificar la procedencia de los pesos antes de usarlo en produccion.
- El repositorio de 113,7 GB y los ~114 GB en BF16 exigen infraestructura considerable; el despliegue en GPU de consumo requiere cuantizacion y puede degradar la calidad.
- Las capacidades agenticas y de tool calling dependen del framework de servicio; la model card no detalla el formato de herramientas para uso local.
- No se han publicado resultados numericos de benchmarks en la informacion disponible, lo que impide validar las afirmaciones de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/basham07/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
