# KvcHub/KaiLu-3-Pro

## Resumen

KaiLu 3 Pro es un modelo de lenguaje conversacional de aproximadamente 1.000 millones de parámetros (1.034.413.056 según los pesos en safetensors) entrenado desde cero por KvcHub. Se distribuye con arquitectura LFM2 en su disposición de capas, aunque el autor aclara que no contiene pesos de LFM2: la disposición se reutiliza únicamente como formato compatible con `Lfm2ForCausalLM`. Su tamaño lo hace ejecutable en un portátil, con un GGUF de unos 1,1 GB que corre en CPU y con mayor velocidad en Apple Silicon o GPU.

El modelo se posiciona como un asistente conversacional pequeño, entrenado en inglés y orientado a instrucciones, con soporte de un modo de razonamiento interno mediante etiquetas think cuando se le pide explícitamente. Su relevancia práctica está en el despliegue local de bajo coste: cabe en memoria de consumo general y se ofrece en formatos listos para llama.cpp, Ollama y LM Studio, además de Transformers.

La licencia es un punto crítico: aunque la model card menciona Apache 2.0 en el texto, los metadatos y el encabezado de acceso restringido remiten a la «KaiLu 3 Pro License», que limita el uso a fines personales y no comerciales sin permiso escrito previo. Esa contradicción debe resolverse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 36 capas: 24 capas de convolución corta con compuerta (kernel 3) y 12 capas de atención (una de cada tres); formato `Lfm2ForCausalLM` |
| Parametros totales | 1.034.413.056 (model card: 1.027.304.448) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con ventanas de 1.024 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits) publicado; bfloat16 en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | KaiLu 3 Pro License (uso personal no comercial); la model card menciona Apache 2.0 de forma contradictoria |
| Formato de pesos | safetensors (bfloat16), GGUF (Q8_0), archivos de configuración para Ollama (`Modelfile`, `template`, `params`) |

Otros datos técnicos: anchura oculta de 1.536, feed-forward SwiGLU de 4.096, 24 cabezas de consulta y 6 de clave-valor (grouped-query attention), QK-norm, RoPE con theta 1.000.000, vocabulario de 32.768 tokens (BPE a nivel de byte entrenado por KvcHub) y embeddings de entrada y salida compartidos.

## Arquitectura y entrenamiento

KaiLu 3 Pro combina capas de convolución corta con compuerta y capas de atención intercaladas (una de cada tres), una disposición propia de la familia LFM2 que reduce el coste de atención en secuencias cortas. Usa grouped-query attention con 24 cabezas de consulta y 6 de clave-valor, QK-norm y RoPE con theta de 1.000.000. El contexto de entrenamiento es de solo 1.024 tokens, lo que limita de forma directa el uso en conversaciones o documentos largos.

El entrenamiento se describe en cuatro fases. Primero, un modelo base de 329 millones de parámetros preentrenado desde cero con 6,6 mil millones de tokens de FineWeb-Edu, Cosmopedia v2, SlimPajama-6B (sin Books3), FineMath, Wikipedia y el corpus de annealing de OpenCoder; después se ajustó con conversaciones de smol-smoltalk y se alineó con DPO sobre UltraFeedback, HelpSteer2 y Anthropic HH-RLHF. Segundo, se amplió a 1B mediante una expansión que preserva la función (anchura de 1.024 a 1.536 y profundidad de 24 a 36 capas), partiendo del conocimiento del modelo de 329M. Tercero, hubo un preentrenamiento adicional con Dolmino Mix (texto web DCLM, StackExchange, artículos peS2o, FLAN y matemáticas). Cuarto, un ajuste fino con Tulu 3 (instrucciones con personas), MetaMathQA, GSM8K, MMLU, ARC-Challenge, HumanEval y General-Knowledge. La model card menciona además un añadido experimental de imagen (`vision_projector.*`) que Transformers ignora y que no funciona por sí solo.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat propio basado en `<|system|>`, `<|user|>` y `<|assistant|>`, y cierre de turno con `<|endoftext|>`.
- Instrucciones y conversación multi-turno, con temperatura recomendada entre 0 y 0,3 para respuestas estables.
- Razonamiento explícito opcional mediante etiquetas think, activado con un mensaje de sistema que indique el modo de razonamiento.
- Razonamiento matemático básico, entrenado con MetaMathQA y GSM8K.
- Conocimiento general y respuesta a preguntas de tipo MMLU y ARC-Challenge por el ajuste fino recibido.
- Generación de código a pequeña escala, por el corpus de OpenCoder y HumanEval en el ajuste fino.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso autónomo: no disponible; solo razonamiento interno acotado por etiquetas think.
- Capacidades multilingües: limitadas al inglés.
- Visión: no operativa; existen tensores de un proyector experimental que no funcionan de forma independiente.

