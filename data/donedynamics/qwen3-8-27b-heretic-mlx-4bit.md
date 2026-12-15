# donedynamics/Qwen3.8-27B-heretic-MLX-4bit

## Resumen

Qwen3.8-27B-heretic-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, derivado a su vez de Qwen/Qwen3.8-27B. El autor de la conversión es donedynamics y el objetivo es ofrecer una versión optimizada para Apple Silicon (chips de la serie M) que pueda ejecutarse con la librería mlx-lm. El modelo base es una variante "abliterated" (también llamada "heretic") en la que se ha eliminado quirúrgicamente el comportamiento de rechazo, de modo que responde a peticiones que un modelo alineado rechazaría.

La conversión es exclusivamente de texto: aunque el modelo original es multimodal (image-text-to-text), mlx-lm solo convierte la torre de lenguaje, por lo que no incluye visión ni procesamiento de imagen o vídeo. La cuantización es afín con tamaño de grupo 64 y 4,501 bits efectivos por peso, lo que reduce el repositorio a 15,5 GB (tres shards) frente a los 50 GB del build en bf16.

El modelo conserva la cabeza de predicción multi-token (MTP) de Qwen3.8-27B, que permite decodificación especulativa: según las mediciones del autor, acelera la generación entre 2,85x y 4,98x en un Mac Studio M3 Ultra. Es relevante ahora porque demuestra que modelos de ~27B parámetros pueden ejecutarse localmente en hardware Apple con velocidades superiores a 100 tok/s cuando se activa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8), con capas recurrentes y cabeza MTP; conversión solo de la torre de lenguaje |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el nombre indica 27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín, group size 64, 4,501 bits efectivos por peso (existen builds 6-bit, 8-bit y bf16 del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (3 shards; shard adicional `model-mtp.safetensors` con la cabeza MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer de la familia Qwen3.5 con capas recurrentes (la model card menciona 48 capas recurrentes en el contexto del bug de `mlx_lm.server`). Sobre ese base, trohrbaugh/Qwen3.8-27B-heretic-ara aplica una modificación de tipo "abliteration" que elimina el comportamiento de rechazo del modelo alineado. Esta conversión MLX no añade ni quita alineación: solo cambia formato y precisión.

La conversión mantiene la cabeza de predicción multi-token (MTP) de Qwen3.8-27B: una capa densa con 15 tensores, tomada del repositorio fuente heretic, almacenada en su propio shard. La cabeza borrador propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en modo chat (pipeline text-generation).
- Modo de razonamiento configurable mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat; el razonamiento está activado por defecto y consume tokens antes de la respuesta.
- Decodificación especulativa mediante la cabeza MTP (requiere mlx-lm 0.32.0 o superior, o mlx-vlm).
- Respuestas a peticiones que un modelo alineado rechazaría (comportamiento abliterated).
- Solo texto: no hay soporte de visión, imagen ni vídeo en esta conversión.
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está pensado para ejecutarse en Macs con chip de la serie M mediante mlx-lm u oMLX, aprovechando la cuantización 4-bit para caber en 15,5 GB de memoria unificada.
- Generación de texto de alta velocidad en local: con MTP activado en oMLX se alcanzan 104,3 tok/s en prompts de 4K y 184,3 tok/s en tareas de copy edit, lo que lo hace adecuado para asistentes interactivos en escritorio.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar cómo se comporta un modelo sin rechazo y comparar sus respuestas con las del modelo original alineado.
- Edición y reescritura de texto: el escenario de copy edit medido por el autor (100% de aceptación de borradores MTP, 184,3 tok/s) indica buen rendimiento en tareas de transformación de texto corto y medio.
- Evaluación de cuantización: junto con los builds 6-bit, 8-bit y bf16 del mismo autor, permite comparar calidad y velocidad entre precisiones en el mismo hardware.
- Servicio local con API compatible con OpenAI: mediante `omlx serve` se expone el modelo como endpoint OpenAI-compatible para integrarlo en aplicaciones locales.
- Procesamiento por lotes en máquina única: `mlx_lm.generate` no está afectado por el bug de `mlx_lm.server`, por lo que es adecuado para scripts de generación offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo publica mediciones de velocidad y memoria en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, mlx-lm 0.31.3, prompt de 68 tokens y 120 tokens generados, en una única ejecución:

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit (este repo) | 15,1 GB | 4,501 | 37,9 tok/s | 15,5 GB |
| 6-bit | 21,9 GB | 6,501 | 27,9 tok/s | 22,2 GB |
| 8-bit | 28,6 GB | 8,501 | 22,2 tok/s | 28,9 GB |
| bf16 | 50,0 GB | 16 | 12,7 tok/s | 54,1 GB |

Rendimiento con la cabeza MTP activada (build 4-bit):

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 36,6 tok/s | 104,3 tok/s | 2,85x | 88% |
| copy edit | off | 37,0 tok/s | 184,3 tok/s | 4,98x | 100% |

## Requisitos de hardware

- Memoria pico medida para el build 4-bit: 15,5 GB en un Mac Studio M3 Ultra con memoria unificada.
- Hardware objetivo: Apple Silicon (mlx-lm, mlx-vlm, oMLX). No está pensado para GPU NVIDIA ni CUDA.
- No se dispone de datos sobre qué Macs concretos (M1, M2, M3, M4, con cuánta memoria) pueden ejecutarlo; por el tamaño del repo (15,5 GB) y la memoria pico medida, se necesita al menos un Mac con memoria unificada superior a 16 GB.
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.server` (con caveats, ver limitaciones), oMLX (`omlx serve`, API compatible con OpenAI) y mlx-vlm.
- Requisito de versión: mlx-lm 0.32.0 o superior para que la cabeza MTP se descarte correctamente al cargar; mlx-lm 0.31.x o anterior interpreta la cabeza como un checkpoint sin convertir, desplaza los pesos de normalización y genera basura.
- Velocidad: 37,9 tok/s sin MTP y hasta 104,3-184,3 tok/s con MTP en Mac Studio M3 Ultra, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-4bit (este) | ~27B (nombre) | No disponible | 37,9 tok/s sin MTP; 104,3-184,3 tok/s con MTP (M3 Ultra) | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3.8-27B-heretic-MLX-6bit | ~27B (nombre) | No disponible | 27,9 tok/s (M3 Ultra) | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3.8-27B-heretic-MLX-bf16 | ~27B (nombre) | No disponible | 12,7 tok/s (M3 Ultra) | Apache 2.0 | Hugging Face, formato MLX |
| trohrbaugh/Qwen3.8-27B-heretic-ara (base) | ~27B (nombre) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- El modelo es abliterated: responde a peticiones que un modelo alineado rechazaría. El autor recomienda evaluarlo antes de ponerlo delante de usuarios y aplicar filtrado propio según el caso de uso.
- Es solo texto: no procesa imagen ni vídeo, aunque el modelo original sea multimodal.
- La cabeza MTP altera la generación: con MTP activado y desactivado las respuestas no son idénticas (en la prueba del autor coinciden solo los primeros 225 de 1.532 caracteres), porque verificar varios tokens en una pasada cambia el orden de las operaciones numéricas.
- Bug conocido en `mlx_lm.server` (mlx-lm 0.32.2 y main): falla con `[metal::malloc] Resource limit (499000) exceeded` tras unos 10.000 tokens generados en una petición, por una cadena de operaciones perezosas en las capas recurrentes (48 capas, ~10.600 tokens). `mlx_lm.generate`, oMLX y mlx-vlm no están afectados; el autor publica un launcher alternativo como solución temporal.
- Requiere mlx-lm 0.32.0 o superior; versiones anteriores generan texto corrupto al cargar la cabeza MTP.
- El modo de razonamiento está activado por defecto y consume tokens antes de la respuesta; con presupuestos pequeños de `max_tokens` puede devolver solo razonamiento.
- No hay datos publicados sobre sesgos, idiomas soportados, longitud de contexto ni benchmarks de calidad.
- Licencia Apache 2.0, que permite uso comercial, pero el comportamiento sin rechazo puede implicar riesgos de contenido que deben gestionarse con filtrado propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 6-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
- Herramienta oMLX: `brew install jundot/omlx/omlx` (repositorio jundot/omlx en GitHub, según la model card)
