# donedynamics/Qwen3.8-27B-heretic-MLX-6bit

## Resumen

Qwen3.8-27B-heretic-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, un derivado "abliterated" (sin comportamiento de rechazo) de Qwen/Qwen3.8-27B. Lo publica el usuario donedynamics y está pensado exclusivamente para Apple Silicon, ya que MLX es el framework de Apple para ejecutar modelos en chips M-series. El repositorio no añade ni elimina alineación: solo cambia formato y precisión respecto al modelo base.

La relevancia de esta ficha es doble. Por un lado, ofrece una vía práctica de ejecutar un modelo de ~27.000 millones de parámetros en un Mac con memoria unificada, con 21,9 GB de pesos y un pico de memoria medido de 22,2 GB. Por otro, incorpora la cabeza de predicción multi-token (MTP) de Qwen, que actúa como decodificación especulativa y permite multiplicar por 3,15 la velocidad en prompts de 4K y por 5,85 en tareas de edición de copia, según las mediciones del autor.

El modelo es de solo texto: aunque el modelo base es multimodal (image-text-to-text), esta conversión descarta la torre de visión, por lo que no acepta imágenes ni vídeo. La licencia es Apache 2.0 y el repo tiene 150 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`), con cabeza MTP; conversión MLX |
| Parametros totales | 26.895.993.856 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín, group size 64, 6.501 bits efectivos por peso (build de 6 bits); el set incluye 4, 6, 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (5 shards, más `model-mtp.safetensors`); 21,9 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5` y de la mención a "48 capas recurrentes" en la descripción del bug de `mlx_lm.server`, lo que sugiere una arquitectura híbrida con componentes recurrentes junto a atención. El modelo base es Qwen/Qwen3.8-27B, del que no se aportan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La variante heretic-ara es una versión abliterated: se ha eliminado quirúrgicamente el comportamiento de rechazo, sin añadir alineación nueva.

La innovación técnica destacable es la cabeza de predicción multi-token (MTP): una capa densa de 15 tensores tomada del repo fuente heretic, almacenada en su propio shard. La cabeza propone varios tokens por adelantado y el modelo completo los verifica en un solo forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios. Cada token sigue siendo decisión del modelo completo; la cabeza solo determina cuántos se comprueban a la vez. La cuantización es afín con group size 64 y 6.501 bits efectivos por peso.

## Capacidades

- Generación de texto conversacional y de base, con plantilla de chat que soporta `enable_thinking` y `reasoning_effort`.
- Modo de razonamiento activado por defecto: consume tokens antes de la respuesta, por lo que conviene desactivarlo con `enable_thinking=False` para respuestas directas.
- Decodificación especulativa mediante la cabeza MTP, con aceleraciones de 3,15x a 5,85x y aceptación de borradores del 87% al 100% según el tipo de prompt.
- Solo texto: sin visión, sin audio y sin entrada de imagen o vídeo (la torre de visión no está incluida).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Al ser abliterated, responde a prompts que un modelo con ajuste de seguridad rechazaría.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de ~27B en un Mac Studio o MacBook con memoria unificada suficiente, usando `mlx_lm.generate` o el servidor compatible con OpenAI de oMLX, sin depender de GPU dedicada.
- Generación de texto de alta velocidad en local: con MTP activado y `mtp_adaptive_max_depth` configurado, tareas de copia o edición alcanzan 158,8 tok/s en el hardware medido, lo que hace viables flujos interactivos de reescritura y corrección.
- Razonamiento con presupuesto de tokens controlado: el modo thinking permite separar la fase de razonamiento de la respuesta y ajustar `max_tokens` para equilibrar calidad y coste en pipelines por lotes.
- Experimentación en investigación sobre alineación y rechazo: al ser una variante abliterated, sirve para estudiar cómo cambia el comportamiento del modelo al eliminar el refusal, comparándolo con el Qwen3.8-27B original.
- Prototipado de asistentes conversacionales sin filtros: entornos de desarrollo donde se necesita que el modelo no decline peticiones para probar plantillas de prompt y flujos de conversación multi-turno.
- Servicio local compatible con la API de OpenAI: mediante `omlx serve` se expone el modelo como endpoint, lo que permite integrarlo en herramientas que ya hablan el protocolo de OpenAI sin cambiar el código cliente.
- Evaluación comparativa de cuantizaciones: el set de 4, 6, 8 bits y bf16, convertido de la misma revisión y medido de la misma forma, permite estudiar el compromiso entre precisión, memoria y velocidad en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo aporta mediciones de velocidad y memoria en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, `mlx-lm` 0.31.3, prompt de 68 tokens y 120 tokens generados, una sola ejecución y un solo prompt:

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,1 GB | 4,501 | 37,9 tok/s | 15,5 GB |
| 6-bit (este repo) | 21,9 GB | 6,501 | 27,9 tok/s | 22,2 GB |
| 8-bit | 28,6 GB | 8,501 | 22,2 tok/s | 28,9 GB |
| bf16 | 50,0 GB | 16 | 12,7 tok/s | 54,1 GB |

