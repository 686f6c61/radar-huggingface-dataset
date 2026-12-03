# h2oai/h2o-lightning-4b

## Resumen
H2O-Lightning-4B es un modelo de decisión de 4B parámetros desarrollado por H2O.ai sobre la base de Qwen/Qwen3.5-4B. A diferencia de un modelo generativo convencional, su función es responder preguntas de decisión tipadas sobre un registro (un documento, un ticket, una política, una conversación) y sobre imágenes asociadas (fotos, capturas, documentos escaneados, gráficos), devolviendo una probabilidad para cada opción en lugar de texto libre.

El modelo soporta tres tipos de decisión: elección entre opciones nombradas (hasta 255 por pregunta), sí/no con probabilidad de que una afirmación sea cierta, y puntuación ordinal sobre una escala declarada con su distribución de probabilidad. Cada decisión se resuelve leyendo un único token de salida (el primer token de respuesta, interpretado como log-probabilidades sobre las etiquetas de las opciones) en un solo forward pass, lo que lo hace adecuado para entornos de producción donde se requiere baja latencia y calibración.

Es relevante ahora porque ocupa los primeros puestos en los benchmarks JevBench e ImageJevBench (edición v0.3.0), orientados específicamente a modelos de decisión, y porque ofrece una alternativa open-weight (Apache 2.0) a sistemas propietarios de decisión. Su naturaleza multimodal image-text-to-text y su diseño de "un token por decisión" lo diferencian de los LLM generativos al uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-4B; modelo de decisión con lectura de log-probabilidades sobre etiquetas |
| Parámetros totales | 4.659.865.088 (~4,66B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona prompts de hasta 2.000 tokens para relectura en modo "unsure" |
| Tipos de cuantización | GGUF (llama.cpp) y MLX 8-bit y 4-bit disponibles en repos de terceros; cuantizaciones adicionales no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar texto e imágenes, y se ha ajustado (finetune) como modelo de decisión. La innovación central es el mecanismo de decisión tipada: en lugar de generar texto, el modelo lee el primer token de respuesta y lo interpreta como log-probabilidades sobre las etiquetas de las opciones (choice, noul o score), resolviendo cada decisión en un único forward pass. En los modos `aa` y `decision_index`, si la probabilidad máxima es inferior a 0,90 (con prompts de hasta 2.000 tokens), se realiza una segunda lectura; en todos los modos, si la respuesta sobre imagen tiene probabilidad inferior a 0,80, se relee con un presupuesto de imagen mayor (parámetros `passes_per_decision` y `processed_input_tokens`). Las preguntas de tipo "box" generan una caja de hasta 32 tokens.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card se centra en el comportamiento de decisión y en los resultados de benchmarks más que en la receta de entrenamiento.

## Capacidades
- Decisión de elección (choice): selecciona una entre hasta 255 opciones nombradas por pregunta, devolviendo probabilidad por opción.
- Decisión sí/no (noul): estima la probabilidad de que una afirmación sea verdadera.
- Decisión de puntuación (score): asigna un nivel ordinal sobre una escala declarada con su distribución de probabilidad.
- Procesamiento multimodal: acepta imágenes junto al registro (fotos, capturas, documentos escaneados, gráficos).
- Decisión sobre cajas (box): genera una caja delimitadora de hasta 32 tokens.
- Modos de relectura para respuestas poco seguras (umbrales de 0,90 en texto y 0,80 en imagen).
- No genera texto libre salvo en las excepciones descritas (relectura y cajas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo está orientado a decisiones puntuales.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Triaje de tickets de soporte: el modelo clasifica cada ticket en una de las categorías del sistema (hasta 255 opciones) devolviendo una probabilidad por categoría, lo que permite enrutar con umbrales de confianza y derivar a revisión humana los casos con baja probabilidad.
- Moderación de contenido con política tipada: dada una publicación y una política, responde sí/no sobre si infringe cada regla, con probabilidad calibrada para fijar umbrales de automatización.
- Procesamiento de documentos escaneados: al aceptar imágenes, puede decidir sobre campos de un formulario o la validez de un documento a partir de la captura, sin necesidad de OCR previo.
- Evaluación de riesgo crediticio o de seguros: asigna un nivel ordinal (score) sobre una escala declarada junto con su distribución de probabilidad, útil para bandas de riesgo y para auditoría del grado de incertidumbre.
- Análisis de gráficos e informes: responde preguntas de decisión sobre gráficos incluidos en un informe (por ejemplo, si una métrica supera un umbral) leyendo la imagen directamente.
- Automatización de computer-use: en la track de computer-use de ImageJevBench obtiene el primer puesto entre modelos open-weight, por lo que puede emplearse para decidir la siguiente acción sobre capturas de pantalla de una interfaz.
- Detección de cajas en imágenes: el modo box permite localizar regiones relevantes (hasta 32 tokens) para pipelines de inspección visual.

## Benchmarks y rendimiento
Los datos disponibles provienen de la model card y corresponden a JevBench e ImageJevBench (edición v0.3.0, lecturas de página de finales de octubre de 2026). No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

| Benchmark / track | Posición | Contexto |
|---|---|---|
| ImageJevBench Composite (v0.3.0) | #1 de 46 open-weight; #2 de 55 total | Por delante de Drex Max (44,65), Jev 1.13.0 + images (26,43), Clef-Flash (20,41), Liquid d1-3B (4,10) |
| ImageJevBench Intelligence (v0.3.0) | #2 de 46 open-weight; #6 de 55 total | Por delante de Clef (47,40) y Liquid d1-3B (16,31) |
| ImageJevBench Capability (v0.3.0) | #2 de 46 open-weight; #6 de 55 total | Por delante de Clef (58,08) y Liquid d1-3B (47,78) |
| JevBench Composite (board 2026-10-28) | #2 de 170 open-weight; #12 de 201 total | Por delante de d1 (Liquid AI, 72,82), Microsoft-Decision-1 (69,08), OpenAI Decisions (62,37), pplx-decider-flash (54,01) |
| ImageJevBench Box track (PREVIEW) | #1 de 4 open-weight; #1 de 5 total | Por delante de Jev 1.14.0 (75,71) |
| ImageJevBench computer-use Composite | #1 de 46 open-weight; #3 de 55 total | Por delante de Liquid d1-3B (66,22) y Clef-Flash (55,29) |

Nota: la model card no incluye las puntuaciones numéricas del propio modelo en todas las tracks, solo las posiciones y los valores de los competidores citados.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con ~4,66B parámetros, en fp16 rondaría los 9-10 GB de pesos, y en cuantizaciones de 8 y 4 bits aproximadamente la mitad y un cuarto, respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: la model card indica que se ha medido en una RTX PRO 6000 de 96 GB; con menos memoria es necesario reducir `MAX_LEN`.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y similares con cuantización, aunque no se confirma en la información disponible.
- Despliegue: build propio de vLLM con per-request attention (recomendado por el autor, con `serve.sh`); también llama.cpp vía GGUF y MLX en Apple silicon mediante repos de terceros.
- Latencia y throughput: no disponibles; el diseño de un token por decisión sugiere baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento JevBench/ImageJevBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H2O-Lightning-4B | ~4,66B | No disponible | #1 Composite ImageJevBench (open-weight); #2 JevBench Composite (open-weight) | Apache 2.0 | Hugging Face, GGUF, MLX, Space demo |
| Liquid d1-3B | 3B (aprox.) | No disponible | Por debajo en Composite ImageJevBench (4,10) y computer-use (66,22) | No disponible | Open-weight |
| Microsoft-Decision-1 | No disponible | No disponible | 69,08 en JevBench Composite (board 2026-10-28) | No disponible | No disponible |
| Jev 1.13.0 + images (TypeSafe) | No disponible | No disponible | 26,43 en ImageJevBench Composite | No disponible | No disponible |

## Limitaciones y advertencias
- No es un modelo generativo general: no produce texto libre salvo en las excepciones documentadas (relectura y cajas), por lo que no sirve para tareas de generación o conversación abierta.
- La calibración depende de umbrales fijos (0,90 en texto, 0,80 en imagen) para la relectura; decisiones con probabilidad alta pero errónea no se detectan por este mecanismo.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5-4B puede heredar sesgos del modelo base.
- Riesgo de alucinación: reducido por el formato de decisión tipada, pero las probabilidades no garantizan corrección; conviene validar con conjuntos propios.
- Límites de idioma: no se especifican los idiomas soportados.
- Límite de opciones: máximo de 255 opciones por pregunta de elección.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen/Qwen3.5-4B.
- Los formatos GGUF y MLX disponibles provienen de versiones anteriores del modelo, no de la release actual, por lo que pueden diferir en comportamiento.
- Para producción se recomienda el build propio de vLLM del autor; otros runtimes pueden no reproducir los resultados de los benchmarks.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/h2oai/h2o-lightning-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/h2oai/h2o-lightning-4b
- GGUF para llama.cpp: https://huggingface.co/h2oai/h2o-lightning-4b-gguf
- MLX 8-bit (NetProjects): https://huggingface.co/netprojects/h2o-lightning-4b-mlx-q8
- MLX 4-bit (NetProjects): https://huggingface.co/netprojects/h2o-lightning-4b-mlx-q4
- Variante sobre otra base: https://huggingface.co/h2oai/h2o-lightning-4b-nemotron-nano
