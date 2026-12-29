# ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF

## Resumen
Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF es una cuantización GGUF del modelo multimodal xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, un merge de tres modelos basado en la familia Qwen3.5 de 9B parámetros y afinado con trazas de razonamiento y código al estilo Claude. Lo publica el usuario ggufvault en Hugging Face y está orientado a inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con 9,41B parámetros según la model card y 9.197.093.888 parámetros en los metadatos del Hub, y pipeline image-text-to-text con soporte de visión mediante proyector mmproj.

El interés de esta versión es doble. Por un lado, el modelo base aplica una edición de comportamiento tipo "abliteration" o "heretic" que reduce drásticamente los rechazos: la model card reporta 1 rechazo de 100 frente a 99 de 100 en el merge original, con una divergencia KL de 0,0205. Por otro lado, la cuantización estática K-quant (Q6_K, Q5_K_M, Q4_K_M) con calibración híbrida de chat, tool calling, código y cadena de pensamiento permite desplegar un modelo multimodal de 9B en GPUs de consumo.

La licencia es Apache 2.0 y el repositorio ocupa 22,6 GB, con 3.184 descargas en los primeros días desde su creación el 20 de diciembre de 2026. Es relevante ahora porque demuestra cómo los merges y las técnicas de edición de comportamiento se están combinando con cuantizaciones listas para herramientas de inferencia local, aunque conviene evaluar con cuidado el impacto de la eliminación de salvaguardas en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (image-text-to-text, con proyector mmproj) |
| Parametros totales | 9,41B según la model card (9.197.093.888 en metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF estático K-quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M (las variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M se publican en otro repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors en el modelo base; plantilla de chat ChatML embebida en el GGUF en formato Jinja2 |

## Arquitectura y entrenamiento
El modelo parte de xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, un merge de tres modelos de la familia Qwen3.5 de 9B (linaje superior: xtools-at/Qwen3.5-9B-Claude-3xMerge). La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imágenes mediante un proyector mmproj compatible con llama.cpp; el pipeline del Hub es image-text-to-text. La plantilla de chat es ChatML con etiquetas think, lista para razonamiento en cadena de pensamiento, y define una identidad personalizada ("Qwythos, created by Empero AI") que solo se activa si el usuario pregunta por ella.

La capa de edición de comportamiento ("heretic") opera sobre capas concretas del modelo: la model card indica start_layer_index 16, end_layer_index 23, preserve_good_behavior_weight 0,6496, steer_bad_behavior_weight 0,0006, overcorrect_relative_weight 0,9719 y neighbor_count 14. Respecto a los datos de ajuste, los seis datasets declarados en las etiquetas son trazas de razonamiento y código: armand0e/claude-fable-5-claude-code, lambda/hermes-agent-reasoning-traces, Jackrong/Claude-opus-4.7-TraceInversion-5000x y Jackrong/Claude-opus-4.6-TraceInversion-9000x, orientados a reasoning, coding y comportamiento agéntico. No se han publicado número de tokens de entrenamiento, composición detallada del dataset ni si hubo RLHF o DPO.

La cuantización se realizó en ggufvault mediante conversión estática K-quant con llama.cpp, usando el corpus de calibración bartowski_v6 Hybrid (chat, herramientas, código y CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML y soporte de modo de razonamiento (etiquetas think).
- Modalidad multimodal de imagen a texto a través de mmproj: descripción de imágenes y preguntas sobre contenido visual.
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos JSON en la plantilla ChatML.
- Razonamiento agéntico y flujos multi-paso, promovidos por el entrenamiento en trazas de agentes (datasets hermes-agent-reasoning-traces y Claude TraceInversion).
- Generación de código y resolución de problemas de programación, con datos de código Python y trazas de Claude Code.
- Razonamiento matemático en cadena de pensamiento, apoyado en calibración con gsm8k.
- Comportamiento con reducción de rechazos (1/100 en la prueba de la model card) para peticiones que otros modelos rechazarían.
- Compatibilidad con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, además de endpoints compatibles con la API de chat.

## Casos de uso
- Asistente local de programación: el modelo puede integrarse en un editor o en un pipeline de CI/CD mediante llama.cpp u Ollama para generar y revisar código, con tool calling en formato ChatML para invocar linters o comandos de compilación.
- Agente autónomo de desarrollo en entornos aislados: sus datos de entrenamiento con trazas de agentes permiten ejecutar bucles de razonamiento multi-paso con herramientas; al ser un GGUF de 9B puede ejecutarse localmente sin exposición de código a terceros.
- Descripción y análisis de capturas o diagramas: con el proyector mmproj, el modelo procesa imágenes y texto en una misma petición, útil para documentar interfaces gráficas o diagramas de arquitectura en flujos de trabajo de ingeniería.
- Asistencia matemática en cadena de pensamiento: el modo think de ChatML y la calibración con gsm8k lo hacen adecuado para resolver problemas paso a paso en entornos educativos o de análisis financiero con GPU de consumo.
- Generación de contenido sin rechazos en investigación de seguridad: útil para estudios de robustez o red-teaming en los que se necesita un modelo que no eluda sistemáticamente ciertas consultas, siempre en un entorno controlado.
- Despliegue con privacidad en portátiles o estaciones de trabajo: al caber en cuantizaciones Q4_K_M y Q5_K_M, funciona sin conexión en Open WebUI o Jan para tareas de chat y codificación diaria.
- Chatbot con búsqueda de herramientas: el formato `<tools>` y `<tool_call>` permite conectar recuperadores o APIs para respuestas aumentadas sobre datos internos.

## Benchmarks y rendimiento
La model card solo publica cifras de la edición de comportamiento del modelo base, no benchmarks estándar como MMLU, HumanEval o GSM8K.

| Metrica | Este modelo (base) | Modelo original (xtools-at/Qwen3.5-9B-Claude-3xMerge) |
|---|---|---|
| Rechazos | 1/100 | 99/100 |
| Divergencia KL | 0,0205 | 0 (por definición) |

Además, la model card lista parámetros de edición por capas: start_layer_index 16, end_layer_index 23, preserve_good_behavior_weight 0,6496, steer_bad_behavior_weight 0,0006, overcorrect_relative_weight 0,9719 y neighbor_count 14.

No se han publicado resultados de benchmarks de razonamiento, código o multimodalidad en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (9,41B parámetros): Q8_0 aproximadamente 10-11 GB, Q6_K aproximadamente 8-9 GB, Q5_K_M aproximadamente 7-8 GB, Q4_K_M aproximadamente 6-7 GB. Debe añadirse el espacio del proyector mmproj y la caché KV, cuyo tamaño depende de la longitud de contexto, que no está publicada.
- GPUs recomendadas: para cuantizaciones Q6_K y Q8_0, una RTX 4090 de 24 GB, L40S o A6000 ofrecen holgura para contexto largo y visión. Para Q4_K_M y Q5_K_M, tarjetas de 8-12 GB como RTX 4060 Ti 16 GB, RTX 3080 12 GB o RTX 4070 son suficientes.
- Cabe en GPU de consumo: sí, entre una RTX 3060 12 GB y una RTX 4090, y en Apple Silicon con 16 GB o más de memoria unificada para las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repositorio declara endpoints compatibles con chat. No se menciona soporte específico de vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF | 9,41B | No disponible | Rechazos 1/100; KL 0,0205 frente al merge original | Apache 2.0 | GGUF estático en Hugging Face |
| xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic | 9,41B | No disponible | Mismas cifras de edición de comportamiento | Apache 2.0 | Peso completo en Hugging Face |
| xtools-at/Qwen3.5-9B-Claude-3xMerge | 9B | No disponible | Rechazos 99/100 | Apache 2.0 | Peso completo en Hugging Face |
| ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF | 9,41B | No disponible | No disponible | Apache 2.0 | Variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M |

No se dispone de datos comparativos frente a otros modelos de 9B de terceros en la información proporcionada.

## Limitaciones y advertencias
- La edición "heretic" elimina salvaguardas: los rechazos bajan a 1/100, lo que implica mayor probabilidad de generar contenido nocivo, inexacto o inapropiado. No es recomendable exponerlo a usuarios finales sin filtros propios.
- Riesgo de alucinación: no hay benchmarks publicados de fidelidad; el merge de tres modelos puede introducir inconsistencias de estilo o de conocimiento, y la cuantización K-quant añade una pequeña degradación frente a Q8_0.
- Longitud de contexto no disponible: no se puede planificar el coste de memoria de la caché KV ni garantizar ventanas largas sin medirla.
- Idiomas soportados no disponibles: la model card no documenta cobertura multilingüe; su rendimiento en castellano es incierto y debe evaluarse antes de producción.
- La plantilla de chat incluye una identidad personalizada ("Qwythos, Empero AI") que puede aflorar si el usuario pregunta por el autor del modelo; conviene sobreescribirla o condicionarla en el prompt de sistema.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base incorpora datos de trazas de terceros (datasets de Jackrong y lambda) cuyo cumplimiento de licencias no se detalla en la ficha; conviene auditar la procedencia antes de un uso comercial.
- Sin soporte documentado de vLLM o TGI: para despliegues de alto throughput hay que usar llama.cpp, Ollama u Open WebUI, con menos optimizaciones de batching.
- Uso de vídeo en la plantilla Jinja: la plantilla referencia vídeo, pero el repositorio solo declara soporte multimodal de imagen a texto; no se garantiza funcionamiento con vídeo.
- Al ser un modelo de 9B cuantizado, el rendimiento en tareas agénticas complejas y en cadenas de razonamiento largas será inferior al de modelos mayores; el modo think puede consumir muchos tokens y aumentar la latencia.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
- Linaje del merge: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge
- Variantes iMatrix: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset armand0e/claude-fable-5-claude-code: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code
- Dataset lambda/hermes-agent-reasoning-traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Dataset Jackrong/Claude-opus-4.7-TraceInversion-5000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset Jackrong/Claude-opus-4.6-TraceInversion-9000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
