# donedynamics/Qwen3.8-27B-heretic-MLX-8bit

## Resumen

Qwen3.8-27B-heretic-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, publicada por el usuario donedynamics para su ejecución en Apple Silicon. El modelo base es una derivación "abliterated" (denominada heretic) del Qwen/Qwen3.8-27B original de Alibaba: se ha eliminado quirúrgicamente el comportamiento de rechazo, de modo que responde a peticiones que un modelo alineado rechazaría. Esta conversión solo cambia formato y precisión; no añade ni retira alineación.

La relevancia de esta ficha radica en dos aspectos. Primero, es una de las pocas builds de la familia Qwen3.8 disponible en MLX con cuantización afinada de grupo 64 y 8,501 bits efectivos por peso, lo que permite ejecutar un modelo de casi 27.000 millones de parámetros en un Mac Studio con memoria unificada. Segundo, incorpora la cabeza de predicción multi-token (MTP) de Qwen, que actúa como decodificación especulativa y multiplica el throughput hasta 6x en ciertos escenarios.

El modelo es de solo texto: la torre de visión del modelo multimodal original no se ha convertido, por lo que no acepta imágenes ni vídeo. Está pensado para desarrolladores que necesitan un modelo grande, sin censura y de alto rendimiento en hardware Apple, y que asumen la responsabilidad de filtrar las salidas según su caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con cabeza MTP para decodificación especulativa |
| Parametros totales | 26.895.993.856 (26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits afín, group size 64, 8,501 bits efectivos por peso (existen builds 4-bit, 6-bit y bf16 del mismo autor) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards; shard adicional model-mtp.safetensors para la cabeza MTP |
| Tamano del repo | 28,6 GB (29,1 GB segun metadatos de Hugging Face) |
| Libreria | mlx (mlx-lm >= 0.32.0) |
| Modalidad | Solo texto (sin vision_config ni tensores de la torre de vision) |
| Descargas / likes | 144 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con 26,9 mil millones de parámetros. La model card menciona 48 capas recurrentes, lo que sugiere una arquitectura híbrida con componentes de atención lineal o estado recurrente junto a capas de atención completa; no se detalla la proporción exacta ni el mecanismo concreto en la información disponible. El modelo original es multimodal (image-text-to-text), pero esta conversión descarta la torre de visión.

El proceso de "abliteration" (heretic) del modelo base elimina el comportamiento de rechazo mediante edición de pesos, sin reentrenamiento adicional documentado. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica destacable es la cabeza de predicción multi-token (MTP): una capa densa de 15 tensores que propone varios tokens por adelantado y el modelo completo los verifica en un solo forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios. Cada token sigue siendo elegido por el modelo completo; la cabeza solo decide cuántos se comprueban a la vez.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con `enable_thinking` y `reasoning_effort`.
- Modo de razonamiento (thinking) activado por defecto, que consume tokens antes de la respuesta; puede desactivarse con `enable_thinking=False`.
- Razonamiento multi-paso y cadenas de pensamiento extensas.
- Decodificación especulativa mediante cabeza MTP, con aceleraciones de 3,47x a 6,09x según el tipo de prompt.
- Respuestas sin rechazo a peticiones que un modelo alineado declinaría (comportamiento abliterated).
- Ejecución nativa en Apple Silicon mediante MLX, con API compatible con OpenAI a través de oMLX.
- Sin capacidades de visión, audio ni entrada de imagen (conversión solo texto).
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.

## Casos de uso

- Generación de texto creativo sin restricciones: para proyectos de ficción, guiones o contenido editorial donde el filtrado excesivo de un modelo alineado resulta contraproducente; el modelo responde a peticiones que otros rechazan, y el filtrado final se delega en la aplicación.
- Asistente conversacional local en Mac: desplegado con oMLX o `mlx_lm.server`, sirve una API compatible con OpenAI en un Mac Studio con 32 GB o más de memoria unificada, sin depender de la nube.
- Razonamiento largo con thinking mode: tareas de análisis, planificación o resolución de problemas donde la cadena de pensamiento mejora la calidad; conviene presupuestar `max_tokens` amplios porque el razonamiento consume tokens antes de la respuesta.
- Edición y reescritura de textos: el escenario de "copy edit" medido en la model card alcanza 132,8 tok/s con MTP activado y 100% de aceptación de borradores, lo que lo hace adecuado para pipelines de corrección masiva.
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de abliteration, permitiendo comparar salidas frente al Qwen3.8-27B original en experimentos controlados.
- Prototipado de agentes y automatización: con la cabeza MTP y `mtp_adaptive_max_depth` configurable, se pueden construir flujos de generación larga con latencia reducida en hardware Apple.
- Evaluación comparativa de cuantizaciones: las cuatro builds del mismo autor (4, 6, 8 bits y bf16) permiten medir el impacto de la precisión en la calidad y la velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí aporta mediciones de throughput y memoria realizadas en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, mlx-lm 0.31.3, prompt de 68 tokens y 120 tokens generados, una sola ejecución:

| Build | Tamano | Bits/peso | Generacion (tok/s) | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,1 GB | 4,501 | 37,9 | 15,5 GB |
| 6-bit | 21,9 GB | 6,501 | 27,9 | 22,2 GB |
| 8-bit (esta build) | 28,6 GB | 8,501 | 22,2 | 28,9 GB |
| bf16 | 50,0 GB | 16 | 12,7 | 54,1 GB |

Aceleración con la cabeza MTP en esta build de 8 bits:

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 21,8 tok/s | 75,6 tok/s | 3,47x | 89% |
| copy edit | off | 21,8 tok/s | 132,8 tok/s | 6,09x | 100% |

El autor advierte que son mediciones de una sola ejecución en una sola máquina y un solo prompt, válidas como guía de orden de magnitud y no como benchmark riguroso.

## Requisitos de hardware

- VRAM/memoria unificada: 28,9 GB de pico para la build de 8 bits; 15,5 GB para la de 4 bits; 54,1 GB para bf16.
- Hardware objetivo: Apple Silicon con memoria unificada. El autor midió en un Mac Studio M3 Ultra con 512 GB; para la build de 8 bits se necesita un equipo con al menos 32 GB de memoria unificada, y 64 GB o más para trabajar con holgura.
- No está pensado para GPU NVIDIA ni CUDA; el formato MLX es específico de Apple Silicon.
- Despliegue: `mlx-lm` (>= 0.32.0 para evitar el fallo de carga de la cabeza MTP), `mlx_lm.generate`, `mlx_lm.server` y oMLX (`brew install jundot/omlx/omlx`), que expone una API compatible con OpenAI.
- Latencia y throughput: 22,2 tok/s en generación simple; hasta 75,6 tok/s con MTP en prompts de 4K y 132,8 tok/s en edición de texto, según las mediciones del autor.
- Advertencia de despliegue: `mlx_lm.server` en mlx-lm 0.32.2 y `main` falla con `[metal::malloc] Resource limit (499000) exceeded` tras unos 10.600 tokens generados en una sola petición, por una fuga de buffers en las capas recurrentes. El autor publica un launcher alternativo que evalúa los contadores cada 256 pasos; `mlx_lm.generate`, oMLX y mlx-vlm no se ven afectados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-8bit (esta ficha) | 26,9 B | no disponible | 8 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B-heretic-MLX-4bit (mismo autor) | 26,9 B | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B-heretic-MLX-bf16 (mismo autor) | 26,9 B | no disponible | bf16 | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.8-27B (original) | 26,9 B | no disponible | bf16 y otras | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a alternativas de otros fabricantes. La comparación se limita a las builds del mismo autor y al modelo original, con las diferencias de precisión, tamaño y velocidad ya expuestas.

## Limitaciones y advertencias

- Modelo abliterated: no aplica filtrado de seguridad. Puede generar contenido dañino, ilegal o explícitamente sensible; es responsabilidad del desplegador añadir moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible; al ser un modelo de 27 B sin datos de benchmarks, conviene validar las salidas en dominios críticos.
- Solo texto: no procesa imágenes ni vídeo, pese a que el modelo base es multimodal.
- Idioma: no se especifican los idiomas soportados; no hay garantía documentada de calidad en castellano.
- Longitud de contexto: no disponible; el modo thinking consume tokens del presupuesto y puede agotar `max_tokens` antes de emitir la respuesta.
- MTP y reproducibilidad: con la cabeza activada, las respuestas greedy no son idénticas a las de MTP desactivado (en la prueba del autor coinciden solo los primeros 233 de 1.644 caracteres), porque el orden de suma cambia y los empates se resuelven de otra forma.
- Compatibilidad de librería: mlx-lm 0.31.x y anteriores cargan mal el checkpoint (desplazan los pesos de normalización y generan basura); es obligatorio usar 0.32.0 o superior.
- Fallo conocido de `mlx_lm.server` con respuestas largas (límite de 499.000 buffers de Metal); requiere el launcher alternativo hasta que se publique un arreglo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base heretic no incluye garantías de ningún tipo y el autor recomienda evaluarlo antes de ponerlo frente a usuarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
- oMLX: https://github.com/jundot/omlx
- mlx-lm: no disponible en la información proporcionada
