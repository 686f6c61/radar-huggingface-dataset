# asuka812378/bilingual-e5-small-zh-en

## Resumen

`bilingual-e5-small-zh-en` es un modelo de extraccion de caracteristicas (embeddings de texto) entrenado y publicado por el usuario asuka812378, derivado del checkpoint multilingue `intfloat/multilingual-e5-small`. Esta especializado en alineacion bilingue y cruzada entre chino e ingles, con soporte adicional de tokens de programacion y codigo, y se distribuye en ONNX cuantizado a INT8 listo para su uso con Transformers.js y ONNX Runtime. La arquitectura es BERT (encoder transformer) con pooling por media y normalizacion L2, y una dimension de salida de 384.

El principal aporte del modelo es la reduccion del vocabulario: parte de los 250.037 tokens del modelo base multilingue y lo poda a 35.008 tokens que cubren chino, ingles y codigo, lo que reduce el ONNX INT8 de 113 MB a 35,53 MB sin unknkows en texto tecnico y de chat bilingue. Ademas, el autor elimina la necesidad de los prefijos `query:` y `passage:` propios de la familia E5, simplificando la integracion en pipelines de recuperacion (RAG) y busqueda hibrida vectorial mas FTS5.

Es relevante ahora porque propone un equilibrio poco habitual: un embedding semantico de 384 dimensiones, de 35,5 MB, que puede ejecutarse en CPU local con latencias del orden de 2,7 ms por consulta y 4,9 ms por pasaje, con un rendimiento reportado en chino e ingles, y muy superior en alineacion cruzada chino-ingles, comparable a modelos decenas de veces mas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, modelo base intfloat/multilingual-e5-small) |
| Parametros totales | No disponible en la informacion proporcionada; el checkpoint de intfloat/multilingual-e5-small tiene alrededor de 118 M de parametros, segun la familia E5-Small (dato no confirmado en la ficha del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el autor menciona `max_length=384` en la fase de fine-tuning incremental con negativos duros |
| Tipos de cuantizacion | ONNX INT8 (dtype `q8` en Transformers.js); el modelo base admite ademas cuantizaciones estandar ONNX, no detalladas por el autor |
| Idiomas soportados | Chino (zh) e ingles (en), con alineacion cruzada chino-ingles; tokens de programacion/codigo incluidos |
| Licencia | MIT |
| Formato de pesos | ONNX (cuantizado INT8); tags de transformers.js y onnx |
| Dimension del embedding | 384 |
| Pooling | Media (`mean`) con normalizacion L2 (`normalize: true`) |
| Prefijos query/passage | Ninguno (`""`) |
| Tamano del repositorio | 0,0 GB en el momento de la consulta; el autor indica 35,53 MB para el ONNX INT8 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT heredado de `intfloat/multilingual-e5-small`, con un vocabulario reducido y entrenado mediante destilacion en dos fases con el objetivo de producir embeddings de 384 dimensiones optimizados para recuperacion y reranking bilingue.

La primera fase coniste en destilar desde `BAAI/bge-m3` sobre aproximadamente 71.000 ejemplos equilibrados: chino (CMRC2018 y DuRetrieval), ingles (Natural Questions y StackExchange) y pares paralelos chino-ingles de OPUS-100. La segunda fase aplica fine-tuning incremental con negativos duros (`max_length=384`) empleando negativos de reranking de C-MTEB y distractores del mismo pasaje de CMRC, con dos profesores desacoplados: `BAAI/bge-m3` para la escala coseno unificada y `BAAI/bge-large-zh-v1.5` para la divergencia KL de ranking en chino.

La innovacion practica mas destacable es la poda de vocabulario: de 250.037 tokens multilingues a 35.008 tokens de chino, ingles y programacion, lo que reduce el tamano del modelo cuantizado de 113 MB a 35,53 MB con cero tokens desconocidos en texto tecnico y de chat bilingue, facilitando la carga en navegador o en CPU.

## Capacidades

- Extraccion de embeddings de texto de 384 dimensiones para busqueda semantica y recuperacion.
- Alineacion bilingue chino-ingles y recuperacion cruzada entre ambos idiomas.
- Manejo de texto tecnico, de programacion y de chat bilingue con vocabulario podado especifico para codigo.
- Uso directo con `@huggingface/transformers` (Transformers.js) y ONNX Runtime, con dtype `q8`.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Sin necesidad de prefijos `query:` / `passage:`, lo que simplifica el uso directo en recuperacion.
- Inferencia en CPU local con carga en frio rapida y bajas latencias por consulta y por pasaje.

## Casos de uso

- Recuperacion hibrida en busqueda documental: combinar la similitud vectorial del modelo con FTS5 y el umbral recomendado de 0,48 para recuperar pasajes relevantes en corpus mixtos chino-ingles.
- RAG bilingue en soporte tecnico: indexar documentacion, incidencias y StackExchange en chino e ingles y responder consultas en cualquiera de los dos idiomas gracias a la alineacion cruzada.
- Clasificacion y deduplicacion de tickets: generar embeddings de incidencias y agrupar o deduplicar tickets por similitud coseno, con inferencia en CPU.
- Motor de busqueda semantica en navegador o en el borde: ejecutar Transformers.js con ONNX INT8 en el cliente, sin servidor, por el tamano de 35,5 MB y la carga en frio de ~264 ms.
- Deteccion de similitud entre codigo y documentacion: aprovechar los tokens de programacion incluidos para vincular fragmentos de codigo con descripciones o preguntas tecnicas.
- Reranking de resultados: dado un pequeno conjunto de candidatos, recalcular la similitud coseno con embeddings normalizados y reordenar resultados antes de alimentar un LLM.
- Filtrado de contenidos en pipelines de chat: medir la similitud con umbrales ajustados (minSimilarity ~0,48) para descartar o enrutar consultas en sistemas hibridos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card del modelo y comparados con `bge-small-zh-v1.5` (22,9 MB) y `jina-v2-base-zh` (154 MB):

| Benchmark | bge-small-zh-v1.5 | jina-v2-base-zh | bilingual-e5-small-zh-en |
|---|---:|---:|---:|
| MRR offline ZH / EN / Cross | 0,636 / 0,734 / 0,674 | 0,597 / 0,931 / 1,000 | 0,584 / 0,950 / 0,950 |
| CLongEval LCvMem (N=20, ZH) | 20/20 (cache hit 83,9 %) | No disponible | 20/20 (cache hit 85,38 %, -5,1 % tokens) |
| Chat largo bilingue/cruzado (N=8) | 4/8 (50,0 %) | No disponible | 7/8 (87,5 %, -44,3 % de coste por consulta resuelta) |

Rendimiento en CPU de escritorio reportado por el autor: ~264 ms de carga en frio, ~2,7 ms por consulta y ~4,9 ms por pasaje.

## Requisitos de hardware

- El modelo en ONNX INT8 ocupa 35,53 MB; la VRAM o RAM necesaria para inferencia es del orden de decenas de megabytes a centenas segun el framework y el batch, no especificada por el autor.
- Disenado para CPU: el autor reporta ~264 ms de carga en frio, ~2,7 ms por consulta y ~4,9 ms por pasaje en CPU de escritorio.
- Cabe ampliamente en GPU de consumo (GTX/RTX), en Apple Silicon y en navegadores mediante Transformers.js.
- Opciones de despliegue: `@huggingface/transformers` (Transformers.js) con `dtype: 'q8'`, ONNX Runtime, Text Embeddings Inference (TEI) y endpoints compatibles, segun los tags del repositorio.
- Latencia y throughput exactos en GPU no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Dimensiones | MRR offline ZH / EN / Cross | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bilingual-e5-small-zh-en | 35,5 MB (ONNX INT8) | 384 | 0,584 / 0,950 / 0,950 | MIT | Hugging Face |
| bge-small-zh-v1.5 | 22,9 MB | No disponible | 0,636 / 0,734 / 0,674 | No disponible | Hugging Face |
| jina-v2-base-zh | 154 MB | No disponible | 0,597 / 0,931 / 1,000 | No disponible | Hugging Face |
| intfloat/multilingual-e5-small (base) | No disponible | 384 | No disponible | No disponible (MIT segun la familia E5) | Hugging Face |

El modelo destaca en EN (0,950 frente a 0,734 de bge-small-zh-v1.5) y Cross (0,950 frente a 0,674), mientras que bge-small-zh-v1.5 mantiene ventaja en ZH (0,636 frente a 0,584). Frente a jina-v2-base-zh (154 MB), obtiene resultados cercanos con un tamano aproximadamente cuatro veces menor.

## Limitaciones y advertencias

- El modelo solo esta especializado en chino e ingles; el vocabulario podado a 35.008 tokens puede degradar la cobertura de otros idiomas respecto al modelo base multilingue.
- Vocabulario reducido a proposito: textos con caracteres fuera de chino, ingles y codigo pueden requerir mapeos a tokens desconocidos.
- Metricas reportadas por el autor, con conjuntos y configuraciones propias (por ejemplo, CLongEval y chat largo con N=8 y N=20); no hay validacion independiente ni resultados en benchmarks estandar como MMLU o C-MTEB completos.
- El modelo es un encoder de embeddings; no genera texto, no ejecuta tool calling ni soporta razonamiento multi-paso. Cualquier uso de agentes debe apoyarse en un LLM adicional.
- El umbral `minSimilarity` de 0,48 esta recomendado para busqueda hibrida con FTS5 y puede requerir recalibracion en otros dominios.
- No se ha publicado informacion sobre sesgos del corpus de entrenamiento ni sobre robustez ante texto adversarial.
- Repositorio reciente y sin traccion (0 descargas y 0 likes en el momento de la consulta); falta evaluacion de la comunidad y soporte mantenido.
- Licencia MIT, por lo que el uso comercial esta permitido siempre que se conserve el aviso de copyright y la licencia; las condiciones del modelo base y de los datos de entrenamiento (OPUS-100, CMRC2018, Natural Questions, StackExchange) deben revisarse al margen de la licencia MIT.

## Enlaces

- Hugging Face: https://huggingface.co/asuka812378/bilingual-e5-small-zh-en
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor de destilacion (BEIR/bge-m3): https://huggingface.co/BAAI/bge-m3
- Profesor de ranking en chino: https://huggingface.co/BAAI/bge-large-zh-v1.5
- Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
