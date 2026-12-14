# alphaedge-ai/granite-embedding-107m-zho-32768

## Resumen

`granite-embedding-107m-zho-32768` es un modelo de embeddings de frases derivado de `ibm-granite/granite-embedding-107m-multilingual` de IBM, publicado por el usuario `alphaedge-ai` y especializado en chino mediante la tecnica de trimming (recorte de vocabulario). El proceso reduce el vocabulario original de 250.002 tokens a 32.768 tokens, lo que elimina el 86,89% de las entradas y deja el modelo en 23.576.448 parametros frente a los 106.994.304 del original, una reduccion del 77,96% del tamano.

El modelo conserva la arquitectura XLM-RoBERTa del original y se distribuye en formato safetensors para su uso con la libreria sentence-transformers y con Text Embeddings Inference (TEI). Su proposito es ofrecer un encoder de frases compacto y de bajo consumo de memoria para tareas de similitud semantica y recuperacion de informacion en chino, manteniendo un rendimiento cercano al del modelo completo dentro de ese idioma.

Es relevante por su reduccion de huella: el repositorio ocupa aproximadamente 0,1 GB y el modelo puede desplegarse en entornos con recursos limitados o en pipelines de retrieval de alta concurrencia. La contrapartida es que el recorte de vocabulario elimina tokens poco frecuentes en chino, por lo que el modelo pierde capacidad multilingue y no debe emplearse fuera de ese idioma. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 23.576.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo del nombre sugiere 32.768 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-embedding-107m-multilingual`, un encoder basado en XLM-RoBERTa entrenado por IBM para generar embeddings de frases y documentos con cabeceras separadas de query y document. Sobre esa base, el autor aplica trimming: se seleccionan las 32.768 entradas de vocabulario mas relevantes para el chino a partir del minado de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, se recortan las matrices de embedding y de la capa de salida al nuevo vocabulario y se conserva el resto de pesos del transformer.

No se documenta en la model card un reentrenamiento posterior ni un ajuste fino adicional tras el recorte; el procedimiento es puramente de reduccion de vocabulario, por lo que el modelo hereda el entrenamiento del original de IBM descrito en el paper `Granite Embedding Models` (arXiv:2502.20204). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, datos que corresponden al modelo base y no se detallan aqui.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y busqueda densa.
- Codificacion asimetrica mediante `encode_query` y `encode_document`, adecuada para retrieval.
- Calculo de similitudes con el metodo `similarity` de sentence-transformers.
- Soporte nativo en chino, con vocabulario optimizado para ese idioma.
- Compatibilidad con Text Embeddings Inference (TEI) y con endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un encoder, no un modelo generativo.

## Casos de uso

- Busqueda semantica en chino: indexar un corpus de documentos chinos con `encode_document` y recuperar los fragmentos mas relevantes ante una consulta con `encode_query`, aprovechando el bajo coste de almacenamiento de los vectores.
- RAG sobre documentacion interna: generar embeddings de chunks en chino para alimentar un sistema de recuperacion aumentada en un pipeline de preguntas y respuestas, con un modelo lo bastante pequeno para ejecutarse en CPU.
- Deduplicacion y clustering de textos: agrupar articulos, tickets o resenas en chino por similitud coseno para detectar duplicados o temas recurrentes.
- Clasificacion por vecino mas cercano: usar los embeddings como caracteristicas para un clasificador k-NN o una regresion logistica en tareas de moderacion o etiquetado en chino.
- Despliegue en entornos con recursos limitados: servir el modelo con TEI en contenedores pequenos o en hardware de gama baja, dado su tamano de 0,1 GB y sus 23,6 millones de parametros.
- Filtrado previo en pipelines multilingues: usar este modelo como primera etapa rapida para candidatos en chino y reservar un modelo mayor para la reordenacion.
- Sistemas de recomendacion de contenido: calcular similitud entre el perfil del usuario y articulos en chino para ordenar candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 (23,6 millones de parametros, aproximadamente 94 MB de pesos) y en torno a 0,5 GB contando activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo no requiere A100 ni H100 y funciona correctamente en GPU de gama de entrada.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) y tambien en CPU.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI) y endpoints compatibles; no se menciona soporte GGUF ni llama.cpp en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-zho-32768 | 23,6 M | no disponible | chino | Apache 2.0 | Hugging Face |
| ibm-granite/granite-embedding-107m-multilingual | 107,0 M | no disponible | multilingue | Apache 2.0 | Hugging Face |
| lbourdois/fineweb-2-trimming (dataset de referencia) | no aplica | no aplica | no aplica | no disponible | Hugging Face |

El modelo trimmed reduce el tamano un 77,96% y el vocabulario un 86,89% respecto al original de IBM, a costa de perder cobertura multilingue. No se dispone de datos de rendimiento comparado entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en chino, por lo que el rendimiento fuera de ese idioma puede degradarse de forma notable; la model card advierte explicitamente de que puede no funcionar bien en otras lenguas.
- No se han publicado evaluaciones propias del modelo trimmed: el rendimiento se asume similar al original de IBM en chino, pero no esta verificado.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de recuperaciones irrelevantes si el dominio de uso difiere del corpus de minado (fineweb-2).
- El sufijo `32768` del nombre sugiere una ventana de contexto de 32.768 tokens, pero la model card no lo confirma; conviene validar la longitud efectiva antes de usarlo en produccion.
- El modelo tiene 28 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM y del dataset de minado.
- Al ser un encoder, no genera texto ni soporta instrucciones; su unico uso valido es la produccion de embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-zho-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
