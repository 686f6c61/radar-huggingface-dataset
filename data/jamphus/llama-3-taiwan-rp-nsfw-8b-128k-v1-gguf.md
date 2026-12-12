# Jamphus/Llama-3-Taiwan-RP-NSFW-8B-128k-v1-GGUF

## Resumen

Llama-3-Taiwan-RP-NSFW-8B-128k-v1 es un ajuste fino (fine-tuning) del modelo yentinglin/Llama-3-Taiwan-8B-Instruct-128k, desarrollado por el usuario Jamphus y publicado en Hugging Face. Se trata de un modelo de 8.030.277.632 parámetros orientado a la generación de texto conversacional en chino tradicional de Taiwán, especializado en roleplay (juego de rol) de contexto largo y con contenido para adultos (NSFW). El modelo parte de la arquitectura Llama 3 con 8B parámetros y conserva la ventana de contexto extendida de 131.072 tokens del modelo base.

El problema que resuelve es la falta de modelos de roleplay nativos en chino tradicional de Taiwán que mantengan coherencia narrativa en conversaciones largas y que no rechacen contenido adulto. El autor entrenó mediante QLoRA de 4 bits sobre 9.086 segmentos de diálogo multirround (aproximadamente 34 millones de tokens), con una mayoría de corpus nativo en chino tradicional (81,4%) y una porción de material traducido y localizado desde japonés e inglés (18,6%). La versión publicada es una colección de cuantizaciones GGUF (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) pensada para su despliegue en llama.cpp, LM Studio y SillyTavern.

Es relevante ahora porque combina tres factores poco habituales en modelos de este tamaño: contexto nativo de 128K preservado tras el ajuste fino, entrenamiento específico para roleplay en chino tradicional sin contaminación de caracteres simplificados, y una licencia Llama 3 que permite uso comercial bajo condiciones. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, por lo que su validación por la comunidad es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), ajuste fino QLoRA 4 bits |
| Parametros totales | 8.030.277.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (max_position_embeddings); entrenado con secuencias de hasta 8.192 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | Chino tradicional de Taiwán (zh); el modelo base soporta además inglés y chino simplificado, aunque el ajuste fino está orientado al chino tradicional |
| Licencia | Llama 3 Community License |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama 3 con 8B parámetros, heredado del modelo base yentinglin/Llama-3-Taiwan-8B-Instruct-128k. El ajuste fino se realizó con Unsloth en configuración QLoRA de 4 bits, con rango r=16, lora_alpha=32, aplicado a todas las capas lineales (q, k, v, o, gate, up, down_proj), precisión bf16 y optimizador adamw_8bit. Tras el entrenamiento, los adaptadores se fusionaron de forma no destructiva (merge_and_unload) sobre los pesos BF16 originales en CPU, verificando que se preservaban los parámetros de RoPE del contexto largo (rope.freq_base = 15296098.0) y max_position_embeddings = 131072.

El conjunto de entrenamiento consta de 9.086 segmentos de diálogo multirround, aproximadamente 34 millones de tokens, con una mediana de 3.824 tokens por segmento y un 100% de las muestras por debajo de 8.192 tokens. La composición es 81,4% de corpus nativo en chino tradicional (silicon-based-girlfriend-dataset con 5.794 segmentos, role-play-chinese con 800 y Traditional_Chinese_roleplay_chat_Dataset con 800) y 18,6% de material localizado desde japonés e inglés (Synthetic-Japanese-Roleplay-NSFW de Aratako en dos variantes, 1.200 y 171 segmentos, y Charcard-Roleplay-ShareGPT-NSFW con 321). Se aplicó OpenCC s2twp para la conversión a chino tradicional de Taiwán, sustitución de términos de uso continental, filtrado de rechazos, bucles y fugas de prompt, y deduplicación entre conjuntos. El entrenamiento fue de 1 epoch (568 pasos, batch efectivo de 16, LR coseno de 1,5e-4) con pérdida calculada únicamente sobre las respuestas del asistente (train_on_responses_only), alcanzando una loss final de 1,065. No se aplicó abliteration ni RLHF/DPO; la baja tasa de rechazo proviene del propio corpus de SFT.

## Capacidades

