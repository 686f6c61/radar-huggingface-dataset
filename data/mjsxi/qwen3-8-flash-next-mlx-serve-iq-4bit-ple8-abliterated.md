# mjsxi/Qwen3.8-Flash-Next-MLX-Serve-iQ-4bit-PLE8-Abliterated

## Resumen

Qwen3.8-Flash-Next-MLX-Serve-iQ-4bit-PLE8-Abliterated es una conversión comunitaria del checkpoint orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado del modelo original Qwen/Qwen3.8-Flash-Next, empaquetada para el runtime MLX-Serve sobre Apple silicon. El autor, mjsxi, aplica una cuantización de 4 bits con calibración por importancia a los expertos enrutados y mantiene en 8 bits las proyecciones no-expertas, además de una tabla de embeddings N-grama externa de 8 bits (PLE8) mapeada en memoria desde disco.

El modelo conserva la arquitectura `qwen4_exp` de tipo Mixture-of-Experts con 48 capas de decodificador, 512 expertos enrutados por capa y 10 expertos seleccionados por token. Incluye pesos de visión en BF16 y predicción multi-token (MTP) nativa, lo que permite decodificación especulativa integrada. El payload total de pesos es de 132,90 GB, con 75,30 GB en safetensors y una tabla N-grama de 57,60 GB.

