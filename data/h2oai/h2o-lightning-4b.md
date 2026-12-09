# h2oai/h2o-lightning-4b

## Resumen

H2O-Lightning-4B es un modelo de decisión de 4B parámetros desarrollado por H2O.ai sobre la base de Qwen/Qwen3.5-4B. A diferencia de un modelo generativo convencional, su función es responder preguntas de decisión tipadas sobre un registro (un documento, un ticket, una póliza, una conversación) y sobre imágenes asociadas a ese registro (fotos, capturas de pantalla, documentos escaneados, gráficos). Devuelve una probabilidad para cada opción en lugar de texto libre.

El modelo soporta tres modalidades de decisión: elección entre opciones con nombre (hasta 255 opciones por pregunta), sí/no (denominado `noul`) y puntuación ordinal sobre una escala declarada con su distribución de probabilidad. Cada decisión se resuelve en un único forward pass leyendo el primer token de respuesta como log-probabilidades sobre las etiquetas de las opciones, lo que elimina la generación de texto en la mayoría de los casos y reduce la latencia de forma significativa.

La relevancia actual del modelo radica en su enfoque en calibración y decisiones tipadas, un nicho poco cubierto por los modelos generativos al uso. H2O.ai lo posiciona como líder en el benchmark JevBench (composite, categoría de modelos open-weight Jev-class) y en el track computer-use de ImageJevBench. La licencia Apache 2.0 y su tamaño contenido lo hacen desplegable en una sola GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B |
| Parámetros totales | 4.659.865.088 (4,66B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona prompts de hasta 2.000 tokens en el modo `aa`/`decision_index`) |
| Tipos de cuantización | GGUF (llama.cpp), MLX 8-bit y 4-bit (builds de terceros); cuantizaciones del repo principal no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar texto e imágenes, y se ajusta como modelo de decisión. La innovación central es la lectura de decisiones: en lugar de generar texto, el modelo lee el primer token de respuesta como log-probabilidades sobre las etiquetas de las opciones, resolviendo la decisión en un solo forward pass. Para preguntas de tipo caja (box) genera hasta 32 tokens.

El mecanismo de calibración incluye relecturas condicionales: en los modos `aa` y `decision_index`, si la probabilidad top es inferior a 0,90 y el prompt no supera los 2.000 tokens, la respuesta de texto se relee una segunda vez; en todos los modos, si la respuesta sobre imagen tiene probabilidad inferior a 0,80, se relee con un presupuesto de imagen mayor. Los parámetros `passes_per_decision` y `processed_input_tokens` contabilizan estas pasadas adicionales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Decisión de elección entre opciones con nombre, hasta 255 opciones por pregunta, devolviendo probabilidad por opción.
- Decisión sí/no (`noul`) con probabilidad de que un enunciado sea verdadero.
- Decisión de puntuación ordinal sobre una escala declarada, con distribución de probabilidad.
- Procesamiento multimodal: imágenes adjuntas al registro (fotos, capturas, documentos escaneados, gráficos).
- Decisión de tipo caja (box) con generación de hasta 32 tokens.
- Relectura calibrada automática ante baja confianza en texto (umbral 0,90) e imagen (umbral 0,80).
- Soporte de computer-use y decisiones multi-paso evaluado en el track correspondiente de ImageJevBench.
- No genera texto libre salvo en las excepciones descritas (relecturas y cajas).

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el texto del ticket y devuelve la probabilidad de cada categoría o cola de destino, lo que permite enrutamiento automático con umbrales de confianza configurables.
- Moderación de contenido con imágenes: dada una publicación con foto y texto, el modelo responde sí/no sobre si infringe cada política, devolviendo probabilidad calibrada para cada una.
- Triaje de documentos escaneados: procesa un documento con su imagen y decide entre opciones como tipo de documento, urgencia o departamento responsable, con distribución de probabilidad por opción.
- Evaluación de riesgo en seguros o crédito: asigna un nivel ordinal sobre una escala definida (por ejemplo, bajo/medio/alto) junto con la distribución completa, lo que facilita la revisión humana en casos de baja confianza.
- Automatización de computer-use: el modelo decide la siguiente acción sobre una captura de pantalla, evaluado en el track computer-use de ImageJevBench, adecuado para agentes que operan interfaces.
- Control de calidad en pipelines de datos: cada registro se somete a preguntas de validación tipadas (sí/no y elección) y las decisiones con probabilidad baja se derivan a revisión manual, aprovechando la calibración del modelo.
- Análisis de gráficos y paneles: responde preguntas de elección o puntuación sobre gráficos adjuntos, útil para informes automatizados donde se requiere una etiqueta y su confianza.

