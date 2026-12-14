# alphaedge-ai/embeddinggemma-nno-32768

## Resumen

embeddinggemma-nno-32768 es una version podada (trimmed) del modelo de embeddings google/embeddinggemma-300m, publicada por alphaedge-ai y optimizada para noruego nynorsk (codigo de idioma `nn`). El modelo reduce el vocabulario original de 262.144 tokens a 32.768 tokens mediante la tecnica de trimming, lo que disminuye el numero de parametros de 307.581.696 a 131.420.928 (una reduccion del 57,27%) y el tamano de la matriz de embeddings de forma proporcional.

El resultado es un encoder de frases (sentence-transformers) de 126,7 millones de parametros en pesos (segun metadatos del Hub) que genera embeddings densos para tareas de similitud semantica, recuperacion de informacion y busqueda vectorial. Su interes radica en que permite desplegar un modelo de embeddings de calidad en entornos con recursos limitados y en un idioma de baja representacion como el nynorsk, donde los modelos multilingues generalistas suelen tener un vocabulario sobredimensionado para la tarea.

La ficha se basa exclusivamente en la informacion disponible en el Hub y la model card; los datos no documentados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (gemma3_text), modelo de embeddings de frases |
| Parametros totales | 131.420.928 (model card); 126.702.336 en pesos (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | noruego nynorsk (`nn`) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de google/embeddinggemma-300m, un encoder basado en la arquitectura gemma3_text disenado para producir representaciones vectoriales de texto. La modificacion principal es la reduccion del vocabulario: se pasa de 262.144 a 32.768 tokens (reduccion del 87,50%), lo que elimina del embedding de entrada los tokens poco relevantes para el nynorsk. Esta poda reduce el tamano total del modelo en un 57,27%.

La seleccion del vocabulario se realizo mediante mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, siguiendo el metodo de trimming descrito en el blog de Hugging Face. No se dispone de informacion sobre el proceso de entrenamiento posterior (fine-tuning, datos de ajuste, uso de RLHF o DPO) ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de frases y documentos para tareas de similitud semantica (`sentence-similarity`).
- Recuperacion de informacion y busqueda vectorial mediante `encode_query` y `encode_document`.
- Calculo de similitudes coseno entre consultas y documentos con `model.similarity`.
- Soporte de la libreria sentence-transformers y de text-embeddings-inference (endpoints compatibles).
- Capacidad multilingue limitada al noruego nynorsk (`nn`) segun los metadatos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Busqueda semantica en corpus en nynorsk: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes en una base vectorial, con un modelo reducido que cabe en infraestructura modesta.
- Sistemas de preguntas y respuestas sobre documentacion en nynorsk: se indexan fragmentos con `encode_document` y se recuperan los mas similares a la pregunta del usuario mediante similitud coseno.
- Clasificacion de textos por similitud: comparar embeddings de documentos con prototipos de categoria para asignar etiquetas sin entrenar un clasificador supervisado.
- Deduplicacion y agrupacion de contenido: calcular similitudes entre pares de textos para detectar duplicados o clusters tematicos en colecciones en nynorsk.
- Recomendacion de contenido: usar los embeddings para sugerir articulos o documentos relacionados a partir de la similitud vectorial.
- Integracion en pipelines RAG: servir el modelo con text-embeddings-inference para alimentar un sistema de generacion aumentada por recuperacion en un idioma de baja representacion.
- Filtrado de spam o moderacion por similitud: comparar mensajes entrantes con embeddings de referencia para detectar contenido no deseado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de reduccion (vocabulario, parametros y tamano) sin metricas de evaluacion como MTEB, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 126,7 millones de parametros en pesos, el modelo en precision completa ocupa aproximadamente 0,5 GB (tamano del repo), por lo que la inferencia cabe en GPUs consumer.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer con al menos 1-2 GB de VRAM libre deberia ser suficiente.
- Cabe en GPU consumer: si, por el tamano del repo (0,5 GB).
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (endpoints compatibles); no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-nno-32768 | 131.420.928 (model card) | 32.768 | no disponible | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para nynorsk | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es el modelo base google/embeddinggemma-300m, del que este modelo es una version podada con un 57,27% menos de parametros y un vocabulario un 87,50% menor. No se dispone de informacion sobre otros modelos de embeddings especificos para nynorsk.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo entrenado con datos web, puede heredar sesgos del corpus original.
- Riesgo de alucinacion: no aplica directamente a un modelo de embeddings, pero los vectores pueden producir recuperaciones erroneas si el vocabulario podado elimina tokens relevantes para ciertos dominios.
- Limitaciones de contexto o idioma: el modelo esta optimizado unicamente para noruego nynorsk (`nn`); su rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente tras la poda del vocabulario.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar las condiciones para uso comercial.
- Caveats para produccion: la model card no documenta evaluaciones de calidad tras la poda, por lo que se recomienda validar el rendimiento en el dominio concreto antes de desplegar. El modelo tiene 30 descargas y 0 likes en el Hub, lo que indica una adopcion muy limitada.
- La reduccion del vocabulario puede degradar la tokenizacion de terminos tecnicos, nombres propios o prestamos no presentes en el corpus de mineria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nno-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
