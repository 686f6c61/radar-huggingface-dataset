# AbusedCookies/NemoChonk-Flash-422B-A24B-Uncensored-MLX-oQ3.5e-mtp

## Resumen

NemoChonk Flash 422B A24B Uncensored MLX oQ3.5e MTP es una cuantizacion mixta en formato MLX (oMLX) del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, que a su vez deriva de Mistral 5 Flash Preview (etiquetado como `mistral_large5`) con una edicion de rechazo eliminada mediante proyeccion que preserva la norma sobre una base de rechazo de rango ocho. El modelo es un transformer de mezcla de expertos (MoE) con 422B parametros totales y 24B activos, e incluye codificador de vision y una cabeza Lightning MTP (multi-token prediction). La cuantizacion oQ3.5e reduce el checkpoint a 223,85 GB (208,48 GiB) de pesos, lo que permite ejecutarlo en Apple Silicon de 128 GiB mediante streaming desde SSD.

La relevancia practica reside en que es una de las pocas conversiones publicas de un MoE de este tamano ejecutable en hardware de consumo Apple, con soporte de entrada imagen-texto, modo de razonamiento configurable (`reasoning_effort` con valores `low`, `high` y `max`) y plantilla de chat original. El autor advierte explicitamente de que el modelo base ha sido "abliterated" (sin rechazo), por lo que puede producir respuestas daninas y errores confiados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `mistral_large5`), con codificador de vision y cabeza Lightning MTP |
| Parametros totales | 422B (segun el nombre del modelo; recuento no verificado por el autor de la ficha) |
| Parametros activos | 24B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3.5e (plan mixto): proyecciones up enrutadas en MXFP4 nativo con grupo 32; proyecciones down enrutadas en 3 bits afines con grupo 64; cabeza MTP en MXFP4; plan afin con grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`, con LICENSE.md y NOTICE de atribucion a Xylolabs) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), 223,85 GB / 208,48 GiB |

## Arquitectura y entrenamiento

El modelo es un MoE con 36 capas de decoder MoE (segun el detalle de la cuantizacion), 422B parametros totales y 24B activos, derivado de Mistral 5 Flash Preview mediante una edicion de Xylolabs que aplica una proyeccion que preserva la norma con una base de rechazo de rango ocho. La cuantizacion oQ3.5e fue realizada por el autor de la ficha con oMLX en nivel 3,5 mejorado: plan afin con grupo 64 y 128 secuencias de calibracion de codigo y multilingues de longitud 512. Las proyecciones up enrutadas de las 36 capas MoE conservan MXFP4 nativo con grupo 32; las down enrutadas usan pesos afines de 3 bits con grupo 64; ambas proyecciones enrutadas de la cabeza MTP mantienen MXFP4. El informe de calibracion registra 305 aplicaciones de datos de importancia y 7 entradas ausentes.

El autor no aplico edicion adicional de rechazo sobre la fuente. La auditoria comparo 106 matrices de proyeccion BF16 dirigidas en los bloques 8 a 49 con el checkpoint original de Mistral y las 106 difirieron, mientras que cuatro tensores de control coincidieron byte a byte. No se dispone de datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo configurable mediante `reasoning_effort` (`low`, `high` por defecto, `max`); el modo directo (`direct_answer: true`) prellena un bloque de pensamiento vacio en esfuerzo bajo.
- Entrada imagen-texto (pipeline `image-text-to-text`) gracias al codificador de vision incluido.
- Decodificacion especulativa mediante cabeza Lightning MTP (multi-token prediction).
- Conversacion multi-turno con plantilla de chat original (`templates/original.jinja`).
- Ejecucion en Apple Silicon con oMLX, incluido streaming desde SSD para checkpoints que exceden la memoria unificada.
- Soporte de cliente compatible con OpenAI en `http://127.0.0.1:11423/v1`.
- Capacidades de tool calling, agentes, multilingues o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento local en Mac de 128 GiB: el modelo puede ejecutarse con streaming desde SSD manteniendo 64 de 512 expertos enrutados por capa en cache y la cabeza MTP residente, lo que permite disponer de un MoE de 422B sin infraestructura de servidor.
- Asistencia conversacional con razonamiento controlado: ajustando `reasoning_effort` a `low` para respuestas directas o a `max` para tareas complejas, se puede adaptar el coste computacional al tipo de consulta.
- Analisis de imagenes con descripcion textual: el codificador de vision incluido permite tareas de image-text-to-text sobre el checkpoint cuantizado.
- Experimentacion con modelos sin rechazo: util para investigacion sobre comportamiento de modelos abliterated, comparando respuestas frente al checkpoint original de Mistral.
- Servidor local compatible con OpenAI: el script `flash_ssd.py` levanta un servidor en loopback que cualquier cliente compatible con la API de OpenAI puede consumir, integrable en herramientas de desarrollo locales.
- Evaluacion de tecnicas de cuantizacion mixta: el plan oQ3.5e con MXFP4 en proyecciones up y 3 bits afines en down sirve como referencia para estudiar el impacto de la precision mixta en MoE grandes.
- Prototipado de decodificacion especulativa con MTP: la cabeza Lightning MTP residente permite medir ganancias de throughput en generacion autoregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas cortas en un Apple M5 Max de 128 GiB: 48,27 GiB de asignaciones MLX activas inmediatamente tras la carga, lecturas en las 36 capas y 15 ciclos Lightning MTP, y respuestas correctas en modo directo para 17 × 23 = 391, capital de Espana = Madrid y 9 + 6 = 15, ademas de la frase esperada en 3 de 3 prompts benignos adicionales. El autor indica que estas pruebas no miden tasa general de rechazo, precision en contexto largo, vision ni uso de herramientas.

