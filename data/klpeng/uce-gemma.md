# klpeng/uce-gemma

## Resumen

UCE Gemma es un codificador de conceptos universal (Universal Concept Encoder, UCE) construido sobre el modelo de embeddings `google/embeddinggemma-2`. Lo desarrolla Kenny Peng (con Jon Kleinberg y Nikhil Garg) y se publica bajo licencia Apache 2.0. Su funcion no es generar texto, sino proyectar cualquier documento de texto en un vector binario disperso sobre un diccionario fijo de 62.311 conceptos etiquetados en lenguaje natural (por ejemplo, "Healthcare and medical topics" o "Graph coloring and chromatic properties").

El modelo resuelve un problema concreto de analisis de datos: convertir corpus no estructurados (tweets, articulos, resenas) en conjuntos de datos estructurados y anotados con conceptos interpretables, sin necesidad de definir taxonomias a mano ni de entrenar un clasificador por etiqueta. Cada documento se representa mediante una matriz CSR de SciPy con 62.311 columnas y como maximo 128 entradas no nulas por fila, lo que permite calcular prevalencias de conceptos y recuperar ejemplos con puntuacion alta de forma directa.

Es relevante ahora porque combina un encoder de embeddings moderno con una capa de interpretabilidad: en lugar de embeddings densos opacos, devuelve etiquetas semanticas legibles y puntuaciones calibradas por umbral, lo que facilita auditoria, analisis exploratorio y construccion de pipelines de anotacion automatica. El repositorio ocupa 1,0 GB y acumula 65 descargas y 29 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de embeddings (base `google/embeddinggemma-2`) con proyeccion a diccionario de conceptos disperso |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB, con `requirements.txt` y codigo del paquete `uce_gemma`) |
| Dimension de salida | 62.311 conceptos, maximo 128 entradas no nulas por documento |
| Umbral de activacion | sigmoide estrictamente superior a 0,92278 |

## Arquitectura y entrenamiento

UCE Gemma reutiliza EmbeddingGemma 2 como backbone para obtener representaciones de texto y las proyecta sobre un diccionario de 62.311 conceptos con etiquetas en lenguaje natural. El encoder puntua cada concepto mediante un logit, conserva los 128 mejores y marca como activo aquel cuyo score sigmoide supera estrictamente el umbral 0,92278. La salida por defecto (`model.encode(texts)`) es binaria; con `binary=False` se obtienen los scores continuos en una matriz CSR de SciPy.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card si documenta que cada entrada del diccionario incluye una etiqueta corta (`label`), una discusion (`discussion`) y una categoria (por ejemplo, `semantic`), lo que permite filtrar conceptos por tipo. El ejemplo de la model card utiliza un muestreo de 1.000 tweets del dataset `Jacobvs/PoliticalTweets` para ilustrar el analisis de prevalencias.

## Capacidades

- Proyeccion de texto a un vector binario disperso sobre 62.311 conceptos etiquetados.
- Anotacion automatica de documentos con conceptos semanticos interpretables en lenguaje natural.
- Calculo de prevalencia de conceptos sobre un corpus (fraccion de documentos por encima del umbral).
- Recuperacion de ejemplos con mayor puntuacion por concepto, con scores continuos cuando se solicita `binary=False`.
- Filtrado de conceptos por categoria (por ejemplo, `semantic`) mediante `model.concept_dict`.
- Inferencia en GPU CUDA cuando esta disponible y en CPU en caso contrario.
- Procesamiento por lotes (`batch_size`, por ejemplo 16).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de opinion politica en redes sociales: codificar un corpus de tweets con `model.encode(texts, binary=False, batch_size=16)` y calcular la prevalencia de conceptos como "Government and public-policy discourse" o "Legislation and laws" para medir la agenda tematica de un periodo.
- Monitorizacion de discurso publico en sanidad: usar el concepto "Healthcare and medical topics" (ID 26) para cuantificar la proporcion de mensajes sobre salud y recuperar los tres ejemplos con mayor score como muestra cualitativa.
- Construccion de datasets etiquetados para entrenamiento supervisado: aplicar el encoder a un corpus no estructurado y exportar la matriz CSR como etiquetas multietiqueta, evitando anotacion manual.
- Auditoria y analisis de contenido en plataformas: filtrar documentos por conceptos sensibles (por ejemplo, "Military and armed forces" o "Promotional announcements and calls to action") para revision humana priorizada.
- Investigacion en ciencias sociales computacionales: comparar la distribucion de conceptos entre subconjuntos de documentos (por fuente, fecha o autor) usando las prevalencias calculadas sobre la matriz dispersa.
- Sistemas de recuperacion tematica: indexar documentos por sus conceptos activos y recuperar todos los textos asociados a un concepto concreto por encima del umbral, con scores ordenables.
- Exploracion de taxonomias: inspeccionar `model.concept_dict` para descubrir que conceptos existen y como se distribuyen en un dominio antes de disenar un estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 1,0 GB en safetensors, por lo que el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; la model card solo indica que usa CUDA si esta disponible.
- Cabe en GPU de consumo: si, dado el tamano de 1,0 GB del repositorio (no se detalla el modelo concreto de GPU).
- Opciones de despliegue: paquete Python `uce_gemma` con `UCEGemma.from_pretrained(".", device=device)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card advierte que la inferencia en CPU puede tardar varios minutos para el ejemplo de 1.000 tweets.
- Dependencias: `requirements.txt` del repositorio, mas `pandas` y `pyarrow` para el ejemplo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo se apoya en `google/embeddinggemma-2`, pero no se ofrecen metricas comparativas frente a otros encoders de conceptos o clasificadores multietiqueta.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UCE Gemma | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (`klpeng/uce-gemma`) |
| `google/embeddinggemma-2` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas UCE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los scores no estan calibrados y pueden variar cerca del umbral 0,92278, segun advierte la model card.
- Solo se conservan los 128 conceptos con mayor logit por documento; conceptos relevantes fuera de ese top 128 no apareceran aunque su score fuese alto.
- El umbral 0,92278 es un valor fijo del ejemplo; no se documenta si es optimo para otros dominios o idiomas.
- No hay informacion sobre sesgos conocidos ni sobre el rendimiento en idiomas distintos del ingles.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la asignacion de conceptos cerca del umbral.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/embeddinggemma-2` puede tener condiciones propias que no se detallan en la informacion disponible.
- El ejemplo de la model card se basa en un corpus de tweets politicos en ingles; no se garantiza el comportamiento en otros dominios.
- La inferencia en CPU puede tardar varios minutos para 1.000 documentos, lo que limita su uso en pipelines de baja latencia sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/klpeng/uce-gemma
- Pagina del proyecto UCE: https://kennypeng.me/uce
- Dataset de ejemplo PoliticalTweets: https://huggingface.co/datasets/Jacobvs/PoliticalTweets
- Modelo base: https://huggingface.co/google/embeddinggemma-2
