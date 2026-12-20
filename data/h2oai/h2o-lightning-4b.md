# h2oai/h2o-lightning-4b

## Resumen

H2O-Lightning-4B es un modelo de decisión de 4.660 millones de parámetros desarrollado por H2O.ai sobre la base de Qwen/Qwen3.5-4B. A diferencia de un modelo generativo convencional, está especializado en responder preguntas de decisión tipadas sobre un registro (documento, ticket, política, conversación) y sobre imágenes asociadas (fotos, capturas, documentos escaneados, gráficos), devolviendo una probabilidad para cada opción en lugar de texto libre.

El modelo cubre tres modalidades de respuesta: elección entre opciones con nombre (hasta 255 por pregunta), sí/no con probabilidad de veracidad y puntuación ordinal con distribución de probabilidad. Cada decisión se resuelve en un único token de salida leído como log-probabilidades en una sola pasada de forward, sin generar texto, salvo relecturas de refuerzo cuando la confianza es baja (por debajo de 0,90 en texto y 0,80 en imagen) y preguntas de tipo caja que generan hasta 32 tokens.

Su relevancia actual radica en que ocupa el primer puesto en el ranking Composite de ImageJevBench (edición v0.3.0) entre 46 modelos Jev-class de pesos abiertos y el segundo en JevBench (170 modelos), con licencia Apache 2.0 y pesos abiertos, lo que lo convierte en una alternativa desplegable frente a sistemas de decisión propietarios por API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona prompts de hasta 2.000 tokens en los modos `aa` y `decision_index` |
| Tipos de cuantizacion | GGUF (llama.cpp) y MLX 8-bit y 4-bit (builds de terceros); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 4,66 B de parámetros, y se ajusta como modelo de decisión tipada. La innovación principal no está en la arquitectura sino en la interfaz de inferencia: en lugar de decodificar texto autoregresivamente, el modelo lee el log-probability del primer token de respuesta sobre las etiquetas de las opciones, resolviendo cada decisión en una sola pasada de forward. Esto reduce drásticamente el coste por decisión frente a un modelo generativo que tendría que emitir una respuesta textual completa.

El mecanismo de calibración incluye relecturas condicionales: en los modos `aa` y `decision_index`, si la probabilidad máxima de una respuesta de texto queda por debajo de 0,90 (con prompts de hasta 2.000 tokens), la decisión se lee una segunda vez; en todos los modos, si una respuesta sobre imagen queda por debajo de 0,80, se relee con un presupuesto de imagen mayor. Las métricas `passes_per_decision` y `processed_input_tokens` contabilizan estas pasadas adicionales. Las preguntas de tipo caja generan su caja con hasta 32 tokens. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Decisiones de elección (`choice`): selecciona una opción entre un conjunto de hasta 255 alternativas con nombre, devolviendo probabilidad por opción.
- Decisiones binarias (`noul`): devuelve la probabilidad de que una afirmación sea verdadera.
- Decisiones de puntuación (`score`): asigna un nivel ordinal sobre una escala declarada, con su distribución de probabilidad.
- Procesamiento multimodal: acepta imágenes junto al registro (fotos, capturas de pantalla, documentos escaneados, gráficos) y responde preguntas de decisión sobre ellas.
- Decisiones de tipo caja (box): localiza una región en la imagen generando hasta 32 tokens de coordenadas.
- Modos de operación `aa` y `decision_index` con relectura de refuerzo ante baja confianza.
- Calibración explícita: el modelo expone probabilidades, no solo etiquetas, lo que permite umbrales de confianza y abstención.
- No genera texto libre de forma general; la salida es una distribución sobre opciones.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de categorías con nombre (hasta 255) y devuelve la probabilidad de cada una en una sola pasada, lo que permite enrutamiento automático con umbral de confianza y escalado a humano cuando la probabilidad máxima es baja.
- Revisión de políticas y cumplimiento documental: dada una política y un documento, se formulan preguntas sí/no (`noul`) sobre si el documento cumple cada cláusula, obteniendo probabilidades calibradas para auditoría.
- Evaluación ordinal de calidad: con una escala declarada (por ejemplo, cinco niveles de severidad), el modelo devuelve la distribución sobre los niveles, útil para priorización de incidencias o scoring de contenido.
- Procesamiento de documentos escaneados y formularios: al aceptar imágenes junto al registro, puede decidir si un campo de un formulario escaneado es legible, si una firma está presente o a qué categoría pertenece un documento.
- Análisis de capturas de pantalla y gráficos: preguntas de decisión sobre gráficos (por ejemplo, si una serie supera un umbral) y localización de regiones mediante el modo caja, aplicable a automatización de interfaz y computer-use.
- Enrutamiento en pipelines de agentes: como componente de decisión de bajo coste (un token por decisión) que selecciona la siguiente acción o herramienta entre un conjunto finito de opciones, con probabilidades para controlar la confianza.
- Moderación y triaje de contenido multimodal: decisiones binarias y de elección sobre texto e imagen combinados, con relectura automática cuando la confianza es baja.

## Benchmarks y rendimiento

