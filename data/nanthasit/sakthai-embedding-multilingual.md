# Nanthasit/sakthai-embedding-multilingual

## Resumen

SakThai Multilingual Embedding es un modelo de sentence-transformers basado en BERT, derivado por ajuste fino de `microsoft/Multilingual-MiniLM-L12-H384` y publicado por el autor Nanthasit. Genera embeddings de frase de 384 dimensiones en un espacio vectorial compartido entre idiomas: dos frases con el mismo significado quedan proximas aunque esten escritas en lenguas distintas, lo que permite busqueda semantica, recuperacion y comparacion sin traducir. El modelo resuelve la etapa de retrieval de pipelines RAG multilingues con un coste computacional bajo, ya que funciona en CPU y ocupa unos 470 MB en precision fp32.

Con 117.653.760 parametros y una ventana de entrada propia de la arquitectura de 512 tokens del encoder BERT, el modelo se posiciona en la gama ligera. Destaca por su vocabulario multilingue de 250.000 tokens y por estar etiquetado como compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face, lo que facilita su despliegue en produccion. Como parte de la familia SakThai, se presenta como la pieza de recuperacion del ecosistema del autor, que incluye tambien modelos de tool calling (bloque `sak-highlight` de la model card).

En la fecha de la ficha (diciembre de 2026) acumula 299 descargas y 1 me gusta, con actualizacion el 25 de diciembre de 2026. La evaluacion propia publicada alrededor del modelo es ligera y no verificada formalmente (autocheck de similitud coseno y un smoke test cross-lingual), por lo que los resultados deben considerarse provisionales frente a benchmarks MTEB/STS formales que el autor indica como pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (familia MiniLM L12) |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; 512 tokens en la arquitectura base BERT |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con cuantizacion generica de sentence-transformers) |
| Idiomas soportados | multilingue (mas de 50 idiomas segun la model card; vocabulario de 250.000 tokens) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT MiniLM L12 de 12 capas y dimension oculta 384, inicializado desde `microsoft/Multilingual-MiniLM-L12-H384` y ajustado fino como sentence-transformer. La salida es un vector de 384 dimensiones que el pipeline `sentence-transformers` normaliza L2 por defecto (`normalize_embeddings=True`), lo que hace que la similitud coseno sea la metrica natural para retrieval y comparacion semantica. La model card cita un vocabulario multilingue de 250.000 tokens, coherente con los modelos MiniLM multilingues de Microsoft.

El autor lista como conjuntos de datos asociados `Nanthasit/sakthai-combined-v6`, `sakthai-combined-v7`, `sakthai-kaggle-notebooks`, `sakthai-irrelevance-supplement`, `food-penguin-v1`, `SimpleToolCalling` y `sakthai-bench-v1`. No se documenta en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de contraste con pares positivos/negativos o negativos de irrelevancia; el nombre del suplemento de irrelevancia sugiere, no obstante, entrenamiento contrastivo. No se describe ninguna tecnica de atencion lineal ni decodificacion especulativa: el modelo es un encoder puro de recuperacion, no generativo.

## Capacidades

- Generacion de embeddings de frase de 384 dimensiones para similitud semantica y recuperacion.
- Representacion cross-lingual: una consulta en ingles puede recuperar documentos en tailandes, frances, japones, aleman, espanol o chino segun la model card.
- Busqueda semantica y recuperacion densa (dense retrieval) para pipelines RAG multilingues.
- Extraccion de caracteristicas (feature-extraction) y tarea sentence-similarity en el pipeline de Hugging Face.
- Inferencia en CPU verificada localmente por el autor.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- Importante: no es un modelo generativo. No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto, codigo o matematicas por si mismo.

## Casos de uso

- Recuperacion multilingue en RAG: indexar una base documental en varios idiomas y consultar en cualquier otro idioma con el mismo modelo; los 384 dims y la inferencia en CPU permiten reindexar corpus grandes sin GPU.
- Busqueda semantica en comercio electronico: emparejar consultas de usuario con descripciones de producto en distintos idiomas sin traducir, usando similitud coseno sobre embeddings normalizados.
- Atencion al cliente con FAQ multilingue: clasificar y recuperar respuestas candidatas de una base de conocimiento al recibir consultas en cualquier idioma soportado.
- Deduplicacion y clustering de documentos: agrupar noticias, tickets o mensajes de soporte semanticamente equivalentes entre idiomas mediante distancia coseno.
- Moderacion o filtrado de relevancia: el dataset de irrelevancia del autor apunta a distinguir pares relevantes de no relevantes, util para filtrar resultados recuperados antes de pasarlos a un LLM.
- Despliegue en entornos edge o sin GPU: el modelo ocupa ~470 MB en fp32 y ejecuta en CPU, adecuado para servidores modestos, portatiles o contenedores con presupuesto de memoria reducido.
- Generacion de caracteristicas para clasificadores: usar los embeddings como entrada de modelos downstream (clasificacion de intenciones, deteccion de temas) en entornos multilingues.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no son ejecuciones formales de MTEB):

