# adambuttrick/funder-set-point-retriever-e5-base

## Resumen

`funder-set-point-retriever-e5-base` es un modelo de recuperación densa (dense retrieval) especializado en el emparejamiento entre identificadores de financiadores de investigación y registros del ROR (Research Organization Registry). Lo desarrolla adambuttrick y se publica bajo licencia MIT. No es un modelo generativo: es un codificador bi-encoder derivado de `intfloat/multilingual-e5-base` que transforma consultas de financiadores y fichas de organizaciones ROR en vectores de 768 dimensiones normalizados, de modo que una búsqueda por producto escalar devuelve los candidatos ROR más probables.

El modelo resuelve un problema concreto de enlazado de entidades en el ámbito de la ciencia abierta: dada una mención de financiación (por ejemplo, el nombre de una agencia, un acrónimo o un identificador FundRef), identificar a qué organización del registro ROR corresponde. Actúa como primera etapa (Stage 1) de un pipeline de dos fases, alimentando hasta 32 candidatos densos al modelo de segunda etapa `funder-set-point-set-model-mmbert-base`.

Con 277 millones de parámetros y una arquitectura transformer XLM-RoBERTa (base de e5), el modelo está pensado para indexar el corpus completo de ROR v2.16 (150.849 registros) y servir consultas en tiempo real. Su relevancia actual radica en que ofrece recuperación multilingüe de alta cobertura sobre un registro real y actualizado, con métricas de recall publicadas y vectores precalculados listos para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (XLM-RoBERTa base, derivado de intfloat/multilingual-e5-base) |
| Parametros totales | 277.453.056 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens para consultas (prefijo `query:`), 128 tokens para fichas ROR (prefijo `passage:`) |
| Tipos de cuantizacion | fp16 (vectores precalculados en `ror_vectors.pt`); el resto de cuantizaciones no disponible |
| Idiomas soportados | multilingüe (heredado de multilingual-e5-base); lista explícita no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (modelo), PyTorch `.pt` (vectores ROR precalculados), JSONL.gz (fichas ROR) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en XLM-RoBERTa con pooling medio y normalización L2, lo que produce vectores comparables por similitud coseno. Se calienta desde la versión `v2.1` del mismo autor sobre `intfloat/multilingual-e5-base`. La consulta se codifica con el prefijo `query:` y hasta 384 tokens; cada ficha ROR se codifica con el prefijo `passage:` y hasta 128 tokens. Las fichas siguen un formato con los campos delante (`[id] name | acr | alt | loc | type | parent/predecessor/successor`), omiten `child`, `related` y `fundref`, y eliminan 61 identificadores FundRef provinciales chinos conflacionados para que los acrónimos y alias multilingües quepan en la ventana de 128 tokens.

El entrenamiento usa 515.423 filas totales: un 55 % de peso sobre 180.044 filas base y un 45 % sobre 335.379 filas extra. El conjunto extra combina 150.000 cadenas de financiadores sintéticas y ruidosas, 117.490 filas no latinas, 24.945 filas de profesor calibradas de `StartLux-Decision-v1.1-27B-Instant`, 14.080 pares mínimos sintéticos y 13.426 positivos reales minados. La función de pérdida es InfoNCE multi-positivo con temperatura 0,02 y 3 negativos duros por consulta, batch de 128 consultas, 3 épocas de 1.800 pasos (5.400 pasos totales), tasa de aprendizaje `2e-5` y semilla 1363. No hay solapamiento con los splits de validación, `wild_400` ni los 2.886 ROR sellados no vistos y sus vecinos de linaje a 1 salto.

## Capacidades

- Recuperación densa de entidades: dado un texto de financiador, devuelve los registros ROR candidatos ordenados por similitud.
- Codificación multilingüe de consultas y fichas, incluyendo escrituras no latinas.
- Soporte de prefijos de tarea (`query:` y `passage:`) para separar consultas de documentos.
- Generación de embeddings normalizados de 768 dimensiones aptos para búsqueda por producto escalar.
- Integración con SentenceTransformers y con Text Embeddings Inference (tag `text-embeddings-inference`).
- Uso de vectores ROR precalculados para evitar recodificar el índice en cada despliegue.
- No es un modelo generativo: no produce texto, no razona, no hace tool calling ni soporta agentes.

## Casos de uso

- Enlazado de financiadores en pipelines de ciencia abierta: dado un campo de financiación extraído de un artículo (nombre, acrónimo o FundRef), el modelo recupera los ROR candidatos que después se validan en la etapa 2, reduciendo el espacio de búsqueda de 150.849 registros a 32 candidatos.
- Normalización de metadatos en repositorios institucionales: al ingerir registros de publicaciones, se codifica la cadena de financiación y se resuelve contra el índice ROR precalculado para poblar el campo de organización financiadora.
- Desambiguación de acrónimos de agencias: gracias al entrenamiento con pares mínimos y cadenas ruidosas, distingue agencias con siglas parecidas y alias multilingües, útil en bases de datos bibliográficas con registros heterogéneos.
- Deduplicación y consolidación de registros de financiación: agrupa menciones que apuntan a la misma organización ROR comparando sus vectores de consulta contra el índice, lo que permite fusionar entradas duplicadas en catálogos internos.
- Búsqueda semántica sobre el registro ROR: como servicio de recuperación en una API de consulta de organizaciones, devuelve candidatos por similitud semántica en lugar de coincidencia exacta de cadenas.
- Enriquecimiento de datos de subvenciones en procesos ETL: dentro de un pipeline batch, se codifican lotes de consultas y se hace producto escalar contra `ror_vectors.pt` para asignar ROR a miles de registros de financiación sin recodificar el índice.
- Soporte a la etapa 2 de un pipeline de dos fases: el modelo entrega el pool de candidatos (Dense@32 o Merged@48) que el cross-encoder `funder-set-point-set-model-mmbert-base` reordena, lo que reduce el coste computacional del reordenamiento.

