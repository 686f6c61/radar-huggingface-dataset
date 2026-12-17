# h2oai/h2o-lightning-4b

## Resumen

H2O-Lightning-4B es un modelo de decisión de 4B parámetros desarrollado por H2O.ai sobre la base de Qwen/Qwen3.5-4B. No es un modelo generativo de texto al uso: responde preguntas de decisión tipadas sobre un registro (un documento, un ticket, una política, una conversación) y sobre las imágenes asociadas (fotos, capturas de pantalla, documentos escaneados, gráficos). Devuelve una probabilidad para cada opción en tres formatos: elección entre opciones nombradas (hasta 255 por pregunta), sí/no y puntuación ordinal con su distribución de probabilidad.

Técnicamente, cada decisión se resuelve leyendo un único token de salida (el primer token de respuesta, interpretado como log-probabilidades sobre las etiquetas de las opciones) en un solo pase hacia delante, sin generar texto. Las excepciones son mecanismos de relectura para respuestas poco seguras: en los modos `aa` y `decision_index`, si la probabilidad máxima es inferior a 0,90 (con prompts de hasta 2.000 tokens) se relee una segunda vez; en todos los modos, si la respuesta de imagen es inferior a 0,80 se vuelve a leer con un presupuesto de imagen mayor. Las preguntas de tipo caja generan la caja (hasta 32 tokens).

Su relevancia actual radica en que ocupa la primera posición en el benchmark ImageJevBench (edición v0.3.0) en la categoría Composite entre modelos Jev-class de pesos abiertos (puesto 2 de 55 incluyendo modelos API), y segunda posición en Intelligence y Capability en el mismo conjunto. Está publicado con licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de decisión automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen/Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona prompts de hasta 2.000 tokens para relectura en modos `aa` y `decision_index`) |
| Tipos de cuantizacion | GGUF (llama.cpp), MLX 8-bit y 4-bit (builds de terceros sobre versiones anteriores) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo se construye como un fine-tune de Qwen/Qwen3.5-4B, un transformer multimodal de 4,66B parámetros con capacidad de procesamiento conjunto de texto e imagen (pipeline `image-text-to-text`). La adaptación convierte el modelo base en un "decision model": en lugar de generar texto libre, el modelo lee el primer token de salida como distribución de log-probabilidades sobre las etiquetas de las opciones de una pregunta tipada. Esto permite obtener decisiones calibradas (probabilidades por opción) en un único pase hacia delante, con un coste de inferencia muy bajo comparado con la generación de texto.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documentan innovaciones de inferencia: mecanismos de relectura condicionada por umbral de confianza (0,90 para texto en modos `aa` y `decision_index`; 0,80 para imagen en todos los modos, con mayor presupuesto de imagen), y un modo de pregunta de caja que genera hasta 32 tokens para localizar regiones. El modelo se sirve con un build propio de vLLM con atención por petición, y la model card menciona parámetros como `passes_per_decision` y `processed_input_tokens` para contabilizar las relecturas.

## Capacidades

- Decisiones tipadas: elección entre hasta 255 opciones nombradas, sí/no y puntuación ordinal con distribución de probabilidad.
- Procesamiento multimodal: texto e imágenes (fotos, capturas, documentos escaneados, gráficos) asociados al registro sobre el que se decide.
- Calibración de probabilidades: devuelve log-probabilidades por opción, aptas para umbrales de confianza y relectura condicionada.
- Modos de operación: `aa`, `decision_index`, modo por defecto (JevBench) y modo de caja (Box track).
- Relectura adaptativa por incertidumbre (umbral 0,90 en texto; 0,80 en imagen).
- Soporte de preguntas de localización de caja (hasta 32 tokens generados).
- Integración con vLLM mediante un build con atención por petición.
- No genera texto libre salvo en las excepciones de relectura y en el modo de caja.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el texto del ticket y una lista de categorías (hasta 255) y devuelve la probabilidad de cada una en un solo pase, lo que permite enrutar automáticamente con umbrales de confianza y escalar a revisión humana cuando la probabilidad máxima es baja.
- Triaje de documentos con imágenes adjuntas: ante un siniestro o una solicitud con fotos o documentos escaneados, el modelo evalúa conjuntamente texto e imagen y devuelve la probabilidad de aprobación, rechazo o categoría de incidencia.
- Evaluación de políticas y cumplimiento: preguntas sí/no sobre si un registro cumple una política concreta, con probabilidad calibrada para fijar umbrales de auditoría y reducir falsos positivos.
- Puntuación ordinal de calidad o riesgo: asignación de un nivel en una escala definida (por ejemplo, severidad 1-5) con su distribución completa, útil para priorización y para medir incertidumbre.
- Automatización de computer-use: el track de computer-use de ImageJevBench evalúa decisiones sobre capturas de pantalla; el modelo puede decidir la siguiente acción sobre una interfaz a partir de la imagen y el estado textual.
- Localización de regiones en documentos: el modo de caja genera coordenadas (hasta 32 tokens) para señalar campos, firmas o elementos relevantes en documentos escaneados, integrable en pipelines de extracción.
- Enrutamiento en agentes multi-paso: como componente de decisión de bajo coste (un pase por decisión) dentro de un agente que necesita elegir entre acciones nombradas en cada paso.

## Benchmarks y rendimiento

