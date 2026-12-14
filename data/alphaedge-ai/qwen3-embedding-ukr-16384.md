# alphaedge-ai/Qwen3-Embedding-ukr-16384

## Resumen

Qwen3-Embedding-ukr-16384 es un modelo de embeddings de texto derivado de Qwen/Qwen3-Embedding-0.6B, publicado por alphaedge-ai y optimizado para ucraniano mediante reduccion de vocabulario (trimming). El modelo conserva la arquitectura y los pesos del original, pero recorta el vocabulario de 151.669 a 16.384 tokens, lo que reduce el numero de parametros un 23,25% (de 595.776.512 a 457.244.672) y el espacio en disco a 0,9 GB.

La relevancia practica esta en el ahorro de memoria y en la especializacion linguistica: al eliminar los tokens poco frecuentes en ucraniano, la matriz de embeddings de entrada se reduce drasticamente, lo que permite desplegar un modelo de similitud semantica de calidad en entornos con recursos limitados. El modelo se distribuye en formato safetensors, es compatible con sentence-transformers y text-embeddings-inference, y se publica bajo licencia Apache 2.0.

La contrapartida es que el modelo pierde cobertura multilingue: los tokens eliminados no estan disponibles, por lo que su rendimiento fuera del ucraniano sera degradado. El nombre "16384" hace referencia al tamano del vocabulario resultante, no a la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) derivado de Qwen3-Embedding-0.6B, con vocabulario recortado |
| Parametros totales | 457.244.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB |
| Vocabulario | 16.384 tokens (original: 151.669; reduccion del 89,20%) |
| Modelo base | Qwen/Qwen3-Embedding-0.6B |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de la familia Qwen3-Embedding, obtenido mediante la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". El proceso consiste en identificar los tokens del vocabulario original que aparecen con menor frecuencia en un corpus de ucraniano y eliminar sus filas correspondientes de la matriz de embeddings de entrada y de la capa de salida, reduciendo el vocabulario de 151.669 a 16.384 tokens. No se ha realizado un reentrenamiento completo: los pesos restantes se conservan del modelo base.

El corpus utilizado para la mineria de tokens fue lbourdois/fineweb-2-trimming, con 200.000 textos en ucraniano. La reduccion de parametros resultante es del 23,25% (de 595.776.512 a 457.244.672 parametros) y la reduccion de vocabulario del 89,20%. No se documentan detalles adicionales sobre datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas especificas del proceso de trimming mas alla de la seleccion de tokens por frecuencia.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion en ucraniano.
- Soporte de codificacion diferenciada de consultas y documentos mediante `encode_query` y `encode_document` de sentence-transformers.
- Calculo de similitudes y ranking de documentos mediante `model.similarity`.
- Compatible con text-embeddings-inference y con endpoints compatibles del Hub.
- Capacidad multilingue limitada al ucraniano: el vocabulario recortado elimina tokens de otros idiomas.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en corpus ucranianos: el modelo genera embeddings de consultas y documentos para un motor de recuperacion vectorial; su reducido tamano (0,9 GB) permite indexar y consultar en entornos con poca memoria.
- Sistemas de preguntas y respuestas sobre documentacion en ucraniano: se codifican fragmentos de documentos y se recuperan los mas similares a la pregunta del usuario antes de pasarlos a un LLM generador.
- Deduplicacion y agrupamiento de textos: la similitud entre embeddings permite detectar articulos o registros duplicados en bases de datos en ucraniano.
- Clasificacion de textos por similitud con prototipos: se codifican frases de referencia por categoria y se asigna la categoria mas cercana a cada texto nuevo.
- Recomendacion de contenido: se calculan embeddings de articulos o productos en ucraniano y se recomiendan los mas similares al historial del usuario.
- Filtrado de spam o moderacion: comparando la similitud de mensajes con embeddings de ejemplos etiquetados se puede construir un clasificador ligero sin entrenamiento adicional.
- RAG en aplicaciones locales: al caber en GPU de consumo y en CPU, es adecuado para pipelines de recuperacion en despliegues de borde con contenido en ucraniano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo "deberia comportarse de forma similar al original" en ucraniano, pero no aporta cifras de MMLU, MTEB ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,8 GB para 457 millones de parametros, mas overhead de activaciones.
- En fp16/bf16: aproximadamente 0,9 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo y en CPU: al ser un modelo de 0,46 mil millones de parametros, la inferencia en CPU es viable para lotes pequenos.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference, y cualquier runtime que cargue safetensors; no se documentan conversiones a GGUF ni a Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/Qwen3-Embedding-ukr-16384 | 457.244.672 | 16.384 | ucraniano | Apache 2.0 | Version recortada del base; 23,25% menos parametros |
| Qwen/Qwen3-Embedding-0.6B | 595.776.512 | 151.669 | multilingue | Apache 2.0 | Modelo base original, cobertura multilingue completa |
| Otros modelos de embeddings para ucraniano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa principal es frente al modelo base: el recorte reduce el tamano un 23,25% y el vocabulario un 89,20%, a costa de perder cobertura de otros idiomas. No se dispone de datos de rendimiento comparado con alternativas especializadas en ucraniano.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en ucraniano; el rendimiento en otros idiomas sera degradado y no debe asumirse equivalencia con el modelo base fuera del ucraniano.
- No se han publicado benchmarks que confirmen el rendimiento en ucraniano; la afirmacion de la model card de que "deberia comportarse de forma similar" no esta respaldada por cifras.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la similitud semantica puede producir recuperaciones erroneas si el corpus contiene textos ambiguos.
- La longitud de contexto no esta documentada en la informacion disponible; no se debe asumir la del modelo base sin verificarla.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Embedding-0.6B tiene su propia licencia que conviene verificar antes de redistribuir.
- El modelo tiene 27 descargas y 0 likes en el Hub; es un artefacto reciente con poca validacion comunitaria.
- No se documentan cuantizaciones oficiales ni soporte en GGUF/Ollama; el despliegue en esos formatos requeriria conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/Qwen3-Embedding-ukr-16384
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Qwen3 Embedding: https://arxiv.org/abs/2506.05176
