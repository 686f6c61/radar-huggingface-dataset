# aoikamishiro/japanese-reranker-base-v2-GGUF

## Resumen

`japanese-reranker-base-v2-GGUF` es una conversion a formato GGUF (en precision F16) del modelo `hotchpotch/japanese-reranker-base-v2`, un reranker de texto en japones basado en la arquitectura ModernBERT. La publica el usuario aoikamishiro y no constituye una distribucion oficial del autor original. Su proposito es permitir ejecutar el reranker en llama.cpp, tanto en CPU como en GPU, sin necesidad de un entorno de Transformers.

El modelo resuelve la tarea de reordenar (reranking) una lista de documentos candidatos segun su relevancia para una consulta dada, devolviendo una puntuacion logit por par consulta-documento. Es relevante en pipelines de busqueda y RAG en japones, donde un retriever inicial (BM25, embeddings) recupera candidatos y este modelo los reordena con mayor precision semantica.

La conversion mantiene las 132.403.713 parametros del modelo base, exporta el tokenizer Unigram a la representacion que entiende llama.cpp y aplica una plantilla de entrada que replica la del original. El repo ocupa 0,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), tarea text-ranking |
| Parametros totales | 132.403.713 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 (configuracion de ejemplo con `-c 8192`; el limite del modelo base no se detalla en la informacion) |
| Tipos de cuantizacion | F16 (unica incluida en el repo) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (uso con llama.cpp) |

## Arquitectura y entrenamiento

Se trata de una conversion de pesos, no de un entrenamiento nuevo. El autor indica explicitamente que no se anadio entrenamiento adicional: los pesos se transformaron a F16. El modelo base es `hotchpotch/japanese-reranker-base-v2`, un reranker en japones de tipo ModernBERT con 132.403.713 parametros.

La conversion se realizo a partir de la revision `f21b54987ac864d7a355f3384bf05d0939e31cb1` del modelo original, usando el script `convert_hf_to_gguf.py` de llama.cpp (commit `7b923e60af99239b876f33c192b736623ab573cf`), con modificaciones en la exportacion del tokenizer. Como el tokenizer original es Unigram, se configuro `tokenizer.ggml.model` como `t5` (el tratamiento Unigram de llama.cpp) y se desactivo el anadido de espacio inicial. Ademas se incorpora la plantilla de ordenacion `<s>{query}</s><s>{document}</s>` para que la forma de entrada coincida con la del modelo original.

## Capacidades

- Reordenacion de documentos (reranking) para una consulta dada, devolviendo una puntuacion de relevancia por documento.
- Puntuaciones en formato logit (sin aplicar sigmoid), tal como expone el endpoint `/v1/rerank` de llama-server.
- Integracion con llama.cpp mediante el modo `--rerank` de `llama-server`.
- Funciona sobre pares consulta-documento en japones; no es un modelo generativo.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio segun la informacion disponible.
- Capacidad de extraccion de caracteristicas (tag `feature-extraction` en metadatos del Hub).

## Casos de uso

- RAG en japones: tras una recuperacion inicial con BM25 o un modelo de embeddings, usar este reranker para ordenar los candidatos y pasar solo los mejor puntuados al modelo generador, mejorando la precision de las respuestas.
- Busqueda empresarial interna: reordenar resultados de bases documentales japonesas (procedimientos, manuales) segun la consulta del empleado.
- Soporte al cliente con base de conocimiento: priorizar articulos relevantes para una pregunta en japones antes de mostrarlos o usarlos como contexto.
- Sistemas de preguntas y respuestas sobre documentacion tecnica: ordenar fragmentos de manuales y fichas por relevancia.
- Filtrado de resultados en motores de busqueda propios: integrar el endpoint `/v1/rerank` de llama-server en una API de busqueda existente para reordenar los top-N recuperados.
- Despliegue en entornos sin GPU o con recursos limitados: al estar en GGUF y ejecutarse en llama.cpp (el autor valido en CPU), permite reranking en servidores modestos sin pila de Transformers.
- Evaluacion de calidad de recuperacion: obtener scores logit por par consulta-documento para analizar y calibrar pipelines de busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor incluye una comparacion de fidelidad numerica entre la conversion y el modelo original (Transformers, float32), que no es una evaluacion de precision de reranking:

| Comparacion | Resultado |
|---|---|
| Diferencia de puntuacion (logit) en 96 pares de consulta y fragmento de documentacion tecnica japonesa sin saltos de linea | Maximo 0,0028 |
| Orden de 8 documentos con 12 consultas | Identico en las 12 consultas |

La validacion se realizo en CPU con llama-server; no se comprobo en GPU.

## Requisitos de hardware

- El repo contiene unicamente pesos F16; el tamano del repo es de 0,3 GB, por lo que la VRAM/RAM necesaria para cargar el modelo es del orden de unos cientos de MB.
- Al ser un modelo de 132 millones de parametros, cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y tambien en CPU.
- Despliegue mediante `llama-server` con los parametros `--rerank -c 8192 -b 8192 -ub 8192`.
- Exposicion de la API en `/v1/rerank` con peticiones JSON que incluyen `query` y `documents`.
- No se proporcionan datos de latencia ni throughput en la informacion disponible.
- No se indica compatibilidad con vLLM, Ollama o TGI (el formato GGUF apunta a llama.cpp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| aoikamishiro/japanese-reranker-base-v2-GGUF | 132.403.713 | 8192 (config. de ejemplo) | GGUF F16 | MIT | Conversion no oficial para llama.cpp |
| hotchpotch/japanese-reranker-base-v2 | 132.403.713 | no disponible en la informacion | Transformers | MIT | Modelo original, para Transformers |
| Otros rerankers en japones | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- No es una distribucion oficial del autor del modelo original; puede haber diferencias debidas a la conversion.
- Limitacion del tokenizer en llama.cpp: los saltos de linea, tabuladores, emojis y algunos kanji poco frecuentes (por ejemplo, el caracter de la variante de吉, U+20BB7) se tokenizan de forma distinta al modelo original. El autor recomienda sustituir saltos de linea y tabuladores por espacios antes de enviar los textos.
- Las puntuaciones devueltas son logits (sin sigmoid); quien necesite probabilidades debe aplicar la funcion sigmoid.
- Solo japones; no se documenta soporte multilingue.
- Riesgo de alucinacion no aplica de forma directa al ser un modelo de ranking, pero las puntuaciones pueden estar mal calibradas para dominios muy distintos al de entrenamiento del modelo base.
- La validacion numerica frente al original se hizo solo en CPU y con un conjunto reducido (96 pares, 12 consultas sobre 8 documentos); no hay evaluacion en GPU ni benchmarks de precision.
- No se han publicado benchmarks de calidad de reranking en la informacion disponible.
- Licencia MIT permite uso comercial, pero el copyright del modelo base pertenece a su autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aoikamishiro/japanese-reranker-base-v2-GGUF
- Modelo base: https://huggingface.co/hotchpotch/japanese-reranker-base-v2
- Repositorio llama.cpp (referencia de la conversion): https://github.com/ggml-org/llama.cpp