| Benchmark | Categoría | Posición (pesos abiertos) | Posición (abiertos + API) | Edición / fecha |
|---|---|---|---|---|
| ImageJevBench | Composite | 1 de 46 | 2 de 55 | v0.3.0, medido 2026-10-28 |
| ImageJevBench | Intelligence | 2 de 46 | 6 de 55 | v0.3.0, medido 2026-10-28 |
| ImageJevBench | Capability | 2 de 46 | 6 de 55 | v0.3.0, medido 2026-10-28 |
| JevBench | Composite | 2 de 170 | 12 de 201 | tablero 2026-10-28, medido 2026-10-04 |
| ImageJevBench Box track (PREVIEW) | Box Capability | 1 de 4 | 1 de 5 | v0.3.0, medido 2026-10-29 |
| ImageJevBench computer-use track | Computer-use Composite | 1 de 46 | 3 de 55 | v0.3.0, medido 2026-10-28 |

En ImageJevBench Composite (v0.3.0) supera a Drex Max (Nace AI, 44,65), Jev 1.13.0 + images (TypeSafe, 26,43), Clef-Flash (Cloudflare, 20,41) y Liquid d1-3B (4,10). En JevBench Composite supera a d1 (Liquid AI, 72,82), Microsoft-Decision-1 (69,08), OpenAI Decisions (62,37) y pplx-decider-flash (Perplexity, 54,01). En Box Capability supera a Jev 1.14.0 (TypeSafe, 75,71). En computer-use supera a Liquid d1-3B (66,22) y Clef-Flash (55,29). Las puntuaciones numéricas propias del modelo no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,66B parámetros, en fp16 serían unos 9,3 GB de pesos; en 8-bit unos 4,7 GB; en 4-bit unos 2,3 GB (estimación a partir del tamaño de parámetros, no confirmada por el autor).
- GPU recomendadas: la model card indica que se ha medido en una RTX PRO 6000 de 96 GB; con GPUs de menos memoria hay que reducir `MAX_LEN`.
- Cabe en consumer GPU: no confirmado por el autor; por tamaño de pesos, las cuantizaciones 8-bit y 4-bit (GGUF/MLX) serían compatibles con GPUs de consumo de 8-16 GB, pero no hay datos oficiales de latencia ni de memoria pico.
- Opciones de despliegue: build propio de vLLM con atención por petición (recomendado por el autor, con `serve.sh`); GGUF para llama.cpp (build de una versión anterior); MLX para Apple silicon (builds de terceros, 8-bit y 4-bit, también de versiones anteriores); demo en Hugging Face Spaces con ZeroGPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El diseño de un solo pase por decisión reduce el coste frente a modelos generativos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H2O-Lightning-4B | 4,66B | No disponible | #1 Composite ImageJevBench v0.3.0 (pesos abiertos) | Apache 2.0 | Hugging Face, GGUF, MLX |
| Liquid d1-3B | No disponible | No disponible | 4,10 en ImageJevBench Composite (v0.3.0) | No disponible | No disponible |
| Jev 1.13.0 + images (TypeSafe) | No disponible | No disponible | 26,43 en ImageJevBench Composite (v0.3.0) | No disponible | No disponible |
| Clef-Flash (Cloudflare) | No disponible | No disponible | 20,41 en ImageJevBench Composite (v0.3.0) | No disponible | No disponible |
| Drex Max (Nace AI) | No disponible | No disponible | 44,65 en ImageJevBench Composite (v0.3.0) | No disponible | No disponible |

Los datos de parámetros, contexto y licencia de los modelos comparables no se detallan en la información proporcionada; solo se dispone de sus puntuaciones en ImageJevBench v0.3.0.

## Limitaciones y advertencias

- El modelo no es un generador de texto general: está diseñado para responder preguntas de decisión tipadas; usarlo como chatbot o para generación libre no es su propósito.
- Riesgo de alucinación en el sentido de calibración: las probabilidades devueltas pueden estar mal calibradas en dominios alejados de los datos de entrenamiento; los umbrales de relectura (0,90 texto, 0,80 imagen) son heurísticos del autor.
- Limitación de contexto: no se documenta la longitud máxima de contexto; las relecturas en modos `aa` y `decision_index` se limitan a prompts de hasta 2.000 tokens.
- Idiomas soportados no documentados: no hay garantía de rendimiento multilingüe más allá de lo que herede de Qwen/Qwen3.5-4B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los builds GGUF y MLX de terceros proceden de versiones anteriores del modelo, no de la versión actual (v1.4.1), por lo que su comportamiento puede diferir.
- Los benchmarks citados (ImageJevBench, JevBench) son tableros específicos del ecosistema Jev-class; las comparativas con modelos generativos generales no están disponibles.
- El despliegue recomendado requiere un build propio de vLLM con atención por petición; no se garantiza compatibilidad con versiones estándar de vLLM.
- La demo en Spaces usa ZeroGPU y puede tener límites de uso.
- No se documentan sesgos conocidos en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h2oai/h2o-lightning-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/h2oai/h2o-lightning-4b
- GGUF para llama.cpp: https://huggingface.co/h2oai/h2o-lightning-4b-gguf
- MLX 8-bit (NetProjects): https://huggingface.co/netprojects/h2o-lightning-4b-mlx-q8
- MLX 4-bit (NetProjects): https://huggingface.co/netprojects/h2o-lightning-4b-mlx-q4
- Variante sobre Nemotron Nano: https://huggingface.co/h2oai/h2o-lightning-4b-nemotron-nano
