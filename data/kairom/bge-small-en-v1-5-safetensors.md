# Kairom/bge-small-en-v1.5-safetensors

## Resumen

Kairom/bge-small-en-v1.5-safetensors es un espejo comunitario en formato safetensors-only del modelo de embeddings BAAI/bge-small-en-v1.5, desarrollado originalmente por el Beijing Academy of Artificial Intelligence (BAAI). No se trata de un modelo generativo, sino de un encoder BERT de tipo sentence-transformers disenado para producir representaciones vectoriales densas de textos en ingles, orientadas a tareas de recuperacion de informacion (retrieval) y generacion aumentada por recuperacion (RAG).

El modelo resuelve el problema de mapear frases y parrafos a un espacio vectorial donde la similitud coseno refleja similitud semantica, lo que permite construir indices de busqueda semantica, sistemas de pregunta-respuesta sobre documentacion y pipelines de RAG ligeros. Con 33,36 millones de parametros y un repositorio de aproximadamente 0,1 GB, esta pensado para ejecutarse en hardware modesto, incluidas CPU y GPUs de consumo.

Su relevancia actual radica en que elimina la dependencia de formatos de pesos potencialmente inseguros (pickle) al ofrecer exclusivamente safetensors, y en que su tamano reducido lo hace adecuado para prototipado rapido y benchmarks locales de RAG. La licencia MIT facilita su integracion en productos comerciales sin fricciones legales. El modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, sentence-transformers) |
| Parametros totales | 33.360.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BAAI/bge-small-en-v1.5 soporta 512 tokens) |
| Tipos de cuantizacion | no disponible (repo safetensors en fp32; el modelo base admite cuantizacion a int8/fp16 mediante herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas y dimension oculta de 384 (arquitectura del modelo base bge-small-en-v1.5), con 33,36 millones de parametros. Produce un unico vector de embedding por entrada, normalmente de 384 dimensiones, entrenado con objetivos de similitud contrastiva para que textos semanticamente proximos queden cerca en el espacio vectorial. Al ser un derivado directo del modelo de BAAI, hereda su proceso de entrenamiento original, que combina preentrenamiento en ingles con ajuste fino sobre pares de textos positivos y negativos (retrieval y pares de similitud).

La model card de este repositorio no documenta detalles adicionales sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo etapas de RLHF o DPO; esa informacion no esta disponible en la informacion proporcionada. La unica intervencion del autor del espejo es la conversion a formato safetensors-only, sin cambios declarados en los pesos ni en la configuracion del modelo.

## Capacidades

- Generacion de embeddings de texto en ingles para similitud semantica y busqueda vectorial.
- Recuperacion de informacion (retrieval) sobre corpus documentales mediante similitud coseno.
- Extraccion de caracteristicas (feature-extraction) por token y pooling a nivel de frase.
- Base para pipelines de RAG: indexacion de documentos y recuperacion de pasajes relevantes.
- Clustering y deduplicacion semantica de textos.
- Clasificacion de textos mediante embeddings como entrada a clasificadores ligeros.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni capacidades de agente por si mismo.
- No soporta vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: se indexan los pasajes con el modelo y se consulta por similitud vectorial, permitiendo encontrar secciones relevantes aunque no compartan palabras exactas con la consulta.
- RAG ligero en local: se usa como retriever en un pipeline de generacion aumentada combinado con un LLM pequeno, aprovechando su tamano de 33 millones de parametros para ejecutarse en CPU sin latencia apreciable.
- Deduplicacion de registros: se calculan embeddings de entradas de bases de datos o tickets y se agrupan por umbral de similitud para eliminar duplicados semanticos.
- Clasificacion de tickets de soporte: los embeddings alimentan un clasificador simple (regresion logistica o SVM) para enrutar incidencias por categoria sin entrenar un transformer completo.
- Prototipado rapido de sistemas de recomendacion de contenido: se representan articulos o productos como vectores y se recomiendan los mas proximos a los que ha consumido el usuario.
- Benchmark local de pipelines de RAG: al ser un espejo safetensors-only, se usa para medir recall y latencia de recuperacion en entornos controlados sin dependencias de formato pickle.
- Filtrado de datos para entrenamiento: se calculan embeddings de un corpus para detectar near-duplicates y reducir contaminacion en datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,36 millones de parametros, aproximadamente 133 MB de pesos); en fp16 alrededor de 67 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas GTX 1050 Ti, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de GPUs de gama alta por su tamano.
- Cabe en cualquier GPU de consumo actual y tambien en CPU; la inferencia en CPU es viable para lotes pequenos.
- Opciones de despliegue: sentence-transformers, Hugging Face Text Embeddings Inference (TEI), transformers con PyTorch, ONNX Runtime y llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU para lotes moderados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kairom/bge-small-en-v1.5-safetensors | 33,36 M | no disponible (base: 512 tokens) | en | MIT | safetensors |
| BAAI/bge-small-en-v1.5 | 33,36 M | 512 tokens | en | MIT | safetensors y otros |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | en | MIT | safetensors y otros |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | en | Apache 2.0 | safetensors y otros |

El modelo es funcionalmente identico a BAAI/bge-small-en-v1.5 en pesos y configuracion; la diferencia es la disponibilidad exclusiva en safetensors. Frente a all-MiniLM-L6-v2, ofrece mayor contexto (512 frente a 256 tokens) y, segun la documentacion del modelo base, mejor rendimiento en retrieval, aunque no se dispone de cifras de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado y probablemente sea deficiente.
- No es un modelo generativo: no puede responder preguntas ni producir texto, solo embeddings.
- Riesgo de alucinacion no aplica directamente, pero la recuperacion puede devolver pasajes irrelevantes si el corpus o las consultas estan fuera de dominio.
- El modelo base bge-small-en-v1.5 esta optimizado para consultas cortas y pasajes de hasta 512 tokens; textos mas largos se truncan.
- La model card del espejo no documenta evaluaciones propias; se hereda el comportamiento del modelo base sin verificacion adicional por parte del autor del espejo.
- Licencia MIT permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base por si hubiera cambiado.
- Al ser un espejo comunitario con 0 descargas y 6 likes, no cuenta con validacion de la comunidad; para produccion se recomienda contrastar con el repositorio oficial de BAAI.
- No se dispone de informacion sobre sesgos especificos del modelo base en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Kairom/bge-small-en-v1.5-safetensors
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Paper de BGE (BAAI General Embedding): no disponible en la informacion proporcionada
- Repositorio de sentence-transformers: no disponible en la informacion proporcionada
