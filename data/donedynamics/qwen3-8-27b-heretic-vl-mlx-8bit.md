# donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit

## Resumen

Qwen3.8-27B-heretic-VL-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX de un derivado "abliterated" del modelo multimodal Qwen/Qwen3.8-27B, orientada a ejecución local en Apple Silicon. El modelo conserva el tower de visión intacto, por lo que procesa entradas de imagen y texto (pipeline `image-text-to-text`), y añade la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa. Lo publica el usuario donedynamics y su modelo base es trohrbaugh/Qwen3.8-27B-heretic-ara.

La relevancia de esta ficha radica en dos aspectos: por un lado, permite ejecutar un modelo de 27.000 millones de parámetros con capacidades de visión en hardware de consumo de Apple (Mac Studio, MacBook Pro con memoria unificada) mediante cuantización de 8 bits y sharding en 6 ficheros; por otro, el modelo base ha sido "abliterated", es decir, se le ha eliminado quirúrgicamente el comportamiento de rechazo, lo que lo hace adecuado para investigación sobre alineación y seguridad, pero arriesgado para despliegues orientados al usuario final.

El repositorio ocupa 30,0 GB, la cuantización 8 bits pesa 27,5 GB con 8,627 bits por peso, y en el Mac Studio M3 Ultra de referencia alcanza 23,1 tok/s en generación con 34,7 GB de memoria pico. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tower de visión + tower de lenguaje), con cabeza MTP para decodificación especulativa |
| Parámetros totales | 27B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (8,627 bits/peso); la familia incluye además 4-bit, 6-bit y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (6 shards + `model-mtp.safetensors` aparte) |

## Arquitectura y entrenamiento

El modelo es una conversión de formato y precisión: no se ha reentrenado ni modificado la alineación respecto a su modelo base. La arquitectura subyacente es Qwen3.8-27B, un transformer multimodal con encoder de visión (`vision_tower` con 333 de los 2180 tensores totales) y tower de lenguaje de 27.000 millones de parámetros. La conversión a MLX mantiene el `vision_config` y todos los tensores de visión, de modo que la capacidad de lectura de imágenes está preservada y verificada empíricamente por el autor con una imagen de prueba que contenía formas geométricas y cadenas de texto.

El modelo incorpora la cabeza de predicción multi-token (MTP) de Qwen3.8-27B, una capa densa de 15 tensores procedente del repositorio fuente, almacenada en su propio shard `model-mtp.safetensors`. Esta cabeza borra varios tokens por adelantado y el modelo completo los verifica en un único forward pass, acelerando la generación. El autor advierte que `mlx-lm` 0.31.x y anteriores interpretan erróneamente la cabeza como señal de checkpoint no convertido, desplazan los pesos de normalización y generan basura; es necesario `mlx-lm` 0.32.0 o superior. La cabeza se ha dejado tal como se publicó, entrenada sobre el modelo original.

En cuanto al entrenamiento, no se dispone de datos sobre el número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base. El proceso de "abliteration" del modelo base (trohrbaugh/Qwen3.8-27B-heretic-ara) elimina el comportamiento de rechazo mediante edición de pesos, pero los detalles técnicos de ese procedimiento no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (activado por defecto; el template de chat admite `enable_thinking` y `reasoning_effort`).
- Comprensión de imágenes (image-text-to-text): lectura de formas, colores, posiciones y texto en imágenes, verificado por el autor con una imagen de prueba.
- Decodificación especulativa mediante cabeza MTP: hasta 6,69x de aceleración en tareas de copy edit con 100% de aceptación de borradores, y 3,72x en prompts de 4K con 88% de aceptación.
- Conversación multi-turno (pipeline `conversational`).
- Capacidad de respuesta sin rechazo (modelo abliterated): responde a prompts que un modelo con alineación estándar declinaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué ocurre cuando se elimina el comportamiento de rechazo de un modelo multimodal de 27B, sirviendo como sujeto de pruebas para evaluar mecanismos de filtrado externo y comparar respuestas con el modelo original.
- Análisis de imágenes en local en Apple Silicon: con 27,5 GB de pesos y 34,7 GB de memoria pico, cabe en Mac Studio o MacBook Pro con 64 GB o más de memoria unificada, permitiendo clasificación, descripción y extracción de texto de imágenes sin enviar datos a la nube.
- Procesamiento de documentos escaneados: el tower de visión permite extraer texto y estructura de capturas o escaneos; combinado con el modo thinking, puede razonar sobre el contenido extraído antes de responder.
- Generación de código asistida con contexto visual: en flujos donde el desarrollador pasa capturas de errores, diagramas de arquitectura o interfaces de usuario, el modelo puede analizar la imagen y generar código o explicaciones.
- Prototipado rápido de asistentes multimodales en macOS: la integración con `mlx-vlm` y con oMLX (API compatible con OpenAI) permite levantar un servidor local con tooling estándar en pocos minutos.
- Aceleración de tareas de edición de texto con MTP: en tareas de copy edit o reescritura, la cabeza MTP alcanza 148,7 tok/s con 100% de aceptación, lo que la hace adecuada para pipelines de revisión de texto de alto volumen en local.
- Evaluación de cuantizaciones: la familia 4/6/8/bf16 permite comparar trade-offs de precisión y velocidad en el mismo hardware, útil para decidir el despliegue óptimo en un parque de equipos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor sí publica mediciones de rendimiento de inferencia en un Mac Studio M3 Ultra (512 GB de memoria unificada, macOS 26.5.2, `mlx-vlm` 0.6.13), con un prompt multimodal de 470 tokens:

