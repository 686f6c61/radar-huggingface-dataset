# Convergent-ch/Quasar-Legion5.0-2.8B-Beta

## Resumen
Quasar-Legion5.0-2.8B-Beta es un modelo de chat en inglés desarrollado por Convergent, un laboratorio independiente con sede en Suiza, entrenado desde cero. Se trata de un modelo de mezcla de expertos (MoE) de tipo decoder con arquitectura Qwen2-MoE, que cuenta con 2,84B de parámetros totales pero solo unos 177,3 millones activos por token. Su interés radica en que explora una configuración MoE agresiva (64 expertos enrutados por capa, con 2 activos por token y un experto compartido adicional) entrenada en precisión FP8.

El modelo se publica en estado beta con un entrenamiento de preentrenamiento incompleto: 2.290 millones de tokens frente a los 10.950 millones planificados, lo que equivale a unos 13 tokens por parámetro activo. El propio autor indica que el modelo no supera a Quasar 3.2 Max, su modelo de chat denso de 805M, y que debe considerarse una versión temprana para evaluar la arquitectura. La longitud de contexto es de solo 1.024 tokens, el vocabulario de 32.768 tokens y la licencia es Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2MoeForCausalLM (decoder transformer MoE), 16 capas, hidden size 1024, 16 cabezas de atención y 4 KV heads (head size 64), RoPE |
| Parametros totales | 2.843.812.864 (unos 2,84B) |
| Parametros activos | 177,3M por token (210,8M contando la capa de salida independiente) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | BF16 (pesos safetensors), Q8_0 (GGUF); precisión de entrenamiento FP8 (e4m3/e5m2) para proyecciones de atención, experto compartido y capa de salida |
| Idiomas soportados | EN |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 5,7 GB) y GGUF (Q8_0, aprox. 3,0 GB) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen2-MoE: 16 capas decoder con 64 expertos SwiGLU enrutados por capa (tamaño 864), seleccionando 2 por token, más 1 experto compartido de tamaño 320 con compuerta sigmoide. El entrenamiento se realizó en precisión FP8 con una escala dinámica por tensor para las proyecciones de atención, el experto compartido y la capa de salida, mientras que los expertos enrutados se mantuvieron en BF16 y los pesos maestros en FP32, usando AdamW de 8 bits.

El preentrenamiento se hizo desde cero en 4.665 pasos de 524.288 tokens, sumando 2.290 millones de tokens. La mezcla de datos fue: texto educativo web de FineWeb-Edu (70 %), texto matemático de FineMath-4plus (13 %) y libros de texto sintéticos de Cosmopedia v2 (17 %). La pérdida de validación final fue 2,600 en la mezcla (FineWeb-Edu 2,882; FineMath 1,929; Cosmopedia 1,953). A continuación se realizó un ajuste fino de chat de 1.459 pasos con aproximadamente 191 millones de tokens (1,7 pasadas sobre un conjunto de 109M de tokens, dato este último ligeramente truncado en la información disponible).

## Capacidades
- Generación de texto y conversación en inglés con plantilla de chat integrada.
- Resolución de problemas de palabras y razonamiento básico (13 de 24 problemas de palabras en su prueba interna, frente a 15/24 de Quasar 3.2 Max).
- Generación de código y matemáticas de forma limitada, coherente con un preentrenamiento corto.
- Capacidades multilingües: solo inglés (no soporta otros idiomas de forma fiable).
- No se indica soporte de tool calling, function calling ni capacidades de visión o audio.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- Compatible con `endpoints_compatible` y despliegue vía Ollama y llama.cpp.

