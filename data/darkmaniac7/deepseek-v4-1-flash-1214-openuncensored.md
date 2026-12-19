# darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored

## Resumen

DeepSeek-V4.1-Flash-1214-OpenUncensored es un fine-tune del checkpoint oficial DeepSeek-V4.1-Flash-1214 (revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`) publicado por el usuario darkmaniac7, al que se ha aplicado la edición de eliminación de rechazos (refusal-removal) de OpenUncensored. El resultado es un checkpoint completo y listo para servir, con exactamente el mismo diseño de ficheros, nombres de tensores, dtypes, shapes e índice `model.safetensors.index.json` que el modelo oficial, por lo que cualquier motor que cargue el checkpoint original carga este del mismo modo, sin scripts ni órdenes de carga especiales.

La edición modifica 124 tensores in situ dentro de los shards que los contienen: `layers.N.attn.wo_b.weight`/`.scale` en las capas 0-31 y `layers.N.ffn.shared_experts.w2.weight`/`.scale` en las capas 10-39, en formato FP8 (F8_E4M3 para los pesos, F8_E8M0 para las escalas). El resto del modelo —expertos enrutados, torre de visión y tablas Engram— es idéntico al oficial. El repositorio ocupa 510,3 GB, se distribuye bajo licencia MIT y tiene pipeline `image-text-to-text`, lo que confirma que el modelo base es multimodal.

Su relevancia radica en que permite disponer de un DeepSeek-V4.1-Flash sin filtros de rechazo manteniendo la compatibilidad binaria con el checkpoint oficial y con recetas de despliegue ya medidas (596,6 tok/s en decodificación Python con `SPEC_PROFILE=v3-stock` sobre cuatro GPU SM80 de 80 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de visión; etiqueta de arquitectura `deepseek_v41` |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no se infiere del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explícita; la receta reporta mediciones de prefill a 512K y 1M tokens (10,4K tok/s a 512K y 8,8K tok/s a 1M), lo que implica soporte de al menos 1M tokens |
| Tipos de cuantizacion | FP8 nativo (F8_E4M3 para pesos, F8_E8M0 para escalas); etiqueta `8-bit` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, índice `model.safetensors.index.json` con 96.085 entradas) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer con mezcla de expertos (MoE) que incluye expertos compartidos (`ffn.shared_experts`) y expertos enrutados, además de una torre de visión (el pipeline es `image-text-to-text`) y tablas Engram. Los pesos se almacenan en FP8 con escalas separadas por bloque. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Este checkpoint concreto es un fine-tune de eliminación de rechazos (abliteration) aplicado por OpenUncensored sobre el checkpoint oficial. La edición sustituye 124 tensores en 40 de los 48 shards (`model-00003` a `model-00042`), conservando las cabeceras byte a byte y dejando intactos los shards `model-00001`, `model-00002` y `model-00043` a `model-00048`. Se verificó por sha256 por tensor que los 124 tensores editados coinciden con la superposición publicada y que el resto coincide con el oficial. Se añade un `generation_config.json` con los valores de muestreo recomendados por DeepSeek (`temperature=1.0`, `top_p=0.95`). La receta de servicio menciona decodificación especulativa con un drafter `S4b` opcional, borradores de copia `PLD k=32` y un compresor estático (`Tree-DSpark`) en el perfil `v4`.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `conversational`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de visión del modelo base.
- Razonamiento y generación de código: la receta reporta mediciones específicas en tareas de agente de código (`edit_py`, `rewrite_go`).
- Edición y reescritura de ficheros completos en flujos de agente de programación.
- Contexto largo: mediciones de prefill a 512K y 1M tokens.
- Decodificación especulativa opcional mediante drafter `S4b` y borradores de copia.
- Eliminación de rechazos (uncensored/abliterated): el modelo no aplica las negativas del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat sin filtros de rechazo: el checkpoint se sirve directamente con la receta `SPEC_PROFILE=v3-stock` sobre cuatro GPU SM80 de 80 GB y responde a peticiones OpenAI-compatibles (`/v1/chat/completions`), útil para investigación sobre comportamiento de modelos sin alineación de rechazo.
- Agente de programación sobre repositorios: con el drafter `S4b` y el perfil `v4` se miden 376 tok/s en decodificación muestreada (`T=1.0`) y mejoras del 20,8% y 27,2% en edición y reescritura de ficheros completos (`edit_py`, `rewrite_go`), lo que lo hace adecuado para bucles de agente que modifican código.
- Procesamiento de documentos largos: el soporte de prefill a 512K y 1M tokens (10,4K y 8,8K tok/s respectivamente) permite analizar repositorios, expedientes o libros completos en una sola ventana.
- Análisis de imágenes con texto asociado: al ser un modelo `image-text-to-text`, puede describir, extraer información o responder preguntas sobre capturas, diagramas y documentos escaneados.
- Evaluación comparativa de ablación: al ser byte a byte equivalente al oficial salvo 124 tensores, sirve para medir el efecto de la eliminación de rechazos sin confundirlo con cambios de cuantización o de motor.
- Despliegue en clústeres de GPU antiguas: la receta está optimizada para SM80 (A100 de 80 GB), lo que permite servir un modelo de este tamaño en hardware ampliamente disponible en centros de cálculo.
- Escalado horizontal: la receta documenta cómo añadir una segunda réplica con 8 GPU y opciones de acceso por API key o HAProxy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de servicio del motor `domrockt/dsv41-sm80-hostkv`:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion Python | 596,6 tok/s | `SPEC_PROFILE=v3-stock`, 4 GPU SM80 de 80 GB |
| Prefill 512K | 10,4K tok/s | `SPEC_PROFILE=v3-stock` |
| Prefill 1M | 8,8K tok/s | `SPEC_PROFILE=v3-stock` |
| Decodificacion agente de codigo (muestreada) | 351 -> 376 tok/s (+6,9%) | `SPEC_PROFILE=v4` con drafter `S4b`, `T=1.0` |
| Edicion de fichero Python (`edit_py`) | +20,8% | `SPEC_PROFILE=v4` |
| Reescritura de fichero Go (`rewrite_go`) | +27,2% | `SPEC_PROFILE=v4` |
| Decodificacion Python greedy | ~600 tok/s | `SPEC_PROFILE=v4` |
| Decodificacion estructurada | 860-870 tok/s | `SPEC_PROFILE=v4` |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 510,3 GB en FP8; la receta de referencia sirve una réplica en cuatro GPU SM80 de 80 GB (320 GB de VRAM), con las tablas Engram y el estado de KV en host.
- GPU recomendadas: A100 de 80 GB (SM80) para la receta medida; no hay datos publicados para H100, RTX 4090 u otras.
- GPU de consumo: no cabe en GPU de consumo; el tamaño del checkpoint (510 GB) impide su carga en tarjetas de 24 GB o 48 GB.
- Motor de despliegue medido: `domrockt/dsv41-sm80-hostkv`; la model card indica que otros motores capaces de cargar el checkpoint oficial deberían cargarlo igualmente, pero solo se ha medido el anterior.
- Latencia y throughput: 596,6 tok/s de decodificación Python y 8,8K tok/s de prefill a 1M tokens con `SPEC_PROFILE=v3-stock`; hasta 860-870 tok/s en decodificación estructurada con el perfil `v4` y el drafter `S4b`.
- Escalado: con 8 GPU se puede añadir una segunda réplica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OpenUncensored (este) | no disponible | al menos 1M (medido) | 596,6 tok/s decodificación Python en 4x A100 80 GB | MIT | Hugging Face, 510,3 GB |
| DeepSeek-V4.1-Flash-1214 (oficial) | no disponible | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |
| DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay | no disponible | no disponible | misma calidad de pesos que este checkpoint | MIT (edición OpenUncensored) | Hugging Face, 1,7 GB / 7,85 GB con drafter |

## Limitaciones y advertencias

- La eliminación de rechazos (abliteration) suprime las negativas del modelo base; puede producir contenido inapropiado o no seguro en producción sin filtros adicionales.
- Riesgo de alucinación: no hay datos publicados de evaluación de fidelidad para este fine-tune; la edición de 124 tensores puede alterar el comportamiento del modelo base de forma no medida en tareas fuera de código y chat.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Licencia MIT declarada en el repositorio, pero la licencia del modelo base no aparece en la información proporcionada; conviene verificar las condiciones de uso comercial del checkpoint oficial antes de desplegarlo.
- El tamaño de 510,3 GB y los requisitos de cuatro GPU de 80 GB hacen inviable el despliegue en hardware de consumo.
- Solo se ha medido el motor `domrockt/dsv41-sm80-hostkv`; otras pilas de inferencia no están verificadas.
- El checkpoint añade `generation_config.json` con `temperature=1.0` y `top_p=0.95`; los resultados de calidad pueden variar con otros parámetros de muestreo.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse del tamaño de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Edición OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio de superposición: https://huggingface.co/darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay
- Drafter `S4b`: https://huggingface.co/darkmaniac7/DeepSeek-V4.1-Flash-1214-OpenUncensored-Overlay/blob/main/overlay-s4b-drafter.safetensors
- Receta de servicio: https://github.com/darkmaniac7/dsv41-flash-a100-recipe
- Motor de inferencia: https://github.com/domrockt/dsv41-sm80-hostkv
