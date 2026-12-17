# MomiV/nomic-embed-text

## Resumen

MomiV/nomic-embed-text es un repositorio de cuantizaciones en formato GGUF del modelo de embeddings de texto nomic-embed-text-v1.5, desarrollado originalmente por Nomic. Se trata de un modelo BERT de 136,7 millones de parametros disenado para generar representaciones vectoriales de texto (feature-extraction y sentence-similarity), no para generacion de texto. La cuantizacion en GGUF permite ejecutarlo con llama.cpp en hardware modesto, incluidos equipos de consumo.

El modelo resuelve el problema de obtener embeddings de alta calidad para busqueda semantica, RAG (generacion aumentada por recuperacion) y similitud entre frases, ofreciendo una ventana de contexto de hasta 8192 tokens que supera ampliamente a los modelos de embeddings clasicos limitados a 512 tokens. Su relevancia actual radica en que es una alternativa abierta (licencia Apache 2.0) y ligera frente a APIs propietarias de embeddings, ejecutable en local sin dependencias de servicios externos.

El repositorio concreto de MomiV contiene los archivos GGUF derivados del modelo base nomic-ai/nomic-embed-text-v1.5, con un tamano de repositorio de 1,9 GB que agrupa las distintas variantes de cuantizacion (desde Q2_K hasta F32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 136.727.040 (~137 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (2048 por defecto en llama.cpp) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q5_0, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16, F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base nomic-embed-text-v1.5 emplea una arquitectura BERT (transformer encoder) con 136,7 millones de parametros, orientada a la extraccion de caracteristicas y a la similitud entre frases. El modelo utiliza escalado RoPE dinamico consciente de NTK (Dynamic NTK-Aware RoPE scaling) para extender la longitud de contexto hasta 8192 tokens; esta tecnica no esta disponible de forma nativa en llama.cpp, por lo que el README recomienda usar escalado YaRN con `--rope-freq-scale .75` para alcanzar el contexto completo.

Los archivos GGUF de este repositorio son cuantizaciones generadas por Nomic del modelo original. El README documenta el error cuadratico medio (MSE) de los embeddings producidos por cada cuantizacion respecto a la implementacion de Sentence Transformers: desde 2,33e-03 en Q2_K hasta 6,08e-11 en F32. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto para similitud entre frases (sentence-similarity) y extraccion de caracteristicas (feature-extraction).
- Soporte de contexto largo de hasta 8192 tokens mediante escalado RoPE (YaRN en llama.cpp).
- Prefijos de instruccion por tarea (`search_query`, `search_document` y otros) que deben anteponerse a cada texto para un uso correcto.
- Procesamiento por lotes (batch) de textos siempre que el total de tokens no exceda la longitud de contexto.
- Compatibilidad con llama.cpp (a partir del commit 4524290e8) para inferencia local.
- No dispone de tool calling, generacion de texto, razonamiento multi-paso ni capacidades multimodales, al ser un modelo exclusivamente de embeddings.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en aplicaciones RAG: el modelo genera embeddings de documentos y consultas (usando los prefijos `search_document` y `search_query`) que permiten recuperar los fragmentos mas relevantes de una base de conocimiento; su contexto de 8192 tokens permite indexar documentos largos sin trocearlos en exceso.
- Deduplicacion de documentos: comparando los embeddings de grandes volumenes de texto se detectan duplicados o casi duplicados mediante similitud coseno, con un coste computacional bajo gracias al reducido tamano del modelo.
- Sistemas de recomendacion basados en contenido: los embeddings de descripciones de articulos o contenidos permiten calcular similitud entre elementos y sugerir alternativas relacionadas.
- Clasificacion de texto por similitud: comparando la representacion de un texto con las de etiquetas o ejemplos representativos se pueden construir clasificadores sin entrenamiento adicional (zero-shot).
- Moderacion y filtrado de contenido: la similitud con frases de referencia permite marcar textos potencialmente problematicos en pipelines de moderacion.
- Agrupacion (clustering) de documentos o tickets de soporte: los embeddings sirven de entrada a algoritmos de clustering para agrupar automaticamente consultas o incidencias por tematica.
- Motor de busqueda interno sobre documentacion tecnica: desplegado con llama.cpp en un servidor modesto, permite indexar y consultar documentacion corporativa en ingles con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README solo incluye la tabla de MSE de las cuantizaciones respecto a la implementacion de Sentence Transformers:

| Cuantizacion | Tamano | MSE |
|---|---|---|
| Q2_K | 48 MiB | 2,33e-03 |
| Q3_K_S | 57 MiB | 1,19e-03 |
| Q3_K_M | 65 MiB | 8,26e-04 |
| Q3_K_L | 69 MiB | 7,93e-04 |
| Q4_0 | 75 MiB | 6,32e-04 |
| Q4_K_S | 75 MiB | 6,71e-04 |
| Q4_K_M | 81 MiB | 2,42e-04 |
| Q5_0 | 91 MiB | 2,35e-04 |
| Q5_K_S | 91 MiB | 2,00e-04 |
| Q5_K_M | 95 MiB | 6,55e-05 |
| Q6_K | 108 MiB | 5,58e-05 |
| Q8_0 | 140 MiB | 5,79e-06 |
| F16 | 262 MiB | 4,21e-10 |
| F32 | 262 MiB | 6,08e-11 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 48 MiB (Q2_K) y 262 MiB (F16/F32) para los pesos, mas el espacio para las activaciones y el contexto (hasta 8192 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas o en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (comando `embedding`), y en general cualquier runtime compatible con GGUF; el modelo original tambien puede ejecutarse con Sentence Transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El uso de `-ngl 99` en llama.cpp descarga todas las capas en GPU para minimizar la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| nomic-embed-text-v1.5 (este, GGUF) | ~137 M | 8192 | Ingles | Apache 2.0 | GGUF |
| nomic-embed-text-v1.5 (original) | ~137 M | 8192 | Ingles | Apache 2.0 | safetensors (Transformers) |
| Otros modelos de embeddings de ~100-150 M | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar este repositorio con el modelo original del que deriva, que comparte parametros, contexto y licencia, diferenciandose unicamente en el formato de pesos (GGUF frente a safetensors) y en la compatibilidad con llama.cpp. No hay datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo soporta ingles; los embeddings de textos en otros idiomas tendran una calidad degradada.
- Es un modelo de embeddings, no un modelo generativo: no puede responder preguntas ni generar texto, solo producir vectores.
- Requiere anteponer prefijos de instruccion por tarea (`search_query`, `search_document`, etc.) a cada texto; omitirlos degrada la calidad de los embeddings.
- En llama.cpp el contexto por defecto es de 2048 tokens; para usar los 8192 tokens completos es necesario configurar escalado YaRN (`--rope-scaling yarn --rope-freq-scale .75`), ya que el escalado NTK-Aware RoPE del modelo original no esta disponible en llama.cpp.
- Las cuantizaciones agresivas (Q2_K, Q3) introducen un error notable en los embeddings (MSE de 2,33e-03 en Q2_K frente a 6,08e-11 en F32); para aplicaciones sensibles a la precision conviene usar Q5_K_M o superior.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la similitud semantica puede producir falsos positivos en tareas de recuperacion o clasificacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos completos antes de su despliegue en produccion.
- El repositorio de MomiV tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad; se recomienda verificar la integridad de los archivos frente al repositorio oficial de Nomic.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MomiV/nomic-embed-text
- Modelo original: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Repositorio GGUF oficial de Nomic: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF
- Commit de compatibilidad de llama.cpp: https://github.com/ggerganov/llama.cpp/commit/4524290e87b8e107cc2b56e1251751546f4b9051
