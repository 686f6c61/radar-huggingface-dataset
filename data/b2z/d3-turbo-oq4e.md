# b2z/d3-turbo-oQ4e

## Resumen

d3-turbo es un modelo de decisión multimodal de 26.090 millones de parámetros desarrollado por vLLM Semantic Router (publicado bajo el espacio de usuario b2z en Hugging Face). A diferencia de un LLM generativo, no produce texto: recibe un estado (texto o JSON, opcionalmente acompañado de imágenes y vídeos) y un conjunto de preguntas a las que responde con una probabilidad calibrada para cada opción, además de cajas delimitadoras y trayectorias sobre imágenes y vídeos.

La versión `b2z/d3-turbo-oQ4e` es una cuantización de 4 bits en formato MLX del modelo base `vllm-sr/d3-turbo`, orientada a ejecución en hardware Apple Silicon. La model card del modelo base indica arquitectura híbrida con capas de atención lineal, un codificador visual de 0,46B de parámetros y una ventana de contexto de 32.768 tokens por pregunta (ampliable a 131.072 con `long_context=True`).

Su relevancia práctica radica en el patrón "lee una vez, responde a todo": frente a los modelos de decisión que releen la entrada por cada pregunta, d3-turbo procesa la entrada una sola vez y responde hasta 255 preguntas sobre ella, lo que reduce de forma significativa la latencia en casos de enrutamiento, clasificación y detección de objetos en escenarios con muchas consultas sobre la misma entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; la model card menciona capas de atención lineal y un codificador visual; el tag del repositorio indica `qwen3_5` como familia |
| Parametros totales | 26,09B (incluye codificador visual de 0,46B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por pregunta por defecto; 131.072 con `long_context=True` |
| Tipos de cuantizacion | Cuantización de 4 bits en formato OQ4E (overlay MLX); no se detallan otras variantes en la información disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (según la model card del modelo base) |
| Formato de pesos | safetensors (librería de carga: mlx) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información disponible. La model card del modelo base indica que se trata de un modelo multimodal con un codificador visual de 0,46B de parámetros y que emplea capas de atención lineal (se recomienda opcionalmente el paquete `flash-linear-attention` para kernels rápidos en GPU), lo que apunta a una arquitectura híbrida de atención lineal y atención completa. Los tags del repositorio incluyen `qwen3_5`, lo que sugiere que la base arquitectónica deriva de la familia Qwen 3.5.

No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se comercializa bajo el paradigma "system-one" o "decision model": un modelo que responde preguntas directamente con probabilidades calibradas en lugar de generar texto, optimizado para leer la entrada una sola vez y resolver todas las preguntas planteadas sobre ella. El repositorio `b2z/d3-turbo-oQ4e` es una cuantización de 4 bits (formato OQ4E, específico de MLX) del modelo base `vllm-sr/d3-turbo`; no se dispone de detalles sobre el procedimiento de cuantización o la pérdida de calidad asociada.

## Capacidades

- Clasificación y decisión sobre texto y JSON: preguntas de opción múltiple (choice), sí/no (yes/no) y puntuaciones en escala (score), con probabilidad calibrada por respuesta.
- Decisiones multimodales con imágenes: detección de objetos mediante cajas delimitadoras (`box`) con confianza calibrada; admite varias imágenes por petición.
- Decisiones multimodales con vídeos: seguimiento de objetivos (`track`) sobre el clip completo a 1 o 2 actualizaciones por segundo, con probabilidad de visibilidad del objetivo; consulta de caja en un instante concreto mediante el campo `at` (en segundos) para vídeos individuales.
- Imágenes dentro de preguntas y opciones: una imagen puede ubicarse dentro de una pregunta o de una opción, y solo esa pregunta la ve.
- Procesamiento de múltiples preguntas por entrada: hasta 255 preguntas sobre la misma entrada con una sola lectura de los datos.
- Contexto largo: hasta 131.072 tokens por pregunta con `long_context=True` (32.768 por defecto); si una pregunta excede el límite, se devuelve el error `max_length_exceeded` sin truncar.
- Sin generación de texto: el modelo no produce respuestas textuales, solo probabilidades, cajas y trayectorias.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponibles; el modelo no está orientado a generar cadenas de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de peticiones en un router semántico: dado un ticket o consulta de usuario, el modelo clasifica si debe ir a facturación, soporte técnico, ventas u otra cola, con probabilidad calibrada para cada opción; integrado en un enrutador tipo vLLM Semantic Router, permite decidir el modelo downstream o el equipo humano sin invocar un LLM generativo.
- Moderación y clasificación de contenido en una sola pasada: sobre un lote de texto o imágenes, d3-turbo puede evaluar varias preguntas simultáneamente (¿es spam?, ¿es ofensivo?, ¿requiere revisión urgente?) con una única lectura de la entrada, lo que reduce el coste frente a modelos generativos.
- Detección de objetos en imágenes industriales o de producto: el modelo devuelve una caja con confianza calibrada para "¿dónde está el objeto X?"; combinado con una pregunta sí/no para verificar presencia, sirve en inspección visual o etiquetado semiautomático.
- Seguimiento de objetivos en vídeo: con `track` a 2 actualizaciones por segundo y la probabilidad de visibilidad por fotograma, se emplea en monitorización, análisis deportivo o control de calidad en línea de producción.
- Selección visual entre opciones: con imágenes dentro de las opciones, el modelo elige la imagen que coincide con la consulta (por ejemplo, "¿cuál de estas fotos muestra el mismo animal?"), útil en motores de búsqueda visual o verificación de producto.
- Clasificación zero-shot en pipelines de datos: la pipeline `zero-shot-classification` y los tipos de pregunta choice/yes-no permiten etiquetar documentos o registros JSON sin entrenamiento específico, usando instrucciones y criterios textuales por petición.
- Evaluación de preguntas de satisfacción (score en escala): puntuación de reseñas, tickets o transcripciones en una escala configurable, con probabilidad por nivel, útil en analítica de experiencias de cliente.
- Enrutado urgente/no urgente: combinando una pregunta `urgent` con preguntas de `route` en la misma llamada sobre un ticket, se obtiene a la vez categoría y prioridad con una sola lectura del texto.

## Benchmarks y rendimiento

Los resultados siguientes provienen de la model card del modelo base `vllm-sr/d3-turbo` y de su evaluación interna ("Jev Decision Index", no es un tablero oficial). Se incluyen como referencia del modelo base; no se dispone de mediciones específicas para esta cuantización de 4 bits.

| Benchmark | d3-turbo | d3 | Nota |
|---|---|---|---|
| Jev Decision Index (texto) | 70,2 | 66,3 | Estimación del autor |
| Suite pública (kit oficial 0.3) | 71,7 | 65,5 | Mejor en las cinco áreas |
| Jev Decision Index Vision | 72,9 | 71,3 | Estimación del autor |
| Box (IoU 0.5) | 0,90 de accuracy; AUROC de confianza 0,96 | no disponible | Test set propio |
| Tracking (vídeo) | success AUC 0,79 / 0,80; presence F1 0,97 | no disponible | Clips propios |
| Imágenes en preguntas y opciones | 0,96 de accuracy | +0,31 con d3 leyendo todas las imágenes | Test propio |

Rendimiento de servicio comparado con d3-flash (misma foto, 1 a 255 preguntas, una AMD Instinct MI325X, AutoModel): d3-turbo tarda de 302 ms a 2,12 s; d3-flash de 154 ms a 32,94 s. d3-flash es más rápido con 1 pregunta; d3-turbo lo supera a partir de 4 preguntas y es 15,5 veces más rápido con 255.

No se han publicado datos de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) para esta cuantización en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 16,4 GB (pesos cuantizados a 4 bits en formato MLX). La VRAM/unified memory estimada para inferencia ronda los 16-18 GB considerando pesos y espacio para activaciones y búferes de contexto; el modelo base de 26,09B en precisión completa requeriría en torno a 52 GB o más en bf16.
- Esta cuantización está pensada para MLX, por lo que el entorno natural es Apple Silicon con memoria unificada suficiente (orientativamente, Mac con 24 GB o más para contexto moderado; 32 GB o más para contexto largo).
- GPU recomendadas para la versión base (formato AutoModel/PyTorch): la model card menciona servicio en una única AMD Instinct MI325X con `long_context=True` (131.072 tokens); no se indican otras GPU específicas.
- Cabe en GPU de consumo: la cuantización de 4 bits de 16,4 GB puede caber en GPUs con 24 GB de VRAM si se usa un runtime compatible con el formato; la versión MLX está orientada a Apple Silicon, no a GPU NVIDIA.
- Opciones de despliegue: MLX (librería indicada en el repositorio); el modelo base se sirve con `transformers` (AutoModel, `trust_remote_code=True`), con `flash-linear-attention` opcional para kernels de atención lineal; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: según la model card del modelo base, una llamada con 1 a 255 preguntas sobre la misma imagen tarda entre 302 ms y 2,12 s en una AMD Instinct MI325X; no hay datos de latencia para la cuantización MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Jev Decision Index texto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3-turbo (versión base, `vllm-sr/d3-turbo`) | 26,09B | 32.768 / 131.072 con `long_context` | 70,2 (estimación del autor) | Apache-2.0 | PyTorch/transformers |
| b2z/d3-turbo-oQ4e (esta versión) | 26,09B (4 bits) | 32.768 / 131.072 con `long_context` | No disponible para esta cuantización | Licencia no indicada en la ficha del repositorio (el modelo base es Apache-2.0) | MLX (Apple Silicon) |
| d3 | No disponible | No disponible | 66,3 | No disponible | Versión anterior del mismo proyecto |
| d3-flash | No disponible | No disponible | No disponible | No disponible | Alternativa del mismo proyecto, más rápida con 1 pregunta |