| Build | Tamaño | Bits/peso | Generación | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,0 GB | 4,695 | 38,9 tok/s | 19,2 GB |
| 6-bit | 21,3 GB | 6,661 | 29,2 tok/s | 27,0 GB |
| 8-bit (este repo) | 27,5 GB | 8,627 | 23,1 tok/s | 34,7 GB |
| bf16 | 51,0 GB | 16 | 13,2 tok/s | 55,8 GB |

El procesamiento de prompt se mantiene en 303-331 tok/s en los cuatro builds; las diferencias aparecen en generación. Con MTP activado en el build 8-bit:

| Prompt | Thinking | MTP off | MTP on | Aceleración | Aceptación |
|---|---|---|---|---|---|
| 4K | off | 22,1 tok/s | 82,2 tok/s | 3,72x | 88% |
| copy edit | off | 22,2 tok/s | 148,7 tok/s | 6,69x | 100% |

El autor advierte que las respuestas greedy con MTP on y off no son idénticas: coinciden los primeros 976 de 1560 caracteres, porque verificar varios tokens en un mismo pase cambia el orden de las sumas y puede inclinar empates.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 34,7 GB de memoria pico para el build 8-bit (medido); 27,0 GB para el 6-bit; 19,2 GB para el 4-bit; 55,8 GB para bf16.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente. El autor midió en un Mac Studio M3 Ultra con 512 GB; para el build 8-bit se necesita un equipo con al menos 36-40 GB de memoria unificada disponible (Mac Studio, MacBook Pro M-series con 48/64 GB o superior).
- Cabe en GPU de consumo: no en GPU NVIDIA de consumo (el formato MLX es específico de Apple Silicon); en Apple Silicon de gama alta sí.
- Opciones de despliegue: `mlx-vlm` (obligatorio para conservar la visión; `mlx-lm` descarta el tower de visión), oMLX (`brew install jundot/omlx/omlx`) con API compatible con OpenAI, y `mlx_lm.server` para texto (con la advertencia de fallo de memoria con `mlx-lm` 0.32.2 y `main` al superar ~10K tokens generados en una petición).
- Latencia y throughput: 23,1 tok/s de generación y 303-331 tok/s de prefill en M3 Ultra con el build 8-bit; hasta 148,7 tok/s con MTP en tareas de copy edit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-8bit (este) | 27B | No disponible | Sí | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B-heretic-VL-MLX-4bit | 27B | No disponible | Sí | Apache 2.0 | MLX, Apple Silicon; 15,0 GB, 38,9 tok/s |
| Qwen3.8-27B-heretic-VL-MLX-bf16 | 27B | No disponible | Sí | Apache 2.0 | MLX, Apple Silicon; 51,0 GB, 13,2 tok/s |
| Qwen3.8-27B-heretic-MLX-* (solo texto) | 27B | No disponible | No | Apache 2.0 | MLX, Apple Silicon; ~4-6 GB menos de memoria pico |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad frente a modelos de la misma categoría (por ejemplo, otros modelos multimodal de 27B), por lo que la comparativa se limita a variantes de la misma familia con distinta cuantización.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo, por lo que responderá a prompts que un modelo alineado declinaría. No es adecuado para despliegues orientados al usuario sin filtrado externo; el autor recomienda evaluarlo antes de ponerlo delante de usuarios.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad; la cuantización a 8 bits introduce pérdida de precisión respecto a bf16.
- MTP no determinista: con la cabeza activada, las respuestas greedy divergen de las obtenidas sin ella a partir de ~976 caracteres en el ejemplo medido, por cambios en el orden de las sumas.
- Incompatibilidad de versiones: `mlx-lm` 0.31.x y anteriores generan basura con este checkpoint por interpretar erróneamente la cabeza MTP; se requiere `mlx-lm` 0.32.0 o superior.
- Fallo de memoria en `mlx_lm.server` 0.32.2 y `main`: al superar ~10K tokens generados en una petición se produce `[metal::malloc] Resource limit (499000) exceeded` por una cadena de operaciones lazy en el contador de padding de las capas recurrentes.
- Visión solo con `mlx-vlm`: usar `mlx-lm` descarta silenciosamente el tower de visión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base abliterated puede no ser conforme con políticas de contenido de plataformas o jurisdicciones concretas.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificación empírica.
- Recuento de parámetros sin verificar: el tamaño de 27B proviene del nombre del modelo, no de un recuento confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Variante 6-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Variante bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Hermano solo texto (4-bit): https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- oMLX: `brew install jundot/omlx/omlx` (repositorio no enlazado en la información disponible)