Rendimiento con la cabeza MTP activada frente a desactivada:

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 27,1 tok/s | 85,1 tok/s | 3,15x | 87% |
| copy edit | off | 27,2 tok/s | 158,8 tok/s | 5,85x | 100% |

El autor advierte que las respuestas con la cabeza activada y desactivada no son idénticas: en una prueba codiciosa de 384 tokens, ambas coinciden en los primeros 364 de 1.517 caracteres y luego divergen por el distinto orden de suma en la verificación.

## Requisitos de hardware

- VRAM/memoria: 21,9 GB de pesos y 22,2 GB de pico medido para el build de 6 bits; el build de 4 bits baja a 15,5 GB y el de 8 bits sube a 28,9 GB.
- Hardware medido: Mac Studio M3 Ultra con 512 GB de memoria unificada. No se aportan mediciones en otros chips.
- Cabe en Apple Silicon con memoria unificada suficiente; no está pensado para GPU NVIDIA ni para CUDA.
- Despliegue: `mlx-lm` 0.32.0 o superior, `mlx-vlm`, oMLX (servidor compatible con OpenAI) y `mlx_lm.server`. Requiere `pip install -U "mlx-lm>=0.32.0"`.
- Advertencia de versión: `mlx-lm` 0.31.x y anteriores interpretan la cabeza MTP como un checkpoint sin convertir, desplazan los pesos de normalización y generan basura; hay que actualizar antes de cargar.
- Limitación conocida en `mlx_lm.server` 0.32.2 y `main`: una petición que genere unos 10K tokens falla con `[metal::malloc] Resource limit (499000) exceeded` por una fuga de buffers en las capas recurrentes; con 48 capas recurrentes el límite llega a unos 10.600 tokens. `mlx_lm.generate`, oMLX y mlx-vlm no se ven afectados.
- Latencia y throughput: 27,9 tok/s sin MTP y entre 85,1 y 158,8 tok/s con MTP según el prompt, en el hardware medido.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar rendimiento con alternativas. La comparación se limita a las variantes del mismo modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | Memoria pico |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-6bit (este) | ~26,9 mil M | no disponible | Apache 2.0 | MLX safetensors | 22,2 GB |
| Qwen3.8-27B-heretic-MLX-4bit | ~26,9 mil M | no disponible | Apache 2.0 | MLX safetensors | 15,5 GB |
| Qwen3.8-27B-heretic-MLX-8bit | ~26,9 mil M | no disponible | Apache 2.0 | MLX safetensors | 28,9 GB |
| Qwen3.8-27B-heretic-MLX-bf16 | ~26,9 mil M | no disponible | Apache 2.0 | MLX safetensors | 54,1 GB |

Comparación con modelos de otras familias: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: no tiene comportamiento de rechazo, por lo que responderá a peticiones que un modelo con ajuste de seguridad declinaría. El autor recomienda evaluarlo antes de ponerlo delante de usuarios y aplicar filtrado propio.
- Solo texto: la torre de visión no está incluida, así que la entrada de imagen y vídeo no funciona aunque el modelo base sea multimodal.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el comportamiento sin filtros traslada al operador la responsabilidad sobre el contenido generado.
- Compatibilidad estricta con `mlx-lm` 0.32.0 o superior; versiones anteriores producen salida corrupta.
- El modo thinking está activado por defecto y consume tokens antes de la respuesta; con `max_tokens` pequeño puede devolver solo razonamiento.
- Bug de memoria en `mlx_lm.server` 0.32.2 y `main` que rompe respuestas de más de ~10K tokens; requiere el launcher alternativo descrito en la model card o esperar una versión corregida.
- Las mediciones de velocidad proceden de una sola ejecución, una sola máquina y un solo prompt; el propio autor las califica de guía de orden de magnitud, no de benchmark.
- Las respuestas con MTP activado no son idénticas a las obtenidas sin él, por lo que no debe usarse como sustituto determinista en pipelines que exijan reproducibilidad exacta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Build de 8 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
