# alphaedge-ai/embeddinggemma-pms-16384

## Resumen

`embeddinggemma-pms-16384` es una version podada del modelo de embeddings `google/embeddinggemma-300m` de Google, especializada en piamontes (codigo de idioma `pms`). El autor, alphaedge-ai, ha reducido el vocabulario original de 262.144 tokens a 16.384, lo que supone un recorte del 93,7 % en el vocabulario y una reduccion del 62,3 % en el numero total de parametros (de 302,8 millones a 114,1 millones). El resultado es un modelo de extraccion de caracteristicas (embeddings) mucho mas ligero, orientado a tareas de recuperacion y similitud semantica en piamontes.

La poda del vocabulario se realizo a partir de datos del conjunto `Lumberjackk/fineweb-2-trimming`, un dataset de ajuste de vocabularios por idioma. El modelo conserva la arquitectura `gemma3_text` del modelo base y se distribuye en formato `safetensors` bajo la libreria `transformers`, con pipeline `fill-mask`. Es relevante porque permite desplegar embeddings multilingues de calidad en un idioma de bajos recursos como el piamontes con una huella de memoria muy reducida (repo de 0,5 GB), lo que facilita su uso en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, modelo base google/embeddinggemma-300m) |
| Parametros totales | 114.119.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pms (piamontes) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/embeddinggemma-300m`, un transformer de la familia Gemma 3 orientado a la generacion de embeddings de texto. La innovacion principal de esta variante es la poda del vocabulario: se reduce de 262.144 a 16.384 tokens, seleccionando el subconjunto relevante para el piamontes mediante mineria sobre el dataset `Lumberjackk/fineweb-2-trimming`. Como consecuencia, el numero de parametros cae de 302.863.104 a 114.119.424, una reduccion del 62,3 %.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El pipeline declarado es `fill-mask` y la tarea principal es `feature-extraction`, es decir, la generacion de representaciones vectoriales para similitud y recuperacion.

## Capacidades

- Generacion de embeddings de texto para consultas y documentos (`encode_query` y `encode_document`).
- Calculo de similitud semantica y ranking de documentos.
- Especializacion en piamontes (`pms`), un idioma de bajos recursos.
- Compatible con `sentence_transformers` y con `text-generation-inference` segun los metadatos.
- Modelo podado y ligero (0,5 GB en el repositorio), adecuado para entornos con poca memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Busqueda semantica en piamontes: el modelo genera embeddings de consultas y documentos para recuperar los fragmentos mas similares en un corpus en piamontes, gracias a su vocabulario especializado.
- Sistemas de recomendacion de contenido en piamontes: se usan los embeddings para medir la similitud entre articulos o entradas y sugerir contenido relacionado.
- Clasificacion y agrupacion de textos: los vectores generados permiten clustering y clasificacion de documentos en piamontes sin necesidad de un modelo grande.
- RAG (generacion aumentada por recuperacion) en entornos ligeros: al ocupar solo 0,5 GB, el modelo puede servir como recuperador en pipelines RAG desplegados en maquinas con recursos limitados.
- Deduplicacion de corpus: la similitud entre embeddings permite detectar documentos duplicados o casi duplicados en conjuntos de datos en piamontes.
- Moderacion y filtrado de contenido: la comparacion de embeddings contra vectores de referencia permite filtrar o priorizar contenido en piamontes.
- Investigacion linguistica: analisis de proximidad semantica entre terminos piamonteses para estudios de vocabulario y uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 114,1 millones de parametros en `safetensors` (repo de 0,5 GB), la inferencia en precision completa requiere aproximadamente 0,5 GB de VRAM; con cuantizacion a 8 bits o 4 bits seria aun menor, aunque no se documentan cuantizaciones especificas.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y en CPU.
- Opciones de despliegue: `transformers`, `sentence_transformers`, `text-generation-inference` (segun metadatos); no se documenta soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-pms-16384 | 114,1 M | no disponible | pms | no disponible | Hugging Face |
| google/embeddinggemma-300m | 302,9 M | no disponible | multilingue | no disponible | Hugging Face |
| Modelos de embeddings para idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base `google/embeddinggemma-300m` es la alternativa directa: tiene 302,9 millones de parametros y un vocabulario de 262.144 tokens, frente a los 114,1 millones y 16.384 tokens de esta variante. La version podada es un 62,3 % mas pequena y esta especializada en piamontes, mientras que el modelo base cubre un rango multilingue mas amplio. No se dispone de datos de benchmarks para comparar el rendimiento relativo.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial.
- El modelo esta especializado exclusivamente en piamontes (`pms`); su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente tras la poda del vocabulario.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente al modelo base ni frente a alternativas.
- Al ser un modelo podado, puede perder cobertura de vocabulario y precision en terminos poco frecuentes o en textos con mezcla de idiomas.
- Riesgo de alucinacion no aplica directamente a un modelo de embeddings, pero la calidad de las representaciones puede degradarse en dominios alejados de los datos de poda.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas.
- Para produccion, conviene validar la calidad de los embeddings en el corpus concreto antes de desplegar, dado que no hay metricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-pms-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de poda: https://huggingface.co/datasets/Lumberjackk/fineweb-2-trimming
