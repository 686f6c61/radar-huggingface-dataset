# nafie-ai/Nafie-100M

## Resumen

Nafie-100M (denominado Nafie-102M en su model card) es un modelo de lenguaje de 102,3 millones de parámetros entrenado desde cero en turco por Bedirhan Gençaslan (nafie-ai). Su propósito principal es aplicar reglas, condiciones y excepciones sobre un texto dado y responder con o sin un paso explícito de razonamiento, controlable mediante etiquetas think. Es el hermano pequeño de Nafie-473M.

El modelo emplea una arquitectura transformer decoder-only con 16 capas y dimensión oculta de 640, atención grouped-query con 2 cabezas KV, QK-norm, RoPE parcial y FFN β-SwiGLU. Su ventana de contexto es de 2048 tokens y utiliza un tokenizador BPE turco de 32.768 tokens. Se distribuye bajo licencia Apache 2.0 con pesos en safetensors y código personalizado que requiere `trust_remote_code=True`.

Su relevancia radica en ser un ejemplo de modelo pequeño (sub-150M) especializado en razonamiento condicional en un idioma de recursos medios como el turco, con un modo de pensamiento conmutable que permite equilibrar precisión y coste computacional en despliegues ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, QK-norm, RoPE parcial y β-SwiGLU |
| Parametros totales | 102.269.568 (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones oficiales) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de arquitectura: 16 capas, hidden size 640, 10 cabezas de consulta de 64 dimensiones, 2 cabezas KV, FFN de 1920 con β-SwiGLU y β por token en [1/4, 4], RMSNorm centrado en cero sin sesgos ni dropout, tokenizador BPE turco de 32.768 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con dimensión oculta 640. La atención usa grouped-query attention con 10 cabezas de consulta y 2 cabezas KV, QK-norm y una puerta de salida elementwise. La codificación posicional es RoPE parcial (16 de 64 dimensiones, θ = 500) con longitudes de onda largas estiradas ×4 para cubrir el contexto de 2048 tokens. La feed-forward es β-SwiGLU con 1920 de dimensión intermedia y un β por token en el rango [1/4, 4]. La normalización es RMSNorm centrado en cero, aplicada en pre-norm y al final, sin sesgos ni dropout.

El preentrenamiento consumió aproximadamente 48.000 millones de tokens (6 épocas sobre un corpus turco de 7.900 millones de tokens) que incluye texto web (FineWeb), subtítulos, texto curado, texto académico, Wikipedia, matemáticas, el diccionario TDK y datos sintéticos. Se optimizó con Muon + AdamW, LR pico de 6e-3 con decaimiento lineal; la última época se repitió con decaimiento 1-sqrt y un 50 % de fuentes de alta calidad. El contexto se entrenó inicialmente a 512 tokens y se extendió directamente a 2048 con unos 2.000 millones de tokens adicionales y escalado de RoPE parcial. El ajuste de instrucciones se realizó durante 3 épocas sobre unos 87 millones de tokens de datos turcos: un conjunto sintético de aplicación de reglas con trazas de razonamiento (≈84 %), Turkish OpenOrca (≈7 %) y unos 70.000 ejemplos generados con Gemma y limpiados (≈8 %), con reproducción de texto de preentrenamiento para limitar el olvido.

## Capacidades

- Generación de texto en turco con formato conversacional de un solo turno.
- Aplicación de reglas, condiciones y excepciones sobre un texto proporcionado en el prompt.
- Modo de razonamiento conmutable mediante `enable_thinking` en `apply_chat_template`, que activa o desactiva las etiquetas think.
- Respuestas directas sin paso de razonamiento cuando el modo pensamiento está desactivado.
- Razonamiento de un solo paso; no soporta conversaciones multiturno de forma fiable.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al turco según la model card.

## Casos de uso