## Casos de uso
- Prototipado local de arquitecturas MoE: el modelo permite probar una configuración de 64 expertos con 2 activos por token en un entorno de 3 GB (GGUF Q8_0), útil para investigar enrutamiento y escalado sin dedicar grandes recursos.
- Aplicaciones de chat ligeras en inglés con contexto corto: gracias a su tamaño reducido cabe en ordenadores modestos y puede gestionar conversaciones de una o varias interacciones dentro de 1.024 tokens.
- Experimentos académicos de entrenamiento en FP8: sirve como referencia reproducible para estudiar el efecto de FP8 en proyecciones y expertos en modelos de menos de 3B parámetros.
- Asistentes locales sin conexión: al distribuirse en GGUF y con Modelfile para Ollama, puede integrarse en despliegues privados en equipos sin GPU dedicada.
- Generación de resúmenes y respuestas breves a partir de textos de pocos centenares de palabras, donde la ventana de 1.024 tokens resulta suficiente.
- Evaluación comparativa interna: sirve como punto de partida para medir la evolución frente a versiones posteriores de Legion o frente a Quasar 3.2 Max en tareas de chat.

## Benchmarks y rendimiento
Prueba interna de chat de Convergent (60 prompts, 111 comprobaciones):

| Modelo | Comprobaciones superadas | Bucles en respuestas |
|---|---|---|
| Quasar-Legion5.0-2.8B-Beta | 54 / 111 | 0 de 180 |
| Quasar 3.2 Max (805M, denso) | 79 / 111 | no disponible |

Resultados en problemas de palabras:

| Modelo | Problemas resueltos |
|---|---|
| Quasar-Legion5.0-2.8B-Beta | 13 / 24 |
| Quasar 3.2 Max (805M, denso) | 15 / 24 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: unos 5,7 GB en BF16 (safetensors) y aproximadamente 3,0 GB en GGUF Q8_0.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o más (RTX 3060 8 GB, RTX 4060, RTX 4090, A100, H100). En BF16 se recomienda al menos 8 GB; en Q8_0 basta con 4-6 GB.
- Cabe en GPU de consumo: sí, en GPUs de 6-8 GB o superiores en Q8_0, y en 8 GB o más en BF16.
- Opciones de despliegue: Ollama (Mediante Modelfile incluido con Q8_0), llama.cpp (GGUF), Transformers (bf16) y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración de muestreo recomendada por el autor: `temperature 0.3`, `top_k 40`, `top_p 0.9`, `repeat_penalty 1.15`, `num_ctx 1024`.

## Comparativa con modelos similares
| Modelo | Parámetros | Activos | Contexto | Rendimiento interno | Licencia |
|---|---|---|---|---|---|
| Quasar-Legion5.0-2.8B-Beta | 2,84B | 177,3M | 1.024 | 54/111 | Apache 2.0 |
| Quasar 3.2 Max (805M, denso, mismo autor) | 805M | no aplica | no disponible | 79/111 | Apache 2.0 |
| Otros modelos MoE de menos de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos externos comparables en la información facilitada.

## Limitaciones y advertencias
- Modelo en estado beta: solo completó 2.290M de los 10.950M de tokens de preentrenamiento previstos, es decir, aproximadamente 13 tokens por parámetro activo, muy por debajo de lo habitual en modelos de este tamaño.
- No supera a Quasar 3.2 Max (805M denso) del mismo autor en la prueba interna de chat (54 frente a 79 comprobaciones).
- Es especialmente débil siguiendo instrucciones y editando texto, según la model card.
- Ventana de contexto muy corta (1.024 tokens), lo que impide conversaciones largas o procesamiento de documentos extensos.
- Solo inglés; no se recomienda su uso en otros idiomas.
- Riesgo elevado de alucinación y respuestas incorrectas por el bajo nivel de entrenamiento; el autor recomienda esperar errores.
- No se documenta soporte de tool calling, visión ni razonamiento avanzado, ni datos sobre sesgos.
- Licencia Apache 2.0 permisiva para uso comercial, pero el estado de madurez recomienda no ponerlo en producción sin evaluaciones exhaustivas adicionales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Legion5.0-2.8B-Beta
- Laboratorio (Convergent): https://convergent-web.vercel.app/about
- Ejecución local (guía del autor): https://convergent-web.vercel.app/run-locally
- Catálogo de modelos Convergent: https://convergent-web.vercel.app/models
- Modelo de referencia Quasar 3.2 Max: https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
