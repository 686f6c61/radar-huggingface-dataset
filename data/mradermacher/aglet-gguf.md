# mradermacher/AGLET-GGUF

## Resumen

AGLET es un modelo de reranking de tipo listwise desarrollado por el usuario Newbiest y publicado en Hugging Face. La versión aquí descrita es la cuantización GGUF realizada por mradermacher, un conocido generador de cuantizaciones estáticas para la comunidad. El modelo cuenta con 4.022.468.096 parámetros totales (aproximadamente 4 mil millones), lo que lo sitúa en la gama media de modelos de reranking, un tamaño que permite su despliegue en hardware de consumo con cuantizaciones agresivas.

El modelo está especializado en reranking listwise, es decir, recibe una consulta y una lista de documentos candidatos y produce una ordenación de relevancia de todos ellos de forma conjunta, en lugar de puntuar cada documento de forma independiente como hacen los rerankers pointwise. Este enfoque listwise permite al modelo capturar interacciones entre documentos y mejorar la calidad de la ordenación final en pipelines de recuperación de información (RAG, búsqueda semántica, etc.).

La relevancia actual de esta ficha radica en que ofrece una alternativa de código abierto (licencia MIT) para la etapa de reranking en sistemas RAG, con cuantizaciones que van desde 1,8 GB (Q2_K) hasta 8,2 GB (f16), lo que facilita su integración en entornos con recursos limitados. No obstante, la información pública disponible es escasa: no se detallan la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer para reranking listwise; detalles no publicados) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Newbiest/AGLET. Por los tags de la model card (reranking, listwise) y el tamano de parametros (4 mil millones), se trata de un transformer encoder o decoder adaptado a la tarea de reranking listwise. En este paradigma, el modelo recibe la consulta y el conjunto de documentos candidatos y genera una permutacion o puntuacion conjunta de relevancia, lo que requiere gestionar secuencias de entrada potencialmente largas que incluyan multiples documentos.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La cuantizacion GGUF ha sido realizada por mradermacher con cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1), y no se ofrecen cuantizaciones ponderadas con imatrix en el momento de la publicacion.

## Capacidades

- Reranking listwise: ordena un conjunto de documentos candidatos segun su relevancia respecto a una consulta, considerando las interacciones entre documentos.
- Puntuacion de relevancia conjunta: a diferencia de los rerankers pointwise, evalua la lista completa en una sola pasada.
- Orientado a pipelines de recuperacion de informacion: disenado para la segunda etapa de sistemas RAG o busqueda semantica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Reranking en pipelines RAG: el modelo se situa tras el recuperador vectorial para reordenar los documentos candidatos por relevancia antes de pasarlos al generador, mejorando la calidad de las respuestas al reducir el ruido en el contexto.
- Busqueda semantica en documentacion tecnica: dado un conjunto de fragmentos recuperados por similitud de embeddings, AGLET reordena los resultados combinando la consulta con la lista completa, lo que ayuda a priorizar los fragmentos mas utiles.
- Filtrado de resultados en motores de busqueda internos: integrado en un motor de busqueda corporativo, el modelo puede reordenar los resultados de una busqueda inicial para presentar primero los documentos mas relevantes.
- Seleccion de contexto para sistemas de preguntas y respuestas: en un sistema QA sobre una base documental, el modelo selecciona y ordena los pasajes mas pertinentes para la pregunta del usuario.
- Evaluacion de relevancia en datasets de recuperacion: util para anotar o validar pares consulta-documento en tareas de evaluacion de sistemas de IR.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF (desde 1,8 GB), puede ejecutarse en CPUs o GPUs de consumo para prototipos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K: ~1,8 GB
  - Q3_K_S: ~2,0 GB
  - Q3_K_M: ~2,2 GB
  - Q3_K_L: ~2,3 GB
  - IQ4_XS: ~2,4 GB
  - Q4_K_S: ~2,5 GB
  - Q4_K_M: ~2,6 GB
  - Q5_K_S: ~2,9 GB
  - Q5_K_M: ~3,0 GB
  - Q6_K: ~3,4 GB
  - Q8_0: ~4,4 GB
  - f16: ~8,2 GB
- GPU recomendadas: no disponible. Por tamano, una RTX 3060 (12 GB) o superior puede ejecutar cualquier cuantizacion; una RTX 4090 ofrece margen amplio para lotes grandes.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones caben en GPUs con 8 GB o mas de VRAM; las cuantizaciones Q4 y Q5 caben incluso en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, llama-cpp-python). Para el modelo base en safetensors, transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AGLET (este) | ~4,0 B | no disponible | MIT | GGUF / safetensors | Reranker listwise, solo ingles |
| BGE-reranker-v2-m3 | ~0,6 B | 8.192 tokens | MIT | safetensors, GGUF | Reranker multilingue, muy extendido |
| bge-reranker-large | ~0,56 B | 512 tokens | MIT | safetensors | Reranker pointwise, referencia clasica |
| mxbai-rerank-large-v1 | ~1,5 B | 512 tokens | Apache 2.0 | safetensors | Reranker pointwise de alta calidad |

No se dispone de datos de rendimiento de AGLET para comparar metricas (nDCG, MRR, etc.) con estas alternativas. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado principalmente en ingles, puede presentar sesgos linguisticos y culturales propios de los datos de entrenamiento.
- Riesgo de alucinacion: en tareas de reranking, el riesgo se manifiesta como ordenaciones erroneas o puntuaciones inconsistentes, especialmente con documentos fuera de dominio.
- Limitaciones de contexto o idioma: la model card solo declara soporte de ingles; no se especifica la longitud maxima de contexto, lo que es un riesgo para listas largas de documentos.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion. No obstante, conviene verificar la licencia del modelo base original (Newbiest/AGLET), que segun los tags tambien es MIT.
- Caveats para produccion: ausencia de benchmarks publicados y de documentacion sobre el entrenamiento; se recomienda evaluar el modelo en el dominio concreto antes de desplegarlo. Las cuantizaciones Q2 y Q3 pueden degradar notablemente la calidad de ordenacion; se recomienda Q4_K_M o superior para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AGLET-GGUF
- Modelo base: https://huggingface.co/Newbiest/AGLET
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#AGLET-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