- Generación de texto conversacional multirround en chino tradicional de Taiwán, con registro narrativo y de roleplay.
- Roleplay de personaje con mantenimiento de persona y contexto a lo largo de conversaciones largas.
- Contenido para adultos (NSFW) en ficción interactiva, sin rechazos sistemáticos derivados del ajuste fino.
- Contexto largo: soporta hasta 131.072 tokens nativamente, aunque el entrenamiento se limitó a 8.192 tokens por muestra.
- Narrativa extensa y descripciones detalladas, con énfasis en fluidez y bajo tono moralizante.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni razonamiento multi-paso documentadas.
- No dispone de visión ni audio.
- Capacidad multilingüe limitada al chino tradicional como idioma principal; el modelo base tiene competencia en inglés y chino simplificado, pero el ajuste fino no la refuerza.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo se conecta vía la API Chat Completions de LM Studio (http://localhost:1234/v1) y mantiene personajes coherentes en sesiones largas gracias al contexto de 128K y a los 9.086 diálogos de entrenamiento.
- Ficción interactiva para adultos: adecuado para narrativa serializada con continuidad argumental, ya que el contexto largo permite arrastrar tramas y descripciones previas sin truncar.
- Creación de personajes y tarjetas de rol: el corpus incluye aperturas de personaje diversas y material de character cards, lo que facilita generar y desarrollar fichas de personaje consistentes.
- Escritura asistida de narrativa en chino tradicional: útil para autores que necesitan generar diálogos y descripciones en registro taiwanés, con la ventaja de que el modelo evita caracteres simplificados y términos continentales.
- Prototipado de chatbots de acompañamiento emocional o de personaje: el modelo mantiene tono afectivo y conversacional, aunque requiere moderación externa para producción.
- Investigación sobre ajuste fino de contexto largo: sirve como caso de estudio de preservación de RoPE y max_position_embeddings tras QLoRA, con documentación detallada del proceso.
- Evaluación de técnicas de localización lingüística: el pipeline de OpenCC s2twp y sustitución de términos es replicable para otros proyectos de adaptación al chino tradicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de roleplay, y el repositorio registra cero descargas y cero likes, por lo que no existe validación externa.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: F16 ~15 GB, Q8_0 ~8 GB, Q6_K ~6,2 GB, Q5_K_M ~5,4 GB, Q4_K_M ~4,6 GB (tamaños de archivo declarados por el autor; la VRAM real incluye el KV cache).
- GPU recomendadas: para Q8_0 con contexto medio, 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4080); para Q6_K, 12 GB permite contexto largo con holgura; para Q4_K_M, 6-8 GB (RTX 3060 8GB, RTX 4060).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde Q4_K_M hacia arriba; el autor recomienda Q6_K como opción principal para 12 GB de VRAM.
- Opciones de despliegue: llama.cpp, LM Studio (con API Chat Completions), SillyTavern como frontend, y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para esta colección GGUF.
- Latencia y throughput: no disponibles. El autor sugiere usar KV cache en Q8_0 y ajustar la longitud de contexto entre 8.192 y 32.768 tokens según la VRAM disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-Taiwan-RP-NSFW-8B-128k-v1 (este) | 8,03B | 131.072 | Roleplay NSFW en chino tradicional | Llama 3 | GGUF en HF, 0 descargas |
| yentinglin/Llama-3-Taiwan-8B-Instruct-128k (base) | 8B | 131.072 | Instrucción general en chino tradicional | Llama 3 | HF, modelo de referencia de la comunidad taiwanesa |
| Modelos de roleplay en chino simplificado (categoría) | 7-8B | variable | Roleplay general | variable | múltiples en HF |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para este modelo ni datos en la información proporcionada sobre los alternativos. La diferencia principal frente al modelo base es el ajuste específico para roleplay NSFW y la preservación del contexto largo; frente a modelos de roleplay en chino simplificado, la ventaja declarada es la ausencia de contaminación por caracteres simplificados y términos continentales.

## Limitaciones y advertencias

- Contenido NSFW: el modelo está entrenado con material para adultos y no incorpora salvaguardas; no debe desplegarse en entornos accesibles a menores sin moderación externa.
- Riesgo de alucinación: como todo modelo de 8B sin RLHF, puede inventar detalles, contradecir el contexto o perder coherencia en conversaciones muy extensas.
- Sesgos: el corpus está dominado por un único dataset (63,8% de silicon-based-girlfriend-dataset), lo que puede sesgar estilos, personas y temáticas hacia ese origen.
- Limitación de contexto efectivo: aunque soporta 131.072 tokens, el entrenamiento se realizó con un máximo de 8.192 tokens por muestra, por lo que el rendimiento más allá de esa longitud no está validado.
- Limitación de idioma: el ajuste fino está orientado al chino tradicional de Taiwán; el rendimiento en otros idiomas o en chino simplificado puede degradarse respecto al modelo base.
- Licencia: Llama 3 Community License impone condiciones para uso comercial (entre ellas, la cláusula de 700 millones de usuarios mensuales y obligaciones de atribución); es necesario revisar los términos antes de un despliegue comercial.
- Sin validación comunitaria: cero descargas y cero likes; no hay evidencia externa de calidad ni de estabilidad en producción.
- Formato: solo se distribuyen pesos GGUF; no hay safetensors del ajuste fino publicados en este repositorio, lo que limita el reentrenamiento o la fusión posterior.
- Fecha de creación futura (2026-12-12) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Jamphus/Llama-3-Taiwan-RP-NSFW-8B-128k-v1-GGUF
- Modelo base: https://huggingface.co/yentinglin/Llama-3-Taiwan-8B-Instruct-128k
- Dataset: https://huggingface.co/datasets/RX5950XT/silicon-based-girlfriend-dataset
- Dataset: https://huggingface.co/datasets/Johnson8187/role-play-chinese
- Dataset: https://huggingface.co/datasets/Tarklanse/Traditional_Chinese_roleplay_chat_Dataset
- Dataset: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-Claude-4.5s-3.5k-formatted
- Dataset: https://huggingface.co/datasets/sinhal/Charcard-Roleplay-ShareGPT-NSFW
- Dataset: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-Claude-3.5s-15.3k-formatted
