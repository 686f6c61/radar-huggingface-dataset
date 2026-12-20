# AbusedCookies/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ3.5e-mtp

## Resumen

NemoChonk Nano 95B-A7B Uncensored MLX oQ3.5e-mtp es una cuantización de precisión mixta en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario AbusedCookies. Se trata de un modelo híbrido de mezcla de expertos (MoE) de Mistral con 512 expertos enrutados por capa y 10 seleccionados por token, que incluye codificador de visión y pesos Lightning MTP (multi-token prediction). El checkpoint ocupa 54,21 GB de pesos (50,49 GiB) y está pensado para ejecutarse en Apple Silicon mediante oMLX.

La particularidad de esta variante es doble: por un lado aplica una edición de tipo "abliterated" (direcciones de OpenUncensored v2 sobre las proyecciones residuales BF16 de los bloques 8 a 35, con fuerza 1,15) para reducir rechazos; por otro, cuantiza con oMLX en un objetivo oQ3.5e de precisión mixta, manteniendo las proyecciones "up" de los expertos enrutados en MXFP4 y comprimiendo las proyecciones "down". Es relevante para quienes quieren ejecutar un MoE grande en hardware Apple con memoria unificada limitada, a costa de asumir riesgos de calidad y seguridad derivados de la edición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas MoE (512 expertos enrutados por capa, top-10 por token) y codificador de visión; incluye pesos Lightning MTP |
| Parametros totales | 95B (según nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | 7B (A7B, según nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización MLX de precisión mixta oQ3.5e; expertos enrutados en MXFP4 en las proyecciones "up"; proyecciones "down" comprimidas; grupo por defecto 64 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | MLX safetensors, repartidos en shards (repo de 54,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de Mistral con mezcla de expertos: cada capa MoE dispone de 512 expertos enrutados, de los que se seleccionan 10 por token. El checkpoint incluye el codificador de visión (pipeline image-text-to-text) y los pesos Lightning MTP para decodificación multi-token. La model card indica 28 capas MoE en la medición de streaming de expertos.

El proceso de construcción de esta variante parte de los pesos originales en BF16 (revisión 8b1fcd46ea). Sobre las proyecciones residuales BF16 de los bloques 8 a 35 se aplica la base v2 de OpenUncensored con tres direcciones por bloque y fuerza 1,15, mediante la operación W − B diag(s) Bᵀ W sobre 72 matrices. Los tensores nativos de expertos no se tocan en esa edición. Los cambios se calculan en FP32, se redondean a BF16 y después se ejecuta la cuantización mejorada de oMLX (revisión ac72c2f80a), con 128 secuencias de calibración de 512 tokens y grupo por defecto 64. oMLX registró estadísticas de importancia para 237 proyecciones y usó redondeo por defecto para 7 sin estadísticas de entrada. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional con canal de razonamiento configurable (niveles `low`, `high` por defecto y `max`; `none` y `off` se mapean a `low`).
- Modo de respuesta directa sin canal de razonamiento separado mediante `chat_template_kwargs: {"direct_answer": true}` o `enable_thinking: false` (solo en peticiones de chat sin herramientas).
- Razonamiento multi-paso con presupuesto de esfuerzo ajustable por petición.
- Capacidades de imagen a texto (image-text-to-text): el checkpoint incluye el codificador de visión.
- Llamada a herramientas (tool calling) en niveles nativos de esfuerzo; la model card advierte de que el modo directo no debe usarse con herramientas.
- Decodificación especulativa mediante los pesos Lightning MTP incluidos.
- Streaming opcional de expertos desde SSD con el lanzador `code/nemo_ssd.py` (caché de hasta 128 de 512 expertos por capa, configurable con `NEMO_RESIDENT`).
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: con 54,21 GB de pesos y el modo de streaming de expertos, el modelo puede servirse en un Mac con 128 GB de memoria unificada, manteniendo una ventana de contexto corta para evitar presión de memoria.
- Razonamiento con esfuerzo ajustable: el parámetro `reasoning_effort` permite usar `low` para respuestas rápidas y `high`/`max` para tareas complejas, lo que facilita equilibrar latencia y precisión en un mismo despliegue.
- Análisis de imágenes en local: al incluir el codificador de visión, el modelo puede procesar entradas image-text-to-text, aunque la model card indica que la visión no fue evaluada en este cuantizado.
- Agentes con llamada a herramientas: los niveles nativos de esfuerzo soportan tool calling; la model card recomienda aprobación humana antes de acciones consecuentes.
- Generación acelerada con MTP: los pesos Lightning MTP permiten decodificación especulativa para reducir la latencia por token en generación de texto.
- Despliegue con presupuesto de memoria reducido: el lanzador `nemo_ssd.py` permite fijar `NEMO_RESIDENT=0.25` y leer expertos desde los shards locales, pasando de 49,06 GB a 16,30 GB de asignaciones MLX activas en una pasada de texto corta en Apple M5 Max (sin contar codificador de visión, drafter ni cachés de contexto largo).
- Experimentación con modelos sin censura: la edición abliterated puede interesar en investigación sobre tasas de rechazo, siempre con revisión humana del contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta dos pruebas de humo con generación codiciosa a esfuerzo bajo en oMLX sobre Apple M5 Max con 128 GB: 391 para 17 × 23 y "Madrid" para la capital de España. El propio autor advierte de que los números de evaluación de los autores originales no son transferibles a este cuantizado y que visión, uso de herramientas, contextos largos y tasas de rechazo no se evaluaron.

## Requisitos de hardware

- VRAM/memoria unificada: 54,21 GB (50,49 GiB) de pesos, más memoria adicional para el runtime, la caché de contexto y las entradas de imagen.
- Medición real en Apple M5 Max (128 GB): 49,06 GB de asignaciones MLX activas en una pasada de texto corta con expertos residentes; 16,30 GB con streaming de expertos (`NEMO_RESIDENT=0.25`). Ambas mediciones excluyen codificador de visión, drafter y cachés de contexto largo.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (probado en Apple M5 Max con 128 GB). No hay datos para GPU NVIDIA/AMD en la información disponible.
- Cabe en GPU de consumo: no hay datos que lo confirmen; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: oMLX (revisión probada ac72c2f80a), con lanzador opcional `code/nemo_ssd.py` para streaming de expertos; descarga con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Uncensored MLX oQ3.5e-mtp (este) | 95B totales / 7B activos (según nombre) | No disponible | MLX safetensors, oQ3.5e | mistral-5-ecosystem-open-weight-license | Cuantizado para Apple Silicon, abliterated, con visión y MTP |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (según nombre) | No disponible | Pesos originales BF16 | Mistral 5 Ecosystem Open-Weight License | Modelo base sin edición ni cuantización MLX |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | No disponible | No disponible | No disponible | No disponible | Fuente de las direcciones de abliteration v2 usadas |
| Release upstream en vLLM | No disponible | No disponible | No disponible | No disponible | La model card indica que este cuantizado es una build separada del release vLLM |

## Limitaciones y advertencias

- La edición abliterated puede reducir rechazos, pero también aumentar errores confiados y producir respuestas inseguras; no garantiza cero rechazos.
- Riesgo de alucinación no medido; el modo de respuesta directa puede reducir la precisión en tareas complejas y no garantiza que el modelo deje de generar texto de razonamiento.
- El modo directo (`direct_answer: true`) no funciona con herramientas y no debe usarse en flujos de tool calling.
- Visión, tool use, contextos largos y tasas de rechazo no fueron evaluados en este cuantizado.
- Los números de evaluación del modelo original no son transferibles a esta build.
- La cuantización oQ3.5e es de precisión mixta con objetivo de 3 bits; el nivel es una meta del cuantizador y las matrices individuales pueden usar formatos distintos, con la pérdida de calidad asociada.
- Licencia: Mistral 5 Ecosystem Open-Weight License; revisar los términos comerciales de la sección 2 antes de uso comercial.
- El streaming de expertos intercambia velocidad por un conjunto de trabajo menor; requiere la revisión probada de oMLX y Python.
- Debe mantenerse juntos tokenizer, plantilla, configuración, índice y todos los shards.
- Se recomienda revisar el contenido generado y exigir aprobación humana antes de que un agente ejecute acciones consecuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ3.5e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Direcciones de abliteration (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/541ca7db5c66d9a4576f6f4afaf0ed1a1a5997c7
- oMLX (revisión probada): https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Licencia: LICENSE.md (en el repositorio del modelo)
