# hf-index-slots/export-for-browser-garden-r7d980192

## Resumen

`export-for-browser-garden-r7d980192` es una exportación a ONNX del modelo `hf-index-slots/fx-export-for-browser-garden`, un ajuste fino de `intfloat/multilingual-e5-small` orientado a la extracción de características (embeddings) para notas de jardinería. Lo publica la cuenta `hf-index-slots` y está pensado específicamente para ejecutarse en el navegador mediante `@huggingface/transformers` (transformers.js).

Se trata de un modelo BERT pequeño (la familia multilingual-e5-small), por lo que su relevancia práctica no está en la generación de texto sino en la recuperación semántica ligera: búsqueda de notas, preguntas frecuentes o documentación en cliente, sin enviar datos a un servidor. El formato exportado mezcla cuantización int8 en la tabla de embeddings y fp16 en los pesos del transformer, con una descarga de unos 158 MB para una llamada de pipeline completa.

La ventana de contexto, el número exacto de parámetros y los idiomas soportados no aparecen en la información proporcionada, más allá de la referencia al modelo base `intfloat/multilingual-e5-small`, cuyo nombre sugiere capacidades multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (modelo base: intfloat/multilingual-e5-small) |
| Parametros totales | No disponible (heredados del modelo base; tamano del repo: 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX con tabla de embeddings int8 por fila, pesos del transformer en fp16 y resto en fp32 |
| Idiomas soportados | No disponible en la model card (modelo base multilingual-e5-small) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); descarga total de ~158 MB para la pipeline `feature-extraction` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer clásico de la familia BERT, derivado de `intfloat/multilingual-e5-small` y ajustado posteriormente por el autor (el export procede de `hf-index-slots/fx-export-for-browser-garden`). No hay información en la model card sobre el dataset de ajuste fino, el número de tokens utilizados ni si hubo etapas de RLHF o DPO; por el pipeline declarado (`feature-extraction`) y las instrucciones de prefijado, se trata de un modelo de embeddings entrenado como el resto de la familia e5: prefijos `query: ` para preguntas y `passage: ` para notas.

La innovación técnica destacable está en la exportación a ONNX: la tabla de embeddings de palabras se guarda como int8 por fila y se desguantiza con `gather` más una escala, mientras que los pesos del transformer se exportan en fp16 y el resto en fp32. Según la model card, los vectores resultantes coinciden con el modelo PyTorch fp32 original con un coseno >= 0,99998 por texto, lo que demuestra que la cuantización introduce una degradación prácticamente nula para extracción de embeddings.

## Capacidades

- Extracción de features (embeddings) para textos: es el único pipeline declarado (`feature-extraction`).
- Generación de representaciones vectoriales para búsqueda semántica y recuperación.
- Prefijado específico de e5: `query: ` para consultas y `passage: ` para documentos/notas.
- Compatible con `@huggingface/transformers` (transformers.js) para ejecución en navegador.
- Pooling opcional con `mean` y normalización L2 en la llamada de pipeline.
- Ajuste fino orientado a un dominio concreto: notas de jardinería (`garden-notes`).
- No se indica soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en una web de jardinería: el modelo permite responder a preguntas del visitante (`query: when to prune lavender`) calculando el embedding de la consulta y comparándolo contra los embeddings de las notas (`passage: ...`), todo en el navegador.
- Asistente local en documentación técnica: un blog puede embeber sus propios artículos al construirse y resolver búsquedas sin red usando el export ONNX de ~158 MB.
- Recuperación dentro de aplicaciones de notas personales: los usuarios pueden indexar sus propias notas (PWA, apps de notas) y hacer búsqueda semántica offline porque el modelo corre en cliente.
- Clasificación y agrupación de textos: los embeddings generados pueden alimentar un clasificador ligero (kNN, regresión logística) o un clustering de notas por temas.
- Detección de duplicados o notas relacionadas en un corpus existente: comparando similitud coseno entre embeddings de `passage:` se localizan entradas casi idénticas o enlazables.
- Recomendación de contenido en páginas estáticas: dentro de un sitio estático se puede calcular la similitud entre la consulta del lector y una lista de artículos preembebidos sin backend.
- Filtrado y moderación ligera de comentarios: embeddings de texto permiten detectar consultas fuera de dominio o duplicados antes de enviarlas a un servicio más pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pequeña; el modelo base es un BERT pequeño (repo de 0,2 GB) y el export descarga ~158 MB, por lo que cabe en GPU consumer con amplio margen (inferencia típica < 1 GB).
- GPU recomendadas: cualquiera con soporte ONNX Runtime (RTX 3060, RTX 4090, A10, A100, H100), aunque el modelo está pensado para CPU y navegador.
- Ejecución en consumer GPU y en navegador: sí; es su caso de uso principal mediante `@huggingface/transformers` (web) y ONNX Runtime.
- Opciones de despliegue: `@huggingface/transformers` (transformers.js) en navegador o Node; ONNX Runtime nativo; no se mencionan vLLM, Ollama ni TGI (no están orientados a feature-extraction de este tamaño).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disposición | Notas |
|---|---|---|---|---|---|
| export-for-browser-garden-r7d980192 | No disponible (base multilingual-e5-small) | No disponible | MIT | Hugging Face, ONNX para navegador | Ajuste de dominio a notas de jardinería |
| intfloat/multilingual-e5-small (base) | No disponible en la información | No disponible | No disponible | Hugging Face | Modelo base; generalista multilingüe |
| hf-index-slots/fx-export-for-browser-garden | No disponible | No disponible | No disponible | Hugging Face | Versión origen del export (PyTorch) |

La única comparación documentada es con su propio modelo base y con el modelo del que procede el export; no hay datos de rendimiento para contrastar con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un ajuste de dominio sobre un modelo generalista puede heredar sesgos del base.
- Riesgo de alucinación: no aplica de forma directa porque no genera texto, pero la calidad de recuperación depende de la calidad de los embeddings y del prefijado correcto (`query:` / `passage:`).
- Idiomas: no se especifican; la familia e5 es multilingüe, pero el ajuste está orientado a notas de jardinería y probablemente en un único idioma.
- Restricciones de licencia: MIT, lo que permite uso comercial, copia y modificación sin restricciones relevantes más allá de conservar el aviso de copyright.
- Producción: la cuantización int8/fp16 introduce una desviación mínima (coseno >= 0,99998 por texto según la card), pero conviene verificar en el propio corpus; no hay benchmarks ni mediciones de latencia.
- La model card no indica longitud de contexto ni tamaño de parámetros; cualquier decisión de despliegue deberá verificarse contra el modelo base `intfloat/multilingual-e5-small`.

## Enlaces

- [Hugging Face: hf-index-slots/export-for-browser-garden-r7d980192](https://huggingface.co/hf-index-slots/export-for-browser-garden-r7d980192)
- Modelo base: [intfloat/multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small)
- Librería cliente: `@huggingface/transformers` (transformers.js)
