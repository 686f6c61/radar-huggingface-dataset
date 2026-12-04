# holycrunch/smollm2-finetuned-chat-instruct-full

## Resumen

`holycrunch/smollm2-finetuned-chat-instruct-full` es un ajuste fino (fine-tuning) de un modelo de la familia SmolLM2, publicado por el usuario holycrunch en Hugging Face. El nombre sugiere que se trata de una variante afinada para conversación e instrucciones ("chat-instruct"), partiendo de una base SmolLM2. El repositorio contiene pesos en formato safetensors con arquitectura declarada como llama y un total de 134.515.008 parámetros, lo que lo sitúa en la gama de modelos pequeños (aproximadamente 135 millones de parámetros), coherente con la variante SmolLM2-135M de Hugging Face.

El modelo es relevante por su tamaño reducido, que permite ejecución en hardware muy modesto (incluso CPU o GPUs de consumo con poca VRAM), lo que lo hace atractivo para prototipado rápido, experimentación educativa y despliegue en entornos con recursos limitados. Sin embargo, al tratarse de un fine-tuning comunitario sin model card detallada, la información sobre datos de entrenamiento, licencia, idiomas y metodología es escasa o inexistente.

No se dispone de información publicada sobre el proceso de entrenamiento, la composición del dataset, ni resultados de benchmarks. La ficha se completa con los datos verificables del repositorio y con las características conocidas de la arquitectura base SmolLM2, indicando explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2, declarada como llama en los tags) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base SmolLM2-135M soporta 8192 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantización posterior a GGUF/4-bit/8-bit mediante herramientas estándar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con aproximadamente 135 millones de parámetros, coherente con la variante SmolLM2-135M desarrollada por Hugging Face. Los tags del repositorio indican `llama` y `safetensors`, lo que confirma el formato de pesos y la familia arquitectónica. No se dispone de información sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni vocabulario, más allá de lo que se puede inferir de la base SmolLM2-135M (que emplea atención con RoPE, SwiGLU y normalización RMSNorm, típicos de la familia).

No hay información publicada sobre el dataset de fine-tuning, el número de tokens utilizados, si se aplicaron técnicas de RLHF, DPO o SFT supervisado, ni sobre innovaciones técnicas específicas. El nombre "full" podría indicar un fine-tuning completo (no LoRA), pero esto no está confirmado en la información disponible. Tampoco se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional e instruccional, presumiblemente orientada a diálogo multi-turno por el sufijo "chat-instruct".
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño del modelo (135M parámetros).
- Generación de código y matemáticas elementales, con calidad limitada por la escala.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Prototipado rápido de chatbots: el modelo puede integrarse en entornos de desarrollo para validar flujos conversacionales antes de escalar a modelos mayores, gracias a su reducido tamaño y facilidad de despliegue.
- Experimentación educativa: útil para estudiar el comportamiento de modelos pequeños ajustados a instrucciones, comparar fine-tunings y analizar sesgos en modelos de 135M parámetros.
- Despliegue en dispositivos con recursos limitados: al caber en CPU y GPUs de consumo con poca VRAM, puede ejecutarse en Raspberry Pi, portátiles sin GPU dedicada o entornos edge para tareas de generación de texto simple.
- Generación de respuestas cortas en asistentes locales: adecuado para autocompletar, sugerencias breves o respuestas FAQ en aplicaciones de escritorio sin conexión.
- Pruebas de pipelines de inferencia: sirve como modelo de referencia para validar integraciones con vLLM, llama.cpp, Ollama o TGI antes de migrar a modelos mayores.
- Filtrado y clasificación de texto ligero: puede adaptarse mediante prompting para tareas de etiquetado simple o moderación básica en entornos con latencia estricta.
- Investigación sobre fine-tuning: útil como caso de estudio de ajuste completo sobre una base pequeña, para analizar olvido catastrófico y degradación de capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 (135M parámetros × 2 bytes), ~0,15 GB en int8 y ~0,08 GB en int4, sin contar overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100, H100 sin problema. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama (previa conversión a GGUF), vLLM, TGI, transformers con PyTorch. La conversión a GGUF es necesaria para llama.cpp/Ollama, ya que el repo solo publica safetensors.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño, se espera throughput alto (cientos de tokens por segundo en GPU moderna) y latencia baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| holycrunch/smollm2-finetuned-chat-instruct-full | 134,5M | no disponible | no disponible | Hugging Face (23 descargas) |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | 8192 tokens | Apache 2.0 | Hugging Face (ampliamente usado) |
| Qwen2.5-0.5B-Instruct | 494M | 32768 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1B | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa se basa en características conocidas de los modelos alternativos; no hay datos de rendimiento del modelo evaluado para comparar benchmarks. El modelo de holycrunch carece de licencia e idiomas declarados, lo que supone una desventaja frente a las alternativas con licencia Apache 2.0.

## Limitaciones y advertencias

- Ausencia de model card: no se documentan datos de entrenamiento, metodología, idiomas ni licencia, lo que dificulta la evaluación rigurosa y el uso comercial.
- Licencia no disponible: sin licencia explícita, el uso comercial es incierto y potencialmente restringido; conviene contactar con el autor antes de usarlo en producción.
- Riesgo de alucinación: como todo modelo de 135M parámetros, la coherencia factual es limitada y la probabilidad de inventar información es alta, especialmente en dominios especializados.
- Capacidad limitada: el tamaño reducido restringe razonamiento complejo, matemáticas avanzadas y generación de código no trivial.
- Contexto no confirmado: aunque la base SmolLM2-135M soporta 8192 tokens, no se garantiza que este fine-tuning preserve esa ventana; conviene validarlo empíricamente.
- Idiomas no declarados: no se puede asegurar un rendimiento multilingüe adecuado; probablemente esté sesgado hacia el idioma del dataset de ajuste (no documentado).
- Sesgos desconocidos: al no documentarse la composición del dataset, no se pueden identificar sesgos específicos de género, raza o ideología.
- Madurez del repositorio: 23 descargas y 0 likes indican poca validación comunitaria; no hay evidencia de uso en producción ni reportes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/holycrunch/smollm2-finetuned-chat-instruct-full
- Modelo base de referencia (SmolLM2-135M): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Variante instruct de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio SmolLM2 (GitHub): https://github.com/huggingface/smollm