## Casos de uso

- Asistente personal local: ejecutable con Ollama o llama.cpp en un portátil, sirve para consultas y conversación en inglés sin conexión ni coste de API, gracias a su GGUF de 1,09 GB.
- Prototipado de chatbots en inglés: su plantilla de chat y su formato de turno definido permiten montar un servidor compatible con la API de OpenAI con `llama-server` y validar flujos conversacionales antes de migrar a un modelo mayor.
- Educación y experimentación: al ser un modelo pequeño entrenado desde cero y con pesos abiertos, es útil para estudiar el efecto de la expansión de 329M a 1B y del ajuste con DPO en un entorno de recursos limitados.
- Prácticas de ajuste fino: con 1B de parámetros y bfloat16 en 2,07 GB, se puede reentrenar o aplicar LoRA en una GPU de consumo para tareas acotadas de clasificación o extracción en inglés.
- Generación de código asistida en local: para autocompletar fragmentos pequeños o explicar código, siempre que se acepte su calidad limitada y se valide la salida.
- Razonamiento matemático guiado: activando el modo de razonamiento con etiquetas think se puede usar para resolver problemas de aritmética y álgebra sencillos en un contexto educativo, con verificación humana.
- Demos y entornos sin GPU: al correr en CPU, encaja en estaciones de trabajo modestas o en pruebas dentro de contenedores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita GSM8K, MMLU, ARC-Challenge y HumanEval como parte del ajuste fino, pero no aporta puntuaciones. El autor solo indica cualitativamente que con temperatura entre 0 y 0,3 se obtienen las mejores respuestas y que a 0,7 el modelo «divaga».

## Requisitos de hardware

- VRAM estimada: unos 2,1 GB para bfloat16 en Transformers; alrededor de 1,1 GB para el GGUF Q8_0 en llama.cpp u Ollama (sin contar el contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4060 y superiores.
- GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPU con memoria unificada.
- CPU: ejecutable en CPU con llama.cpp; el autor indica que es rápido en CPU y más rápido en Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI), Ollama (`ollama run hf.co/KvcHub/KaiLu-3-Pro`), LM Studio y Transformers 4.54 o superior.
- Latencia y throughput: no disponibles de forma numérica. El contexto de 1.024 tokens y el tamaño de 1B sugieren latencias bajas en hardware de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KaiLu 3 Pro | ~1,03B | 1.024 tokens (entrenamiento) | KaiLu 3 Pro License (no comercial); Apache 2.0 mencionada de forma contradictoria | Hugging Face, GGUF, Ollama |
| SmolLM2-1.7B (HuggingFaceTB) | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face, GGUF, amplio ecosistema |
| Qwen2.5-1.5B (Alibaba) | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Llama 3.2 1B (Meta) | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, GGUF, amplio ecosistema |

Los datos de los modelos comparados provienen del conocimiento general y no de la información proporcionada; no se dispone de comparaciones de rendimiento con KaiLu 3 Pro.

## Limitaciones y advertencias

- Ambigüedad de licencia grave: la model card afirma Apache 2.0, pero los metadatos y el acceso restringido imponen la KaiLu 3 Pro License, que prohíbe el uso comercial (productos de pago, APIs, trabajo interno de empresa o para clientes) sin permiso escrito de KvcHub. Hay que tratar el uso comercial como no permitido hasta aclararlo.
- Contexto muy corto: 1.024 tokens de entrenamiento, insuficiente para documentos largos, conversaciones extensas o RAG con muchos fragmentos.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación alto por su tamaño; el autor recomienda temperaturas de 0 a 0,3 y advierte que a 0,7 el modelo divaga.
- Capacidad limitada en matemáticas, código y razonamiento multi-paso frente a modelos de 1-2B más modernos con contextos mucho mayores.
- El proyector de visión incluido es experimental, no funcional de forma autónoma y no debe considerarse una capacidad real.
- Sesgos: no se documentan evaluaciones de sesgo; los datos de alineación (UltraFeedback, HH-RLHF) no garantizan un comportamiento libre de sesgos.
- Tracción mínima: 136 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni validación externa.
- Entrenado con ventanas de 1.024 tokens: ampliar el contexto en inferencia puede degradar la coherencia aunque el RoPE lo permita técnicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KvcHub/KaiLu-3-Pro
- Licencia: https://huggingface.co/KvcHub/KaiLu-3-Pro/blob/main/LICENSE
- Sitio del autor: https://kvchub.com
- Contacto del autor: hello@kvchub.com
