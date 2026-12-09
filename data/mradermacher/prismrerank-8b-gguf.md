# mradermacher/PrismRerank-8B-GGUF

## Resumen

PrismRerank-8B es un modelo de reranking (reordenación de documentos recuperados) construido sobre una base Qwen3 de 8.188.548.096 parámetros y publicado por el usuario flintglass. Este repositorio concreto, mradermacher/PrismRerank-8B-GGUF, contiene las cuantizaciones estáticas en formato GGUF del modelo original, generadas por mradermacher con el objetivo de facilitar su despliegue en entornos de inferencia local y en pipelines de recuperación aumentada por generación (RAG).

El modelo resuelve la segunda fase de un pipeline de retrieval: dado un conjunto de documentos candidatos devueltos por un buscador vectorial o léxico, el reranker asigna una puntuación de relevancia a cada par consulta-documento para reordenarlos antes de pasarlos al generador. Está etiquetado como "commercial-safe" y "zero-ms-marco", lo que sugiere un entrenamiento orientado a evitar dependencias de licencias restrictivas y a generalizar sobre corpus de recuperación difíciles.

La relevancia actual del modelo radica en su combinación de tamaño contenido (8B), licencia Apache 2.0, soporte multilingüe declarado para once idiomas (inglés, árabe, bengalí, finés, indonesio, japonés, coreano, ruso, suajili, telugu y tailandés) y disponibilidad en cuantizaciones que van desde 3,4 GB hasta 16,5 GB, lo que permite desplegarlo en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según etiqueta del repositorio) |
| Parametros totales | 8.188.548.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | multilingual, en, ar, bn, fi, id, ja, ko, ru, sw, te, th |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |
| Tamano del repo | 73,4 GB |
| Modelo base | flintglass/PrismRerank-8B |
| Dataset de entrenamiento | flintglass/PrismRetrieve-Hard-Corpus |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta "qwen3" y el número de parámetros. Se trata, por tanto, de una adaptación de un transformer decoder-only de la familia Qwen3, reorientado a la tarea de reranking. No se especifica si el reranking se implementa mediante una cabeza de clasificación sobre el token de pooling, mediante un modelo de cross-encoder generativo o mediante puntuación de logits; tampoco se detalla la longitud de contexto efectiva ni la estrategia de atención.

