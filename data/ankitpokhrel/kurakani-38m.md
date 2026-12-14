# ankitpokhrel/Kurakani-38M

## Resumen

Kurakani-38M es un modelo de lenguaje de 38 millones de parámetros entrenado desde cero por Ankit Pokhrel para nepali romanizado, es decir, nepali escrito con caracteres latinos ("k cha khabar?"). Se trata de un modelo base de estilo LLaMA, con tokenizador propio, código de arquitectura propio y datos de preentrenamiento propios, publicado bajo licencia Apache 2.0. Su relevancia radica en que los modelos públicos han visto muy poco nepali romanizado: según el autor, este modelo de 38M supera en bits por carácter (BPC) a modelos públicos de 20 a 50 veces su tamaño.

El modelo emplea una arquitectura decoder de 12 capas, d_model de 512, 8 cabezas de atención con 4 cabezas KV (GQA), SwiGLU, RoPE, RMSNorm y embeddings atados, con una ventana de contexto de 512 tokens. Fue entrenado con 75 millones de tokens de nepali romanizado limpio procedente de Reddit, comentarios de YouTube, texto web (FineWeb-2 `npi_Latn`), tuits y reseñas.

Es un proyecto de aprendizaje, no un modelo conversacional: continúa texto en el estilo de comentarios de redes sociales y no sigue instrucciones. Para uso conversacional el autor remite a Kurakani-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo LLaMA: 12 capas, d_model 512, 8 cabezas con 4 cabezas KV (GQA), SwiGLU (d_ff 1344), RoPE, RMSNorm, pre-norm, embeddings atados |
| Parametros totales | 41.562.624 (etiquetado como 38M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Nepali romanizado (ne) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de estilo LLaMA con 12 capas, dimensión de modelo 512, 8 cabezas de atención con 4 cabezas KV (GQA), SwiGLU con dimensión feed-forward de 1344, RoPE, RMSNorm, pre-norm y embeddings atados. El tokenizador es un BPE a nivel de bytes entrenado sobre el mismo texto, con 8.192 tokens y una media de 3,74 caracteres por token (el tokenizador de Qwen empaqueta el mismo texto a 3,22 caracteres por token).

Los datos de entrenamiento consisten en 75 millones de tokens de nepali romanizado limpio: subreddits nepaleses de Reddit, comentarios de YouTube, texto web de FineWeb-2 (`npi_Latn`), tuits y reseñas. El filtrado se realizó con una regla combinada con un identificador de idioma basado en vocabulario aprendido (95% de precisión y recall sobre tuits etiquetados por humanos) y posterior deduplicación. El entrenamiento constó de 4.600 pasos de 65K tokens (unas 4 pasadas), con learning rate de 8e-4, warmup y decaimiento coseno, durante 2,7 horas en una única GPU Kaggle T4. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, no instruccional).
- Especialización en nepali romanizado, incluyendo slang y registro de redes sociales.
- Manejo básico de inglés, presente en los datos de entrenamiento.
- Tokenizador propio optimizado para nepali romanizado (8.192 tokens, 3,74 caracteres por token).
- Sin soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Sin capacidades multilingües más allá de nepali romanizado e inglés.

## Casos de uso

- Investigación lingüística sobre nepali romanizado: el modelo permite medir perplejidad y BPC en un dominio con escasa cobertura en modelos públicos, sirviendo como línea base para estudios de normalización y variantes ortográficas.
- Generación de datos sintéticos de dominio: al estar entrenado solo con texto de redes sociales nepalesas, puede producir continuaciones para aumentar corpus de entrenamiento de modelos mayores, siempre con revisión humana por el riesgo de contenido sin sentido.
- Prototipado de autocompletado en aplicaciones de mensajería: con 512 tokens de contexto y un tamaño de 38M, puede ejecutarse en local para sugerir continuaciones de frases en nepali romanizado en chats o comentarios.
- Educación y experimentación: el repositorio incluye el código de arquitectura en PyTorch puro (`kurakani/`), lo que lo convierte en un caso práctico para aprender a entrenar un LLM desde cero (tokenizador, datos, entrenamiento en una T4).
- Evaluación comparativa de tokenizadores: su BPE de 8.192 tokens y 3,74 caracteres por token permite comparar eficiencia de tokenización frente a tokenizadores multilingües como el de Qwen (3,22 caracteres por token) en el mismo corpus.
- Filtrado y clasificación de texto nepali romanizado: como modelo base puede puntuar perplejidad de frases para construir un identificador de idioma o un filtro de calidad de corpus, aunque requeriría ajuste fino para uso en producción.

## Benchmarks y rendimiento

El autor publica una comparativa en bits por carácter (BPC) sobre texto de nepali romanizado reservado (menor es mejor):

| Modelo | Parametros | BPC |
|---|---|---|
| Kurakani-38M | 38M | 1,76 |
| Gemma 4 E2B | 2B | 2,80 |
| Qwen3.5-2B-Base | 2B | 2,87 |
| Qwen3.5-0.8B-Base | 0,8B | 2,96 |
| SmolLM2-360M | 360M | 3,10 |
| Gemma 3 1B | 1B | 3,14 |

El propio autor advierte de que el texto reservado procede de las mismas fuentes que los datos de entrenamiento, lo que favorece ligeramente al modelo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en fp32 (el tamaño del repo es de 0,2 GB); menos de 0,1 GB en fp16 o cuantizado.
- GPU recomendadas: cualquier GPU, incluida una Kaggle T4 o incluso CPU; el entrenamiento se realizó en una única T4 en 2,7 horas.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: el repositorio incluye código PyTorch propio (`kurakani/`) con dependencias de `tokenizers` y `regex`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPC en nepali romanizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurakani-38M | 38M | 512 | 1,76 | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M | No disponible | 3,10 | No disponible en la información | Hugging Face |
| Qwen3.5-0.8B-Base | 0,8B | No disponible | 2,96 | No disponible en la información | Hugging Face |
| Gemma 3 1B | 1B | No disponible | 3,14 | No disponible en la información | Hugging Face |

La comparativa se limita al BPC en nepali romanizado publicado por el autor; no hay datos de benchmarks estándar para ninguno de los modelos en la información disponible.

## Limitaciones y advertencias

- Modelo base únicamente: continúa texto en el estilo de comentarios de redes sociales; no sigue instrucciones.
- El contenido generado es a menudo sin sentido aunque la gramática parezca correcta.
- Refleja el lenguaje de Reddit y YouTube, incluidos slang y opiniones, con los sesgos asociados.
- Contexto muy limitado: 512 tokens.
- La evaluación en BPC usa texto de las mismas fuentes que el entrenamiento, lo que puede inflar los resultados.
- El tokenizador es menos eficiente que el de Qwen en el mismo texto (3,74 frente a 3,22 caracteres por token).
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está diseñado para producción conversacional.
- No se documentan cuantizaciones ni integración con motores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/ankitpokhrel/Kurakani-38M
- Modelo conversacional relacionado: https://huggingface.co/ankitpokhrel/Kurakani-2B