## Benchmarks y rendimiento

Recall de enlaces micro en porcentaje, según `evaluation/stage1_retrieval_eval.json`. Dense@32 usa solo el retriever; Merged@48 fusiona Dense@32 con candidatos léxicos aislados por modo hasta 48 candidatos por consulta.

| Split | Consultas | Dense@32 | Merged@48 |
|---|---:|---:|---:|
| `val` | 15.798 | 99,65 | 99,82 |
| `val` no latino | 294 | 100,00 | 100,00 |
| `test` | 15.853 | 99,77 | 99,89 |
| `test` no latino | 332 | 99,66 | 100,00 |
| `unseen_organizations` global | 30.180 | 99,45 | 99,80 |
| `unseen_organizations` 2.886 ROR sellados | 25.528 | 99,50 | 99,83 |
| `unseen_organizations` no latino | 491 | 97,99 | 97,99 |
| `benchmark_v2_16_aligned` sin ponderar | 3.505 | 99,66 | 100,00 |
| `benchmark_v2_16_aligned` ponderado por ocurrencia | 3.505 | 100,00 | 100,00 |
| `wild_400` post-cutoff Crossref y DataCite | 400 | no disponible | 100,00 |

## Requisitos de hardware

- VRAM para inferencia: el modelo tiene 277 millones de parámetros; en fp32 ocupa aproximadamente 1,1 GB de pesos, en fp16 unos 0,55 GB. Con overhead de activaciones, cabe holgadamente en 2-4 GB de VRAM.
- Índice ROR: los vectores precalculados de 150.849 registros a 768 dimensiones en fp16 ocupan aproximadamente 232 MB; en fp32, unos 463 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para servir alto throughput, A100 o H100 no son necesarias pero permiten mayor paralelismo de batch.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: SentenceTransformers, Text Embeddings Inference (tag `text-embeddings-inference`), y cualquier runtime que cargue safetensors de XLM-RoBERTa. llama.cpp y Ollama no aplican al ser un encoder, no un modelo generativo.
- Latencia y throughput: no disponible en la información proporcionada. La búsqueda por producto escalar sobre 150.849 vectores de 768 dimensiones es una operación trivial en GPU (milisegundos) y viable en CPU con NumPy o FAISS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| funder-set-point-retriever-e5-base | 277 M | 384 (query) / 128 (passage) | Recuperación densa financiador-ROR | MIT | Hugging Face |
| intfloat/multilingual-e5-base | 278 M | 512 | Embeddings multilingües generales | MIT | Hugging Face |
| BAAI/bge-m3 | 568 M | 8.192 | Embeddings multilingües y multi-función | MIT | Hugging Face |

La comparación con `multilingual-e5-base` es directa porque es su modelo base: este retriever añade especialización en el dominio de financiadores y ROR, prefijos de tarea propios y un índice precalculado, a costa de una ventana de contexto menor en la ficha (128 tokens). Frente a `bge-m3`, este modelo es más pequeño y especializado, pero `bge-m3` ofrece contexto mucho mayor y recuperación híbrida (densa, léxica y multi-vector) de propósito general. No se dispone de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio específico: está entrenado exclusivamente para emparejar financiadores con ROR; su uso como encoder general de propósito general no está validado.
- Ventana de ficha limitada a 128 tokens: las fichas ROR se truncan, y el autor elimina campos (`child`, `related`, `fundref`) y 61 identificadores FundRef chinos conflacionados, lo que puede perder información en casos límite.
- El rendimiento en escrituras no latinas es algo inferior en organizaciones no vistas (97,99 % en Dense@32 y Merged@48), aunque sigue siendo alto.
- Riesgo de falsos positivos en acrónimos ambiguos: aunque el entrenamiento incluye pares mínimos y negativos duros, la recuperación densa puede devolver candidatos plausibles pero incorrectos que la etapa 2 debe filtrar.
- Dependencia de la versión del registro: el índice está construido sobre ROR v2.16; cambios posteriores en el registro requieren recodificar las fichas.
- No es un modelo generativo: no produce texto ni razona; cualquier uso que requiera generación debe combinarse con otro modelo.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía alguna sobre el rendimiento en dominios distintos al evaluado.
- El pipeline completo asume la etapa 2 (`funder-set-point-set-model-mmbert-base`); usar solo el retriever limita la precisión final al pool de candidatos recuperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adambuttrick/funder-set-point-retriever-e5-base
- Modelo de etapa 2: https://huggingface.co/adambuttrick/funder-set-point-set-model-mmbert-base
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Profesor usado en el entrenamiento: https://huggingface.co/startlux-models/StartLux-Decision-v1.1-27B-Instant
- Research Organization Registry (ROR): https://ror.org
