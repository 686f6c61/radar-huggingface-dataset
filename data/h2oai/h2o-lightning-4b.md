# h2oai/h2o-lightning-4b

## Resumen

H2O-Lightning-4B es un modelo de decisión de 4B parámetros desarrollado por H2O.ai sobre la base de Qwen3.5-4B. A diferencia de un modelo generativo convencional, su función es responder preguntas de decisión tipadas sobre un registro (un documento, un ticket, una póliza, una conversación) y sobre las imágenes que lo acompañan (fotos, capturas de pantalla, documentos escaneados, gráficos). Devuelve una probabilidad para cada opción en lugar de texto libre.

El modelo soporta tres tipos de decisión: elección entre opciones nombradas (hasta 255 por pregunta), sí/no con probabilidad de que una afirmación sea cierta, y puntuación ordinal sobre una escala declarada con su distribución de probabilidad. Cada decisión se resuelve leyendo un único token de salida en una pasada forward, sin generar texto, salvo excepciones puntuales de relectura cuando la confianza es baja.

Es relevante porque ataca un problema distinto al de los LLM generativos: la calibración de decisiones y la evaluación de riesgo en pipelines automatizados. Su posicionamiento en los tableros JevBench e ImageJevBench (edición v0.3.0) lo sitúa como referencia entre modelos open-weight de su clase, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B), adaptada a decisión tipada con lectura de log-probabilidades sobre etiquetas de opción |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible de forma explícita; las relecturas por baja confianza se aplican a prompts de hasta 2.000 tokens |
| Tipos de cuantizacion | GGUF (llama.cpp) y MLX 8-bit y 4-bit disponibles en repositorios de terceros; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con pipeline image-text-to-text, y se ajusta como modelo de decisión. En lugar de generar secuencias, lee el primer token de respuesta como log-probabilidades sobre las etiquetas de las opciones, de modo que cada decisión consume un único token en una pasada forward. Para las decisiones de tipo caja (box) sí genera hasta 32 tokens.

El proceso de decisión incorpora mecanismos de relectura condicionada por incertidumbre: en los modos `aa` y `decision_index`, si la probabilidad top cae por debajo de 0,90 y el prompt no supera los 2.000 tokens, la respuesta de texto se relee; en todos los modos, si una respuesta sobre imagen queda por debajo de 0,80, se relee con un presupuesto de imagen mayor. Los contadores `passes_per_decision` y `processed_input_tokens` registran estas repeticiones. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión de elección entre opciones nombradas, hasta 255 opciones por pregunta.
- Decisión binaria sí/no (`noul`) con probabilidad de veracidad de una afirmación.
- Decisión de puntuación ordinal sobre una escala declarada, con distribución de probabilidad completa.
- Procesamiento multimodal: documentos, tickets, pólizas, conversaciones, fotos, capturas de pantalla, documentos escaneados y gráficos.
- Decisiones de tipo caja (box) con generación de hasta 32 tokens.
- Salida calibrada en forma de probabilidades por opción, apta para umbrales y evaluación de riesgo.
- Modos de operación específicos: `aa`, `decision_index`, modo por defecto para JevBench y modo caja.
- Integración con vLLM mediante un build propio con atención por petición.
- Soporte de despliegue en llama.cpp (GGUF) y Apple silicon (MLX).
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso ni thinking mode.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica cada ticket en una de las categorías del sistema (hasta 255 opciones) devolviendo la probabilidad de cada una, lo que permite enrutar automáticamente y derivar a revisión humana los casos con confianza baja.
- Verificación documental en seguros o banca: dada una póliza o un contrato y una afirmación, el modo sí/no devuelve la probabilidad de que la afirmación sea cierta, útil para comprobaciones automáticas de cobertura o cumplimiento.
- Evaluación de riesgo crediticio o de fraude: el modo de puntuación ordinal asigna un nivel sobre una escala declarada con su distribución, lo que permite fijar umbrales de decisión y auditar la incertidumbre del modelo.
- Procesamiento de documentos escaneados y capturas: al aceptar imagen y texto, puede decidir sobre formularios, facturas o pantallas sin un pipeline OCR separado, releyendo a mayor resolución cuando la confianza es baja.
- Moderación de contenido y clasificación de conversaciones: el modo de elección permite etiquetar conversaciones multi-turno en categorías predefinidas con probabilidades comparables entre categorías.
- Automatización de computer-use: el track de computer-use de ImageJevBench evalúa decisiones sobre capturas de pantalla, aplicable a agentes que deben elegir la siguiente acción sobre una interfaz.
- Detección de cajas sobre imágenes: el modo box genera coordenadas para localizar regiones de interés en documentos o gráficos, con hasta 32 tokens de salida.

