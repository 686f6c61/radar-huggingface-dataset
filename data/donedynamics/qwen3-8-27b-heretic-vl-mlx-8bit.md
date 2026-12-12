# donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit

## Resumen

Qwen3.8-27B-heretic-VL-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX de un modelo multimodal derivado de Qwen3.8-27B, publicada por el usuario donedynamics para su ejecución en Apple Silicon. El modelo conserva la torre de visión del modelo original (333 de los 2180 tensores pertenecen a `vision_tower`) y mantiene la cabeza de predicción multi-token (MTP) de Qwen, lo que permite decodificación especulativa con el propio modelo como verificador. Su pipeline es `image-text-to-text`, con 27.781 millones de parámetros totales y un repositorio de 30 GB distribuido en 6 shards.

La particularidad del modelo es que su base, `trohrbaugh/Qwen3.8-27B-heretic-ara`, es una variante "abliterated" (etiquetada como heretic) de `Qwen/Qwen3.8-27B` en la que se ha eliminado quirúrgicamente el comportamiento de rechazo. Esta conversión no añade ni retira alineamiento: solo cambia formato y precisión. La licencia declarada es Apache 2.0, heredada de la estirpe Qwen.

Es relevante ahora porque demuestra que es posible ejecutar un modelo multimodal de casi 28.000 millones de parámetros con visión funcional en hardware de consumo de Apple, con velocidades de generación de 23,1 tok/s sin MTP y hasta 149,3 tok/s con decodificación especulativa activada en casos favorables, según las mediciones del propio autor en un Mac Studio M3 Ultra.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con torre de visión y cabeza MTP; pesos en formato MLX |
| Parámetros totales | 27.781.427.952 (27,78 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 8 bits (8,627 bits/peso en este build); la familia incluye 4-bit, 6-bit, 8-bit y bf16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, más `model-mtp.safetensors` para la cabeza MTP |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo Qwen3.8-27B que integra una torre de visión junto al modelo de lenguaje. La conversión a MLX preserva `vision_config` y los 333 tensores del codificador visual, de modo que el modelo procesa imágenes además de texto. Incluye además la cabeza de predicción multi-token (MTP) de Qwen, una capa densa de 15 tensores extraída del repositorio fuente heretic y almacenada en un shard independiente (`model-mtp.safetensors`). Esta cabeza actúa como modelo borrador: propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de forma que cada token sigue siendo una decisión del modelo principal y la cabeza solo determina cuántos se comprueban a la vez.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La cadena de linaje es `Qwen/Qwen3.8-27B` → `trohrbaugh/Qwen3.8-27B-heretic-ara` → este build MLX. El proceso de abliteración se aplicó en el modelo intermedio, no en esta conversión. La plantilla de chat soporta los parámetros `enable_thinking` y `reasoning_effort`, con el modo de razonamiento activado por defecto.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat.
- Comprensión de imágenes: el autor verificó que el modelo identifica formas, colores, posiciones y texto en una imagen de prueba generada, leyendo cadenas como `MAC512 VISION TEST` y `7391-ZQ` de forma exacta.
- Decodificación especulativa mediante la cabeza MTP, con tasas de aceptación de borradores del 88 % en prompts de 4K y del 100 % en tareas de edición de copia.
- Conversación multi-turno (etiqueta `conversational` en los tags del repositorio).
- Respuestas sin rechazo ante prompts que un modelo alineado declinaría, por la abliteración heredada de la base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos con imagen y texto: el modelo acepta entradas multimodales (imagen más prompt de texto) y puede extraer información de capturas, diagramas o formularios, aprovechando la torre de visión preservada y verificada por el autor.
- Asistencia de accesibilidad en macOS: integrado mediante `mlx-vlm` en una aplicación de escritorio para Apple Silicon, puede describir el contenido de imágenes al usuario con una latencia de 23,1 tok/s en el build de 8 bits.
- Edición y revisión de texto con decodificación especulativa: en tareas de copia y corrección, el MTP alcanza 149,3 tok/s con un 100 % de aceptación de borradores, lo que lo hace adecuado para pipelines de reescritura masiva de documentos.
- Investigación sobre alineamiento y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazo, comparar respuestas frente a la versión alineada de Qwen3.8-27B y evaluar mecanismos de filtrado externos.
- Prototipado local sin conexión: con 27,5 GB de pesos y 34,7 GB de memoria pico, cabe en un Mac Studio o MacBook Pro de gama alta con memoria unificada suficiente, lo que permite trabajar con datos sensibles sin salir del equipo.
- Servicio de inferencia compatible con OpenAI: mediante `omlx serve` se expone una API compatible con OpenAI que sirve el modelo como `Qwen3.8-27B-heretic-VL-MLX-8bit`, útil para integrarlo en aplicaciones existentes que ya consumen esa interfaz.
- Procesamiento por lotes de imágenes en local: la fase de prefill ronda los 303-331 tok/s en todas las variantes, por lo que el coste dominante es la generación y no la carga de la imagen, lo que favorece flujos con muchas imágenes y respuestas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de velocidad y memoria en un Mac Studio M3 Ultra (512 GB de memoria unificada, macOS 26.5.2, `mlx-vlm` 0.6.13, prompt multimodal de 470 tokens):

| Build | Tamaño | Bits/peso | Generación (tok/s) | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,0 GB | 4,695 | 38,9 | 19,2 GB |
| 6-bit | 21,3 GB | 6,661 | 29,2 | 27,0 GB |
| 8-bit (este repo) | 27,5 GB | 8,627 | 23,1 | 34,7 GB |
| bf16 | 51,0 GB | 16 | 13,2 | 55,8 GB |

Efecto de la cabeza MTP en este build:

| Prompt | Thinking | MTP off | MTP on | Aceleración | Aceptación de borradores |
|---|---|---|---|---|---|
| 4K | off | 22,1 tok/s | 80,8 tok/s | 3,66x | 88 % |
| copy edit | off | 22,4 tok/s | 149,3 tok/s | 6,68x | 100 % |

El autor advierte que estas cifras provienen de una sola ejecución, una sola máquina y un solo prompt, y deben tomarse como guía de orden de magnitud, no como benchmark formal. También señala que las respuestas con MTP activado y desactivado no son idénticas: en una prueba de 1.560 caracteres, ambas coinciden en los primeros 608.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 34,7 GB de pico para el build de 8 bits con visión; el hermano solo de texto consume entre 4 y 6 GB menos.
- Hardware de referencia del autor: Mac Studio M3 Ultra con 512 GB de memoria unificada. No se han publicado mediciones en otros equipos.
- Cabe en GPU de consumo: no en el sentido habitual de VRAM dedicada; requiere Apple Silicon con memoria unificada suficiente (por encima de 35 GB para el build de 8 bits). Para equipos con menos memoria, el build de 4 bits (19,2 GB de pico) es la opción.
- Despliegue: `mlx-vlm` (obligatorio para conservar la visión; `mlx-lm` descarta la torre visual de forma silenciosa), `mlx-lm` 0.32.0 o superior para la cabeza MTP, y `omlx` para servir una API compatible con OpenAI.
- Latencia y throughput: 23,1 tok/s de generación y 303-331 tok/s de prefill en el hardware de referencia; con MTP activado, hasta 80,8 tok/s en prompts de 4K y 149,3 tok/s en edición de copia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-8bit (este) | 27,78 mil millones | No disponible | Sí | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B-heretic-VL-MLX-4bit | 27,78 mil millones | No disponible | Sí | Apache 2.0 | MLX, Apple Silicon; 38,9 tok/s, 19,2 GB pico |
| Qwen3.8-27B-heretic-VL-MLX-bf16 | 27,78 mil millones | No disponible | Sí | Apache 2.0 | MLX, Apple Silicon; 13,2 tok/s, 55,8 GB pico |
| Qwen/Qwen3.8-27B (base alineada) | 27,78 mil millones | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada, por lo que la comparación se limita a las variantes de la misma familia publicadas por el mismo autor.

## Limitaciones y advertencias

- El modelo es una variante abliterated: responde a prompts que un modelo alineado rechazaría. El autor recomienda evaluarlo antes de ponerlo frente a usuarios y aplicar filtrado propio según el caso de uso.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el comportamiento habitual de los modelos de lenguaje de su escala.
- Las respuestas con MTP activado y desactivado divergen tras un punto de coincidencia (608 de 1.560 caracteres en la prueba del autor), porque el orden de las operaciones cambia y los empates entre tokens pueden resolverse de forma distinta.
- `mlx-lm` 0.31.x y versiones anteriores interpretan la cabeza MTP como señal de checkpoint no convertido, desplazan los pesos de normalización y generan texto corrupto. Es obligatorio usar `mlx-lm` 0.32.0 o superior.
- `mlx_lm.server` en las versiones 0.32.2 y `main` falla con `[metal::malloc] Resource limit (499000) exceeded` tras generar unos 10K tokens en una sola petición, por una fuga en la evaluación perezosa de contadores de padding en las capas recurrentes. Es una limitación del servidor, no del modelo.
- El modo de pensamiento está activado por defecto y consume tokens antes de la respuesta; con presupuestos de `max_tokens` pequeños puede devolver solo el razonamiento.
- Solo se ha medido en un Mac Studio M3 Ultra; el rendimiento en otros equipos Apple Silicon es desconocido.
- No hay información sobre idiomas soportados ni sobre el contexto máximo, lo que dificulta planificar despliegues con documentos largos.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones de la estirpe Qwen3.8-27B antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Build de 6 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Build solo texto de 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Herramienta omlx: https://github.com/jundot/omlx
