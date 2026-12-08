# BOAR-App/granite-embedding-97m-multilingual-r2-GGUF

## Resumen

`BOAR-App/granite-embedding-97m-multilingual-r2-GGUF` es una cuantización en formato GGUF (concretamente Q8_0) del modelo de embeddings `ibm-granite/granite-embedding-97m-multilingual-r2` desarrollado por IBM. Se trata de un modelo encoder de 97,4 millones de parámetros diseñado para generar representaciones vectoriales densas de texto, orientado a tareas de similitud semántica, búsqueda y recuperación de información (retrieval). La versión original es bilingüe inglés-portugués según la model card.

El modelo lo publica el proyecto BOAR, una aplicación de búsqueda que utiliza este encoder como motor de embeddings para sus "knowledge packs" (paquetes de conocimiento) alojados en Hugging Face. La relevancia de esta ficha radica en que ofrece el modelo de IBM en un formato GGUF cuantizado a 8 bits, lo que facilita su despliegue en entornos con `llama.cpp` u otras herramientas compatibles con GGUF, reduciendo el peso respecto a los pesos originales en safetensors.

Al tratarse de un modelo de embeddings y no de un modelo generativo, no dispone de ventana de contexto conversacional ni de capacidades de generación de texto: su función es transformar fragmentos de texto en vectores para búsqueda semántica, clustering o sistemas RAG. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings; detalles internos de capas y dimensiones no disponibles en la informacion proporcionada) |
| Parametros totales | 97.441.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repo) |
| Idiomas soportados | en, pt (segun la model card del autor) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-embedding-97m-multilingual-r2`, un encoder de la familia Granite Embedding de IBM con 97,4 millones de parámetros. La información proporcionada no detalla la configuración interna (número de capas, dimensión de embedding, cabezas de atención) ni los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO o técnicas de contraste). La model card únicamente indica que se trata de un modelo de embeddings orientado a similitud semántica y que la versión aquí publicada es una conversión a GGUF con cuantización Q8_0.

La contribución de esta publicación es fundamentalmente de empaquetado: convertir los pesos originales a GGUF en precisión de 8 bits para permitir su ejecución en herramientas del ecosistema `llama.cpp`. No se documentan innovaciones arquitectónicas adicionales ni procesos de destilación o ajuste específicos en la información disponible.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda vectorial.
- Recuperación de información (retrieval) y ranking de pasajes.
- Soporte bilingüe inglés-portugués según la model card.
- Integración en pipelines de sentence-similarity (pipeline declarado: `sentence-similarity`).
- Compatible con endpoints (`endpoints_compatible` en los tags).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es exclusivamente un encoder de embeddings.
- No dispone de modo thinking ni capacidades de agente.

## Casos de uso

- Búsqueda semántica en aplicaciones de conocimiento: el modelo genera vectores para indexar y recuperar documentos en inglés y portugués, adecuado para el proyecto BOAR y sus knowledge packs.
- Sistemas RAG (generación aumentada por recuperación): se usa como retriever para obtener los fragmentos más relevantes antes de pasarlos a un LLM generativo, gracias a su reducido tamaño (97M parámetros).
- Deduplicación y clustering de documentos: calcular similitud entre embeddings para agrupar textos temáticamente similares o detectar duplicados en corpus bilingües.
- Motor de búsqueda embebido en aplicaciones de escritorio o móviles: el formato GGUF Q8_0 y su tamaño (~0,1 GB de repo) permiten ejecutarlo en local sin GPU dedicada mediante `llama.cpp`.
- Clasificación de texto por similitud: comparar la representación de un texto con prototipos de cada clase para tareas de etiquetado zero-shot en inglés o portugués.
- Filtrado y moderación de contenido: medir la cercanía semántica de mensajes frente a listas de referencia para priorizar revisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 97,4M de parámetros en Q8_0, el peso ronda los 100 MB; la inferencia puede ejecutarse en CPU con requisitos de memoria muy bajos (del orden de cientos de MB incluyendo overhead).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos con unos pocos cientos de MB de RAM libre.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), Ollama y otras herramientas compatibles con GGUF; el modelo base en safetensors puede servirse con librerías de sentence-transformers, pero esta versión concreta está pensada para el ecosistema GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| granite-embedding-97m-multilingual-r2-GGUF (este) | 97,4M | no disponible | en, pt | apache-2.0 | GGUF |
| ibm-granite/granite-embedding-97m-multilingual-r2 (base) | 97,4M | no disponible | en, pt | apache-2.0 | safetensors |
| Otros modelos de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no puede producir texto, razonar ni responder preguntas directamente.
- Cobertura lingüística limitada a inglés y portugués según la model card; el rendimiento en castellano no está documentado.
- No se han publicado métricas de evaluación (MTEB u otras) en la información disponible, por lo que el rendimiento real en retrieval no puede verificarse.
- La cuantización Q8_0 puede introducir una ligera degradación en la calidad de los embeddings frente a los pesos originales en safetensors; no se cuantifica esa pérdida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de IBM por si añade requisitos adicionales.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base, no documentado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BOAR-App/granite-embedding-97m-multilingual-r2-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Proyecto BOAR: https://github.com/rferrari/boar-app
- Knowledge packs: https://huggingface.co/datasets/BOAR-App/boar-knowledge-packs
