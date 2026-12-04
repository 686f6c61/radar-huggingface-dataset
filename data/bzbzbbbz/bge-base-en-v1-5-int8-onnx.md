# bzbzbbbz/bge-base-en-v1.5-int8-onnx

## Resumen

bzbzbbbz/bge-base-en-v1.5-int8-onnx es una exportacion a ONNX del modelo de embeddings de frases BAAI/bge-base-en-v1.5, cuantizada dinamicamente a int8 en las operaciones MatMul y Gather mediante onnxruntime. No se trata de un modelo nuevo ni de un reentrenamiento: es un artefacto de despliegue que conserva los pesos y el comportamiento del modelo original de BAAI (Beijing Academy of Artificial Intelligence) en un formato optimizado para inferencia en CPU.

El modelo subyacente, BGE base en su version 1.5, es un encoder transformer de tipo BERT con aproximadamente 110 millones de parametros, disenado para generar embeddings densos de frases y pasajes en ingles. Su proposito es alimentar sistemas de recuperacion de informacion: busqueda semantica, RAG (retrieval-augmented generation), deduplicacion y clustering de documentos, entre otros. La variante int8 ONNX reduce el peso del repositorio a unos 0,1 GB y permite ejecucion en CPU con un consumo de memoria del orden de 300 MB, segun la model card.

La relevancia de esta ficha es practica: ofrece a desarrolladores una via de despliegue ligera del conocido modelo BGE sin necesidad de GPU ni de framework de PyTorch en produccion. Conviene senalar que el repositorio tiene cero descargas y cero likes en el momento de la consulta, no declara pipeline ni idiomas en los metadatos, y su creador es un usuario individual, no el equipo de BAAI, por lo que debe tratarse como una conversion de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (modelo de embeddings de frases) |
| Parametros totales | no disponible (el modelo base BGE base tiene aproximadamente 110 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BGE admite hasta 512 tokens) |
| Tipos de cuantizacion | int8 dinamica (MatMul + Gather) via onnxruntime |
| Idiomas soportados | no disponible en los metadatos; el modelo base esta orientado a ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (int8) |
| Tamano del repositorio | 0,1 GB (aproximadamente 110 MB segun la model card) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base BAAI/bge-base-en-v1.5, un encoder transformer de la familia BERT con alrededor de 110 millones de parametros, entrenado por BAAI para producir embeddings de frases y pasajes. La model card de esta conversion no aporta detalles sobre el entrenamiento original: no indica numero de tokens, composicion del dataset ni si hubo etapas de contraste o ajuste fino con datos sinteticos. Esa informacion corresponderia a la model card del modelo base, no a este repositorio.

La innovacion tecnica de este artefacto es exclusivamente de despliegue: exportacion a ONNX y cuantizacion dinamica a int8 de las operaciones MatMul y Gather con onnxruntime. La cuantizacion dinamica calcula los rangos de escala en tiempo de ejecucion, lo que simplifica la conversion y suele mantener una calidad cercana al modelo en fp32 en tareas de embeddings. La model card indica que debe usarse el vector [CLS] L2-normalizado y que las consultas deben ir prefijadas con la cadena "Represent this sentence for searching relevant passages: ", convencion habitual en la familia BGE para busqueda asimetrica consulta-pasaje.

## Capacidades