No se dispone de información sobre otros modelos de decisión comparables de terceros en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: devuelve probabilidades, cajas y trayectorias; no es adecuado para respuestas abiertas ni conversación generativa.
- La caja devuelta es siempre exactamente una, incluso cuando el objeto no está presente; conviene emparejar una pregunta `box` con una pregunta sí/no para comprobar presencia.
- Las preguntas que superan el límite de tokens se responden con el error `max_length_exceeded`; no hay truncamiento automático, lo que puede provocar fallos silenciosos si no se gestiona el error.
- Riesgo de alucinación: no disponible en la información proporcionada; al devolver probabilidades calibradas el riesgo se manifiesta como confianza mal calibrada en clases incorrectas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no especificados; no hay garantía de comportamiento multilingüe.
- Licencia: la ficha del repositorio `b2z/d3-turbo-oQ4e` no indica licencia; la model card del modelo base declara Apache-2.0. Conviene verificar la licencia aplicable a esta derivación cuantizada antes de uso comercial.
- Es una cuantización de 4 bits: puede degradar la precisión de las probabilidades frente al modelo base; no hay datos publicados de la pérdida de rendimiento de esta variante.
- El repositorio utiliza `custom_code` y requiere `trust_remote_code=True` en `transformers`; hay que revisar el código remoto antes de ejecutarlo en producción.
- Disponibilidad: el modelo base requiere `transformers==5.17.0` según la model card; dependencia de versión estricta que puede complicar el despliegue.
- El repositorio tiene muy pocas descargas (32) y un tamaño de 16,4 GB; no hay verificación independiente de su calidad o integridad más allá de la model card del autor.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/b2z/d3-turbo-oQ4e
- Modelo base: https://huggingface.co/vllm-sr/d3-turbo
- Space oficial: https://huggingface.co/spaces/vllm-sr/d3-turbo
- API gratuita: https://decision.vllm-sr.ai
- Repositorio vLLM Semantic Router: https://github.com/vllm-project/semantic-router
