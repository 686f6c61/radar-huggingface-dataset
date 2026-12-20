# AbusedCookies/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ3e-mtp es una cuantizacion mixta en formato MLX del modelo Mistral NemoChonk Nano 95B-A7B, un transformer hibrido de mezcla de expertos (MoE) con 512 expertos enrutados por capa y 10 seleccionados por token. El checkpoint, publicado por AbusedCookies, incluye el codificador de vision y los pesos de Lightning MTP (multi-token prediction), y esta pensado para ejecutarse en Apple Silicon a traves de oMLX.

La particularidad principal es que se trata de una version "abliterated": se aplico la base v2 de OpenUncensored sobre las proyecciones residuales BF16 de los bloques 8 a 35 para reducir los rechazos del modelo. El resultado son 49,98 GB de pesos (46,55 GiB) en cuantizacion mixta de 3 bits (oQ3e), con las proyecciones enrutadas comprimidas para disminuir la memoria necesaria para los expertos.

Es relevante porque demuestra un flujo completo de adaptacion y cuantizacion para Apple Silicon sobre un modelo MoE de gran tamano, incluyendo streaming opcional de expertos desde SSD para reducir el conjunto de trabajo en memoria. La licencia es la Mistral 5 Ecosystem Open-Weight License, con terminos comerciales especificos en la seccion 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (512 expertos enrutados por capa, 10 seleccionados por token), con codificador de vision y Lightning MTP |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e (mixed-precision, 3-bit), group size 64; expertos enrutados en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), 49,98 GB (46,55 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de mezcla de expertos de Mistral, con 512 expertos enrutados por capa MoE y 10 seleccionados por token. El checkpoint incluye el codificador de vision y los pesos de Lightning MTP (multi-token prediction). La cuantizacion oQ3e comprime ambas proyecciones enrutadas para reducir la memoria necesaria para los expertos, partiendo de expertos nativos en MXFP4.

El proceso de construccion aplico la base v2 de OpenUncensored sobre las proyecciones residuales BF16 originales en los bloques 8 a 35, con tres direcciones por bloque y una fuerza de 1,15, mediante la operacion W − B diag(s) Bᵀ W sobre 72 matrices. Los tensores nativos de expertos no se modificaron. Los cambios se calcularon en FP32, se redondearon a BF16 y despues se ejecuto la cuantizacion mejorada de oMLX, que solicito 128 secuencias de calibracion de 512 tokens con group size 64. oMLX registro datos de importancia para 265 proyecciones y uso su redondeo por defecto para 7 sin estadisticas de entrada registradas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables: `low`, `high` (por defecto) y `max`.
- Modo de respuesta directa sin canal de razonamiento separado mediante `direct_answer: true` en `chat_template_kwargs`, o `enable_thinking: false` si se omite `reasoning_effort`.
- Entrada de imagen y texto (pipeline `image-text-to-text`), gracias al codificador de vision incluido.
- Soporte de tool calling y function calling, con la restriccion de usar un nivel de esfuerzo nativo para las llamadas a herramientas.
- Capacidades de agente y razonamiento multi-paso, aunque el autor advierte que el modo directo puede reducir la precision en tareas complejas.
- Prediccion multi-token (Lightning MTP) incluida en el checkpoint.
- Capacidades multilingues: no disponible.
- La edicion abliterated reduce los rechazos, pero no garantiza cero rechazos.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse en oMLX con niveles de esfuerzo ajustables y una ventana de contexto corta para tareas de chat general, aprovechando la cuantizacion de 3 bits para caber en memoria unificada de 128 GB.
- Analisis de imagenes con descripcion y preguntas: el codificador de vision incluido permite procesar entradas de imagen y texto en un mismo flujo conversacional, util para prototipos de inspeccion visual o extraccion de informacion de capturas.
- Automatizacion de agentes con tool calling: el soporte de function calling y razonamiento multi-paso permite integrar el modelo en flujos que consultan APIs o ejecutan herramientas, con la advertencia de requerir aprobacion humana antes de acciones consecuentes.
- Investigacion sobre alineacion y rechazos: la version abliterated sirve para estudiar el comportamiento de modelos sin las capas de rechazo, comparando tasas de rechazo y errores confiados frente al modelo base.
- Despliegue con streaming de expertos desde SSD: el lanzador `nemo_ssd.py` permite mantener hasta 128 de 512 expertos por capa en memoria y leer los fallos de cache desde los shards locales, util para reducir el conjunto de trabajo en equipos con memoria limitada.
- Evaluacion de cuantizacion mixta MLX: el checkpoint y sus informes de calibracion (`oq_imatrix_report.json`, `build.json`, `SHA256SUMS`) permiten reproducir y auditar el proceso de cuantizacion oQ3e sobre un MoE de gran tamano.
- Generacion de codigo y matematicas basicas: las pruebas de humo del autor (17 × 23 = 391 y capital de Espana = Madrid) confirman generacion basica, aunque no se han publicado benchmarks que respalden un uso intensivo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los numeros de evaluacion de los autores originales no son transferibles a esta cuantizacion, y que vision, tool use, contextos largos y tasas de rechazo no se han evaluado. Las unicas pruebas registradas son dos smoke tests de generacion voraz con esfuerzo bajo: 391 para 17 × 23 y Madrid para la capital de Espana.

## Requisitos de hardware

- VRAM/memoria unificada: 49,98 GB (46,55 GiB) de pesos, mas memoria adicional para el runtime, cache de contexto y entradas de imagen. En una pasada corta solo texto en Apple M5 Max, el autor midio 44,83 GB de asignaciones MLX activas con expertos residentes y 15,24 GB con streaming (`NEMO_RESIDENT=0.25`), excluyendo el codificador de vision, el drafter y las caches de contexto largo.
- GPU recomendadas: Apple Silicon con al menos 128 GB de memoria unificada (probado en Apple M5 Max con 128 GB). No hay datos de ejecucion en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales por el tamano de los pesos; el streaming de expertos reduce el conjunto de trabajo pero no el almacenamiento necesario en SSD.
- Opciones de despliegue: oMLX (revision probada ac72c2f80a), con lanzador opcional `nemo_ssd.py` para streaming de expertos; el checkpoint es MLX y no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El streaming de expertos intercambia velocidad por un conjunto de trabajo menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ3e-mtp | 95B totales / 7B activos (no verificado) | no disponible | MLX safetensors, 3-bit mixto | mistral-5-ecosystem-open-weight-license | Hugging Face, 23 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (no verificado) | no disponible | BF16 original | licencia de Mistral | Hugging Face (modelo base) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos (no verificado) | no disponible | BF16/FP8 | licencia de Mistral | Hugging Face (fuente de la base abliterated) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion abliterated puede reducir los rechazos, pero tambien aumentar los errores confiados y producir respuestas inseguras; no garantiza cero rechazos.
- Riesgo de alucinacion: no se han evaluado tasas de alucinacion ni de rechazo en esta cuantizacion.
- El modo de respuesta directa (`direct_answer: true`) puede reducir la precision en tareas complejas y no garantiza que el modelo deje de generar texto de razonamiento.
- No se han evaluado vision, tool use ni contextos largos en este build; los resultados de los autores originales no son transferibles.
- La cuantizacion de 3 bits mixta puede degradar la calidad frente al BF16 original; no hay benchmarks que cuantifiquen la perdida.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License, con terminos comerciales en la seccion 2 que deben revisarse antes de uso comercial.
- Requiere revisar el contenido generado antes de usarlo y aprobacion humana antes de que un agente ejecute acciones consecuentes.
- El streaming de expertos depende de una revision concreta de oMLX (ac72c2f80a) y de una instalacion de Python; el lanzador es opcional.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Base abliterated de OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/541ca7db5c66d9a4576f6f4afaf0ed1a1a5997c7
- oMLX (revision probada): https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Licencia: LICENSE.md en el repositorio del modelo
- Informe de calibracion: oq_imatrix_report.json en el repositorio del modelo
- Detalles de build: build.json en el repositorio del modelo
- Sumas de verificacion: SHA256SUMS en el repositorio del modelo
- Plantilla original: templates/original.jinja en el repositorio del modelo
- Lanzador de streaming: code/nemo_ssd.py en el repositorio del modelo
