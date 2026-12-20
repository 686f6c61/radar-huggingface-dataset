# furiosa-ai/e5-mistral-7b-instruct

## Resumen

`furiosa-ai/e5-mistral-7b-instruct` es un paquete de despliegue publicado por FuriosaAI que empaqueta el modelo de embeddings `intfloat/e5-mistral-7b-instruct` junto con un Furiosa Executable Bundle (FXB) para ejecutarlo en el acelerador FuriosaAI RNGD mediante la librería Furiosa-LLM. No se trata de un modelo nuevo: los pesos son los del modelo upstream, en FP16 y sin cuantización, y el valor añadido del repositorio es la compilación lista para el hardware de FuriosaAI.

El modelo subyacente es un encoder de texto basado en el backbone decoder denso Mistral-7B-v0.1, afinado para tareas de recuperación y similitud semántica. Genera embeddings densos de 4.096 dimensiones mediante last-token pooling y normalización L2, y es instruction-aware: las consultas se prefijan con una descripción de tarea en formato `Instruct: ...\nQuery: ...`, mientras que los documentos se indexan sin instrucción.

Su relevancia actual es acotada pero específica: permite servir un modelo de embeddings de 7B con una API compatible con OpenAI (`/v1/embeddings`) sobre RNGD, con paralelismo tensorial de 8 PEs que cabe en una sola tarjeta. Para quien no use hardware FuriosaAI, la referencia correcta es el repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (backbone decoder denso), `MistralModel` |
| Parametros totales | no disponible en la informacion proporcionada (el nombre del modelo indica 7B; el recuento no esta verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | sin cuantizacion; pesos upstream en FP16 |
| Idiomas soportados | ingles (el modelo upstream se afinó con datos multilingues, pero recomienda uso principal en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, mas Furiosa Executable Bundle (FXB); tamano del repo 28,8 GB |
| Dimension de embedding | 4.096 |
| Pooling | last-token pooling con normalizacion L2 |
| Pipeline | feature-extraction (text-embeddings-inference, endpoints compatibles) |
| Hardware soportado | FuriosaAI RNGD |
| Motor de inferencia | Furiosa-LLM |
| Estrategia de paralelismo | tensor-parallel de 8 PEs, equivalente a una tarjeta RNGD |

## Arquitectura y entrenamiento

El backbone es Mistral-7B-v0.1, un transformer decoder denso con atención de ventana deslizante y grouped-query attention en su configuración original. Sobre ese backbone, el modelo upstream aplica un ajuste fino supervisado orientado a instrucciones para convertir el decoder en un encoder de frases: la representación se extrae del último token y se normaliza en L2, de modo que el producto escalar entre vectores equivale a la similitud coseno.

El repositorio de FuriosaAI no aporta información sobre el conjunto de datos de entrenamiento, el número de tokens vistos, la composición del corpus ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco documenta innovaciones de decodificación especulativa ni mecanismos de atención lineal. El único detalle técnico propio del paquete es la compilación a FXB para RNGD y el mapeo de paralelismo tensorial a 8 PEs por tarjeta.

## Capacidades

- Generación de embeddings densos de 4.096 dimensiones para texto, con normalización L2 y producto escalar equivalente a similitud coseno.
- Recuperación de pasajes (retrieval) y búsqueda semántica sobre corpus documentales.
- Similitud semántica y clasificación de pares de frases.
- Modelo instruction-aware: acepta una descripción de tarea en la consulta mediante el formato `Instruct: ...\nQuery: ...`, lo que permite adaptar el comportamiento del encoder a distintas tareas de recuperación sin reentrenamiento.
- Soporte de servidor con API compatible con OpenAI, incluido el endpoint `/v1/embeddings`.
- Uso offline mediante la API Python de Furiosa-LLM (`LLM(...).embed(...)`).
- Compatibilidad con Sentence Transformers y Transformers a través del modelo upstream.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades de visión ni audio.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y fragmentos de código con el modelo sin instrucción y consultar con el prefijo `Instruct: Given a web search query, retrieve relevant passages that answer the query`, obteniendo recuperación sensible a la intención de la consulta.
- RAG sobre base de conocimiento interna: generar embeddings de 4.096 dimensiones para trozos de documentos y almacenarlos en un índice vectorial; la normalización L2 permite usar similitud coseno directamente en la búsqueda.
- Deduplicación y agrupación de contenido: calcular similitud entre titulares, descripciones de producto o tickets para detectar duplicados y clusters temáticos sin reglas manuales.
- Enrutado de consultas en atención al cliente: comparar la consulta del usuario con un conjunto de intenciones predefinidas y derivar al flujo o departamento correspondiente; el formato instruction-aware permite describir la tarea de clasificación en la propia consulta.
- Filtrado de candidatos en pipelines de recomendación: precomputar embeddings de catálogo y recuperar los ítems más afines a la consulta o al historial antes de aplicar un ranking más costoso.
- Evaluación de calidad de respuestas: medir la similitud semántica entre una respuesta generada y una referencia para construir métricas automáticas en procesos de evaluación de sistemas RAG.
- Despliegue en infraestructura FuriosaAI: servir el modelo con `furiosa-llm serve` en una sola tarjeta RNGD y exponerlo a aplicaciones existentes que ya hablan el protocolo de OpenAI, sin cambiar el código cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results` y referencias a MTEB, pero no se proporcionan cifras concretas de MMLU, MTEB ni de ninguna otra evaluación en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio es de 28,8 GB, lo que incluye pesos en FP16 más el Furiosa Executable Bundle; no se debe inferir de ese dato un requisito exacto de memoria.
- Hardware objetivo: FuriosaAI RNGD, con tensor-parallel de 8 PEs que se mapea en una única tarjeta (8 PEs por tarjeta).
- GPU consumer: no hay datos sobre ejecución en GPUs NVIDIA o AMD en la información proporcionada. El uso en esas plataformas requeriría el modelo upstream con Transformers o Sentence Transformers.
- Opciones de despliegue documentadas: `furiosa-llm serve` (servidor compatible con OpenAI en el puerto 8000 por defecto) y la API Python `furiosa_llm.LLM` con el método `embed`.
- Frameworks alternativos mencionados: Sentence Transformers y Transformers, a través del repositorio upstream.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/e5-mistral-7b-instruct | no disponible (nombre indica 7B) | no disponible | 4.096 | MIT | Hugging Face, compilado para RNGD |
| intfloat/e5-mistral-7b-instruct | no disponible en la informacion | no disponible | 4.096 | MIT | Hugging Face, upstream |
| Otros modelos de embeddings de la familia E5 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo upstream, del que este repositorio es un empaquetado: mismos pesos, misma dimensión de embedding y misma licencia MIT, con la diferencia de que el paquete de FuriosaAI añade el FXB para RNGD y la integración con Furiosa-LLM. No se dispone de datos para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para completar texto, responder preguntas ni ejecutar herramientas; su única salida son vectores.
- El modelo upstream recomienda uso principal en inglés pese a haberse afinado con datos multilingües; el rendimiento en castellano u otros idiomas no está documentado en la información disponible.
- El uso correcto exige respetar el formato instruction-aware: la instrucción se añade a las consultas y no a los documentos. Omitirla o aplicarla de forma incorrecta degrada la recuperación.
- No se documentan sesgos conocidos ni tasas de error en la información proporcionada; al ser un encoder de similitud, hereda los sesgos de su corpus de entrenamiento, que no se detalla.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo upstream y de las dependencias de Furiosa-LLM antes de desplegar en producción.
- El paquete está orientado a hardware FuriosaAI RNGD; fuera de esa plataforma hay que usar el repositorio upstream, y no se documentan requisitos de memoria ni latencias para otros aceleradores.
- El tamaño de 28,8 GB del repositorio incluye artefactos de compilación, por lo que no debe interpretarse como el peso en memoria del modelo durante la inferencia.
- Los recuentos de parámetros y descargas de la ficha de Hugging Face no están verificados y no deben usarse para dimensionar infraestructura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/e5-mistral-7b-instruct
- Modelo upstream: https://huggingface.co/intfloat/e5-mistral-7b-instruct
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Servidor Furiosa-LLM (`furiosa-llm serve`): https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- FuriosaAI: https://furiosa.ai
- Licencia MIT: https://opensource.org/license/mit
