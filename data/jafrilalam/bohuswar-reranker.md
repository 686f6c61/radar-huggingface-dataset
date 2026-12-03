# jafrilalam/bohuswar-reranker

## Resumen

Bohuswar Reranker (বহুস্বর) es un cross-encoder especializado en el reordenamiento de candidatos para busqueda de informacion en bengalí dialectal. Lo desarrolla el usuario jafrilalam y parte del modelo base BAAI/bge-reranker-v2-m3 (arquitectura XLM-RoBERTa), al que se ha aplicado un ajuste fino completo sobre pares de frases dialecto-estandar. Su proposito es resolver un problema concreto: los recuperadores multilingues genericos no entienden bien textos en dialectos como chittagoniano, sylheti, noakhali, barishal o mymensingh, ni sus variantes romanizadas (banglish).

El modelo recibe una consulta y un candidato de forma conjunta y devuelve una unica puntuacion de relevancia. Esta pensado como segunda etapa de un pipeline de recuperacion: primero un embedder o BM25 recupera unas 50 candidaturas y despues este reranker las reordena. Con un recuperador generico como Qwen3-Embedding-0.6B, mejora el MRR@10 de 0,537 a 0,692, y el R@1 de 0,477 a 0,681.

Con 567 millones de parametros, licencia Apache 2.0 y un coste de entrenamiento de aproximadamente una hora en una NVIDIA T4, es un modelo ligero y facil de desplegar. Es relevante ahora porque cubre un nicho practico (atencion al cliente y busqueda en bengalí dialectal) que los modelos multilingues genericos cubren mal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (fine-tune de BAAI/bge-reranker-v2-m3) |
| Parametros totales | 567.755.777 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | entrenado con max_length 256; longitud nativa del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | bn (bengalí), con dialectos chittagoniano, sylheti, noakhali, barishal y mymensingh, en escritura bengalí y romanizada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un cross-encoder construido sobre XLM-RoBERTa, inicializado desde BAAI/bge-reranker-v2-m3 y ajustado completamente. A diferencia de un bi-encoder, procesa consulta y candidato de forma conjunta, lo que le permite modelar la interaccion entre ambos y detectar correspondencias dialecto-estandar que un embedder por separado no captura.

El entrenamiento usa el corpus paralelo Vashantor (barishal, chittagong, noakhali y sylhet, en escritura bengalí y romanizada), dejando mymensingh fuera como dialecto no visto. Se generaron 15.923 consultas, cada una con un positivo y los 4 negativos mas duros extraidos del top 30 de Bohuswar Embed, lo que da 79.615 pares en total. La perdida es entropia cruzada binaria con peso positivo de aproximadamente 4 para compensar el desbalance de clases. Configuracion: 1 epoca, learning rate 1e-5, batch size 8, max length 256, 10 % de warmup, optimizador Adafactor, fp16 y semilla 42. El entrenamiento completo se ejecuto en una sola NVIDIA T4 en aproximadamente una hora. No se menciona RLHF ni DPO.

## Capacidades

- Puntuacion de relevancia consulta-candidato en un unico paso (cross-encoding), devolviendo un score por par.
- Comprension de bengalí dialectal: chittagoniano, sylheti, noakhali, barishal y mymensingh.
- Manejo de texto en escritura bengalí y en romanizacion (banglish).
- Reordenamiento de listas de candidatos mediante `rank()` con devolucion de documentos ordenados.
- Uso como puntuador de pares dialecto-estandar para validar coincidencias (por ejemplo, mensaje de usuario frente a entrada de FAQ).
- Integracion con sentence-transformers y text-embeddings-inference.
- No incluye tool calling, function calling, capacidades de agente, vision ni audio: es un modelo de ranking, no generativo.

## Casos de uso

- Busqueda en atencion al cliente en bengalí dialectal: dado un mensaje del usuario en chittagoniano o banglish, recuperar primero candidatos con un embedder y reordenarlos aqui para devolver la FAQ o articulo correcto. Adecuado porque el modelo entiende la variante dialectal que el recuperador generico no captura.
- Segunda etapa de un pipeline RAG: con BM25 o Qwen3-Embedding-0.6B como primera etapa, el reranker eleva el MRR@10 de 0,537 a 0,692, lo que mejora la calidad de las respuestas generadas aguas abajo.
- Verificacion de coincidencia mensaje-FAQ: usar el score del par para comprobar si un mensaje entrante corresponde a una entrada conocida antes de enrutarlo.
- Moderacion y deduplicacion de contenido: ordenar o agrupar mensajes dialectales similares puntuando pares con el cross-encoder.
- Sistemas de busqueda interna para comunidades bangladesies: indexar documentacion en bengalí estandar y consultarla con lenguaje coloquial o romanizado.
- Filtrado de candidatos en pipelines de traduccion o normalizacion dialecto-estandar: seleccionar la frase estandar mas probable para una consulta dialectal dada.
- Evaluacion de calidad de recuperadores: usar el reranker como referencia para medir si un embedder nuevo ordena correctamente candidatos dialectales.

