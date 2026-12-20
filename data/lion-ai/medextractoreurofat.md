# lion-ai/MedExtractorEuroFat

## Resumen

MedExtractorEuroFat es un modelo de extraccion de informacion estructurada (span extraction y NER zero-shot) desarrollado por lion-ai, construido a partir del encoder de texto de google/gemma-4-E2B-it con una cabeza de extraccion adicional. Su tarea consiste en recibir un texto clinico o biomedico y una lista de campos definidos por el usuario (nombre, tipo y descripcion) y devolver, en un unico forward pass, el span exacto del texto que corresponde a cada campo o `null` si no aparece. Los campos de tipo lista devuelven todos los spans coincidentes.

El modelo esta orientado especificamente a lenguas europeas: cubre polaco, ingles, aleman, frances, italiano, espanol, portugues, catalan, neerlandes, checo, sueco, rumano, ucraniano, ruso y turco. Segun la model card, alcanza 64,8 F1 de media en 15 corpus biomedicos zero-shot no vistos en entrenamiento y 67,6 F1 en 20 benchmarks clinicos y de NER europeos retenidos, con un rendimiento especialmente fuerte en polaco (81,8 F1 en notas clinicas open-schema). Su relevancia actual radica en que ofrece extraccion zero-shot de esquema abierto con licencia Apache 2.0, entrenado solo con datos abiertos con licencia comercial, y con un throughput declarado de 88 notas clinicas por segundo en una GPU.

La arquitectura es un encoder bidireccional derivado de Gemma 4 E2B con 1,9B parametros activos por token y 4,6B almacenados (incluyendo 2,8B en tablas de embeddings), mas una cabeza de routing de 5,2M parametros. Soporta hasta 8.192 tokens de contexto y 32 campos por pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional derivado de Gemma 4 E2B (text encoder con mascara de atencion bidireccional) mas cabeza de extraccion |
| Parametros totales | 4,6B almacenados (2,8B en tablas de embeddings) |
| Parametros activos | 1,9B por token (+ 5,2M de cabeza de routing) |
| Longitud de contexto | Hasta 8.192 tokens por pasada (textos mas largos se truncan) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16 en CUDA/MPS y float32 en CPU) |
| Idiomas soportados | pl, en, de, fr, it, es, pt, ca, nl, cs, sv, ro, uk, ru, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder de texto de google/gemma-4-E2B-it, al que se aplica una mascara de atencion bidireccional, y le anade una cabeza de extraccion con 5,2M de parametros que enruta cada campo solicitado hacia los spans del texto. El resultado es un modelo de span extraction que, en una sola pasada, resuelve todos los campos definidos por el usuario simultaneamente. Los tipos de campo soportados son `text`, `number`, `date`, `duration` y `list[...]`. Las descripciones de los campos pueden escribirse en cualquier lengua europea e incluir convenciones de span (por ejemplo, "mencion mas externa y larga" o "solo el valor").

El entrenamiento se realizo exclusivamente con datos abiertos con licencia comercial y notas sinteticas, sin registros reales de pacientes. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Se mencionan dos umbrales configurables en inferencia: `null_threshold` (por defecto 0,3) y `list_threshold` (por defecto 0,7), ajustables segun la tarea; para NER con etiquetas simples se recomienda `list_threshold=0.3`. La API `extract` admite listas de documentos y sub-batching automatico por presupuesto de tokens (`max_batch_tokens=16384`).

## Capacidades

- Extraccion zero-shot de campos definidos por el usuario sobre texto clinico y biomedico, con devolucion de spans exactos o `null`.
- Soporte de campos de tipo `text`, `number`, `date`, `duration` y `list[...]`, con multiples spans por campo en los tipos lista.
- NER biomedico zero-shot con esquema abierto.
- Extraccion multilingue con descripciones de campo en cualquier lengua europea, independientemente del idioma del documento (por ejemplo, campos en polaco sobre notas en ingles).
- Extraccion sobre documentos largos: hasta 8.192 tokens y 32 campos por pasada.
- Salida con offsets de caracteres, score y probabilidad de `null` mediante `with_spans=True`.
- Procesamiento por lotes con sub-batching automatico por presupuesto de tokens.
- No dispone de generacion de texto libre, razonamiento conversacional, tool calling ni capacidades de vision o audio; es un modelo exclusivamente extractivo.

## Casos de uso

- Extraccion estructurada de notas clinicas: el modelo recibe una nota hospitalaria y un esquema de campos (edad, fecha de ingreso, medicacion activa, alergias) y devuelve los spans exactos en una sola pasada, con hasta 8.192 tokens de contexto para notas largas.
- Codificacion de historiales para investigacion: conversion de texto clinico en variables estructuradas (diagnosticos, dosis, duraciones) para construir cohortes y datasets analiticos sin anotacion manual.
- NER biomedico zero-shot: extraccion de entidades (farmacos, enfermedades, proteinas) sin entrenamiento especifico, util cuando no existe un dataset etiquetado para el dominio o el idioma.
- Procesamiento multilingue en hospitales europeos: un mismo esquema de campos en polaco puede aplicarse a notas en ingles o aleman, lo que simplifica pipelines que cubren varias lenguas con un solo modelo.
- De-identificacion y revision de datos clinicos: extraccion de campos sensibles (fechas, nombres, identificadores) para su posterior enmascarado en pipelines de anonimizacion.
- Enriquecimiento de literatura biomedica: extraccion de relaciones y entidades (gen, farmaco, dosis, patologia) de articulos cientificos en varios idiomas europeos.
- Prellenado de formularios clinicos: generacion de borradores de formularios a partir de texto libre, con salida `null` explicita para los campos no mencionados, lo que reduce falsos rellenos.
- Evaluacion y control de calidad de registros: comparacion de campos extraidos frente a valores de referencia para detectar inconsistencias en historiales.

