# alphaedge-ai/granite-embedding-107m-ita-32768

## Resumen

Granite-embedding-107m-ita-32768 es un modelo de embeddings de frases derivado de ibm-granite/granite-embedding-107m-multilingual, publicado por alphaedge-ai. Se trata de una version "trimmed" (podada) del modelo original, en la que se ha reducido el vocabulario de 250.002 a 32.768 tokens para optimizarlo especificamente para el idioma italiano. El resultado es un modelo un 77,96 % mas pequeno en parametros (23,5 M frente a 107 M) y con un vocabulario un 86,89 % menor, manteniendo una arquitectura xlm-roberta y la licencia Apache 2.0 del modelo base.

La relevancia de este modelo reside en su eficiencia: al eliminar los tokens del vocabulario poco frecuentes en italiano, reduce drasticamente el footprint de memoria y el coste de inferencia, lo que lo hace atractivo para despliegues en produccion con recursos limitados, busqueda semantica en corpus italianos y sistemas RAG. El modelo se distribuye en formato sentence-transformers (safetensors) y es compatible con text-embeddings-inference y endpoints de Hugging Face. No obstante, su uso queda restringido practicamente al italiano: los tokens eliminados afectan a otros idiomas, por lo que no se recomienda para tareas multilingues.

El modelo se genero mediante la metodologia de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en italiano. Con solo 26 descargas y 0 likes en el momento de la consulta, es un modelo de nicho, orientado a desarrolladores que necesitan un encoder italiano ligero y no requieren las capacidades multilingues del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (transformer encoder) |
| Parametros totales | 23.576.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | italiano (it) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (via sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en xlm-roberta, heredado directamente del modelo base ibm-granite/granite-embedding-107m-multilingual. La innovacion principal no reside en la arquitectura, sino en el proceso de trimming: se redujo el vocabulario del tokenizer de 250.002 a 32.768 tokens, eliminando aquellos poco frecuentes en italiano. Este proceso se llevo a cabo identificando los tokens mas relevantes mediante el analisis de 200.000 textos del dataset lbourdois/fineweb-2-trimming, que actua como corpus de minado para determinar que tokens conservar. Como consecuencia, el numero de parametros cae de 106.994.304 a 23.576.448, una reduccion del 77,96 %.

No se documenta en la model card si hubo un reentrenamiento adicional, fine-tuning o ajuste con RLHF/DPO tras el trimming; el autor indica que el modelo podado "deberia comportarse de forma similar al original" en italiano, lo que sugiere que se conservan los pesos del modelo base para los tokens supervivientes y se eliminan las filas correspondientes de la matriz de embeddings. La model card no detalla el numero de tokens de entrenamiento original ni la composicion del dataset del modelo base; esa informacion corresponde a la documentacion de ibm-granite/granite-embedding-107m-multilingual (paper arXiv:2502.20204), no reproducida aqui.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion en italiano.
- Codificacion separada de consultas y documentos mediante `encode_query` y `encode_document`, optimizada para tareas de retrieval.
- Busqueda semantica y ranking de documentos por similitud coseno.
- Soporte para sentence-transformers, lo que facilita su integracion en pipelines de Python.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- Capacidad multilingue muy limitada: solo italiano; el resto de idiomas del modelo base queda practicamente fuera del vocabulario.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de embeddings, no generativo).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en corpus italianos: indexar documentos en italiano y recuperar los mas relevantes para una consulta, aprovechando la reduccion de vocabulario para acelerar la tokenizacion y reducir memoria.
- Sistemas RAG (retrieval-augmented generation) en italiano: usar el modelo como retriever para alimentar un LLM generativo con fragmentos de contexto relevantes, con un coste de inferencia bajo gracias a sus 23,5 M de parametros.
- Clasificacion y clustering de textos italianos: generar embeddings de noticias, resenas o tickets de soporte y agruparlos por similitud para analisis de temas o deduplicacion.
- Deduplicacion de contenidos: comparar embeddings de articulos o registros para detectar duplicados o near-duplicates en bases de datos italianas.
- Motores de recomendacion basados en contenido: representar items (articulos, productos, documentos) como vectores y recomendar los mas similares a los que el usuario ha consumido.
- Despliegue en entornos con recursos limitados: al ser un 77,96 % mas pequeno que el original, cabe en CPU y en GPUs de gama baja, lo que permite servir embeddings italianos en edge o en contenedores pequenos.
- Filtrado previo en pipelines multilingues: usar este modelo como primera etapa rapida para documentos italianos antes de pasar a un modelo multilingue mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (23,5 M de parametros ocupan aproximadamente 94 MB en pesos, mas overhead de activaciones y tokenizer); en FP16 o cuantizacion aun menos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference (TEI), Hugging Face Inference Endpoints, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-ita-32768 | 23,5 M | 32.768 (segun nombre) | Italiano | Apache 2.0 | Hugging Face |
| ibm-granite/granite-embedding-107m-multilingual | 107 M | no disponible en la informacion | Multilingue | Apache 2.0 | Hugging Face |
| Modelos de embeddings italianos especializados (p. ej. variantes de sentence-transformers para italiano) | no disponible | no disponible | Italiano | variable | Hugging Face |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de otros modelos italianos equivalentes en la informacion proporcionada. Frente al original, este modelo sacrifica cobertura multilingue a cambio de un 77,96 % menos de parametros y un 86,89 % menos de vocabulario, manteniendo (segun el autor) un rendimiento similar en italiano.

## Limitaciones y advertencias

- El modelo solo esta optimizado para italiano; su rendimiento en otros idiomas sera degradado o nulo, ya que los tokens no italianos fueron eliminados del vocabulario.
- No se han publicado benchmarks que verifiquen la afirmacion del autor de que el rendimiento es similar al original en italiano; conviene validarlo en el dominio concreto de uso.
- La longitud de contexto de 32.768 tokens se infiere del nombre del modelo, no esta confirmada explicitamente en la model card; verificar antes de usarla en produccion.
- Riesgo de sesgos heredados del modelo base y del corpus de minado (fineweb-2), que puede infrarepresentar variedades dialectales o registros informales del italiano.
- Al ser un modelo de embeddings, no genera texto; no debe usarse para tareas generativas, razonamiento ni agentes.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minado.
- El proceso de trimming puede degradar la tokenizacion de terminos tecnicos, nombres propios o prestamos no italianos frecuentes en dominios especializados (medicina, derecho, tecnologia).
- Modelo de nicho con muy pocas descargas y sin validacion comunitaria; para produccion se recomienda evaluar alternativas mas establecidas si el rendimiento es critico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-ita-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/granite-embedding-107m-32768.png
