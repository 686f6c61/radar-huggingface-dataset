# much1na/mxbai-large-h1024-12L-pruned

## Resumen

mxbai-large-h1024-12L-pruned es una version podada (pruned) del modelo de embeddings mixedbread-ai/mxbai-embed-large-v1, publicado por el usuario much1na en Hugging Face. Se trata de un modelo BERT orientado a feature-extraction (generacion de embeddings de texto) al que se le han eliminado 12 de sus 24 capas originales, conservando las capas impares [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]. El resultado es un modelo de 182.937.600 parametros y un repositorio de 0,4 GB, aproximadamente la mitad del tamano del modelo base.

La relevancia de esta ficha es limitada pero clara: se trata de un experimento de reduccion de coste computacional en inferencia de embeddings, sin reentrenamiento posterior al podado. El modelo mantiene la licencia Apache 2.0 del original, esta etiquetado solo para ingles y no cuenta con descargas ni likes en el momento de la consulta, lo que sugiere un uso experimental o de investigacion mas que un despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), podado de 24 a 12 capas |
| Parametros totales | 182.937.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT derivado de mixedbread-ai/mxbai-embed-large-v1. La modificacion consiste en un podado estructural de capas: de las 24 capas del modelo original se conservan exclusivamente las capas impares (1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23), reduciendo la profundidad a la mitad. El pooling utilizado es CLS pooling, igual que en el modelo base.

No se ha realizado reentrenamiento ni ajuste fino tras el podado, segun indica la model card. Esto implica que los pesos de las capas conservadas son los originales del modelo base y que no hubo una fase de recuperacion de rendimiento (distillation o fine-tuning) para compensar la perdida de capacidad. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo tecnicas de RLHF o DPO, ya que esos datos corresponden al modelo base y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto para tareas de feature-extraction en ingles.
- Representacion de frases y documentos mediante CLS pooling.
- Uso como modelo de recuperacion (retrieval) y similitud semantica, heredado del modelo base.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- No soporta tool calling, function calling ni modo agente.
- No dispone de capacidades de vision, audio ni generacion de texto autoregresiva.
- Capacidad multilingue limitada al ingles (etiqueta de idioma: en).

## Casos de uso

- Busqueda semantica en ingles: el modelo genera embeddings de consultas y documentos para un motor de recuperacion vectorial, con un coste de inferencia reducido al tener la mitad de capas que el original.
- Clasificacion de texto por similitud: comparar embeddings de frases para agrupar o etiquetar documentos en pipelines de procesamiento por lotes.
- Deduplicacion de contenidos: calcular similitud coseno entre embeddings para detectar documentos duplicados o casi duplicados en corpus en ingles.
- Recomendacion basada en contenido: representar items y preferencias de usuario como vectores para sistemas de recomendacion simples en ingles.
- Prototipado de RAG: usar el modelo como encoder en fases de experimentacion donde el ahorro de memoria y latencia frente al modelo base de 24 capas sea prioritario.
- Evaluacion comparativa de podado: servir como referencia en estudios sobre el impacto de eliminar capas en modelos de embeddings sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 182.937.600 parametros; en precision completa (fp32) requiere aproximadamente 0,73 GB de pesos, y en fp16/bf16 alrededor de 0,37 GB, sin contar activaciones ni overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU para cargas por lotes moderadas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers, text-embeddings-inference (segun los tags del Hub), y en general cualquier runtime compatible con modelos BERT en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| much1na/mxbai-large-h1024-12L-pruned | 182.937.600 | no disponible | apache-2.0 | Podado de 24 a 12 capas, sin reentrenamiento |
| mixedbread-ai/mxbai-embed-large-v1 | no disponible en la informacion | no disponible | apache-2.0 | Modelo base original de 24 capas |
| Otros modelos de embeddings en ingles | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El podado se realizo sin reentrenamiento, por lo que es esperable una degradacion del rendimiento frente al modelo base de 24 capas; no se han publicado metricas que lo cuantifiquen.
- Solo soporta ingles, lo que limita su uso en entornos multilingues.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero si puede producir representaciones de baja calidad en dominios alejados del entrenamiento original.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base conviene verificar las condiciones del modelo original.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que sugiere que no ha sido validado por la comunidad; no se recomienda su uso en produccion sin evaluacion previa.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre cuantizaciones probadas.

## Enlaces

- Hugging Face: https://huggingface.co/much1na/mxbai-large-h1024-12L-pruned
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1