## Benchmarks y rendimiento

Tarea: para cada consulta dialectal, ordenar la frase estandar correcta entre 2.507 candidatos; la primera etapa devuelve el top 50. Mymensingh no se vio en entrenamiento.

| Primera etapa | Reranker | Test R@1 | Test MRR@10 | MRR@10 dialecto no visto |
|---|---|---|---|---|
| Base Qwen3-Embedding-0.6B | base bge-reranker-v2-m3 | 0,477 | 0,537 | 0,668 |
| Base Qwen3-Embedding-0.6B | Bohuswar Reranker | 0,681 | 0,692 | 0,815 |
| Bohuswar Embed | base bge-reranker-v2-m3 | 0,562 | 0,647 | 0,753 |
| Bohuswar Embed | ninguno | 0,966 | 0,979 | 0,994 |
| Bohuswar Embed | Bohuswar Reranker | 0,968 | 0,980 | 0,991 |

Con el embedder base como primera etapa, R@1 (0,681) queda cerca de R@10 (0,705): cuando la frase correcta esta en la lista de candidatos, el reranker casi siempre la coloca primera. La mayoria de los fallos provienen de la primera etapa. Con Bohuswar Embed como primera etapa, el reranker apenas aporta (0,979 a 0,980).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2 GB en fp16 (567 M de parametros); menos de 1 GB en cuantizacion de 8 bits, si se dispone de ella.
- GPU recomendadas: NVIDIA T4, RTX 3090, RTX 4090, A10, L4, A100 o H100; el modelo es pequeno y no requiere GPU de gama alta.
- Cabe en practicamente cualquier GPU de consumo con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU para volumenes bajos.
- Opciones de despliegue: sentence-transformers (CrossEncoder), text-embeddings-inference (el modelo declara compatibilidad con endpoints), y frameworks que acepten safetensors con arquitectura XLM-RoBERTa.
- Latencia y throughput: no se han publicado mediciones. El entrenamiento en una T4 tardo aproximadamente una hora para 79.615 pares, lo que da una idea del orden de magnitud, pero no sustituye una medicion de inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bohuswar Reranker | 567 M | 256 (entrenamiento) | Cross-encoder dialecto-estandar bn | apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | no disponible en la informacion | no disponible | Cross-encoder multilingue generico | no disponible en la informacion | Hugging Face |
| Qwen3-Embedding-0.6B | 0,6 B (aprox.) | no disponible | Embedder multilingue (bi-encoder) | no disponible en la informacion | Hugging Face |
| Bohuswar Embed | no disponible en la informacion | no disponible | Embedder especializado en dialectos bn | no disponible en la informacion | Hugging Face |

Comparado con el reranker base bge-reranker-v2-m3, Bohuswar Reranker mejora claramente en dialectos: con Qwen3-Embedding-0.6B como primera etapa sube el MRR@10 de 0,537 a 0,692, mientras que el base baja a 0,647 cuando se usa tras Bohuswar Embed. Frente a un embedder como Qwen3-Embedding-0.6B, la diferencia es de proposito: uno recupera y el otro reordena. No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo con frases conversacionales cortas de un unico dataset; los pasajes largos no se han probado.
- Cubre unicamente cinco dialectos; otros dialectos del bengalí no estan contemplados.
- Los negativos duros se minaron automaticamente y algunos son parafrasis reales, por lo que el modelo puede penalizar parafrasis validas que difieran solo en pronombre o formas de cortesia.
- Los resultados provienen de una sola ejecucion de entrenamiento; no hay validacion cruzada ni multiples semillas.
- Los scores son muy confiados (casi todos cerca de 1 o de 0) y las parafrasis cercanas pueden obtener ambos valores proximos a 1,0; no debe usarse un umbral fijo para decidir que no existe respuesta sin calibrarlo con datos propios.
- Riesgo de alucinacion no aplica en sentido generativo (no produce texto), pero si puede ordenar mal candidatos cuando la primera etapa no incluye la respuesta correcta.
- La licencia del modelo es apache-2.0, pero el autor advierte de revisar los terminos del corpus Vashantor antes de cualquier uso comercial.
- El checkpoint actual corresponde a la etiqueta `sentence-ebb5835c4fe5`; conviene fijarlo con `revision` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jafrilalam/bohuswar-reranker
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Embedder complementario: https://huggingface.co/jafrilalam/bohuswar-embed
- Corpus Vashantor: https://data.mendeley.com/datasets/bj5jgk878b