| Tarea | Conjunto / evaluacion | Metrica | Valor | Verificado | Notas |
|---|---|---|---|---|---|
| sentence-similarity | SakThai cron eval 2026-07-31 | Cosine similarity (self-check) | 0,92 | no | Autocheck de inferencia en vivo; no es un run formal de MTEB |
| sentence-similarity | SakThai cross-lingual smoke 2026-08-01 | Cross-lingual EN↔FR cosine | 0,9142 | si | Smoke benchmark verificado el 2026-08-01 |
| retrieval | Multilingual retrieval/STS pending | STS-Spearman | no disponible | no | Pendiente; el autor espera el rango tipico de MiniLM L12 multilingue (~0,75-0,85) |

No se han publicado resultados de benchmarks formales (MTEB, BEIR, STS) en la informacion disponible. Los dos valores anteriores son controles internos de inferencia, no comparables directamente con benchmarks publicos de otros modelos.

## Requisitos de hardware

- VRAM/almacenamiento: pesos safetensors de ~470 MB en fp32 (repo de 0,5 GB); en CPU basta con ~1 GB de RAM para carga y procesamiento por lotes pequenos.
- GPU recomendadas: no es necesaria GPU; cualquier GPU moderna vale, pero el modelo esta pensado para inferencia en CPU. En GPU basta con cualquier tarjeta de 4 GB o superior.
- Cabe sobradamente en GPUs de consumo (RTX 4060, RTX 4090, Apple Silicon, iGPU) y en CPU.
- Despliegue: `sentence-transformers` (referencia de la model card), Text Embeddings Inference (TEI) y endpoints de Hugging Face; compatible con llama.cpp/Ollama solo en la medida en que conviertan encoders BERT, lo cual no se documenta para este modelo.
- Latencia y throughput: no disponible en la informacion proporcionada; solo consta la verificacion local de inferencia en CPU sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Nanthasit/sakthai-embedding-multilingual | ~117,7 M | 384 | ~512 (arquitectura BERT) | MIT | Objeto de esta ficha; evaluacion MTEB pendiente |
| microsoft/Multilingual-MiniLM-L12-H384 | ~117,7 M | 384 | ~512 | MIT (modelo base en el Hub) | Modelo base sin ajuste especifico de retrieval en sentence-transformers; referencia directa |
| Modelos tipo paraphrase-multilingual-MiniLM-L12-v2 | ~117,7 M | 384 | ~512 | Apache 2.0 | Alternativa conocida de la misma familia para embeddings multilingues; datos de rendimiento no disponibles en esta ficha |
| Nanthasit/Sak-Gem (modelo hermano) | no disponible | no disponible | no disponible | no disponible | Citado como hermano en la model card; sin datos de arquitectura en la informacion disponible |

La comparativa se limita a modelos de la misma familia y tamano porque no se dispone de resultados de benchmark del modelo que permitan comparaciones de rendimiento fiables; el resto de filas son alternativas conocidas en su categoria (embeddings multilingues de ~118 M de parametros, 384 dims).

## Limitaciones y advertencias

- Evaluacion insuficiente: los dos valores de similitud coseno (0,92 y 0,9142) son autochecks y un smoke test internos, no un MTEB/STS formal. El propio autor deja pendiente el STS-Spearman con un rango esperado de ~0,75-0,85.
- Los benchmarks de la familia SakThai que aparecen en el bloque promocional de la model card (BFCL v3 AST, bench-v2 selection) corresponden a los modelos de tool calling (3B, 1,5B, 0,5B), no a este modelo de embeddings.
- Modelo encoder sin capacidad generativa: no sustituye a un LLM en tareas de generacion, razonamiento, agentes o tool calling.
- Ventana de entrada limitada a la de BERT (~512 tokens); documentos largos requieren troceado previo.
- El modelo es multilingue por vocabulario, pero la model card solo verifica un smoke test cross-lingual EN↔FR; el soporte real por idioma no esta medido con rigor.
- Sesgos y alucinacion: como modelo de embeddings no alucina texto, pero puede heredar sesgos linguisticos y culturales del corpus de ajuste fino; no se documentan analisis de sesgo.
- Licencia MIT: permite uso comercial sin restricciones documentadas en la informacion disponible, pero el autor no detalla los terminos de los datasets de ajuste fino (`sakthai-combined-v6/v7`, etc.), que conviene revisar antes de uso comercial.
- Modelo poco popular (299 descargas, 1 me gusta) y en evolucion rapida (actualizado el 25-12-2026); el autor indica un modelo hermano y una coleccion activa, por lo que el pin de version (revision del Hub) es recomendable en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-embedding-multilingual
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil de GitHub del autor: https://github.com/beer-sakthai
- Leaderboard anunciado en la model card: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo hermano: https://huggingface.co/Nanthasit/Sak-Gem
- Conjuntos de datos citados: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6, https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7, https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement, https://huggingface.co/datasets/Nanthasit/sakthai-bench-v1