## Benchmarks y rendimiento

| Benchmark | Resultado o posicion |
|---|---|
| ImageJevBench v0.3.0, Composite (open-weight Jev-class) | #1 de 46 (frente a Drex Max 44,65; Jev 1.13.0 + images 26,43; Clef-Flash 20,41; Liquid d1-3B 4,10) |
| ImageJevBench v0.3.0, Intelligence (open-weight Jev-class) | #2 de 46 (por delante de Clef 47,40 y Liquid d1-3B 16,31) |
| ImageJevBench v0.3.0, Capability (open-weight Jev-class) | #2 de 46 (por delante de Clef 58,08 y Liquid d1-3B 47,78) |
| JevBench, Composite (open-weight Jev-class) | #2 de 170 (por delante de d1 de Liquid AI 72,82; Microsoft-Decision-1 69,08; OpenAI Decisions 62,37; pplx-decider-flash 54,01) |
| ImageJevBench Box track (PREVIEW), Box Capability | #1 de 4 (por delante de Jev 1.14.0, 75,71) |
| ImageJevBench computer-use track, Composite | #1 de 46 (por delante de Liquid d1-3B 66,22 y Clef-Flash 55,29) |

Los resultados corresponden a la release v1.4.1 (@d7f1b05a), medidos el 2026-10-28 con temperatura de imagen 1.0, salvo el track de caja (medido el 2026-10-29) y el tablero JevBench (release v1.1, medido el 2026-10-04). No se publican en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- El autor reporta el despliegue en una única GPU de 96 GB (RTX PRO 6000); con menos memoria es necesario reducir `MAX_LEN`.
- VRAM estimada para inferencia: no disponible de forma explícita; depende de la longitud de contexto configurada y del build de vLLM con atención por petición.
- GPU recomendadas: RTX PRO 6000 de 96 GB según la medición del autor; no se detallan otras GPU validadas.
- En consumer GPU: existen builds GGUF para llama.cpp y MLX 8-bit y 4-bit para Apple silicon, lo que permite ejecución en equipos de consumo, aunque el autor no publica cifras de memoria para esos formatos.
- Opciones de despliegue: build propio de vLLM con atención por petición (recomendado, con `serve.sh`), llama.cpp vía GGUF y MLX en Apple silicon.
- Latencia y throughput: no disponibles; el modelo está optimizado para una única pasada forward por decisión, con relecturas condicionadas por umbrales de confianza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Posicion en JevBench (Composite) |
|---|---|---|---|---|
| H2O-Lightning-4B | 4,66B | no disponible | Apache 2.0 | #2 de 170 open-weight |
| Microsoft-Decision-1 | no disponible | no disponible | no disponible | por detrás de H2O-Lightning-4B (69,08 frente al resultado del modelo) |
| d1 (Liquid AI) | no disponible | no disponible | no disponible | 72,82, por detrás de H2O-Lightning-4B |
| OpenAI Decisions | no disponible | no disponible | propietaria (API) | 62,37 |
| pplx-decider-flash (Perplexity) | no disponible | no disponible | propietaria (API) | 54,01 |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada; las cifras de JevBench corresponden al tablero del 2026-10-28.

## Limitaciones y advertencias

- No es un modelo generativo de texto: fuera de los modos `aa`, `decision_index` y caja, no produce respuestas en lenguaje natural, sino probabilidades sobre opciones predefinidas.
- La calibración depende de umbrales internos (0,90 para texto y 0,80 para imagen); por debajo de ellos se producen relecturas que incrementan latencia y coste.
- El límite de 2.000 tokens para la relectura de texto condiciona el comportamiento en prompts largos.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación no cuantificado en la información disponible; al emitir probabilidades, el riesgo se traslada a una confianza mal calibrada en dominios fuera de distribución.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe más allá de lo que herede de Qwen3.5-4B.
- Los builds GGUF y MLX proceden de releases anteriores del modelo, no de la versión actual, por lo que pueden diferir en comportamiento.
- El despliegue recomendado requiere un build específico de vLLM con atención por petición; no se garantiza compatibilidad con builds estándar.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de los benchmarks y tableros citados corresponden a mediciones del autor y deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h2oai/h2o-lightning-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/h2oai/h2o-lightning-4b
- GGUF para llama.cpp: https://huggingface.co/h2oai/h2o-lightning-4b-gguf
- MLX 8-bit (NetProjects): https://huggingface.co/netprojects/h2o-lightning-4b-mlx-q8
- MLX 4-bit (NetProjects): https://huggingface.co/netprojects/h2o-lightning-4b-mlx-q4
- Variante sobre otra base: https://huggingface.co/h2oai/h2o-lightning-4b-nemotron-nano
