# donedynamics/Qwen3.8-27B-heretic-MLX-8bit

## Resumen

Qwen3.8-27B-heretic-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, que a su vez es una variante "abliterated" (sin comportamiento de rechazo) de Qwen/Qwen3.8-27B. Lo publica el usuario donedynamics y está pensado exclusivamente para Apple Silicon, ya que utiliza el framework MLX de Apple. El modelo es de solo texto: la torre de visión del modelo base multimodal no se incluye en esta conversión.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una ventana de contexto gestionada por capas recurrentes (arquitectura híbrida Qwen3.5), una cuantización de 8 bits con 8,501 bits efectivos por peso (grupo de 64, cuantización afín) que ocupa 28,6 GB en 6 shards, y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa con aceleraciones medidas de entre 3,43x y 6,15x. El modelo está etiquetado como "uncensored" y "abliterated", lo que implica que no aplica filtros de rechazo y requiere evaluación y filtrado propios antes de exponerlo a usuarios finales.

La licencia es Apache 2.0 y el repositorio acumula 157 descargas, con una fecha de creación en agosto de 2026 y última actualización en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas recurrentes (48 capas recurrentes según la model card) y cabeza MTP; derivado de Qwen3.5 |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado por el autor del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afín, grupo de 64, 8,501 bits efectivos por peso (existen builds 4-bit, 6-bit y bf16 del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, 6 shards, 28,6 GB (repo: 29,1 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es multimodal (image-text-to-text) y emplea una arquitectura híbrida con capas recurrentes, según se deduce de la mención a "48 recurrent layers" en la model card y de la etiqueta `qwen3_5`. Esta conversión a MLX solo incluye la torre de lenguaje: el config no lleva `vision_config` y ningún tensor pertenece a la torre de visión, por lo que la entrada de imagen y vídeo no funciona. La variante "heretic" es una versión abliterated en la que se ha eliminado quirúrgicamente el comportamiento de rechazo del modelo original; esta conversión no añade ni elimina alineación adicional.

La innovación técnica más destacable es la cabeza de predicción multi-token (MTP) de Qwen, compuesta por una capa densa con 15 tensores tomados del repositorio fuente heretic, almacenada en un shard separado `model-mtp.safetensors`. La cabeza propone varios tokens por adelantado y el modelo completo los verifica en un único forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios. Cada token sigue siendo elección del modelo completo; la cabeza solo decide cuántos se comprueban a la vez. Es importante señalar que `mlx-lm` 0.31.x y anteriores interpretan esta cabeza como señal de un checkpoint sin convertir, desplazan los pesos de normalización y generan basura: es necesario `mlx-lm` 0.32.0 o superior, o `mlx-vlm`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de razonamiento, con modo de pensamiento activado por defecto mediante las etiquetas think del chat template.
- Control del esfuerzo de razonamiento mediante `reasoning_effort` y desactivación del modo pensamiento con `enable_thinking=False` en `apply_chat_template`.
- Decodificación especulativa mediante la cabeza MTP, con aceptación de borradores medida entre el 90 % y el 100 % según el tipo de prompt.
- Generación de texto en streaming y respuestas largas (con la salvedad del bug de `mlx_lm.server` descrito en limitaciones).
- Sin capacidades de visión ni vídeo: la conversión es solo texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo pensamiento y la ventana de contexto del modelo base podrían habilitarlo.
- Capacidades multilingües: no disponible (el campo de idiomas del repo está vacío).
- Sin filtros de rechazo (abliterated), lo que permite responder a prompts que un modelo con alineación de seguridad declinaría.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo se ejecuta con `mlx-lm` en un Mac Studio M3 Ultra con 512 GB de memoria unificada, generando 22,2 tok/s sin MTP y hasta 133,3 tok/s con MTP activado en tareas de edición de copia. Es adecuado para desarrolladores que quieren inferencia privada sin GPU dedicada.
- Decodificación especulativa en producción local: activando la cabeza MTP en oMLX con `mtp_enabled: true` y `mtp_adaptive_max_depth: 7`, se obtienen aceleraciones de 3,43x en prompts de 4K y 6,15x en tareas de edición, manteniendo la verificación completa del modelo, lo que resulta útil para reducir latencia en aplicaciones interactivas.
- Edición y revisión de textos largos: el modelo muestra un rendimiento especialmente alto en tareas de edición de copia (133,3 tok/s con MTP, 100 % de aceptación de borradores), por lo que encaja en pipelines de corrección y reescritura de documentos.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, permite estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados, comparando respuestas frente al Qwen3.8-27B original.
- Generación de código y razonamiento técnico: el modo pensamiento con `reasoning_effort` configurable permite ajustar el presupuesto de razonamiento antes de la respuesta, útil para depuración y resolución de problemas en scripts locales.
- Servicio compatible con OpenAI en red local: con `omlx serve` se expone una API compatible con OpenAI bajo el nombre `Qwen3.8-27B-heretic-MLX-8bit`, lo que facilita integrarlo en herramientas cliente existentes sin modificar el código de la aplicación.
- Evaluación comparativa de cuantizaciones: el autor publica cuatro builds (4, 6, 8 bits y bf16) medidos de la misma forma, lo que permite elegir el equilibrio entre calidad y memoria según el hardware disponible (desde 15,1 GB en 4 bits hasta 50,0 GB en bf16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento y memoria de los cuatro builds, realizadas en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, `mlx-lm` 0.31.3, con prompt de 68 tokens y 120 tokens generados, en una sola ejecución y una sola máquina:

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,1 GB | 4,501 | 37,9 tok/s | 15,5 GB |
| 6-bit | 21,9 GB | 6,501 | 27,9 tok/s | 22,2 GB |
| 8-bit (este repo) | 28,6 GB | 8,501 | 22,2 tok/s | 28,9 GB |
| bf16 | 50,0 GB | 16 | 12,7 tok/s | 54,1 GB |

Rendimiento con y sin cabeza MTP (greedy, 384 tokens):

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 21,6 tok/s | 74,1 tok/s | 3,43x | 90 % |
| Edicion de copia | off | 21,7 tok/s | 133,3 tok/s | 6,15x | 100 % |

El autor advierte de que las respuestas greedy con la cabeza activada y desactivada no son idénticas: verificar varios tokens en un mismo paso suma los números en distinto orden, por lo que un empate cercano entre dos tokens puede resolverse al contrario y el texto diverge a partir de ahí. En la prueba realizada, ambas respuestas coinciden en los primeros 233 de 1.644 caracteres. Los resultados de calidad mencionados se obtuvieron con la cabeza activada.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 28,9 GB de memoria pico medida en el build de 8 bits. El build de 4 bits requiere 15,5 GB y el de 6 bits 22,2 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor midió en un Mac Studio M3 Ultra con 512 GB. No se dispone de datos para A100, H100 ni RTX 4090 porque el formato MLX está orientado a Apple Silicon.
- Compatibilidad con GPU de consumo: cabe en Apple Silicon con al menos 32 GB de memoria unificada en el build de 8 bits (28,9 GB pico), o en 16 GB con el build de 4 bits. No aplica a GPUs NVIDIA o AMD en este formato.
- Opciones de despliegue: `mlx-lm` (versión 0.32.0 o superior obligatoria por la cabeza MTP), `mlx-vlm`, `mlx_lm.server` y oMLX (`brew install jundot/omlx/omlx`), que expone una API compatible con OpenAI.
- Latencia y throughput: 22,2 tok/s sin MTP y entre 74,1 y 133,3 tok/s con MTP en las condiciones medidas; el bf16 rinde 12,7 tok/s y el 4 bits 37,9 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-8bit (esta ficha) | 27B | No disponible | 22,2 sin MTP; 74,1-133,3 con MTP | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B-heretic-MLX-4bit (mismo autor) | 27B | No disponible | 37,9 | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B-heretic-MLX-bf16 (mismo autor) | 27B | No disponible | 12,7 | Apache 2.0 | MLX, Apple Silicon |
| trohrbaugh/Qwen3.8-27B-heretic-ara (modelo base) | 27B | No disponible | No disponible | Apache 2.0 | safetensors (formato original) |
| Qwen/Qwen3.8-27B (modelo original) | 27B | No disponible | No disponible | No disponible en la información | Multimodal, incluye visión |

No se dispone de datos de modelos comparables de otros fabricantes (por ejemplo, Llama o Mistral de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: no aplica filtros de rechazo, por lo que responderá a prompts que un modelo alineado declinaría. El autor recomienda evaluarlo antes de exponerlo a usuarios y aplicar filtrado propio según el caso de uso.
- Solo texto: la torre de visión del modelo base no está incluida; la entrada de imagen y vídeo no funciona.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni benchmarks de calidad; no hay datos que permitan acotar este riesgo.
- Bug conocido en `mlx_lm.server` (mlx-lm 0.32.2 y `main`): tras generar unos 10.000 tokens en una petición, el servidor falla con `[metal::malloc] Resource limit (499000) exceeded`. La causa es una cadena de operaciones perezosas en las capas recurrentes que retiene un buffer de Metal por paso hasta el límite de 499.000 buffers (con 48 capas recurrentes, unos 10.600 tokens). `mlx_lm.generate`, oMLX y mlx-vlm no se ven afectados. El autor publica un lanzador alternativo que evalúa los contadores cada 256 pasos en segundo plano.
- Incompatibilidad de versiones: `mlx-lm` 0.31.x y anteriores desplazan los pesos de normalización al cargar la cabeza MTP y generan texto corrupto; es obligatorio usar 0.32.0 o superior.
- Diferencia entre respuestas con y sin MTP: la decodificación especulativa puede alterar el resultado greedy por reordenación de operaciones numéricas; en la prueba del autor la coincidencia se rompió tras 233 de 1.644 caracteres.
- El recuento de parámetros no está verificado por el autor del repositorio; el tamaño de 27B procede del nombre del modelo.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de alineación de seguridad traslada al desplegador la responsabilidad sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face (8 bits): https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Build 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Build 6 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- oMLX (servidor compatible con OpenAI para MLX): https://github.com/jundot/omlx
