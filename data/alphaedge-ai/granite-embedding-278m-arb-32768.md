# alphaedge-ai/granite-embedding-278m-arb-32768

## Resumen

`granite-embedding-278m-arb-32768` es un modelo de embeddings de frases (sentence-similarity) derivado de `ibm-granite/granite-embedding-278m-multilingual` mediante la tecnica de *trimming* de vocabulario, especializado en arabe (codigo `arb`). Lo publica el usuario `alphaedge-ai` y reduce el vocabulario original de 250.002 tokens a 32.768 tokens, lo que recorta el numero de parametros de 278.043.648 a 111.207.936 (un 60,00% menos) y el espacio en disco del repositorio a 0,4 GB.

El modelo resuelve el problema de desplegar embeddings multilingues en entornos donde solo se necesita un idioma: al eliminar los tokens poco frecuentes en arabe, se obtiene una huella de memoria mucho menor manteniendo, segun el autor, un rendimiento similar al original en esa lengua. Esta pensado para busqueda semantica, RAG y similitud de frases en arabe.

La arquitectura subyacente es XLM-RoBERTa (tag `xlm-roberta` en el Hub), con pesos en safetensors y compatibilidad con `sentence-transformers` y con Text Embeddings Inference (TEI). La licencia es Apache 2.0. No se especifica la longitud de contexto efectiva del modelo en la informacion disponible, aunque el sufijo `32768` del nombre hace referencia al tamano del vocabulario, no a la ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 111.207.936 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base figura como `quantized` respecto al original por reduccion de vocabulario) |
| Idiomas soportados | arabe (codigo `arb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-RoBERTa, reutilizado a partir de `ibm-granite/granite-embedding-278m-multilingual`. La unica modificacion estructural es la reduccion del vocabulario: de 250.002 a 32.768 tokens (un 86,89% de reduccion), lo que elimina la capa de embeddings correspondiente a los tokens no seleccionados y reduce el total de parametros en un 60,00%.

La seleccion de tokens se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens conservar en arabe. No se detalla en la informacion disponible si hubo un reentrenamiento posterior, ajuste fino o RLHF/DPO tras el recorte; cabe esperar que el modelo herede el entrenamiento del original para los tokens conservados. El modelo base se documenta en el paper *Granite Embedding Models* (arXiv:2502.20204).

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica.
- Recuperacion de informacion (retrieval) y ranking por similitud coseno.
- Busqueda semantica en arabe.
- Integracion con `sentence-transformers` mediante `encode_query` y `encode_document`.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints del Hub.
- Capacidades multilingues limitadas: solo se garantiza el rendimiento en arabe; el resto de idiomas puede degradarse al haberse eliminado tokens de su vocabulario.
- No soporta tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en arabe: indexar un corpus de documentos arabes y recuperar los mas relevantes para una consulta mediante similitud coseno entre embeddings de query y de documento.
- RAG (generacion aumentada por recuperacion) sobre documentacion en arabe: usar el modelo como recuperador para alimentar un LLM generador con los fragmentos mas relevantes.
- Deduplicacion y clustering de textos arabes: calcular embeddings de un conjunto de articulos o registros y agrupar por similitud para detectar duplicados o temas.
- Moderacion y clasificacion de contenido: comparar mensajes entrantes con embeddings de referencia de categorias predefinidas para asignar etiquetas.
- Sistemas de recomendacion de contenido: representar items y preferencias del usuario en el mismo espacio vectorial para sugerir articulos o productos afines.
- Atencion al cliente con FAQ: almacenar las respuestas frecuentes como embeddings y recuperar la mas cercana a la consulta del usuario en arabe, reduciendo la carga de un LLM generativo.
- Despliegue en entornos con recursos limitados: al ocupar 0,4 GB y tener 111M de parametros, cabe en CPU y en GPUs de gama baja para servicios de embeddings a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma cualitativamente que el modelo recortado "deberia rendir de forma similar al original" en el idioma seleccionado, sin cifras de MMLU, MTEB ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo de pesos (111M parametros x 4 bytes), mas overhead de activaciones y tokenizador.
- En fp16/bf16: alrededor de 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPUs de consumo: GTX 1650, RTX 3050, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), `transformers` y servidores compatibles con endpoints del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 111M de parametros, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-278m-arb-32768 | 111.207.936 | 32.768 | arabe | Apache 2.0 | Hugging Face |
| ibm-granite/granite-embedding-278m-multilingual | 278.043.648 | 250.002 | multilingue | Apache 2.0 | Hugging Face |
| Otros derivados trimmed del mismo base | no disponible | no disponible | segun idioma | Apache 2.0 | Hugging Face |

El modelo base multilingue ofrece cobertura de muchos idiomas a cambio de un mayor consumo de memoria; esta version recortada es un 60,00% mas pequena y esta especializada en arabe, a costa de perder rendimiento fuera de ese idioma.

## Limitaciones y advertencias

- Rendimiento degradado fuera del arabe: al eliminar tokens no frecuentes en esa lengua, el modelo puede fallar con texto en otros idiomas.
- Riesgo de alucinacion y sesgos: hereda los sesgos del corpus de entrenamiento original (FineWeb-2 y datos del modelo base); no se documentan evaluaciones de sesgo para esta version.
- Longitud de contexto no documentada: se desconoce la ventana maxima efectiva; conviene validarla antes de usarla con documentos largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la calidad del recorte frente al original en tareas MTEB.
- Modelo de embeddings, no generativo: no produce texto, solo vectores; no sirve para generacion, razonamiento ni tool calling.
- Procedencia: el autor es un usuario independiente (`alphaedge-ai`), no IBM; conviene auditar los pesos antes de usarlos en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de trimming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-278m-arb-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-278m-multilingual
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
