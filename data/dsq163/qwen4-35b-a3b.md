# dsq163/Qwen4-35B-A3B

## Resumen
Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en el Hub de Hugging Face bajo la cuenta dsq163, con metadatos que lo identifican como parte de la familia Qwen4 y licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, al que se anaden 20.000 millones de parametros de embeddings n-gram y 2.000 millones de un modulo de prediccion multi-token (MTP). La arquitectura combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) para reducir el coste de inferencia en secuencias largas.

El modelo destaca por su ventana de contexto nativa de 1.048.576 tokens y por un enfoque orientado a tareas agenticas de largo alcance, con mejoras en eficiencia de tokens y en generacion de codigo para entregables visuales. La model card menciona compatibilidad con Transformers, vLLM, SGLang y TokenSpeed, y una actualizacion del modulo MTP en diciembre de 2026 que mejora la velocidad de generacion sin alterar los pesos principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), con vision encoder |
| Parametros totales | 35B en el modelo de lenguaje (mas 20B de embeddings n-gram y 2B de MTP; 56.823.261.843 en los metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo emplea un diseno hibrido de atencion: Gated DeltaNet como mecanismo de atencion lineal (32 cabezas para V, 16 para QK, dimension de cabeza 128) combinado con Qwen Sparse Attention (16 cabezas para Q, 2 para KV, dimension de cabeza 256, dimension de RoPE 64) y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. La dimension oculta es 2048, el modelo tiene 40 capas y el embedding de tokens es de 248.320 (con padding). Se anaden 10.000.000 de embeddings n-gram (bigramas y trigramas en la capa 2) y un modulo MTP de 1 capa entrenado con multiples pasos. Tambien incorpora un Gated Residual con 4 ramas y rango de cuello de botella 256.

La model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. La innovacion principal es la combinacion de atencion lineal y dispersa, que reduce la huella de cache y acelera la inferencia en secuencias largas, junto con los embeddings n-gram que mejoran la calidad sin coste computacional adicional.

## Capacidades
- Generacion de texto y razonamiento en contexto largo (hasta 1.048.576 tokens).
- Capacidades de vision: el pipeline es image-text-to-text y el modelo incluye un vision encoder.
- Generacion de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo alcance y razonamiento multi-paso.
- Eficiencia de tokens: menos rondas de interaccion y razonamiento mas conciso en todos los niveles de esfuerzo.
- Soporte de tool calling y function calling: no se detalla de forma explicita en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento extendido: la model card menciona niveles de esfuerzo de razonamiento, aunque no se especifican los detalles.

## Casos de uso
- Asistentes agenticos de largo alcance: el modelo puede mantener tareas prolongadas con multiples pasos y contexto de hasta 1.048.576 tokens, lo que lo hace adecuado para automatizacion de flujos de trabajo profesionales complejos.
- Desarrollo de frontend y entregables visuales: su capacidad declarada para generar codigo de interfaz y entregables creativos permite integrarlo en pipelines de generacion de aplicaciones web.
- Modelado 3D y desarrollo de videojuegos: la model card destaca su rendimiento en tareas con software y herramientas profesionales, por lo que puede asistir en la generacion de activos y scripts.
- Analisis de documentos extensos: con un millon de tokens de contexto, es viable procesar informes, contratos o bases de codigo completas en una sola pasada sin fragmentacion.
- Atencion al cliente automatizada: la combinacion de contexto largo y eficiencia de tokens permite gestionar conversaciones multi-turno extensas con menor coste por tarea.
- Procesamiento de imagenes con texto: al ser un modelo image-text-to-text, puede emplearse en tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes.
- Inferencia autoalojada de alto rendimiento: su arquitectura MoE con 3B parametros activos y compatibilidad con vLLM, SGLang y TokenSpeed lo hace apto para despliegues en produccion con requisitos de throughput elevados.

## Benchmarks y rendimiento
La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en la informacion proporcionada. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con 35B parametros totales y 3B activos, el peso completo en safetensors ocupa 113,7 GB en el repositorio; en cuantizacion de 4 bits el modelo completo rondaria los 18-20 GB, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas.
- Compatibilidad con GPU de consumo: no disponible. El tamano del repositorio (113,7 GB) sugiere que la inferencia en precision completa no cabe en GPU de consumo, pero no hay confirmacion.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card. Tambien se menciona una API gestionada en Qwen Cloud.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares
No se dispone de datos de rendimiento numericos ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) | 1.048.576 | Apache 2.0 | Hugging Face (dsq163) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; como modelo generativo de lenguaje, existe riesgo inherente de alucinacion, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la longitud de contexto es de 1.048.576 tokens, pero no se especifican los idiomas soportados ni posibles degradaciones en contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos completos de la licencia.
- Caveats para produccion: el repositorio pertenece a la cuenta dsq163, no a una organizacion oficial de Qwen, y tiene 0 descargas y 0 likes en el momento de la consulta; la model card referencia servicios y enlaces de Qwen, pero la autoria real de los pesos no esta verificada en la informacion disponible. El modelo depende de versiones recientes de los frameworks de inferencia para un rendimiento optimo.

## Enlaces
- Hugging Face: https://huggingface.co/dsq163/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