## Benchmarks y rendimiento

| Benchmark | MedExtractorEuroFat | Gemma 4 31B (prompted) | MedExtractor Liquid | GLiNER (mejor) |
|---|---|---|---|---|
| NER biomedico zero-shot, media en 15 corpus no vistos | 64,8 F1 | 64,0 F1 | 63,8 F1 | Mas de 11 puntos por debajo |
| Media en 20 benchmarks clinicos y NER europeos retenidos | 67,6 F1 | No disponible | 38,9 F1 | No disponible |
| Notas clinicas polacas open-schema | 81,8 F1 | No disponible | 40,7 F1 | No disponible |
| Campos en polaco sobre notas en ingles | 78,0 F1 | No disponible | 20,0 F1 | No disponible |

Desglose por idioma en los 20 benchmarks europeos retenidos: DE 73,3; FR 71,4; PT 69,0; CA 68,8; IT 65,8; PL 65,3; ES 55,9.

Otros datos declarados en la model card: 94,9% de precision de span exacto y 0,0% de falsos rellenos en notas clinicas fuera de distribucion. Throughput de 88 notas clinicas por segundo en una GPU, 2,2 veces GLiNER2-large y 9,5 veces Gemma 4 31B servido con vLLM en la misma tarjeta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repositorio pesa 9,3 GB en safetensors; con bfloat16 el modelo almacenado (4,6B parametros) requiere del orden de 9 GB de VRAM, mas overhead de activaciones y la cabeza de extraccion.
- GPU recomendadas: no se especifican modelos concretos en la model card. El ejemplo de uso emplea CUDA con `dtype=torch.bfloat16` y tambien soporta Apple Silicon (MPS).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; con 4,6B parametros almacenados y bfloat16, las tarjetas de 16 GB o mas serian las candidatas razonables, pero no hay dato oficial.
- Opciones de despliegue: la model card solo documenta transformers (requiere `transformers >= 5.0` con soporte de Gemma 4 y `trust_remote_code=True`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 88 notas clinicas por segundo en una GPU (tarjeta no especificada); 2,2 veces GLiNER2-large y 9,5 veces Gemma 4 31B con vLLM en la misma tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedExtractorEuroFat | 4,6B almacenados / 1,9B activos | 8.192 tokens, 32 campos | 64,8 F1 zero-shot biomedico; 67,6 F1 europeo | Apache 2.0 | Hugging Face (lion-ai) |
| MedExtractor Liquid | No disponible | No disponible | 63,8 F1 zero-shot biomedico; 38,9 F1 europeo | No disponible | No disponible |
| Gemma 4 31B (prompted) | 31B | No disponible | 64,0 F1 zero-shot biomedico | No disponible | Hugging Face (google) |
| GLiNER (familia) | No disponible | No disponible | Mas de 11 puntos por debajo en zero-shot biomedico | No disponible | No disponible |
| GLiNER2-large | No disponible | No disponible | 2,2 veces mas lento que MedExtractorEuroFat | No disponible | No disponible |

## Limitaciones y advertencias

- No es un dispositivo medico: entrenado y evaluado solo con datasets publicos y notas sinteticas, nunca con registros reales de pacientes. La model card exige verificar cada salida antes de usarla en atencion sanitaria.
- Riesgo de alucinacion: aunque declara 0,0% de falsos rellenos en notas fuera de distribucion, la extraccion puede fallar en dominios, lenguas o formatos no representados; conviene revisar los spans devueltos y usar `with_spans=True` para auditar scores y `p_null`.
- Limitacion de contexto: los textos de mas de 8.192 tokens se truncan; los campos por encima de 32 por pasada no se procesan.
- Cobertura linguistica desigual: el rendimiento varia notablemente por idioma (DE 73,3 frente a ES 55,9 en los benchmarks europeos retenidos), por lo que el espanol queda por debajo de la media.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de google/gemma-4-E2B-it, cuyos terminos deben verificarse por separado.
- Dependencia tecnica: requiere `transformers >= 5.0` con soporte de Gemma 4 y `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor.
- No apto para generacion, razonamiento conversacional ni tareas fuera de la extraccion de spans.
- El recuento de parametros de la ficha de Hugging Face figura sin verificar; el tamano del repo (9,3 GB) no debe usarse para inferir VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lion-ai/MedExtractorEuroFat
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Imagen de ejemplo (tema claro): https://huggingface.co/lion-ai/MedExtractorEuroFat/resolve/main/assets/example_light.png
- Imagen de ejemplo (tema oscuro): https://huggingface.co/lion-ai/MedExtractorEuroFat/resolve/main/assets/example_dark.png
