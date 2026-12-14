# alphaedge-ai/multilingual-e5-small-uzs-16384

## Resumen

multilingual-e5-small-uzs-16384 es una versión recortada (trimmed) del modelo de embeddings intfloat/multilingual-e5-small, publicada por el usuario alphaedge-ai. El recorte se ha realizado mediante reducción del vocabulario, pasando de 250.037 tokens a 16.384 tokens, lo que reduce el tamaño del modelo de 117.653.760 a 27.931.008 parámetros (un 76,26% menos). El objetivo es disponer de un encoder de frases especializado en uzbeko (código de idioma `uzs`) con una huella de memoria mucho menor, manteniendo un comportamiento similar al original para ese idioma.

El modelo conserva la arquitectura BERT del original y se distribuye en formato sentence-transformers, por lo que genera embeddings de frases y documentos con las mismas convenciones de uso (encode_query y encode_document). Es relevante para despliegues de búsqueda semántica y recuperación de información en uzbeko donde el coste de memoria y el tamaño del artefacto importan, por ejemplo en entornos con recursos limitados o en pipelines de text-embeddings-inference.

La ficha se basa exclusivamente en la información disponible en el Hub: la model card no incluye resultados de benchmarks ni detalles adicionales de entrenamiento más allá del proceso de recorte sobre 20.805 textos del dataset lbourdois/fineweb-2-trimming. El modelo tiene 8 descargas y 0 likes en el momento de la consulta, y se publicó el 14 de noviembre de 2025 con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) heredada de intfloat/multilingual-e5-small |
| Parametros totales | 27.931.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el autor no documenta variantes cuantizadas; el recorte de vocabulario no es una cuantizacion numerica) |
| Idiomas soportados | uzbeko (`uzs`); el resto de idiomas del original pueden degradarse al haberse eliminado tokens de vocabulario |
| Licencia | MIT |
| Formato de pesos | safetensors (sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de la familia E5 multilingüe, recortado mediante la técnica de trimming descrita en el blog de Hugging Face. El recorte reduce el vocabulario de 250.037 a 16.384 tokens, lo que elimina las filas correspondientes de la matriz de embeddings y de la capa de salida, y reduce el tamaño total del modelo un 76,26%. La selección de tokens se realizó minando 20.805 textos del dataset lbourdois/fineweb-2-trimming, presumiblemente en uzbeko, de modo que el vocabulario retenido cubre los tokens más frecuentes de ese idioma.

No se documenta en la información disponible si hubo un reentrenamiento posterior al recorte, ni el número de tokens de entrenamiento, la composición del dataset original de E5, ni si se aplicaron fases de RLHF o DPO (poco habituales en modelos de embeddings). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal; se trata de un encoder estándar orientado a similitud semántica. La model card indica que el modelo recortado debería rendir de forma similar al original para el idioma seleccionado, pero que puede degradarse en otros idiomas.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y ranking.
- Recuperación de información (retrieval) en uzbeko mediante encode_query y encode_document.
- Búsqueda semántica y deduplicación de textos en uzbeko.
- Agrupamiento (clustering) y clasificación de textos a partir de embeddings.
- Compatible con text-embeddings-inference y con endpoints compatibles del Hub.
- No soporta tool calling ni function calling (es un modelo de embeddings, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: el vocabulario recortado prioriza uzbeko y puede degradar otros idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en uzbeko: indexar documentos con encode_document y consultar con encode_query para recuperar los fragmentos más relevantes según similitud coseno; el vocabulario recortado cubre los tokens frecuentes del idioma y reduce el coste de almacenamiento del índice.
- Motor de preguntas y respuestas sobre base documental (RAG) en uzbeko: usar el modelo como retriever en un pipeline que alimente a un LLM generativo, aprovechando su bajo consumo de memoria para convivir con el generador en la misma máquina.
- Deduplicación de contenidos: calcular embeddings de un corpus uzbeko y agrupar por similitud para eliminar duplicados o near-duplicates en tareas de limpieza de datos.
- Clasificación y enrutado de tickets o mensajes: generar embeddings de textos entrantes y entrenar un clasificador ligero encima para asignar categorías, con un modelo de 28M de parámetros que cabe en CPU.
- Moderación y agrupamiento de comentarios: agrupar mensajes similares para revisión manual, reduciendo el volumen que llega a los moderadores.
- Despliegue en entornos con recursos limitados: servir el modelo con text-embeddings-inference o sentence-transformers en contenedores pequeños, ya que el repositorio ocupa 0,1 GB y el modelo tiene 27,9M de parámetros.
- Búsqueda interna en aplicaciones móviles o edge: por su tamaño reducido, puede ejecutarse en dispositivos con poca memoria para búsqueda semántica local en uzbeko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 27,9M de parámetros; en fp32 ocupa aproximadamente 112 MB de pesos, en fp16 unos 56 MB y en int8 unos 28 MB, a lo que hay que sumar el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060 o superiores, e incluso en iGPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre; también funciona en CPU.
- Opciones de despliegue: sentence-transformers (librería nativa), text-embeddings-inference, endpoints compatibles del Hub y, en general, cualquier runtime que cargue safetensors de BERT.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-uzs-16384 | 27.931.008 | no disponible | uzbeko (recortado) | MIT | Hugging Face |
| intfloat/multilingual-e5-small | 117.653.760 | no disponible | multilingüe | MIT | Hugging Face |
| intfloat/multilingual-e5-base | no disponible en la informacion | no disponible | multilingüe | MIT | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | no disponible en la informacion | no disponible | multilingüe | Apache 2.0 | Hugging Face |

El modelo recortado ofrece una reducción del 76,26% en parámetros y del 93,44% en vocabulario frente a multilingual-e5-small, a cambio de perder cobertura en idiomas distintos del uzbeko. No se dispone de comparativas de rendimiento publicadas entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en idiomas distintos del uzbeko, ya que se eliminaron tokens poco frecuentes en la selección.
- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en textos fuera de dominio o en idiomas no cubiertos.
- No se documentan sesgos conocidos ni evaluaciones de equidad en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base intfloat/multilingual-e5-small, también MIT.
- El modelo tiene muy poca adopción (8 descargas, 0 likes) y no se han publicado benchmarks; para producción conviene evaluarlo en el dominio concreto antes de adoptarlo.
- La longitud máxima de contexto no está documentada en la información disponible; debe verificarse en la configuración del tokenizador antes de usarlo con documentos largos.
- La fecha de actualización del repositorio (2026-12-14) es posterior a la de creación; conviene revisar si hubo cambios en los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-uzs-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Multilingual E5: https://arxiv.org/abs/2402.05672