- Validación de políticas de devolución o garantía: el modelo recibe las reglas de una tienda y un caso concreto y determina si aplica una excepción, como en el ejemplo de la model card sobre un producto devuelto a los 10 días con el embalaje cerrado.
- Clasificación y aplicación de normativa interna: dado un reglamento y una situación, el modelo responde si la situación cumple o incumple una condición, útil para triaje documental en back-office.
- Extracción de decisiones condicionales en formularios: evaluar si una solicitud cumple los requisitos descritos en un texto de referencia, con salida directa o con traza de razonamiento según el modo elegido.
- Asistente de consulta sobre documentación turca: responder preguntas autocontenidas sobre un fragmento de texto normativo o técnico dentro del límite de 2048 tokens.
- Generación de respuestas con justificación auditable: activar el modo pensamiento para obtener la traza de razonamiento antes de la respuesta final en escenarios donde se requiere explicabilidad.
- Prototipado y experimentación en PLN turco: modelo pequeño (102M) adecuado para pruebas de ajuste fino, evaluación de técnicas de razonamiento o investigación sobre modelos compactos en idiomas de recursos medios.
- Despliegue en entornos con recursos limitados: inferencia en CPU para respuestas cortas o en GPU consumer, útil para demos locales y servicios de bajo volumen.

## Benchmarks y rendimiento

Evaluación zero-shot en el benchmark turco CETVEL, con prompts en el formato de chat del modelo, hasta 2000 ejemplos muestreados aleatoriamente por tarea y decodificación greedy para QA. La columna de Nafie-473M procede de su model card (datasets completos, prompts sin formato), por lo que las metodologías no son idénticas.

| Familia | Nafie-102M | Nafie-473M |
|---|---|---|
| Multiple-choice QA | 39,90 | 44,22 |
| Natural language inference | 36,00 | 36,34 |
| Extractive QA (exact match) | 0,22 | 0,42 |
| Text classification | 54,04 | 38,3 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos (102M parámetros × 4 bytes), más overhead de activaciones; el tamaño del repositorio es de 0,4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque su tamaño no justifica GPUs de datacenter.
- Cabe en GPU consumer y en CPU; el autor indica que la generación es rápida en GPU y aceptable en CPU para respuestas cortas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (método documentado por el autor). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el código personalizado y la ausencia de KV cache hacen que estas herramientas no estén soportadas de forma nativa según la información disponible.
- Latencia y throughput: no disponibles. Nota relevante: el código del modelo no implementa KV cache, por lo que la generación re-codifica la secuencia en cada paso, lo que penaliza respuestas largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nafie-102M | 102,3M | 2048 | Apache 2.0 | Hugging Face (nafie-ai/Nafie-100M) | Turco, razonamiento condicional, modo pensamiento conmutable |
| Nafie-473M | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Hugging Face (nafie-ai/nafie-473M) | Hermano mayor de la misma familia; mejores resultados en CETVEL según la model card |
| Otros modelos pequeños en turco | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Modelo de un solo turno: no es un modelo conversacional; el ajuste de instrucciones no incluyó conversaciones multiturno y no utiliza de forma fiable los turnos anteriores.
- El modo pensamiento puede inventar hechos: el autor señala que en sus pruebas el modo sin pensamiento fue más preciso porque el paso de razonamiento a veces alucina datos.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo turco: no se documenta capacidad multilingüe.
- Sin KV cache en el código: la generación re-codifica la secuencia en cada paso, lo que aumenta la latencia en respuestas largas.
- Riesgo de alucinación inherente a un modelo de 102M parámetros con datos de ajuste parcialmente sintéticos (≈84 % del conjunto de instrucciones).
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento con texto web (FineWeb) y datos sintéticos puede introducir sesgos no evaluados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el código personalizado requiere `trust_remote_code=True`, lo que implica ejecutar código del autor.
- Decodificación recomendada: greedy con `repetition_penalty=1.1`; no se garantiza buen comportamiento con muestreo.
- El nombre del repositorio (Nafie-100M) difiere del nombre en la model card (Nafie-102M); el recuento real de parámetros es 102.269.568.

## Enlaces

- Hugging Face: https://huggingface.co/nafie-ai/Nafie-100M
- Modelo hermano Nafie-473M: https://huggingface.co/nafie-ai/nafie-473M
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
