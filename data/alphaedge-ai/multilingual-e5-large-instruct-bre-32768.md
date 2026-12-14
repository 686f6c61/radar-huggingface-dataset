# alphaedge-ai/multilingual-e5-large-instruct-bre-32768

## Resumen

`multilingual-e5-large-instruct-bre-32768` es un modelo de embeddings de frases (sentence-similarity) publicado por alphaedge-ai, derivado de `intfloat/multilingual-e5-large-instruct` mediante la tecnica de *trimming* de vocabulario. El modelo conserva la arquitectura XLM-RoBERTa del original pero reduce el vocabulario de 250.037 a 32.768 tokens, lo que elimina los tokens poco frecuentes en breton y reduce el numero de parametros de 559.890.432 a 337.442.816 (un 39,73 % menos). El resultado es un encoder de 0,34 mil millones de parametros y 0,7 GB de pesos en safetensors, pensado para busqueda semantica y recuperacion de informacion en breton.

La relevancia de este modelo es practica: permite desplegar un encoder multilingue de calidad en entornos con recursos limitados (CPU, GPUs de gama baja, edge) cuando el corpus objetivo esta en breton. El precio a pagar es una perdida casi total de cobertura para otras lenguas, ya que los tokens eliminados eran precisamente los de idiomas distintos del breton. No es un modelo generativo ni de chat: produce vectores densos para similitud coseno.

El modelo se publico en febrero de 2026 y se actualizo en diciembre de 2026. Cuenta con 19 descargas y 0 likes en el Hub, lo que indica un uso muy incipiente. La licencia es MIT y es compatible con text-embeddings-inference y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), derivado de intfloat/multilingual-e5-large-instruct |
| Parametros totales | 337.442.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 32768 se refiere al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; cuantizaciones GGUF/ONNX no listadas) |
| Idiomas soportados | br (breton) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 250.037 del original) |
| Dimension de embedding | no disponible |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del encoder XLM-RoBERTa de `multilingual-e5-large-instruct`, con 24 capas y atencion bidireccional, pero con la capa de embeddings de entrada reducida a 32.768 tokens. El proceso de trimming consistio en identificar los tokens efectivamente utilizados en breton a partir de 54.409 textos del dataset `lbourdois/fineweb-2-trimming` y conservar unicamente esos tokens mas los especiales. Los pesos de las filas del embedding correspondientes a tokens eliminados se descartan, y el resto de la red no se reentrena: el modelo resultante es una version podada del original.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; se trata de un derivado de un modelo ya entrenado, no de un entrenamiento desde cero. La innovacion tecnica es precisamente el trimming de vocabulario: reduce el tamano del modelo un 39,73 % y la memoria en inferencia de forma proporcional, a cambio de especializarse en una sola lengua. El autor advierte que el modelo puede no funcionar bien en otros idiomas porque los tokens de esos idiomas ya no estan en el vocabulario.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica (pipeline sentence-similarity).
- Recuperacion de informacion (retrieval) y ranking de documentos en breton.
- Busqueda semantica sobre corpus en breton con `encode_query` y `encode_document`.
- Calculo de similitud coseno mediante `model.similarity`.
- Integracion con `sentence-transformers` y con text-embeddings-inference.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un LLM generativo.
- Capacidad multilingue practicamente nula fuera del breton.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en breton: indexar un corpus de documentos bretones y recuperar los fragmentos mas relevantes para una consulta, usando los embeddings de query y documento del modelo.
- Motor de preguntas frecuentes (FAQ) en breton: precalcular embeddings de las respuestas y emparejar la consulta del usuario por similitud coseno, sin necesidad de un LLM generativo.
- Deduplicacion y agrupacion de textos bretones: calcular embeddings de un conjunto de articulos o registros y agrupar por cercania para eliminar duplicados o construir clusters tematicos.
- Clasificacion zero-shot ligera: usar los embeddings como features de entrada para un clasificador lineal (regresion logistica, SVM) en tareas de moderacion o etiquetado de contenido en breton.
- RAG en breton con recursos limitados: como retriever en un pipeline de generacion aumentada, desplegado en CPU o en una GPU consumer, gracias a sus 0,34 mil millones de parametros y 0,7 GB de pesos.
- Deteccion de similitud entre pares de frases: evaluar si dos oraciones bretonas son parafrasis o traducciones equivalentes, util para control de calidad de corpus paralelos.
- Despliegue en edge o entornos con poca memoria: el recorte del 39,73 % de parametros permite ejecutar el encoder en dispositivos donde el original de 559 millones no cabria con holgura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP32 para los pesos (337 M de parametros); en FP16 alrededor de 0,35 GB. El consumo real depende del tamano de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. En A100 o H100 el modelo queda sobredimensionado para su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: `sentence-transformers` (libreria nativa), text-embeddings-inference (tag declarado en el Hub), endpoints de Hugging Face. No se listan pesos GGUF ni ONNX en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-large-instruct-bre-32768 | 337 M | 32.768 | br | MIT | no disponible |
| intfloat/multilingual-e5-large-instruct (original) | 560 M | 250.037 | multilingue | MIT | no disponible |
| intfloat/multilingual-e5-large | 560 M | 250.037 | multilingue | MIT | no disponible |
| BAAI/bge-m3 | no disponible en la informacion | no disponible | multilingue | MIT | no disponible |

El modelo trimmed ofrece un 39,73 % menos de parametros y un 86,89 % menos de vocabulario que el original, a cambio de perder cobertura multilingue. Frente a `multilingual-e5-large`, la diferencia es la misma: mismo origen, mismo recorte de vocabulario. La comparacion con `bge-m3` no puede cuantificarse con los datos disponibles.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en breton; el autor advierte que puede no funcionar bien en otros idiomas porque los tokens de esas lenguas se eliminaron del vocabulario.
- Al ser un encoder de similitud, no genera texto ni razona: no debe usarse como sustituto de un LLM en tareas generativas.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero si riesgo de recuperaciones erroneas por similitud superficial.
- No se han publicado benchmarks que validen la calidad del recorte en breton; el rendimiento real frente al original es una incognita.
- El sufijo `32768` del nombre hace referencia al tamano de vocabulario, no a la ventana de contexto; no debe interpretarse como contexto de 32.768 tokens.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base y del dataset de minado.
- Con 19 descargas y 0 likes, el modelo tiene muy poca validacion comunitaria; para produccion conviene evaluarlo contra el original en el corpus concreto.
- No se ofrece informacion sobre sesgos; al derivar de un modelo multilingue entrenado con datos web, puede heredar sesgos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-large-instruct-bre-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Multilingual E5: https://arxiv.org/abs/2402.05672
