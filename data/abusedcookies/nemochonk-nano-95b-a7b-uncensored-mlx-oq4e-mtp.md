# AbusedCookies/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-mtp es una cuantización mixta en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario AbusedCookies. Se trata de un modelo híbrido de mezcla de expertos (MoE) con 512 expertos enrutados por capa y 10 seleccionados por token, que incluye codificador de visión y pesos de Lightning MTP (multi-token prediction). El checkpoint ocupa 58,44 GB de pesos (54,42 GiB) y está pensado para ejecutarse en Apple Silicon mediante oMLX.

La particularidad de esta variante es que se ha aplicado una edición de tipo "abliterated" (eliminación de direcciones de rechazo) sobre las proyecciones residuales BF16 de los bloques 8 a 35, usando la base v2 de OpenUncensored con fuerza 1,15, seguida de una cuantización mixta oQ4e de oMLX. El resultado es un modelo orientado a reducir rechazos, con soporte de entrada imagen-texto y esfuerzo de razonamiento configurable (low, high, max). Es relevante para desarrolladores que necesitan desplegar un MoE grande en hardware Apple con memoria unificada y quieren evaluar el efecto de la edición de rechazos sobre la fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 512 expertos enrutados por capa y 10 seleccionados por token; incluye codificador de visión y pesos Lightning MTP |
| Parametros totales | No disponible (el nombre indica 95B, dato no verificado) |
| Parametros activos | No disponible (el nombre indica A7B, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (cuantización mixta MLX de 4 bits, con expertos enrutados en MXFP4 nativo y grupo por defecto de 64) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (ver LICENSE.md, términos comerciales en la sección 2) |
| Formato de pesos | MLX safetensors (checkpoint mixto de precisión; tokenizer, plantilla, configuración, índice y shards deben mantenerse juntos) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE híbrido con 512 expertos enrutados por capa MoE y 10 expertos activos por token. El checkpoint incluye el codificador de visión y los pesos de Lightning MTP, lo que permite decodificación especulativa mediante multi-token prediction. La variante publicada conserva las dos proyecciones enrutadas en formato MXFP4 original y aplica una cuantización oQe de oMLX con 128 secuencias de calibración de 512 tokens y grupo de 64; se registraron estadísticas de importancia para 209 proyecciones y se usó redondeo por defecto en 7 sin estadísticas de entrada.

Sobre el modelo original se aplicó la edición de OpenUncensored v2 a las proyecciones residuales BF16 de los bloques 8 a 35: tres direcciones por bloque con fuerza 1,15, aplicando W − B diag(s) Bᵀ W sobre 72 matrices. Los tensores nativos de expertos no se modificaron. Los cambios se calcularon en FP32, se redondearon a BF16 y después se ejecutó la cuantización mejorada de oMLX. oMLX lee directamente el tronco BF16 y descarta las escalas FP8 opcionales. No se dispone de datos de entrenamiento, número de tokens ni proceso de RLHF/DPO del modelo original en la información proporcionada.

## Capacidades

- Generación de texto conversacional con modo de razonamiento configurable: esfuerzo `low`, `high` (por defecto) y `max`, pasado por petición mediante `reasoning_effort`.
- Modo de respuesta directa sin canal de razonamiento separado mediante `chat_template_kwargs: {"direct_answer": true}`, que fija esfuerzo `low` y prellena un bloque de pensamiento vacío; también se activa con `enable_thinking: false` si se omite `reasoning_effort`.
- Entrada imagen-texto (pipeline `image-text-to-text`): el checkpoint incluye el codificador de visión.
- Decodificación especulativa mediante los pesos Lightning MTP incluidos.
- Llamada a herramientas (tool calling) en niveles nativos de esfuerzo; el modo de respuesta directa no está pensado para herramientas.
- Streaming opcional de expertos desde SSD mediante el lanzador incluido, que mantiene hasta 128 de 512 expertos por capa MoE en memoria y lee los fallos de caché de los shards locales.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de cuantizaciones en Apple Silicon: usar el checkpoint en oMLX sobre un Apple M5 Max con 128 GB para medir fidelidad de la cuantización oQ4e frente al modelo original, comparando tokens generados en tareas de texto corto.
- Investigación sobre edición de rechazos: analizar cómo la abliteración de los bloques 8 a 35 con fuerza 1,15 afecta a tasas de rechazo, errores confiados y seguridad de las respuestas en dominios sensibles.
- Despliegue local con memoria limitada: emplear el lanzador `nemo_ssd.py` con `NEMO_RESIDENT=0.25` para reducir las asignaciones activas de MLX de 53,29 GB a 17,36 GB en un pase de texto corto, a cambio de velocidad.
- Asistentes multimodales en local: aprovechar el codificador de visión incluido para tareas de descripción de imágenes y conversación sobre contenido visual en hardware Apple, siempre que se añada memoria unificada para la caché de contexto e imágenes.
- Generación especulativa de bajo coste: usar los pesos Lightning MTP incluidos para acelerar la decodificación en aplicaciones de chat con contexto corto y esfuerzo de razonamiento bajo.
- Pruebas de integración de agentes con tool calling: validar pipelines de agentes multietapa en oMLX usando niveles nativos de esfuerzo y revisión humana obligatoria antes de acciones consecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta dos pruebas de humo con generación greedy a esfuerzo bajo: 391 para 17 × 23 y Madrid para la capital de España. Vision, tool use, contextos largos y tasas de rechazo no fueron evaluados en este build, y los números del autor original no son transferibles a esta cuantización.

## Requisitos de hardware

- Pesos: 58,44 GB (54,42 GiB) en disco; se requiere memoria unificada adicional para el runtime, la caché de contexto y las entradas de imagen.
- Memoria activa MLX medida en un Apple M5 Max de 128 GB: 53,29 GB con expertos residentes en un pase de texto corto; 17,36 GB con streaming y `NEMO_RESIDENT=0.25`. Ambas cifras excluyen codificador de visión, drafter y cachés de contexto largo.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el build se cargó en oMLX sobre un Apple M5 Max con 128 GB. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos; en Apple Silicon requiere al menos memoria unificada del orden de los 60 GB para carga completa, o el lanzador de streaming para reducir el conjunto de trabajo.
- Opciones de despliegue: oMLX (revisión probada ac72c2f80a8d4d4888c8d7765382e117b39c8361) y el lanzador opcional `code/nemo_ssd.py`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbusedCookies/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-mtp | No disponible (nombre: 95B totales, A7B activos) | No disponible | Sin benchmarks; dos pruebas de humo | mistral-5-ecosystem-open-weight-license | MLX safetensors, 58,5 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | No disponible (nombre: 95B totales, A7B activos) | No disponible | No disponible en la información | mistral-5-ecosystem-open-weight-license | Pesos originales BF16 en Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | No disponible | No disponible | No disponible en la información | No disponible | Repositorio de la base de abliteración v2 |

## Limitaciones y advertencias

- La edición de abliteración puede reducir rechazos, pero también aumentar errores confiados y producir respuestas inseguras; no garantiza cero rechazos.
- Los dos únicos tests documentados son pruebas de humo de generación básica; visión, tool calling, contextos largos y tasas de rechazo no están evaluados.
- El modo de respuesta directa puede reducir la precisión en tareas complejas y no garantiza que el modelo deje de generar texto de razonamiento.
- El streaming de expertos desde SSD sacrifica velocidad para reducir el conjunto de trabajo en memoria.
- La cuantización mixta oQ4e es un objetivo del cuantizador: matrices individuales pueden usar formatos distintos, y el checkpoint debe mantenerse completo (tokenizer, plantilla, configuración, índice y shards).
- Licencia con términos comerciales específicos en la sección 2 del LICENSE.md; revisar antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria.
- Se recomienda revisar el contenido generado y exigir aprobación humana antes de que un agente ejecute acciones consecuentes.
- Idiomas soportados y longitud de contexto no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos originales (commit 8b1fcd46ea): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Base de abliteración OpenUncensored v2: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/541ca7db5c66d9a4576f6f4afaf0ed1a1a5997c7
- oMLX (revisión probada): https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Licencia: LICENSE.md en el repositorio del modelo
- Informe de calibración: oq_imatrix_report.json en el repositorio
- Detalles de build: build.json en el repositorio
- Sumas de verificación: SHA256SUMS en el repositorio
- Plantilla original: templates/original.jinja en el repositorio
- Lanzador de streaming: code/nemo_ssd.py en el repositorio