| Benchmark | Posicion | Ambito | Referencia |
|---|---|---|---|
| ImageJevBench v0.3.0, Composite | #1 de 46 | Modelos Jev-class de pesos abiertos (#2 de 55 incluyendo API) | Release v1.4.1 @d7f1b05a, medido 2026-10-28, temperatura de imagen 1.0 |
| ImageJevBench v0.3.0, Intelligence | #2 de 46 | Modelos Jev-class de pesos abiertos (#6 de 55 incluyendo API) | Release v1.4.1 @d7f1b05a |
| ImageJevBench v0.3.0, Capability | #2 de 46 | Modelos Jev-class de pesos abiertos (#6 de 55 incluyendo API) | Release v1.4.1 @d7f1b05a |
| JevBench (board 2026-10-28), Composite | #2 de 170 | Modelos Jev-class de pesos abiertos (#12 de 201 incluyendo API) | Release v1.1, medido 2026-10-04 |
| ImageJevBench Box track (PREVIEW), Box Capability | #1 de 4 | Sistemas Jev-class de pesos abiertos (#1 de 5 incluyendo API) | Release v1.4.1 via paquete de serving de H2O, medido 2026-10-29 |
| ImageJevBench computer-use track, Composite | #1 de 46 | Sistemas Jev-class de pesos abiertos (#3 de 55 incluyendo API) | Release v1.4.1 @d7f1b05a, medido 2026-10-28 |

Comparaciones citadas en la model card: en ImageJevBench Composite supera a Drex Max (Nace AI, 44,65), Jev 1.13.0 + images (TypeSafe, 26,43), Clef-Flash (Cloudflare, 20,41) y Liquid d1-3B (4,10). En JevBench Composite supera a d1 (Liquid AI, 72,82), Microsoft-Decision-1 (69,08), OpenAI Decisions (62,37) y pplx-decider-flash (Perplexity, 54,01). En Box Capability supera a Jev 1.14.0 (TypeSafe, 75,71). En computer-use supera a Liquid d1-3B (66,22) y Clef-Flash (55,29). No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,66 B de parámetros, en bf16 serían unos 9,3 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits unos 4,7 GB y en 4 bits unos 2,3 GB, estimaciones derivadas del tamaño de parámetros y no datos publicados por el autor.
- GPU recomendadas: la model card indica que se ha medido en una RTX PRO 6000 de 96 GB con `serve.sh`; con GPUs de menos memoria es necesario reducir `MAX_LEN`.
- Cabe en GPU de consumo: no confirmado por el autor; las builds MLX de terceros para Apple silicon (8-bit y 4-bit) y GGUF para llama.cpp apuntan a despliegue en hardware de consumo, pero no se publican requisitos mínimos.
- Opciones de despliegue: build propio de vLLM de H2O con per-request attention (recomendado por el autor, scripts `serve.sh`, `run_decision_index.sh` y `run_default.sh`); GGUF para llama.cpp; MLX para Apple silicon (repositorios de terceros); demo en Hugging Face Spaces sobre ZeroGPU.
- Latencia y throughput: no disponibles. La model card destaca que cada decisión consume un token de salida en una sola pasada, con relecturas adicionales solo en casos de baja confianza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (JevBench / ImageJevBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H2O-Lightning-4B | 4,66 B | No disponible | #1 de 46 ImageJevBench Composite; #2 de 170 JevBench Composite | Apache 2.0 | Pesos abiertos en Hugging Face |
| Jev 1.13.0 + images (TypeSafe) | No disponible | No disponible | 26,43 en ImageJevBench Composite (referencia citada) | No disponible | API |
| Drex Max (Nace AI) | No disponible | No disponible | 44,65 en ImageJevBench Composite (referencia citada) | No disponible | API |
| Liquid d1-3B (Liquid AI) | 3 B | No disponible | 4,10 en ImageJevBench Composite; 72,82 en JevBench Composite | No disponible | Pesos abiertos |
| Microsoft-Decision-1 | No disponible | No disponible | 69,08 en JevBench Composite | No disponible | API |

Las cifras de los competidores son las citadas en la model card de H2O-Lightning-4B; no se dispone de detalles adicionales de parámetros, contexto ni licencia de los modelos comparados.

## Limitaciones y advertencias

- El modelo no es un generador de texto general: solo responde decisiones tipadas; usarlo para generación libre no es su propósito y no hay datos sobre ese uso.
- Riesgo de alucinación en el sentido de decisiones mal calibradas: aunque devuelve probabilidades, la model card no publica métricas de calibración (ECE, Brier) fuera de los benchmarks Jev.
- La relectura de refuerzo en texto solo aplica a los modos `aa` y `decision_index` y con prompts de hasta 2.000 tokens; fuera de ese rango o en otros modos no hay segunda lectura.
- La relectura de imagen se dispara por debajo de 0,80 de probabilidad máxima, lo que incrementa el coste computacional en entradas de baja calidad.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de la del modelo base Qwen/Qwen3.5-4B.
- Las builds GGUF, MLX y la variante Nemotron Nano están creadas a partir de releases anteriores del modelo, no de la versión actual; el rendimiento puede diferir.
- El despliegue recomendado requiere un build propio de vLLM de H2O con per-request attention, lo que añade dependencia de un fork y complejidad operativa frente a un despliegue estándar.
- La medición de referencia se hizo en una GPU de 96 GB; en GPUs con menos memoria hay que reducir `MAX_LEN`, con impacto no cuantificado en calidad.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h2oai/h2o-lightning-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/h2oai/h2o-lightning-4b
- GGUF para llama.cpp: https://huggingface.co/h2oai/h2o-lightning-4b-gguf
- MLX 8-bit (terceros): https://huggingface.co/netprojects/h2o-lightning-4b-mlx-q8
- MLX 4-bit (terceros): https://huggingface.co/netprojects/h2o-lightning-4b-mlx-q4
- Variante sobre Nemotron Nano: https://huggingface.co/h2oai/h2o-lightning-4b-nemotron-nano
