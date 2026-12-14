# alphaedge-ai/granite-embedding-107m-ces-16384

## Resumen

`granite-embedding-107m-ces-16384` es un modelo de embeddings de frases (sentence-transformers) derivado de `ibm-granite/granite-embedding-107m-multilingual` de IBM, especializado para el checo mediante la tecnica de *trimming* de vocabulario. El autor del derivado es `alphaedge-ai`. El modelo resuelve el problema del coste de memoria y almacenamiento en sistemas de recuperacion de informacion (RAG, busqueda semantica) en checo: al reducir el vocabulario de 250.002 a 16.384 tokens, el numero de parametros cae de 106.994.304 a 17.284.992 (una reduccion del 83,84%), lo que se traduce en un footprint mucho menor para indexar y servir embeddings.

La arquitectura subyacente es XLM-RoBERTa (un encoder transformer), reentrenado parcialmente tras recortar la matriz de embeddings de entrada y salida para conservar solo los tokens relevantes en checo. La ventana de contexto implicita del nombre (16.384) corresponde al tamano de vocabulario recortado, no a la longitud de secuencia. El modelo se publica bajo licencia Apache 2.0 y esta pensado para tareas de similitud semantica y recuperacion en checo, no como modelo generativo.

Es relevante porque demuestra una via practica para abaratar despliegues multilingues: en lugar de servir un encoder de 107M parametros con vocabulario de 250k para un solo idioma, se sirve una version de 17M con el mismo comportamiento aproximado en checo, con menos memoria y menor latencia de indexacion. La contrapartida es que pierde capacidades en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), derivado por trimming de vocabulario |
| Parametros totales | 17.284.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el nombre "16384" se refiere al tamano de vocabulario, no a la ventana) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | checo (cs) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `granite-embedding-107m-multilingual` es un encoder XLM-RoBERTa entrenado por IBM para generar embeddings de frases y documentos, con soporte para `encode_query` y `encode_document` (embedding asimetrico query/documento). El derivado se obtiene mediante *trimming*: se calcula la frecuencia de tokens sobre un corpus de minado de 200.000 textos en checo provenientes del dataset `lbourdois/fineweb-2-trimming`, se seleccionan los 16.384 tokens mas relevantes y se recortan las matrices de embedding de entrada y de salida del vocabulario original de 250.002 tokens. Esto elimina el 93,45% del vocabulario y el 83,84% de los parametros totales.

No se documenta un reentrenamiento completo ni ajuste fino adicional tras el recorte: la model card indica que el modelo recortado "deberia comportarse de forma similar al original" en checo, lo que sugiere que se conservan los pesos del encoder y solo se recortan las matrices de vocabulario. No hay informacion sobre RLHF, DPO ni datos de entrenamiento adicionales en la informacion disponible.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion (pipeline `sentence-similarity`).
- Embedding asimetrico: API `encode_query` y `encode_document` para busqueda query-documento.
- Busqueda semantica y recuperacion densa (dense retrieval) en checo.
- Calculo de similitudes coseno entre consultas y fragmentos de texto.
- Soporte de integracion con `sentence-transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un encoder puro.
- Capacidad multilingue limitada: solo checo (el recorte elimina tokens de otros idiomas).

## Casos de uso

- Busqueda semantica en checo dentro de un corpus documental: se indexan los documentos con `encode_document` y se consulta con `encode_query`, aprovechando el bajo footprint (17M parametros) para indexar grandes volumenes con poca RAM.
- RAG (retrieval-augmented generation) sobre documentacion en checo: el modelo actua como retriever denso que alimenta a un LLM generativo; su tamano reducido permite servirlo junto al generador en la misma GPU.
- Clasificacion y deduplicacion de textos checos: se calculan embeddings y se agrupan por similitud coseno para detectar duplicados o agrupar noticias/documentos.
- Sistemas de recomendacion de contenido en checo: se embeben items y usuarios y se ordenan por similitud semantica con bajo coste de almacenamiento del indice vectorial.
- Filtrado de spam o moderacion semantica en checo: comparacion de mensajes contra un conjunto de referencia de ejemplos etiquetados.
- Despliegue en entornos con recursos limitados (edge, CPU, contenedores pequenos): con 17M parametros y safetensors de ~0,1 GB, cabe en memoria muy ajustada y permite inferencia en CPU con latencia baja.
- Evaluacion de similitud de pares de frases en checo (paraphrase detection, STS) en pipelines de control de calidad de traducciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo recortado "deberia comportarse de forma similar al original" en checo, sin cifras de MMLU, MTEB ni STS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17M parametros, ~70 MB de pesos); en fp16 ~35 MB. El repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada son suficientes.
- Cabe en GPU consumer y en CPU: si, en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), Hugging Face Inference Endpoints (tag `endpoints_compatible`), ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano (17M parametros) se espera throughput alto y latencia de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-ces-16384 | 17,28M | 16.384 | checo | Apache 2.0 | no disponible |
| ibm-granite/granite-embedding-107m-multilingual (base) | 106,99M | 250.002 | multilingue | Apache 2.0 | no disponible |
| Otras variantes trimmed del mismo autor | no disponible | no disponible | por idioma | Apache 2.0 | no disponible |

El modelo base es la referencia directa: mismo comportamiento esperado en checo con un 83,84% menos de parametros, a costa de perder cobertura en otros idiomas. No se dispone de datos de benchmarks para comparar calidad de recuperacion frente al base ni frente a alternativas como multilingual-e5 o bge-m3 en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta checo: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento en otros idiomas sera deficiente.
- El nombre "16384" se refiere al vocabulario recortado, no a la longitud de contexto; no confundir con ventana de 16k tokens.
- No hay benchmarks publicados que confirmen la equivalencia de calidad con el modelo base; la afirmacion de "comportamiento similar" es del autor y no esta cuantificada.
- Riesgo de degradacion en dominios con vocabulario especializado (terminologia tecnica, nombres propios, codigo) cuyos tokens hayan sido eliminados del vocabulario.
- Riesgo de alucinacion no aplica directamente (no es generativo), pero si puede producir embeddings pobres para textos fuera de dominio.
- Para uso comercial, la licencia Apache 2.0 lo permite sin restricciones adicionales conocidas; verificar la licencia del modelo base (Apache 2.0) y del dataset de minado.
- Modelo con muy poca adopcion (32 descargas, 0 likes) y creado recientemente: sin validacion comunitaria ni soporte documentado mas alla de la model card.
- No apto para generacion de texto, razonamiento, codigo ni tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-ces-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
