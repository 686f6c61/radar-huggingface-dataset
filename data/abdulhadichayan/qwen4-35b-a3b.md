# abdulhadichayan/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo causal language model con vision encoder, distribuido por el usuario abdulhadichayan en Hugging Face bajo el identificador abdulhadichayan/Qwen4-35B-A3B. Segun la model card, corresponde a la serie abierta Qwen4, construida sobre una arquitectura hibrida de atencion lineal y atencion dispersa, con un modulo Mixture of Experts de 256 expertos (8 enrutados mas 1 compartido). El repositorio ocupa 113,7 GB y los metadatos del Hub reportan 56.823.261.843 parametros totales en los pesos.

La relevancia del modelo radica en su eficiencia para secuencias largas: declara una ventana de contexto nativa de 1.048.576 tokens, un modulo de prediccion multi-token (MTP) para acelerar la generacion y un esquema de n-gram embeddings (10 millones de bigramas y trigramas en la capa 2) que mejora la calidad sin incrementar el coste computacional ni la memoria del acelerador. El objetivo declarado son cargas de trabajo agenticas de largo horizonte, desarrollo de codigo y entregables visuales.

El pipeline registrado en el Hub es image-text-to-text, lo que indica soporte de entrada de imagen y texto. La licencia es Apache 2.0 y los formatos publicados son pesos safetensors compatibles con transformers, vLLM, SGLang y TokenSpeed. No se dispone de datos sobre idiomas soportados, cuantizaciones publicadas ni resultados numericos de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con capas MoE; incluye vision encoder |
| Parametros totales | 35B en el modelo de lenguaje (3B activados), mas 20B de n-gram embedding y 2B de MTP; 56.823.261.843 parametros reportados en los metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens de forma nativa |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Datos adicionales de arquitectura recogidos en la model card: dimension oculta de 2048, 40 capas, vocabulario de 248.320 tokens (con padding), 10 millones de n-gram embeddings (bigramas y trigramas en la capa 2), distribucion de capas 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128, Qwen Sparse Attention con 16 cabezas de Q y 2 de KV de dimension 256 (RoPE de 64), indexer MQA con 4 cabezas de consulta y 1 cabeza de clave compartida de dimension 128, presupuesto de 512 bloques o 2048 tokens, 256 expertos con dimension intermedia 512, Gated Residual de 4 ramas con rango de cuello de botella 256 y un modulo MTP de 1 capa entrenado en multiples pasos.

## Arquitectura y entrenamiento

El modelo emplea un transformer causal con encoder de vision y un diseno hibrido de atencion: bloques repetidos de tres capas Gated DeltaNet (atencion lineal) seguidas de una capa de Qwen Sparse Attention (atencion dispersa con indexer), cada una acompanada de una capa MoE. La Gated DeltaNet reduce el coste de la cache KV en secuencias largas, mientras que la atencion dispersa mantiene capacidad de seleccion precisa con un presupuesto de 2048 tokens indexados. El MoE cuenta con 256 expertos, de los que se activan 8 enrutados y 1 compartido, con dimension intermedia de 512, lo que explica que solo 3B de los 35B parametros del LM esten activos por token.

El entrenamiento se divide en pre-entrenamiento y post-entrenamiento, segun la model card, sin detallar el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. Si se documenta el uso de n-gram embeddings a modo de memoria de bigramas y trigramas en la capa 2, un modulo MTP de 1 capa entrenado en multiples pasos (actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin cambiar los pesos principales) y un esquema de Gated Residual. La ventana nativa de un millon de tokens se presenta como consecuencia directa del diseno de atencion hibrida y de la reduccion de la huella de cache.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable en distintos niveles de esfuerzo.
- Comprension de imagenes y texto (pipeline image-text-to-text), con encoder de vision integrado.
- Generacion de codigo, incluido desarrollo frontend y entregables visuales y creativos.
- Capacidades agenticas de largo horizonte: seguimiento de tareas prolongadas y multi-paso.
- Soporte de tool calling y function calling orientado a agentes.
- Eficiencia de tokens: la model card indica menos rondas de interaccion y razonamiento mas conciso a igual nivel de esfuerzo.
- Contexto extenso de 1.048.576 tokens para documentos y conversaciones muy largas.
- Prediccion multi-token (MTP) para acelerar la generacion.
- Compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Entrada de audio: no disponible.

## Casos de uso

