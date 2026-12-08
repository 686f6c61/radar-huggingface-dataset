# Kairom/all-MiniLM-L6-v2-archive

## Resumen

Kairom/all-MiniLM-L6-v2-archive es un archivo comunitario en formato safetensors del modelo sentence-transformers/all-MiniLM-L6-v2, desarrollado originalmente por Sentence Transformers (equipo de UKP Lab). No se trata de un modelo nuevo ni de un fine-tuning con datos propios: la model card indica explicitamente que todos los pesos, la arquitectura y el credito pertenecen al modelo original, y que este repositorio solo redistribuye los pesos en safetensors bajo la etiqueta community-archive.

El modelo subyacente es un encoder BERT miniaturizado de 6 capas y 22,7 millones de parametros, disenado para generar embeddings de frases (sentence embeddings) de 384 dimensiones. Su proposito es producir representaciones vectoriales densas de texto para tareas de similitud semantica, busqueda semantica, clustering y recuperacion de informacion. Es un modelo de embedding, no un modelo generativo: no produce texto ni razona de forma autonoma.

Su relevancia actual es la de un componente de infraestructura barato y rapido para pipelines RAG y sistemas de recuperacion: con 22,7 M de parametros y un repo de 0,1 GB, se ejecuta en CPU y en GPUs de consumo con latencia muy baja, lo que lo hace idoneo como primera etapa de filtrado o como baseline de embeddings. Este repositorio concreto, con 0 descargas y 0 likes en el momento de la consulta, debe tratarse como un espejo de pesos, no como una fuente canonica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM, 6 capas) |
| Parametros totales | 22.713.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base all-MiniLM-L6-v2 usa 256 tokens de longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en el repo; el modelo base admite cuantizacion a int8 y formatos GGUF/ONNX en el ecosistema) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base esta entrenado principalmente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder de tipo BERT destilado (MiniLM) con 6 capas, 384 dimensiones ocultas y 22,7 M de parametros, entrenado con objetivos de similitud de frases (contrastive learning) para producir embeddings normalizados de 384 dimensiones. La model card de este repositorio no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los pares de frases ni si hubo etapas de RLHF o DPO; esos detalles pertenecen a la model card del modelo original y no se incluyen en la informacion proporcionada.

La innovacion tecnica relevante es la destilacion de conocimiento de un transformer mayor hacia un encoder pequeno manteniendo una calidad de embeddings competitiva en tareas de similitud semantica, lo que reduce drasticamente el coste de inferencia. Este repositorio no introduce cambios de arquitectura: solo reempaqueta los pesos en safetensors y los publica bajo la etiqueta community-archive.

## Capacidades

- Generacion de embeddings de frases y parrafos de 384 dimensiones para similitud semantica.
- Busqueda semantica y recuperacion densa (dense retrieval) sobre corpus de documentos.
- Clustering y deduplicacion de textos por similitud coseno.
- Clasificacion de textos y analisis de sentimiento mediante embeddings como features.
- Reranking ligero de candidatos recuperados por un retriever de primera etapa.
- No soporta tool calling ni function calling: no es un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el modelo base esta orientado principalmente al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar fragmentos de manuales y recuperar los mas similares a una consulta del usuario mediante similitud coseno entre embeddings de 384 dimensiones; el coste por embedding es minimo.
- Primera etapa de un pipeline RAG: generar embeddings de chunks de documentos para recuperacion densa y pasar los candidatos a un modelo generativo mayor; el tamano de 22,7 M de parametros permite indexar millones de fragmentos en CPU.
- Deduplicacion de registros: calcular embeddings de titulos o descripciones y agrupar por umbral de similitud para eliminar duplicados en bases de datos de catalogo.
- Clasificacion y enrutado de tickets de soporte: usar los embeddings como entrada de un clasificador ligero para asignar categoria o cola de atencion sin depender de un LLM generativo.
- Filtrado de contenido y moderacion asistida: comparar la similitud de un mensaje con una lista de ejemplos etiquetados para detectar casos cercanos a categorias conocidas.
- Baseline de evaluacion de embeddings: servir como referencia rapida en la comparacion de modelos de embedding mas grandes antes de justificar el coste de un modelo superior.
- Recomendacion de articulos o productos: calcular la similitud entre el embedding del historial del usuario y el catalogo para generar recomendaciones por contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; aproximadamente 25-50 MB en cuantizacion int8 para los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 lo ejecutan con holgura.
- Cabe en cualquier GPU de consumo e incluso en CPU: con 22,7 M de parametros la inferencia en CPU es viable para cargas moderadas.
- Opciones de despliegue: sentence-transformers (libreria nativa), Hugging Face Transformers, ONNX Runtime, TensorRT, y servidores de embeddings como Infinity o Text Embeddings Inference (TEI); tambien es posible exportarlo a GGUF para llama.cpp en el ecosistema del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, el throughput en GPU es del orden de miles de frases por segundo y en CPU de cientos, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairom/all-MiniLM-L6-v2-archive | 22,7 M | 384 | no disponible (base: 256 tokens) | apache-2.0 | Hugging Face (espejo comunitario) |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 384 | 256 tokens | apache-2.0 | Hugging Face (modelo canonico) |
| sentence-transformers/all-mpnet-base-v2 | ~109 M | 768 | 384 tokens | apache-2.0 | Hugging Face |
| BAAI/bge-small-en-v1.5 | ~33 M | 384 | 512 tokens | MIT | Hugging Face |

La comparativa se limita a caracteristicas estructurales; no se dispone de resultados de benchmarks en la informacion proporcionada para comparar calidad de recuperacion entre estos modelos.

## Limitaciones y advertencias

- Es un espejo comunitario, no la fuente canonica: para produccion conviene referenciar sentence-transformers/all-MiniLM-L6-v2 directamente.
- No es un modelo generativo: no puede responder preguntas, redactar texto ni ejecutar herramientas.
- El modelo base esta orientado principalmente al ingles; el rendimiento en castellano no esta garantizado ni documentado en la informacion disponible.
- La longitud de contexto del modelo base es de 256 tokens, insuficiente para documentos largos sin troceado previo.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios muy especializados.
- Sesgos: no documentados en la informacion proporcionada; el modelo base hereda los sesgos de sus datos de entrenamiento, no detallados aqui.
- Licencia apache-2.0 permite uso comercial, pero al tratarse de un espejo conviene verificar la licencia y los terminos del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kairom/all-MiniLM-L6-v2-archive
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
