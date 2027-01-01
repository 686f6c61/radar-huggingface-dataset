# iBinh/bge-small-en-v1.5-GGUF

## Resumen

`iBinh/bge-small-en-v1.5-GGUF` es una conversion a formato GGUF del modelo de embeddings de frases `BAAI/bge-small-en-v1.5`, publicada por el usuario iBinh. El modelo original lo desarrolla BAAI (Beijing Academy of Artificial Intelligence) y pertenece a la familia BGE (BAAI General Embedding), disenada para tareas de similitud semantica y recuperacion de informacion. Esta version concreta se distribuye como copia para uso en el bot FEIT, segun indica su model card.

El modelo transforma texto en vectores densos de 384 dimensiones, lo que permite construir indices de busqueda semantica, sistemas RAG y motores de recomendacion sin depender de APIs externas. Con 33,2 millones de parametros y un tamano de repositorio de 0,1 GB, es lo suficientemente ligero para ejecutarse en CPU o en GPUs de consumo, lo que lo hace adecuado para despliegues locales y entornos con recursos limitados.

Su relevancia actual radica en que combina el rendimiento probado del modelo base en el benchmark MTEB con el formato GGUF, compatible con motores de inferencia como llama.cpp, lo que facilita su integracion en pipelines de generacion aumentada por recuperacion (RAG) y en aplicaciones donde el peso del modelo y la latencia de arranque son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like), modelo de embeddings de frases |
| Parametros totales | 33.212.160 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles de cuantizacion concretos no disponibles en la informacion proporcionada) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base `BAAI/bge-small-en-v1.5` sigue una arquitectura transformer de tipo encoder, derivada de la familia BERT, optimizada para producir representaciones vectoriales de frases y pasajes. Con 33,2 millones de parametros, se situa en la gama "small" de la familia BGE, pensada para maximizar la eficiencia en inferencia manteniendo una calidad competitiva en tareas de recuperacion semantica. La salida es un embedding de 384 dimensiones (dato no detallado en la informacion proporcionada sobre esta ficha, pero propio de la arquitectura del modelo base).

La model card de esta version no documenta detalles del entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se describe ningun proceso de entrenamiento adicional por parte de iBinh; la model card indica explicitamente que FEIT no entrena ni comprime el modelo, sino que los archivos proceden de repositorios publicos de Hugging Face. La innovacion de esta publicacion se limita a la conversion del modelo original al formato GGUF con licencia MIT.

## Capacidades

- Generacion de embeddings de frases y pasajes para tareas de similitud semantica.
- Extraccion de caracteristicas (pipeline `feature-extraction`) y recuperacion de informacion.
- Soporte para motores de busqueda semantica y sistemas RAG.
- Uso en tareas evaluadas por el benchmark MTEB.
- Capacidades multilingues limitadas: solo ingles.
- No dispone de generacion de texto, razonamiento, codigo ni vision (es un modelo de embeddings, no generativo).
- No se documenta soporte de tool calling, agentes ni multi-step reasoning.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Busqueda semantica en aplicaciones locales: el modelo genera embeddings vectoriales con los que se puede construir un indice de documentos y responder consultas por similitud coseno, ejecutandose en CPU gracias a su tamano reducido y formato GGUF.
- Sistemas RAG sin API externa: integrado en un pipeline con un generador de texto local, el modelo vectoriza los fragmentos de un corpus y recupera los pasajes mas relevantes para cada pregunta, reduciendo la dependencia de servicios en la nube.
- Clasificacion de textos por similitud: comparando el embedding de un texto con embeddings de referencia de distintas categorias se puede asignar etiquetas sin reentrenar el modelo.
- Deduplicacion y agrupacion de documentos: el modelo permite calcular similitud entre pares de textos para detectar duplicados o agrupar documentos similares en corpus de gran tamano.
- Motor de recomendacion basado en contenido: los embeddings de descripciones de productos o articulos se usan para encontrar items semanticamente cercanos a las preferencias de un usuario.
- Moderacion y filtrado de contenido: la similitud con embeddings de textos de referencia permite detectar contenido cercano a categorias prohibidas o no deseadas.
- Evaluacion de calidad de respuestas: en sistemas de preguntas y respuestas, el embedding permite medir si una respuesta generada se acerca semanticamente a la respuesta esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye puntuaciones propias y solo enlaza al modelo base `BAAI/bge-small-en-v1.5`, cuyos resultados en MTEB no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 33,2 millones de parametros, el modelo ocupa aproximadamente 130 MB en precision FP32 y menos de 100 MB en cuantizaciones GGUF de 4-8 bits; la memoria real depende del nivel de cuantizacion elegido, no detallado en la informacion proporcionada.
- GPU recomendadas: cualquier GPU consumer como GTX 1060, RTX 3060 o RTX 4090 es sobrada; tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU (CPU o Raspberry Pi).
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF; para la version original en safetensors, sentence-transformers y transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| iBinh/bge-small-en-v1.5-GGUF | 33,2 M | No disponible | Ingles | MIT | GGUF |
| BAAI/bge-small-en-v1.5 (base) | 33,2 M | No disponible | Ingles | MIT | Safetensors |
| BAAI/bge-base-en-v1.5 | No disponible en la informacion | No disponible | Ingles | MIT | Safetensors |
| all-MiniLM-L6-v2 | No disponible en la informacion | No disponible | Ingles | Apache 2.0 | Safetensors |

La diferencia principal frente al modelo base es el formato de pesos (GGUF frente a safetensors), que habilita la inferencia en llama.cpp y reduce el peso en disco; los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles: los textos en otros idiomas, incluido el castellano, produciran embeddings de baja calidad.
- Es un modelo de embeddings, no generativo: no produce texto ni responde preguntas por si mismo.
- La model card no documenta sesgos conocidos; el modelo base puede heredar sesgos presentes en sus datos de entrenamiento, pero no se detallan.
- Riesgo de alucinacion no aplica directamente (no genera texto), aunque los resultados de similitud pueden ser poco fiables en dominios muy especializados.
- La longitud de contexto no esta documentada en la informacion proporcionada; los textos muy largos pueden requerir truncamiento.
- Licencia MIT: permite uso comercial con atribucion, sin restricciones adicionales en la informacion disponible.
- Publicacion con 0 descargas y 0 likes en el momento de la consulta; la procedencia y el mantenimiento del repositorio no estan verificados mas alla de lo indicado en la model card.
- La model card esta redactada parcialmente en vietnamita y describe la publicacion como una copia para un bot concreto (FEIT), no como una version oficial del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iBinh/bge-small-en-v1.5-GGUF
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