- Asistentes de conocimiento profesional de largo horizonte: el contexto nativo de 1.048.576 tokens y las capacidades agenticas permiten mantener hilos de trabajo prolongados con historial y documentos extensos sin truncar.
- Atencion al cliente multicanal: conversaciones multi-turno con historial extenso y posible entrada de imagenes (capturas, facturas, fotos de producto) gracias al pipeline image-text-to-text y al vision encoder.
- Automatizacion de desarrollo de software: generacion de codigo con tool calling para integrarse en pipelines de CI/CD y en tareas agente que encadenan edicion, ejecucion y verificacion.
- Desarrollo frontend y prototipado visual: la model card destaca mejoras en entregables creativos como frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Analisis de documentos largos y revisión legal o tecnica: un millon de tokens permite procesar informes completos, expedientes o codebases medianas en una sola pasada.
- Agentes de automatizacion de flujos administrativos: soporte de function calling y multi-step reasoning para orquestar APIs y sistemas internos en procesos repetitivos.
- Indexacion y busqueda semantica con imagenes: combinacion de entrada visual y contexto largo para sistemas de recuperacion sobre archivos mixtos.
- Inferencia local autoalojada: solo 3B parametros activos por token y compatibilidad con vLLM y SGLang lo hacen adecuado para despliegues propios; la community de Qwen4 lo ha empleado en escenarios self-hosted segun la model card.

## Benchmarks y rendimiento

La model card publica los resultados en una imagen externa (score.png) sin desglosar cifras en texto. Los benchmarks mencionados en la nota al pie son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy (con min_pixels de 4096x32x32). No se han publicado resultados numericos de benchmarks en la informacion disponible, por lo que no se incluye tabla comparativa de cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 113,7 GB en safetensors, lo que supone en torno a 120 GB de VRAM en BF16/FP16 para cargar los pesos completos. La model card no publica cifras de cuantizacion concretas (no disponible).
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano de pesos, el despliegue en precision completa requiere nodos con varias GPU de clase数据中心 (por ejemplo, configuraciones de 2 a 4 aceleradores de 40-80 GB).
- GPU consumer: no cabe en una GPU consumer de forma completa; un despliegue parcial dependiente de cuantizacion no esta documentado (no disponible).
- Opciones de despliegue: vLLM, SGLang y TokenSpeed como motores recomendados por la model card para produccion y alto rendimiento; tambien compatible con transformers. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La model card recomienda usar las versiones mas recientes de los frameworks porque la eficiencia varia significativamente entre ellos, y cita el modulo MTP como mejora de velocidad de generacion (actualizacion de diciembre de 2026).
- Reduccion de cache KV: la atencion lineal y dispersa reduce drasticamente la huella de cache en secuencias largas, lo que disminuye los requisitos de memoria del contexto respecto a una atencion completа.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales, 3B activos (+20B n-gram, +2B MTP) | 1.048.576 tokens | Apache 2.0 | Pesos en Hugging Face (abdulhadichayan/Qwen4-35B-A3B); API en Qwen Cloud | No disponible en cifras |
| Qwen4-Max | No disponible | No disponible | No disponible | Citado en la model card como referencia del blog de Qwen | No disponible |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Mencionado en la model card como version previa de la serie | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo describe el modelo objeto de la ficha y referencias cualitativas a otros miembros de la familia Qwen4; no se ofrecen parametros, ventanas de contexto ni resultados de rendimiento de los modelos comparables.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no documentado en la model card; siendo un modelo generativo de lenguaje con vision, es esperable en tareas de facto factual sin verificacion, pero no hay datos publicados.
- Idiomas soportados: no disponibles, por lo que no se garantiza calidad en castellano.
- Contexto: la ventana nativa es de 1.048.576 tokens; el comportamiento mas alla de esa longitud y la calidad efectiva en extremos de la ventana no estan documentados.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de cambios.
- Repositorio de terceros: el identificador abdulhadichayan/Qwen4-35B-A3B corresponde a una cuenta de usuario del Hub, no al espacio oficial de Qwen; conviene verificar la procedencia e integridad de los pesos antes de produccion.
- Modulo MTP: la actualizacion de diciembre de 2026 modifica el modulo MTP; la model card afirma que los pesos principales no cambian, pero procede validar la calidad en la version concreta usada.
- Inferencia: la eficiencia varia significativamente entre frameworks, segun la model card; hay que fijar versiones recientes de vLLM, SGLang o TokenSpeed.
- Tarea: el pipeline declarado es image-text-to-text; otras capacidades como audio o deteccion no estan declaradas.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdulhadichayan/Qwen4-35B-A3B
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la informacion disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
