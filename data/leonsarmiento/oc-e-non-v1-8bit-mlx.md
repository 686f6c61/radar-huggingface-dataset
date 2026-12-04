# leonsarmiento/Oc-e-Non-v1-8bit-mlx

## Resumen

Oc-e-Non-v1-8bit-mlx es una cuantización en 8 bits del modelo Oc-e-Non-v1, publicada por el usuario leonsarmiento como homenaje póstumo a Philipp Emanuel Weidmann (p-e-w), creador de la herramienta Heretic. El modelo original es una versión "tersificada" de Qwen3-4B-Instruct-2507, obtenida mediante ablación de rangos arbitrarios (ARA) con Heretic v2.1.0.dev0, que reduce la longitud media de respuesta aproximadamente un 50 % (212,3 frente a 413,9 tokens) manteniendo un rendimiento muy cercano al del modelo base. Esta versión concreta aplica una receta de cuantización uniforme de 8 bits con grupo de 64 y esquema afín, empaquetada para el framework MLX de Apple.

El modelo es un transformer denso de tipo Qwen3ForCausalLM con 4.022.468.096 parámetros, 36 capas, dimensión oculta de 2560 y atención GQA con 32 cabezas de consulta y 8 de clave/valor. Está pensado para ejecución local en hardware Apple Silicon mediante mlx_lm, LM Studio u oMLX, y su principal atractivo es ofrecer respuestas notablemente más concisas que el modelo base sin sacrificar calidad de forma apreciable.

