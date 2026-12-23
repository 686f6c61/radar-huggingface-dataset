# alphaedge-ai/embeddinggemma-war-16384

## Resumen

`embeddinggemma-war-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, publicado por el usuario `alphaedge-ai`. Se trata de una version "trimmed" (podada) del modelo original, optimizada especificamente para el idioma waray (war), mediante la reduccion del vocabulario del tokenizador de 262.144 a 12.907 tokens. El resultado es un modelo un 62,23 % mas pequeno en parametros (116,1 M frente a 307,6 M) y con un vocabulario un 95,08 % menor, manteniendo la arquitectura original de Gemma 3 text.

El modelo resuelve el problema de eficiencia en la generacion de embeddings para un idioma de bajos recursos como el waray: al eliminar los tokens del vocabulario original que no aparecen en el corpus del idioma, se reduce el tamano del modelo y se acelera la inferencia sin perder cobertura linguistica para ese idioma. Es relevante para desarrolladores que necesitan busqueda semantica, recuperacion de informacion o clustering de textos en waray con un modelo ligero desplegable en entornos con recursos limitados.

El modelo se distribuye en formato safetensors con la libreria `sentence-transformers` y es compatible con `text-embeddings-inference` y endpoints. Cuenta con 33 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (transformer), derivada de `google/embeddinggemma-300m` |
| Parametros totales | 111.449.088 (metadatos del Hub); 116.167.680 segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base relation es "quantized", pero no se detallan tipos) |
| Idiomas soportados | Waray (war) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una version podada de `google/embeddinggemma-300m`, que a su vez se basa en la arquitectura Gemma 3 text. La poda se realizo mediante la tecnica de "trimming" descrita en el blog de Hugging Face, que consiste en reducir el vocabulario del tokenizador a los tokens relevantes para un idioma concreto y ajustar las matrices de embeddings y de salida en consecuencia. En este caso, el corpus de mineria de waray contiene 9.998 tokens distintos; se conservaron todos ellos junto con los tokens especiales, los tokens de fallback de bytes y los tokens de merge BPE intermedios necesarios, dando un total de 12.907 tokens (a pesar de que el nombre del repositorio indica 16384).

El proceso de mineria utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es la reduccion del vocabulario en un 95,08 %, lo que reduce el tamano del modelo en un 62,23 % y disminuye el coste computacional de la capa de embeddings.

## Capacidades

- Generacion de embeddings de frases y documentos para tareas de similitud semantica.
- Soporte de `encode_query` y `encode_document` para recuperacion asimetrica.
- Calculo de similitudes y ranking entre consultas y documentos.
- Capacidades multilingues limitadas al waray (war), segun la etiqueta de idioma del modelo.
- Compatible con `sentence-transformers`, `text-embeddings-inference` y endpoints.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en waray: el modelo genera embeddings de consultas y documentos en waray, permitiendo recuperar pasajes relevantes mediante similitud coseno en un indice vectorial. Su tamano reducido (116 M de parametros) facilita el despliegue en servidores modestos.
- Clustering de textos en waray: agrupar noticias, articulos o comentarios en waray por tematica usando los embeddings generados, con un coste de inferencia bajo gracias al vocabulario podado.
- Sistemas de recomendacion de contenido en waray: calcular similitudes entre items (articulos, videos, productos) para sugerir contenido relacionado en un idioma de bajos recursos.
- Deduplicacion y near-duplicate detection: identificar documentos casi identicos en corpus en waray mediante la comparacion de embeddings, util en pipelines de limpieza de datos.
- RAG (retrieval-augmented generation) para waray: usar el modelo como retriever en un pipeline RAG donde el generador sea un modelo multilingue, aprovechando la ventana de contexto no especificada y la eficiencia del retriever.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas descriptivas en waray para clasificar documentos sin entrenamiento supervisado.
- Analisis de similitud entre consultas de usuarios: en un motor de busqueda interno, ordenar resultados por relevancia semantica en waray.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 116 M de parametros en fp32 el modelo ocupa aproximadamente 0,46 GB, y en fp16 aproximadamente 0,23 GB. El tamano del repositorio es de 0,4 GB.
- GPU recomendadas: no disponible. Por su tamano, cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, por su reducido numero de parametros (116 M).
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference`, endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-war-16384 | 116,2 M (model card) / 111,4 M (Hub) | 12.907 | No disponible | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | 262.144 | No disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para waray | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es con el modelo base `google/embeddinggemma-300m`: el modelo podado reduce parametros en un 62,23 % y vocabulario en un 95,08 %, a cambio de perder cobertura de idiomas distintos del waray. No se dispone de informacion sobre otros modelos de embeddings especificos para waray.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en waray (war); su rendimiento en otros idiomas no esta garantizado y probablemente sea degradado tras la poda del vocabulario.
- El nombre del repositorio indica 16384, pero el vocabulario real es de 12.907 tokens; hay que tenerlo en cuenta al integrarlo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la calidad de los embeddings frente al modelo original.
- Riesgo de alucinacion: no aplica directamente a un modelo de embeddings, pero la calidad de la recuperacion depende de la representacion; sin benchmarks no se puede evaluar el riesgo de recuperaciones erroneas.
- Restricciones de licencia: el uso esta gobernado por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- La model card no detalla la longitud de contexto soportada, lo que limita la planificacion de pipelines con documentos largos.
- El modelo tiene 33 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- La relacion con el modelo base es "quantized" segun los metadatos, pero no se especifican los tipos de cuantizacion aplicados.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-war-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
