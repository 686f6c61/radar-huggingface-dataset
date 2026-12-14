# alphaedge-ai/Qwen3-Embedding-ast-16384

## Resumen

Qwen3-Embedding-ast-16384 es un modelo de embeddings de texto derivado de Qwen/Qwen3-Embedding-0.6B, publicado por alphaedge-ai y optimizado para la lengua asturiana mediante reduccion de vocabulario (tecnica de trimming). El resultado es un modelo un 23,25 % mas pequeno que el original, con 457.244.672 parametros frente a los 595.776.512 del modelo base, y un vocabulario de 16.384 tokens frente a 151.669.

El modelo resuelve el problema de desplegar un encoder de embeddings en un idioma de bajos recursos sin cargar todo el vocabulario multilingue del modelo original. Al eliminar los tokens poco frecuentes en asturiano, reduce el consumo de memoria y el tamano del repositorio (0,9 GB) manteniendo un comportamiento esperado similar al original para ese idioma.

Es relevante porque demuestra una via practica de adaptacion de modelos de embeddings multilingues a idiomas minoritarios: en lugar de reentrenar, se recorta el vocabulario a partir de un corpus de minado de 63.347 textos. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de busqueda semantica y RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia Qwen3-Embedding), derivado por trimming de vocabulario |
| Parametros totales | 457.244.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizable, pero la model card no detalla formatos) |
| Idiomas soportados | Asturiano (ast) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-0.6B, un encoder de la familia Qwen3 orientado a tareas de similitud semantica y recuperacion. Sobre ese modelo base se aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario de 151.669 a 16.384 tokens (una reduccion del 89,20 %), lo que elimina los embeddings de tokens poco relevantes para el asturiano y reduce el numero de parametros en un 23,25 %.

El proceso de seleccion de tokens se basa en un corpus de minado de 63.347 textos procedente del dataset lbourdois/fineweb-2-trimming. No se indica en la informacion disponible si hubo un reentrenamiento adicional tras el recorte ni detalles sobre el regimen de entrenamiento, funcion de perdida o datos de ajuste. La model card advierte explicitamente de que el modelo puede rendir peor en otros idiomas distintos del asturiano, ya que los tokens eliminados no estaban presentes en el vocabulario final.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (pipeline sentence-similarity).
- Codificacion separada de consultas y documentos mediante `encode_query` y `encode_document`, lo que permite configurar prefijos distintos para cada rol.
- Calculo de similitudes y ranking de documentos frente a una consulta.
- Uso como modelo de embeddings en pipelines de busqueda semantica y RAG.
- Compatibilidad con la libreria sentence-transformers y con Text Embeddings Inference (tag text-embeddings-inference y endpoints_compatible).
- Capacidad multilingue limitada: el modelo esta especializado en asturiano y no se garantiza su rendimiento en otras lenguas.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en asturiano: indexar un corpus de documentos en asturiano y recuperar los fragmentos mas relevantes para una consulta mediante similitud coseno entre embeddings de consulta y de documento. El modelo es adecuado porque su vocabulario esta recortado especificamente para ese idioma.
- RAG sobre documentacion en asturiano: usar el modelo como encoder de recuperacion en un pipeline de generacion aumentada, reduciendo el coste de memoria frente al modelo base de 0,6B al tener un 23,25 % menos de parametros.
- Clasificacion y agrupamiento de textos: generar embeddings de un conjunto de textos en asturiano y aplicar clustering o clasificacion por vecino mas cercano para organizar contenidos (noticias, foros, documentacion administrativa).
- Deduplicacion y deteccion de near-duplicates: comparar embeddings de articulos o registros para identificar contenidos repetidos en un corpus en asturiano.
- Sistemas de recomendacion de contenido: representar items y preferencias de usuario como vectores y ordenar candidatos por similitud semantica.
- Despliegue en entornos con recursos limitados: al ocupar menos memoria que el modelo base, es adecuado para servir embeddings en CPU o en GPUs de gama media mediante Text Embeddings Inference.
- Evaluacion de similitud entre pares de frases: usar `model.similarity` para puntuar pares de textos en tareas de validacion o anotacion linguistica en asturiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia rendir de forma similar al original" en asturiano, sin cifras concretas de MMLU, MTEB ni otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 457 millones de parametros en precision completa (fp32) serian aproximadamente 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, calculo orientativo no confirmado por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer de gama media y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2 GB de VRAM en fp16, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: sentence-transformers (libreria declarada), Text Embeddings Inference (tag text-embeddings-inference) y endpoints compatibles (tag endpoints_compatible). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/Qwen3-Embedding-ast-16384 | 457.244.672 | 16.384 | no disponible | ast | Apache 2.0 |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | 151.669 | no disponible | multilingue | Apache 2.0 |
| Otros modelos de embeddings para asturiano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base Qwen/Qwen3-Embedding-0.6B: el recortado reduce un 23,25 % los parametros y un 89,20 % el vocabulario, a cambio de perder cobertura en idiomas distintos del asturiano. No se dispone de datos de rendimiento comparado entre ambos.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del asturiano: los tokens eliminados del vocabulario no estaban presentes en el corpus de minado, por lo que el modelo no es adecuado para uso multilingue general.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero si existe riesgo de recuperaciones erroneas si el corpus de minado no representa el dominio de uso.
- Sesgos: no se documentan sesgos conocidos, pero el corpus de minado (63.347 textos de fineweb-2) puede introducir sesgos de dominio y de registro linguistico.
- Longitud de contexto no documentada: no se indica la ventana maxima de tokens, lo que dificulta planificar el troceado de documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar las atribuciones del modelo base y del metodo de trimming.
- Caveat para produccion: la model card no reporta evaluaciones cuantitativas; se recomienda validar el modelo en el dominio concreto antes de sustituir al modelo base.
- El modelo tiene un uso muy limitado en el Hub (10 descargas, 0 likes) y fue creado en 2026, por lo que la comunidad de validacion es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-ast-16384
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Qwen3 Embedding: https://arxiv.org/abs/2506.05176