Su relevancia actual radica en dos factores: por un lado, demuestra el uso práctico de técnicas de ablación de comportamiento sobre modelos abiertos de 4B; por otro, facilita el despliegue en equipos de sobremesa con memoria unificada, gracias a un único shard de 4,29 GB en formato MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM), 36 capas, hidden 2560, GQA 32 Q / 8 KV, head_dim 128, embeddings atados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Uniforme 8 bits, group size 64, afín (8,500 bits por peso) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del Qwen3-4B-Instruct-2507 base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (un solo shard, metadatos `format: mlx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso Qwen3 con 36 capas, dimensión oculta de 2560, atención con query grouping (32 cabezas de consulta y 8 de clave/valor, head_dim 128), embeddings atados y un vocabulario de 151.936 tokens. El modelo es exclusivamente de texto: no incluye torre de visión. La plantilla de chat es idéntica byte a byte a la del modelo fuente y se distribuye tanto en `tokenizer_config.json` como en `chat_template.jinja`.

El modelo original fue producido por p-e-w con Heretic v2.1.0.dev0 aplicando ablación de rangos arbitrarios (ARA) sobre Qwen/Qwen3-4B-Instruct-2507. Los parámetros de la ablación son: start_layer_index 14, end_layer_index 31, preserve_good_behavior_weight 0,3448, steer_bad_behavior_weight 0,1004, overcorrect_relative_weight 0,9811 y neighbor_count 14. Esta técnica modifica los pesos en un rango de capas intermedias para reducir la verbosidad del modelo sin reentrenamiento. La cuantización posterior a 8 bits con grupo de 64 y esquema afín fue realizada por leonsarmiento y empaquetada con mlx_lm (tipo nativo `qwen3`).

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3-4B-Instruct-2507.
- Respuestas deliberadamente concisas: la longitud media cae de 413,9 a 212,3 tokens, lo que la hace adecuada para interacciones donde la brevedad es prioritaria.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas de forma independiente en esta cuantización).
- Soporte de conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens).
- Plantilla de chat compatible con el ecosistema Qwen3, lo que facilita su integración en pipelines existentes.
- Ejecución nativa en Apple Silicon mediante MLX.
- No incluye visión, audio ni tool calling documentado específicamente en esta model card.

## Casos de uso

- Asistentes locales en Mac: el modelo cabe en un único shard de 4,29 GB y se ejecuta con mlx_lm, LM Studio u oMLX en equipos Apple Silicon con memoria unificada de 8 GB o superior, lo que permite asistentes privados sin conexión.
- Generación de resúmenes y respuestas breves: gracias a su entrenamiento orientado a la concisión, es útil en interfaces donde se esperan contestaciones de una o dos frases, como chatbots de FAQ o asistentes de terminal.
- Procesamiento de documentos largos: con 262.144 tokens de contexto puede ingerir manuales, contratos o hilos completos de conversación y responder preguntas concretas sobre ellos.
- Automatización de tareas de texto en pipelines locales: al ser un modelo pequeño y cuantizado, puede integrarse en scripts de procesamiento por lotes (clasificación, extracción, reformulación) sin depender de APIs externas.
- Educación y experimentación: sirve como banco de pruebas para estudiar el efecto de técnicas de ablación (Heretic ARA) comparando sus salidas con las del Qwen3-4B original.
- Prototipado rápido de aplicaciones de chat: la plantilla idéntica al modelo fuente permite intercambiar entre esta cuantización y el modelo original sin cambiar el código de integración.
- Despliegue en entornos con recursos limitados: al ser una cuantización de 8 bits, reduce el uso de memoria frente al modelo en bf16 manteniendo una calidad cercana.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los reportados por el autor del modelo fuente:

| Metrica | Oc-e-Non-v1 | Qwen3-4B-Instruct-2507 (base) |
|---|---|---|
| Longitud media de respuesta (tokens) | 212,3 | 413,9 |
| PIQA acc_norm | 0,7535 | 0,7595 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Tampoco hay mediciones de latencia o throughput para esta cuantización concreta.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 4,3 GB y el shard cuantizado 4,29 GB; se recomienda al menos 6-8 GB de memoria unificada para inferencia con contexto moderado.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) por el uso de MLX; no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; en GPUs NVIDIA no es el formato adecuado.
- Opciones de despliegue: mlx_lm (nativo), LM Studio, oMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta versión MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración de generación sugerida por el autor: temperatura 0,7, top_p 0,8, top_k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Oc-e-Non-v1-8bit-mlx (este) | 4,02B | 262.144 | MLX 8-bit | Apache 2.0 | Tersificado, respuestas ~50 % más cortas |
| p-e-w/Oc-e-Non-v1 | 4,02B | 262.144 | safetensors (bf16/fp) | Apache 2.0 | Modelo fuente sin cuantizar |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | 262.144 | safetensors | Apache 2.0 | Modelo base original, respuestas más largas |
| Qwen3-4B en 8 bits (otras cuantizaciones) | 4,02B | 262.144 | GGUF/MLX | Apache 2.0 | Sin tersificación; PIQA y longitud de respuesta diferentes |

La comparación directa con otros modelos de 4B (Llama 3.2 3B, Phi-3.5-mini, Gemma 2 2B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: no procesa imágenes, audio ni vídeo.
- La tersificación puede provocar respuestas demasiado escuetas en tareas que requieren explicaciones detalladas; el autor advierte que el modelo es "deliberadamente conciso".
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en tareas de conocimiento factual y matemáticas complejas.
- Sesgos: no se documentan evaluaciones de sesgo; se heredan los del Qwen3-4B-Instruct-2507 original.
- Idiomas: no se especifica la cobertura lingüística en esta model card; conviene verificar el comportamiento en castellano antes de usarlo en producción.
- Formato MLX: no es directamente compatible con stacks CUDA (vLLM, TGI, llama.cpp) sin conversión previa.
- El modelo está pensado para Apple Silicon; el rendimiento en otros entornos no está documentado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones del modelo base Qwen3-4B-Instruct-2507 por si hubiera cláusulas adicionales.
- Repositorio con muy pocas descargas (33) y sin likes: no hay validación comunitaria amplia de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/leonsarmiento/Oc-e-Non-v1-8bit-mlx
- Modelo fuente: https://huggingface.co/p-e-w/Oc-e-Non-v1
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Heretic (sitio del proyecto): https://heretic-project.org