Su relevancia radica en que es una de las pocas conversiones verificadas de este checkpoint para MLX-Serve con soporte de visión, tool calling estructurado y MTP, validada en un Apple M5 Max con 128 GB de memoria unificada. El autor declara que el checkpoint fuente está "abliterated" o sin censura, por lo que el modelo puede presentar una reducción del comportamiento de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` (Mixture-of-Experts, transformer decoder) |
| Parametros totales | no disponible |
| Parametros activos | 10 expertos enrutados de 512 por capa (48 capas); total de parametros activos no disponible |
| Longitud de contexto | 262.144 tokens (ventana máxima probada) |
| Tipos de cuantizacion | 4 bits con calibración por importancia en expertos enrutados; 8 bits en proyecciones no-expertas elegibles; embeddings de entrada a 4 bits; cabeza de salida a 8 bits; tabla N-grama externa a 8 bits (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (101 ficheros, 3.167 tensores indexados) + tabla N-grama externa `ngram_table.bin` |

Datos adicionales de la conversión: 72 tensores MTP nativos, 333 tensores de visión en BF16, grupo de proyección de tamaño 64, tamaño de safetensors 75,30 GB, tamaño total de pesos 132,90 GB, tamaño del repositorio 54,4 GB.

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 48 capas de decodificador, 512 expertos enrutados por capa y 10 expertos seleccionados por token. La conversión mantiene los pesos de visión en BF16 y los 72 tensores de predicción multi-token (MTP) nativos, que permiten decodificación especulativa sin un drafter externo. La cuantización aplica 4 bits con calibración por importancia a los expertos enrutados, 8 bits a las proyecciones no-expertas elegibles, 4 bits a los embeddings de entrada y 8 bits a la cabeza de salida, con grupo de proyección de 64. La tabla de embeddings N-grama (PLE8) se almacena externamente en 8 bits con grupo 32 y el servidor la mapea en memoria desde SSD.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó RLHF o DPO. El checkpoint fuente (orcarouter/Qwen3.8-Flash-Next-Uncensored) está descrito por su autor como "abliterated" o "uncensored", y esta conversión no aplica entrenamiento adicional ni ediciones de rechazo: preserva el comportamiento del fuente en la medida en que la cuantización lo permite. La conversión se realizó con ddalcu/mlx-serve en la revisión `c05df81`. La validación incluyó reconstrucción muestreada de MTP frente a BF16, escaneo de finitud en coma flotante, generación de texto, modo thinking, tool calling estructurado y una prueba de imagen sólida en rojo (que solo verifica soporte básico de entrada de imagen, no calidad de razonamiento visual).

## Capacidades

- Generación de texto y razonamiento, con modo thinking activable mediante `enable_thinking`.
- Generación y depuración de código; la validación funcional cubrió tareas de código, depuración y matemáticas con 3/3 aciertos en cada una.
- Razonamiento matemático (tarea de velocidad media en dos segmentos validada).
- Entrada de imágenes (pipeline `image-text-to-text`), con pesos de visión en BF16.
- Tool calling estructurado y flujos de trabajo con herramientas (tool workflow validado 3/3).
- Predicción multi-token (MTP) nativa para decodificación especulativa, con modos adaptativo 1–8 y fijo 1.
- Capacidades multilingües: no disponible (idiomas no declarados en la información proporcionada).
- Comportamiento "abliterated"/sin censura heredado del checkpoint fuente, con posible reducción de rechazos.

## Casos de uso

- Asistente local de programación en Apple silicon: el modelo puede generar y depurar código con tool calling estructurado, integrándose en un flujo de edición asistida sobre MLX-Serve con contexto de hasta 262.144 tokens para repositorios grandes.
- Automatización de flujos con herramientas: su soporte validado de tool workflow y salida estructurada permite orquestar llamadas a funciones en pipelines locales, con la advertencia de restringir permisos y exigir aprobación en acciones consecuentes.
- Análisis de imágenes con prompt textual: al aceptar entrada de imagen y texto, puede usarse para descripción, extracción de información o preguntas sobre capturas y diagramas en un entorno local sin conexión.
- Experimentación en investigación sobre alineación y seguridad: al ser un checkpoint "abliterated", es útil para estudiar comportamiento de rechazo, sesgos y robustez, siempre en entornos controlados.
- Razonamiento de contexto largo: la ventana probada de 262.144 tokens permite resumir documentos extensos, analizar logs o mantener conversaciones multi-turno con historial amplio.
- Evaluación de cuantización y MTP: sirve como banco de pruebas para medir el impacto de la cuantización 4/8 bits y de la decodificación especulativa (MTP adaptativo 1–8 frente a fijo 1) en throughput y calidad.
- Generación de código en producción con revisión humana: adecuado para prototipado y generación asistida, pero requiere revisión de código y argumentos de herramientas antes de ejecutar.

## Benchmarks y rendimiento

Rendimiento medido en un Apple M5 Max con 128 GB de memoria unificada, MLX-Serve 26.12.3, contexto de 8.192 tokens, thinking activado, temperatura 0, KV sin cuantizar, sin prefix caching ni prompt lookup decoding, peticiones secuenciales. Mediana de cuatro tareas repetidas tres veces tras warm-up.

| MTP | Prefill tok/s | Decode tok/s | TTFT ms | Peak RSS GiB | Aceptados / redactados |
|---|---|---|---|---|---|
| Off | 536,0 | 60,4 | 153 | 51,98 | — |
| Adaptativo 1–8 | 542,7 | 129,8 | 149 | 59,27 | 1.513 / 1.850 (81,8 %) |
| Fijo 1 | 560,8 | 93,7 | 137 | 59,55 | 921 / 960 (95,9 %) |

Verificación funcional y coincidencia greedy (cada tarea repetida tres veces):

| MTP | Code | Debug | Math | Tool workflow | Coincidencias visibles | Coincidencias completas |
|---|---|---|---|---|---|---|
| Off | 3/3 | 3/3 | 3/3 | 3/3 | 12/12 | 12/12 |
| Adaptativo 1–8 | 3/3 | 3/3 | 3/3 | 3/3 | 12/12 | 9/12 |
| Fijo 1 | 3/3 | 3/3 | 3/3 | 3/3 | 12/12 | 9/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: el payload total de pesos es de 132,90 GB (75,30 GB en safetensors más 57,60 GB de tabla N-grama mapeada desde disco). El autor recomienda un SSD local rápido para el mapeo de la tabla.
- Equipo de referencia: Apple M5 Max con 128 GB de memoria unificada, con MLX-Serve 26.12.3. El pico de RSS medido fue de 51,98 GiB (MTP off) a 59,55 GiB (MTP fijo 1) con contexto de 8.192 tokens.
- GPU recomendadas: no disponible para GPUs NVIDIA/AMD; el modelo está orientado a Apple silicon vía MLX-Serve.
- ¿Cabe en GPU de consumo? No disponible para GPUs de consumo; requiere Apple silicon con memoria unificada amplia (128 GB en el equipo de referencia).
- Opciones de despliegue: MLX-Serve (loader específico de arquitectura); compatibilidad con otros runtimes MLX y con Transformers no verificada.
- Latencia y throughput: TTFT de 137–153 ms y decodificación de 60,4 tok/s (MTP off) a 129,8 tok/s (MTP adaptativo 1–8) en el equipo de referencia, con contexto de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MLX-Serve-iQ-4bit-PLE8-Abliterated (este) | no disponible (MoE, 512 expertos, 10 activos) | 262.144 tokens (probado) | 129,8 tok/s decode con MTP adaptativo en M5 Max | qwen-community-1.0 | Hugging Face, MLX-Serve |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación de derivación (este modelo es una cuantización del checkpoint Uncensored, que a su vez deriva del original).

## Limitaciones y advertencias

- El checkpoint fuente está descrito como "abliterated" o "uncensored"; las modificaciones del fuente pueden reducir el comportamiento de rechazo y producir salidas inexactas, sesgadas o inseguras.
- Riesgo de alucinación: el autor advierte explícitamente de que las salidas pueden ser inexactas; se recomienda revisar el código generado y los argumentos de herramientas antes de ejecutarlos.
- Restricciones de seguridad en producción: restringir permisos de herramientas y exigir aprobación para acciones consecuentes.
- Licencia qwen-community-1.0: es necesario revisar los términos del fichero LICENSE para uso comercial; la información proporcionada no detalla las condiciones.
- Compatibilidad limitada: los ficheros están dirigidos al loader específico de MLX-Serve; no se ha verificado compatibilidad con otros runtimes MLX ni con Transformers.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe.
- Los benchmarks de rendimiento provienen de un único equipo (M5 Max, 128 GB) y un conjunto limitado de prompts; dependen de la longitud del prompt y de la carga del sistema.
- La prueba de imagen sólida en rojo solo establece soporte básico de entrada de imagen, no calidad de razonamiento visual.
- La tabla N-grama externa de 57,60 GB debe mantenerse junto a los safetensors; su ausencia o un SSD lento degradan el despliegue.
- El modelo no tiene descargas ni likes registrados en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mjsxi/Qwen3.8-Flash-Next-MLX-Serve-iQ-4bit-PLE8-Abliterated
- Modelo base (Uncensored): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- MLX-Serve (repositorio): https://github.com/ddalcu/mlx-serve
- MLX-Serve (revisión de conversión): https://github.com/ddalcu/mlx-serve/tree/c05df81c58d671a718e067b63ebba7e2d2f86f6d
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