## Requisitos de hardware

- VRAM/unified memory: el checkpoint completo ocupa 223,85 GB (208,48 GiB), por encima de la memoria unificada de un Mac de 128 GiB; con streaming desde SSD el servidor reporto 48,27 GiB de asignaciones MLX activas tras la carga (sin contar crecimiento de contexto, buffers temporales ni otros procesos).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (el autor probo en Apple M5 Max de 128 GiB); no hay datos para GPU NVIDIA.
- Cabe en consumer GPU: no hay informacion para GPU de consumo NVIDIA; en Apple Silicon requiere streaming desde SSD en equipos de 128 GiB o menos.
- Opciones de despliegue: oMLX (revision fuente probada `ac72c2f80a8d4d4888c8d7765382e117b39c8361`) con paquetes MLX compatibles; script opcional `code/flash_ssd.py` para streaming desde SSD; servidor loopback compatible con OpenAI en el puerto 11423.
- Latencia y throughput: no disponibles; el autor advierte de que los fallos de cache leen filas de expertos desde los shards y pueden ser mucho mas lentos que la inferencia en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Flash 422B A24B Uncensored MLX oQ3.5e MTP (este) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422B totales / 24B activos | no disponible | no disponible | Hugging Face (fuente de la cuantizacion) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | Hugging Face (checkpoint original) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar rechazos ("abliterated"); el autor advierte de que la edicion puede aumentar respuestas daninas y errores confiados, y recomienda revisar las salidas antes de actuar sobre ellas.
- Riesgo de alucinacion: el autor senala explicitamente que puede producir "confident mistakes"; no hay mediciones de tasa de rechazo ni de precision general.
- Limitaciones de contexto e idioma: no disponibles; no se han publicado datos de precision en contexto largo, vision ni uso de herramientas.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license, con seccion 2 y atribucion a Xylolabs en NOTICE; revisar terminos de uso comercial antes de desplegar.
- El script de streaming instala hooks en proceso sobre interfaces privadas de oMLX y requiere la revision de runtime coincidente; el autor recomienda no habilitar carga de codigo remoto e inspeccionar el script antes de ejecutarlo.
- La carga ordinaria en la aplicacion de escritorio puede intentar cargar el checkpoint completo, lo que excede la memoria de un Mac de 128 GiB.
- El etiquetado de 3,5 bits no incluye el sobrecoste de almacenamiento de escalas, sesgos y capas de mayor precision.
- Los recuentos de parametros (422B totales, 24B activos) provienen del nombre del modelo y no estan verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/NemoChonk-Flash-422B-A24B-Uncensored-MLX-oQ3.5e-mtp
- Modelo base (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Metodologia de la fuente (BENCHMARKS.md): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored/blob/085d2d8fbd19fa7d2ab52bdc594ff7c2789c2668/BENCHMARKS.md
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revision fuente de oMLX: https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Archivos de auditoria y build incluidos en el repo: `audit.json`, `oq_imatrix_report.json`, `build.json`, `SHA256SUMS`, `smoke.json`, `templates/original.jinja`, `code/flash_ssd.py`, `LICENSE.md`, `NOTICE`
