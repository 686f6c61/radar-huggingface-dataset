# mangaba-ai/Mangaba-Embed

## Resumen

Mangaba-Embed es un modelo de embeddings de frases publicado por Mangaba AI (Brasil) para busqueda semantica y RAG en portugues. Segun la model card, sus pesos corresponden al modelo base `intfloat/multilingual-e5-base` sin alteracion, evaluados en portugues por Mangaba AI. Tiene 278 millones de parametros y produce vectores de 768 dimensiones.

El modelo resuelve la recuperacion de pasajes relevantes a partir de preguntas en portugues, con un rendimiento reportado equivalente a BGE-M3 (568 M de parametros) en la tarea de busqueda pregunta-a-trecho sobre SQuAD v1 en portugues. Es relevante para pipelines de RAG y busqueda semantica en portugues que necesiten un equilibrio entre calidad y tamano del modelo.

La arquitectura deriva de `intfloat/multilingual-e5-base` (familia XLM-RoBERTa), y se distribuye bajo licencia MIT en formato safetensors con integracion en `sentence-transformers` y `text-embeddings-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en XLM-RoBERTa (modelo base: `intfloat/multilingual-e5-base`) |
| Parametros totales | 278.044.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (`pt`), multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `sentence-transformers`) |
| Dimension del embedding | 768 |
| Tamano del repositorio | 1,1 GB |
| Prefijos de entrada | `query: ` para preguntas, `passage: ` para pasajes |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia XLM-RoBERTa, heredado de `intfloat/multilingual-e5-base`. La model card indica explicitamente que los pesos son los del modelo base **sin alteracion**; Mangaba AI no describe un proceso de fine-tuning propio en la informacion disponible. El pipeline declarado es `sentence-similarity`, orientado a generar embeddings normalizados para similitud coseno.

No se proporcionan datos sobre el dataset de entrenamiento, numero de tokens, composicion, ni si hubo tecnicas de alineacion o RLHF. La unica informacion de evaluacion es la comparativa en SQuAD v1 en portugues descrita en la seccion de benchmarks.

## Capacidades

- Generacion de embeddings de frases y pasajes en portugues (768 dimensiones).
- Busqueda semantica pregunta-a-trecho en corpus en portugues.
- Recuperacion para pipelines de RAG (retrieval-augmented generation).
- Soporte multilingue heredado del modelo base `multilingual-e5-base` (el idioma declarado principal es `pt`).
- Compatibilidad con `sentence-transformers` y `text-embeddings-inference`.
- Uso de prefijos `query: ` y `passage: ` para distinguir consultas y documentos.
- No se declaran capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- **RAG sobre documentacion en portugues**: indexar pasajes con el prefijo `passage:` y consultar con `query:`; los embeddings normalizados de 768 dimensiones permiten recuperar los fragmentos mas relevantes para alimentar un LLM generador.
- **Busqueda semantica en bases de conocimiento corporativas**: sustituir busqueda por palabras clave en intranets o bases de articulos en portugues, usando similitud coseno sobre los vectores generados.
- **Atencion al cliente con FAQ**: almacenar respuestas frecuentes como pasajes y recuperar la mas cercana a la pregunta del usuario antes de pasarla a un generador o devolverla directamente.
- **Deduplicacion y agrupacion de documentos**: calcular similitud entre textos en portugues para detectar duplicados o agrupar contenidos similares.
- **Motor de recomendacion de contenido**: representar articulos o noticias en portugues y recomendar elementos proximos en el espacio de embeddings.
- **Evaluacion de calidad de recuperacion**: usar el modelo como baseline en experimentos de retrieval en portugues, dado que la model card reporta metricas sobre SQuAD v1 en portugues.
- **Clasificacion zero-shot por similitud**: comparar embeddings de textos con descripciones de categorias para asignar etiquetas sin entrenamiento adicional.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre SQuAD v1 en portugues (validacion): 10.570 preguntas, cada una buscada entre 2.067 trechos de la Wikipedia.

| Modelo | Trecho correcto en 1.º | Entre los 10 primeros | MRR@10 | Parametros |
|---|---|---|---|---|
| multilingual-e5-small | 67,5% | 93,2% | 0,765 | 118 M |
| BGE-M3 | 70,3% | 94,5% | 0,790 | 568 M |
| Mangaba-Embed | 70,3% | 94,5% | 0,791 | 278 M |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 278 M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 1,1 GB, y en fp16/bf16 alrededor de 0,56 GB, mas el overhead de activaciones y batch.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, por el tamano de los pesos (278 M de parametros), aunque no se especifican modelos concretos en la documentacion.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SQuAD pt, MRR@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Embed | 278 M | no disponible | 0,791 | MIT | Hugging Face (`mangaba-ai/Mangaba-Embed`) |
| intfloat/multilingual-e5-base | 278 M | no disponible | no disponible en la informacion | MIT | Hugging Face |
| intfloat/multilingual-e5-small | 118 M | no disponible | 0,765 | MIT | Hugging Face |
| BGE-M3 | 568 M | no disponible | 0,790 | no disponible en la informacion | Hugging Face |

Segun la model card, Mangaba-Embed iguala a BGE-M3 en acierto en primer puesto y top-10 con la mitad de parametros, y supera a multilingual-e5-small en las tres metricas reportadas.

## Limitaciones y advertencias

- Los pesos son identicos a los de `intfloat/multilingual-e5-base`; las mejoras reportadas frente al modelo base no se detallan en la informacion disponible y el rendimiento depende del uso correcto de los prefijos `query: ` y `passage: `.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no aplica directamente a un modelo de embeddings, pero la recuperacion puede devolver pasajes irrelevantes; la model card reporta un 94,5% de acierto en top-10 en su evaluacion, lo que implica fallos en el resto.
- Limitaciones de contexto o idioma: la longitud maxima de contexto no esta documentada; el idioma principal declarado es portugues, y el soporte multilingue se hereda del modelo base sin evaluacion especifica.
- Restricciones de licencia: MIT; la model card indica que el ajuste, los pesos resultantes y el card son propiedad intelectual de Mangaba AI, con titularidad registrada a nombre del fundador Dheiver Santos hasta la constitucion del CNPJ.
- Caveat de produccion: el modelo esta orientado a recuperacion, no a generacion; debe combinarse con un LLM para tareas de respuesta.
- El numero de descargas (74) y likes (0) en el momento de la consulta es bajo, lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Embed
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Coleccion de modelos de tarea de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Articulo con el informe de evaluacion: https://www.mangaba.ia.br/artigos/busca-semantica-portugues-embeddings
- Sitio de Mangaba AI: https://mangaba.ia.br
- Repositorio de modelos en el Hub: https://huggingface.co/mangaba-ai