- Generacion de embeddings densos de frases y pasajes en ingles para busqueda semantica y recuperacion.
- Similitud semantica entre textos mediante producto escalar o coseno de vectores normalizados.
- Recuperacion asimetrica consulta-pasaje usando el prefijo de consulta indicado en la model card.
- Clustering y deduplicacion de documentos a partir de representaciones vectoriales.
- Clasificacion y filtrado por similitud (por ejemplo, umbrales de relevancia en pipelines RAG).
- Inferencia en CPU sin GPU, gracias al formato ONNX int8.
- No soporta tool calling, agentes, vision ni audio: es un encoder de embeddings, no un modelo generativo.
- Capacidades multilingues: no disponibles; el modelo base esta orientado al ingles.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar los pasajes con este modelo y consultar con el prefijo de busqueda para recuperar fragmentos relevantes; el bajo consumo en CPU permite desplegarlo junto al servicio de busqueda sin GPU dedicada.
- RAG sobre corpus en ingles: generar embeddings de los chunks de una base de conocimiento y recuperar los mas cercanos a la pregunta del usuario antes de pasarlos a un LLM generativo; la cuantizacion int8 reduce costes de infraestructura.
- Deduplicacion de registros: calcular embeddings de titulos o descripciones y agrupar por similitud coseno para eliminar duplicados en bases de datos o catalogos.
- Clasificacion zero-shot ligera: comparar el embedding de un texto con embeddings de etiquetas o prototipos y asignar la categoria mas cercana, util para triaje de tickets o moderacion basica.
- Motor de recomendacion de contenidos: representar articulos o productos y recomendar elementos cercanos en el espacio vectorial a partir del historial del usuario.
- Despliegue en entornos sin GPU: servir el modelo con onnxruntime en contenedores pequenos (del orden de 300 MB de RAM segun la model card), por ejemplo en funciones serverless o dispositivos de borde.
- Filtrado previo en pipelines de agentes: descartar documentos irrelevantes antes de invocar un modelo generativo, reduciendo tokens y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas de recuperacion (MTEB, BEIR) ni comparaciones con el modelo en fp32, por lo que no es posible cuantificar la perdida de calidad introducida por la cuantizacion int8.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU. La model card indica un uso de memoria del orden de 300 MB de RAM.
- GPU recomendadas: no disponibles; al ser ONNX int8, puede ejecutarse tambien con onnxruntime en GPU, pero no se documentan requisitos.
- GPU de consumo: el modelo cabe sobradamente en cualquier GPU de consumo, aunque su ventaja es funcionar sin ella.
- Despliegue: onnxruntime (CPU o GPU), servidores de embeddings compatibles con ONNX y contenedores ligeros. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bzbzbbbz/bge-base-en-v1.5-int8-onnx | aproximadamente 110 M (modelo base) | no disponible (base: 512 tokens) | ONNX int8 | MIT | Hugging Face, 0 descargas |
| BAAI/bge-base-en-v1.5 | aproximadamente 110 M | 512 tokens | safetensors/PyTorch | MIT | Hugging Face, modelo oficial |
| BAAI/bge-small-en-v1.5 | no disponible en esta ficha | 512 tokens | safetensors/PyTorch | MIT | Hugging Face, modelo oficial |

La comparacion relevante es con el modelo base oficial: misma arquitectura y licencia, pero en precision completa y formato PyTorch. Esta conversion anade portabilidad a ONNX y menor huella de memoria a cambio de una perdida de calidad no documentada. La variante small del mismo autor ofrece un punto intermedio de coste si el rendimiento de recuperacion no es critico.

## Limitaciones y advertencias

- Conversion de terceros: el repositorio pertenece a un usuario individual, no a BAAI; no hay garantia de mantenimiento ni de equivalencia exacta con el modelo oficial.
- Sin validacion publicada: cero descargas y cero likes; no se han publicado evaluaciones de la perdida de calidad por la cuantizacion int8.
- Idioma: el modelo base esta orientado al ingles; no se declaran idiomas soportados en los metadatos.
- Longitud de contexto: no documentada en esta ficha; el modelo base admite hasta 512 tokens, por lo que textos mas largos deben trocearse.
- Uso correcto: debe emplearse el vector [CLS] L2-normalizado y el prefijo de consulta indicado; obviarlo degrada la recuperacion asimetrica.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgos: heredados del corpus de entrenamiento del modelo base, no evaluados en esta conversion.
- Licencia MIT: permite uso comercial, pero conviene conservar la atribucion correspondiente al modelo base y revisar los terminos del repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bzbzbbbz/bge-base-en-v1.5-int8-onnx
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