Respecto al entrenamiento, la model card únicamente referencia el dataset flintglass/PrismRetrieve-Hard-Corpus y las etiquetas "zero-ms-marco" y "commercial-safe", que apuntan a un corpus de recuperación difícil construido para evitar el sesgo de MS MARCO y a un filtrado de licencias compatibles con uso comercial. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reranking de documentos: puntuación de pares consulta-documento para reordenar resultados de un retrieval inicial.
- Recuperación aumentada por generación (RAG): integración como segunda etapa de filtrado en pipelines de búsqueda.
- Multilingüe: cobertura declarada de inglés, árabe, bengalí, finés, indonesio, japonés, coreano, ruso, suajili, telugu y tailandés, además de la etiqueta genérica "multilingual".
- Etiquetado como "conversational", lo que sugiere formato de plantilla de chat compatible con transformers.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") para despliegue gestionado.
- Capacidades de generación de texto heredadas de la base Qwen3, aunque el ajuste está orientado a reranking y no se documentan explícitamente.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Reranking en pipelines RAG corporativos: tras un retrieval híbrido (BM25 + embeddings) que devuelve 50-100 candidatos, el modelo reordena los 10-20 más relevantes antes de pasarlos al LLM generador, mejorando la precisión de las respuestas y reduciendo el contexto inyectado.
- Búsqueda semántica multilingüe: en organizaciones con documentación en inglés, japonés, árabe o ruso, el modelo puntúa pares consulta-documento entre idiomas, aprovechando su cobertura declarada de once lenguas.
- Atención al cliente con base de conocimiento: el reranker filtra artículos de ayuda y FAQs antes de que un modelo generativo componga la respuesta, reduciendo alucinaciones al limitar el contexto a los documentos mejor puntuados.
- Búsqueda legal o compliance: reordenación de fragmentos de contratos y normativa recuperados por similitud vectorial, priorizando los pasajes con mayor coincidencia semántica con la consulta del analista.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M (5,1 GB) o Q5_K_M (5,9 GB), el modelo cabe en GPUs consumer de 8-12 GB de VRAM, permitiendo prototipado local de pipelines de retrieval sin infraestructura cloud.
- Evaluación offline de sistemas de búsqueda: uso del reranker como juez de relevancia para medir la calidad de un índice vectorial o de un motor léxico antes de desplegar cambios en producción.
- Investigación en recuperación de información: al estar entrenado sobre un corpus "hard" y evitar MS MARCO, sirve como baseline para estudiar sesgos de benchmark en tareas de reranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,4 GB; Q4_K_S ~4,9 GB; Q4_K_M ~5,1 GB; Q5_K_M ~5,9 GB; Q6_K ~6,8 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB. Añadir entre 1 y 2 GB adicionales para el contexto KV cache según la longitud de secuencia.
- GPU recomendadas: para f16, una A100 40 GB o H100; para Q8_0, una RTX 4090 (24 GB) o A10G; para Q4_K_M y Q5_K_M, una RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 6 GB de VRAM usando Q4_K_S o Q4_K_M; en GPUs de 4 GB solo con Q2_K o Q3_K_S y contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI si se dispone de la plantilla de reranking adecuada.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del número de documentos a puntuar y de la longitud de cada par consulta-documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismRerank-8B (este) | 8,19 B | no disponible | Apache 2.0 | GGUF, safetensors | Reranker multilingüe, entrenado sobre PrismRetrieve-Hard-Corpus |
| BGE Reranker v2-m3 | ~0,6 B | 8.192 tokens | MIT | safetensors, ONNX | Reranker multilingüe ligero, muy extendido en RAG |
| Jina Reranker v2 | ~0,28 B | 1.024 tokens | CC BY-NC 4.0 | safetensors | Multilingüe, pero licencia no comercial |
| Qwen3-Reranker-8B | ~8 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Reranker oficial de la familia Qwen3, base probable de este modelo |

La comparativa se basa en características públicas de modelos de la misma categoría; no se dispone de resultados de benchmarks comparativos en la información proporcionada para cuantificar diferencias de rendimiento.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación (nDCG, MRR, Recall@k) en la información disponible, por lo que no es posible verificar su calidad frente a alternativas.
- El modelo hereda los sesgos del corpus PrismRetrieve-Hard-Corpus y de la base Qwen3; no se documenta ningún proceso de mitigación.
- Riesgo de alucinación: aunque el reranking es una tarea discriminativa, si se usa en modo generativo la puntuación puede ser inestable; se recomienda validar el formato de salida en producción.
- La longitud de contexto no está documentada, lo que impide garantizar el comportamiento con documentos largos o consultas multi-turno extensas.
- La cobertura multilingüe declarada incluye once idiomas, pero no se especifica el nivel de rendimiento por idioma; el castellano no aparece en la lista explícita, aunque la etiqueta "multilingual" podría cubrirlo.
- Licencia Apache 2.0 permite uso comercial, pero las cuantizaciones GGUF son obra de un tercero (mradermacher) y conviene verificar la cadena de licencias del modelo base.
- El repositorio GGUF tiene 73,4 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario para evitar consumo innecesario de almacenamiento.
- No se dispone de información sobre el proceso de entrenamiento (tokens, RLHF, dataset), lo que dificulta evaluar la robustez del modelo ante dominios especializados.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/PrismRerank-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismRerank-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Página de descargas del cuantizador: https://hf.tst.eu/model#PrismRerank-8B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