## Benchmarks y rendimiento

Resultados publicados en la model card (JevBench e ImageJevBench, edición v0.3.0, página leída el 2026-10-31):

| Benchmark | Posición | Contexto |
|---|---|---|
| ImageJevBench Composite | #1 de 46 (open-weight Jev-class); #2 de 55 (open o API) | Por delante de Drex Max (44,65), Jev 1.13.0 + images (26,43), Clef-Flash (20,41), Liquid d1-3B (4,10) |
| ImageJevBench Intelligence | #2 de 46 (open-weight); #6 de 55 (open o API) | Por delante de Clef (47,40) y Liquid d1-3B (16,31) |
| ImageJevBench Capability | #2 de 46 (open-weight); #6 de 55 (open o API) | Por delante de Clef (58,08) y Liquid d1-3B (47,78) |
| JevBench Composite | #2 de 170 (open-weight); #12 de 201 (open o API) | Por delante de d1 (Liquid AI, 72,82), Microsoft-Decision-1 (69,08), OpenAI Decisions (62,37), pplx-decider-flash (54,01) |
| ImageJevBench Box track (PREVIEW) | #1 de 4 (open-weight); #1 de 5 (open o API) | Por delante de Jev 1.14.0 (75,71) |
| ImageJevBench computer-use | #1 de 46 (open-weight); #3 de 55 (open o API) | Por delante de Liquid d1-3B (66,22) y Clef-Flash (55,29) |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el despliegue de referencia se midió en una RTX PRO 6000 de 96 GB, y la model card indica que una GPU con menos memoria requiere reducir `MAX_LEN`.
- GPU recomendadas: RTX PRO 6000 (96 GB) como referencia medida; GPUs con menos memoria son viables ajustando `MAX_LEN`.
- Cabe en GPU de consumo: no confirmado para el despliegue completo; existen builds MLX 8-bit y 4-bit para Apple silicon y GGUF para llama.cpp, que reducen los requisitos.
- Opciones de despliegue: build propio de vLLM de H2O.ai con atención por petición (`serve.sh`); llama.cpp mediante el repo GGUF; MLX en Apple silicon; transformers como librería base.
- Latencia y throughput: no disponibles cifras concretas; el diseño de un solo forward pass por decisión busca minimizar latencia, y el track Box de ImageJevBench define la clase Jev como sistemas dentro de 2x la latencia y coste de Jev 1.14.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H2O-Lightning-4B | 4,66B | No disponible | Decisiones tipadas multimodales | Apache 2.0 | Hugging Face, GGUF, MLX |
| Liquid d1-3B (Liquid AI) | 3B (aprox.) | No disponible | Decisiones | No disponible | No disponible |
| Clef / Clef-Flash (Cloudflare) | No disponible | No disponible | Decisiones | No disponible | No disponible |
| Jev 1.13.0 / 1.14.0 (TypeSafe) | No disponible | No disponible | Decisiones | No disponible | No disponible |

En los benchmarks citados, H2O-Lightning-4B supera a Liquid d1-3B, Clef-Flash y Jev 1.13.0 + images en el composite de ImageJevBench, y a d1, Microsoft-Decision-1, OpenAI Decisions y pplx-decider-flash en el composite de JevBench. No se dispone de datos de parámetros, contexto ni licencia de los competidores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para decisiones tipadas, no para generación de texto libre; su uso fuera de ese paradigma puede dar resultados pobres.
- La calibración depende de umbrales (0,90 en texto, 0,80 en imagen) y de relecturas que incrementan el coste; decisiones con probabilidad baja deben derivarse a revisión humana.
- No se detallan los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- No se especifica la longitud de contexto máxima, lo que limita la planificación de cargas con documentos largos.
- Riesgo de sesgo y alucinación inherente al modelo base Qwen3.5-4B; no se documentan evaluaciones de sesgo en la información disponible.
- Los builds GGUF y MLX provienen de versiones anteriores del modelo, no de la release actual, por lo que pueden diferir en comportamiento.
- El despliegue de referencia requiere un build específico de vLLM de H2O.ai; no se garantiza compatibilidad con versiones estándar.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h2oai/h2o-lightning-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/h2oai/h2o-lightning-4b
- GGUF para llama.cpp: https://huggingface.co/h2oai/h2o-lightning-4b-gguf
- MLX 8-bit: https://huggingface.co/netprojects/h2o-lightning-4b-mlx-q8
- MLX 4-bit: https://huggingface.co/netprojects/h2o-lightning-4b-mlx-q4
- Variante sobre Nemotron Nano: https://huggingface.co/h2oai/h2o-lightning-4b-nemotron-nano
