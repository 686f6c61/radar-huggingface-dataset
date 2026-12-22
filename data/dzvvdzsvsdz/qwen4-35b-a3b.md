# dzvvdzsvsdz/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado bajo el identificador `dzvvdzsvsdz/Qwen4-35B-A3B` en Hugging Face, con licencia Apache 2.0 y formato de pesos safetensors compatible con Transformers, vLLM, SGLang y TokenSpeed. Segun la model card, se trata de un modelo post-entrenado de la familia Qwen4 con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, a los que se suman 20.000 millones de parametros de n-gram embeddings y 2.000 millones de un modulo de Multi-Token Prediction (MTP).

La relevancia del modelo radica en su ventana de contexto nativa de 1.048.576 tokens, posible gracias a una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce la huella de cache KV y acelera la inferencia en secuencias largas. La model card lo orienta a cargas de trabajo agenticas de largo horizonte y a tareas de codigo y generacion visual, e incluye un modulo MTP actualizado en diciembre de 2026 para mejorar la velocidad de generacion.

Conviene senalar que el repositorio tiene un numero muy bajo de descargas (31) y cero likes en el momento de la consulta, y que los datos de pesos completos reportados por el Hub (56.823.261.843 parametros, 113,7 GB) no coinciden exactamente con la cifra de 35B+20B+2B declarada en la model card, por lo que la atribucion exacta de autoridad del repositorio no esta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE + n-gram embeddings + MTP, con vision encoder |
| Parametros totales | 35B en el LM (mas 20B de n-gram embedding y 2B de MTP); el Hub reporta 56.823.261.843 parametros de pesos completos |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido de 40 capas con un patron de repeticion `10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE))`. La dimension oculta es 2048 y el vocabulario de tokens es de 248.320 (con padding). Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto de 512. Ademas incorpora un modulo de residual con compuerta de 4 ramas y rango de cuello de botella 256, y un n-gram embedding de 10.000.000 de bigramas/trigramas en la capa 2. El modulo MTP tiene 1 capa y se entreno con multiples pasos; segun la model card, su actualizacion de diciembre de 2026 mejora la velocidad de generacion sin alterar los pesos principales. La model card indica que el modelo paso por pre-entrenamiento y post-entrenamiento, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contexto muy largo (hasta 1.048.576 tokens).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con vision encoder integrado.
- Codigo y desarrollo de software, incluida la model card menciona frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte y razonamiento multi-paso, con enfasis declarado en eficiencia de tokens y menor numero de rondas de interaccion.
- Modo de pensamiento (thinking) con niveles de esfuerzo diferenciados, segun la model card.
- Compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no se detalla explicitamente en la informacion disponible, aunque la model card menciona "official built-in tools" en el servicio Qwen Cloud.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de repositorios completos y refactorizacion de codigo: con 1M de tokens de contexto, el modelo puede ingerir un codebase de gran tamano en una sola pasada y razonar sobre dependencias entre modulos sin trocear el contexto.
- Agentes autonomos de largo horizonte: la combinacion de contexto extenso, modo thinking y eficiencia de tokens permite ejecutar tareas de multiples pasos (investigacion, edicion de ficheros, ejecucion de comandos) con menos rondas de interaccion.
- Generacion de interfaces y prototipos frontend: la entrada multimodal imagen-texto permite pasar capturas o mockups y obtener codigo HTML/CSS/JS correspondiente.
- Procesamiento de documentos extensos con tablas y figuras: el vision encoder y el contexto largo facilitan la extraccion de informacion de informes, contratos o papers de cientos de paginas.
- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial muy largo y consultar herramientas externas mediante function calling.
- Asistencia en modelado 3D y pipelines creativos: la model card cita explicitamente el uso con software profesional para entregables visuales y de juego.
- Despliegue autoalojado en entornos con requisitos de privacidad: al ser Apache 2.0 y compatible con vLLM/SGLang, puede servirse en infraestructura propia sin dependencia de API externa.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y menciona los siguientes conjuntos: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con `min_pixels` fijado a 4096x32x32). Sin embargo, los valores numericos no aparecen en el texto disponible, por lo que no se pueden reproducir en tabla.

No se han publicado resultados numericos de benchmarks en la informacion textual disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, el repo ocupa 113,7 GB en safetensors, lo que sugiere pesos en precision alta; la cuantizacion a 8 o 4 bits reduciria sustancialmente ese requisito, pero no se confirman formatos GGUF o cuantizados en el repositorio.
- GPU recomendadas: no disponible. Por el tamano del repositorio, el despliegue en precision completa requeriria hardware de clase A100/H100 con varios aceleradores.
- Cabe en GPU de consumo: no disponible; no se especifican versiones cuantizadas para RTX 4090 u otras.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia estructural, el propio modelo se presenta como parte de la serie Qwen4 junto a Qwen4-Max (modelo insignia ultra-disperso para aplicaciones agenticas) y menciona Qwen3.8-Flash-Next como generacion anterior de la arquitectura; no se aportan parametros, contexto ni licencias de esos modelos en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face (repo `dzvvdzsvsdz/Qwen4-35B-A3B`) |
| Qwen4-Max | no disponible | no disponible | no disponible | mencionado en la model card |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | mencionado en la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinacion: no se aportan evaluaciones de factualidad ni tasas de alucinacion.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se especifica el rendimiento real en el extremo de esa ventana ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveat de autoria y trazabilidad: el repositorio pertenece al usuario `dzvvdzsvsdz`, con 31 descargas y 0 likes, y el numero de parametros del Hub (56,8B) no coincide con el desglose de la model card (35B + 20B + 2B). Conviene verificar la procedencia antes de usar en produccion.
- Consistencia de la informacion: la model card menciona servicios y enlaces de Qwen Cloud y Qwen4-Max que no se han podido verificar desde la informacion disponible; el contenido de la model card se ha tratado como material de referencia, no como instrucciones.
- Despliegue: el tamano del repositorio (113,7 GB) implica requisitos de almacenamiento y memoria considerables; no se documentan recetas de cuantizacion ni requisitos minimos de hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dzvvdzsvsdz/Qwen4-35B-A3B
- Qwen Cloud (servicio API mencionado en la model card): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la informacion disponible)
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
