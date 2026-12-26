# Nanthasit/Sak-Gem

## Resumen
Sak-Gem es un modelo de embeddings de frases (sentence transformer) publicado por el usuario Nanthasit en Hugging Face, obtenido mediante fine-tuning del modelo base google/embeddinggemma-300m. Proyecta frases y parrafos a un espacio vectorial denso de 768 dimensiones y esta pensado para tareas de similitud semantica (semantic textual similarity), busqueda semantica, minado de parafrasis, clasificacion y clustering.

La ficha del autor lo describe explicitamente como un checkpoint experimental de comprobacion de cordura (*sanity check*), producido con una ejecucion de verificacion funcional de solo tres muestras y la metrica `dataset_size:3`, con el objetivo de validar la compatibilidad del pipeline de embeddings con embeddinggemma-300m. Para tareas de produccion en tailandes/ingles el propio autor redirige a otro de sus modelos, Nanthasit/sakthai-embedding-multilingual.

Aunque el modelo base Gemma 3 y ciertos self-checks del autor mencionan capacidades multilingues, la model card solo declara el idioma ingles (`language: en`) como soportado oficialmente. Su relevancia actual es, por tanto, limitada: sirve como referencia tecnica de integracion (formato sentence-transformers, salida normalizada de 768 dimensiones) y no como alternativa productiva a un embedding afinado con datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SentenceTransformer con backbone Gemma3TextModel (transformer de texto), pooling por media (mean) con `include_prompt: true`, dos capas Dense lineales sin sesgo (768→3072→768) y normalizacion L2 |
| Parametros totales | 302.863.104 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (maxima secuencia de entrada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Ingles (`en`); se menciona un smoke check cross-lingual TH↔EN no verificado |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms); la version inicial de la card decia Apache 2.0 por error |
| Formato de pesos | safetensors |
| Dimension de salida | 768 dimensiones, similaridad coseno |
| Tamano del repositorio | 1,3 GB |
| Libreria / pipeline | sentence-transformers; pipeline_tag: sentence-similarity (tags: feature-extraction, dense, text-embeddings-inference, endpoints_compatible) |
| Funcion de perdida de entrenamiento | MultipleNegativesRankingLoss |

## Arquitectura y entrenamiento
La arquitectura sigue el patron clasico de sentence-transformers: un modulo 0 con el encoder Gemma3TextModel en modo `feature-extraction` que devuelve `last_hidden_state`; un modulo 1 de pooling por media sobre tokens (`embedding_dimension: 768`, `include_prompt: True`); dos capas Dense lineales sin sesgo con funcion de activacion identidad que expanden a 3072 y vuelven a proyectar a 768 dimensiones; y un modulo 4 de normalizacion L2 final. Las representaciones resultantes se comparan con similaridad coseno.

El entrenamiento se declara como `generated_from_trainer` con perdida `MultipleNegativesRankingLoss` y un conjunto de datos de tamano 3 (`dataset_size:3`). No hay informacion en la model card sobre numero de tokens de entrenamiento, composicion del dataset, numero de pasos ni si hubo etapas adicionales de ajuste. El autor advierte que el checkpoint procede de una verificacion funcional de tres muestras sobre embeddinggemma-300m (revision base 57c266a740f537b4dc058e1b0cda161fd15afa75) y que no es un modelo destinado a produccion.

## Capacidades
- Extraccion de embeddings densos de 768 dimensiones para frases y parrafos de hasta 2048 tokens.
- Similitud semantica entre textos (semantic textual similarity) mediante similaridad coseno sobre vectores normalizados.
- Busqueda semantica y recuperacion de pasajes por vecindad de embeddings.
- Minado de parafrasis y deteccion de duplicados semanticos.
- Clasificacion y clustering de textos en el espacio de embeddings.
- Compatibilidad con Text Embeddings Inference y con los endpoints de inferencia compatibles de Hugging Face.
- Idiomas: solo se declara ingles; hay un unico smoke test cross-lingual tailandes↔ingles (coseno 0.6885) no verificado que no implica soporte oficial.
- Cualquier capacidad generativa del backbone Gemma 3 (generacion de texto, razonamiento, codigo, tool calling, vision) no esta expuesta por este checkpoint, que solo produce embeddings del modulo sentence-transformers.

## Casos de uso
- Validacion de pipeline de embeddings: el proposito declarado del checkpoint es comprobar que la integracion con sentence-transformers, Text Embeddings Inference o los endpoints compatibles de Hugging Face carga correctamente los pesos y devuelve vectores normalizados de 768 dimensiones.
- Pruebas de integracion en CI: puede usarse como modelo ligero en tests automatizados que verifiquen el contrato de entrada/salida (secuencias de hasta 2048 tokens, salida de 768 dimensiones) antes de desplegar un embedding afinado en produccion.
- Prototipos de busqueda semantica en ingles: con el self-check publicado (coseno 0.8641 para un par semanticamente cercano frente a 0.1825 para un par no relacionado) se puede montar una demo minima de indice vectorial para validar el esquema de almacenamiento y la metrica coseno.
- Agrupacion exploratoria de documentos en ingles: las 768 dimensiones normalizadas permiten aplicar k-means o HNSW para comprobar el flujo de clustering o deduplicacion antes de sustituir el modelo por uno afinado.
- Comparacion de baseline frente a modelos definitivos: sirve como referencia cuantitativa de partida (embeddinggemma-300m sin fine-tuning efectivo) al evaluar mejoras de modelos de la familia SakThai en tareas de recuperacion o parafrasis.
- Educacion y reproduccion del flujo de entrenamiento: al documentarse la combinacion MultipleNegativesRankingLoss con tres muestras, es util como ejemplo minimo reproducible de como se construye y publica un sentence transformer derivado de embeddinggemma-300m con metadatos model-index.

## Benchmarks y rendimiento
Los unicos datos disponibles son los self-checks declarados por el autor en el model-index, todos marcados con `verified: false` y generados por un cron local de inferencia (`.eval_results/sakgem-selfcheck-20261223T010544Z.yaml`). No son ejecuciones formales de MTEB ni están comparados con otros modelos.

| Prueba (dataset local-cron) | Metrica | Valor | Notas |
|---|---|---|---|
| Sak-Gem live inference self-check 2026-12-23 | Similitud coseno, par EN semanticamente cercano | 0,8641 | Self-check, no verificado |
| Sak-Gem unrelated-pair control 2026-12-23 | Similitud coseno, par EN deliberadamente no relacionado (control) | 0,1825 | Self-check, no verificado |
| Sak-Gem cross-lingual smoke 2026-12-23 | Similitud coseno cross-lingual TH↔EN | 0,6885 | Self-check, no verificado |

No se han publicado resultados de benchmarks (MMLU, MTEB, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con 302,9 millones de parametros en precision fp16 los pesos ocupan aproximadamente 0,6 GB; en fp32, en torno a 1,2 GB. Sumando activaciones para secuencias de hasta 2048 tokens, el consumo realista rondara 1-2 GB con un lote pequeno.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; funciona en T4, L4, A10 y en tarjetas consumer como RTX 3060, RTX 4070 o superiores.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM; en CPU tambien es viable para cargas por lotes moderadas.
- Opciones de despliegue: sentence-transformers (biblioteca original), Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), Hugging Face Inference Endpoints (tag `endpoints_compatible`) y, en principio, cualquier backend que cargue safetensors con arquitectura Gemma3TextModel.
- Latencia y throughput: no disponible; no se publican medidas de latencia ni de tokens por segundo.
- QAT/cuantizaciones: no se documentan variantes cuantizadas; el tag `gemma` y el formato safetensors permiten, en teoria, conversiones a otras precisiones, pero no estan verificadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension salida | Licencia | Observaciones |
|---|---|---|---|---|---|
| Nanthasit/Sak-Gem | 302.863.104 | 2048 tokens | 768 | Gemma Terms of Use | Checkpoint sanity check con dataset_size:3; solo ingles declarado; self-checks no verificados |
| google/embeddinggemma-300m | No disponible en la informacion (modelo base) | No disponible en la informacion (base del modelo) | No disponible en la informacion | Gemma Terms of Use | Modelo base oficial del que deriva Sak-Gem; Sak-Gem es un fine-tuning de 3 muestras |
| Nanthasit/sakthai-embedding-multilingual | No disponible | No disponible | No disponible | No disponible en la informacion | Recomendado por el propio autor para embeddings de produccion TH/EN en lugar de Sak-Gem |
| Nanthasit/sakthai-context-3b-merged-v8.1 | 3B | No disponible | No aplica (modelo generativo) | No disponible en la informacion | Otra categoria (generativo con tool calling, BFCL v3 AST 86,5%), citado solo por proceder del mismo autor |

## Limitaciones y advertencias
- Checkpoint experimental: el autor lo etiqueta como "Experimental Sanity Check Checkpoint", resultado de una ejecucion de verificacion con 3 muestras. No debe emplearse en produccion.
- Riesgo de sobreajuste extremo: con `dataset_size:3` y MultipleNegativesRankingLoss, la capacidad de generalizacion semantica esta practicamente sin demostrar; los self-checks publicados usan unicamente dos pares de control y un par cross-lingual.
- Licencia: se rige por Gemma Terms of Use; la version inicial de la card indicaba Apache 2.0 por error. Cualquier uso comercial exige revisar las condiciones de Gemma Terms of Use.
- Idiomas: la card declara solo ingles; no hay evidencia verificada de soporte en castellano ni en otros idiomas, y el smoke cross-lingual TH↔EN no esta verificado ni acompanado de evaluacion sistematica.
- Evaluacion insuficiente: no hay resultados MTEB ni comparaciones contra otros embeddings; los valores de coseno declarados no constituyen benchmark reproducible.
- Longitud de contexto limitada: 2048 tokens, insuficiente para documentos largos sin troceado previo.
- Alucinacion y sesgos: no hay datos especificos publicados para este checkpoint; al derivar de embeddinggemma-300m, hereda los sesgos y limitaciones del modelo base, que no se detallan en la card.
- Confusion de lenguajes no aplica porque el modelo no genera texto, pero si conviene advertir que el backbone Gemma 3 no se expone aqui: cualquier expectativa de generacion, razonamiento o tool calling es erronea para este artefacto.
- Metadata inconsistente en el propio repo (por ejemplo, contadores de descargas en el badge distintos a los metadatos del Hub): conviene no fiarse de los badges de la card.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/Nanthasit/Sak-Gem
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Modelo recomendado por el autor para produccion TH/EN: https://huggingface.co/Nanthasit/sakthai-embedding-multilingual
- Leaderboard citado en la card: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Documentacion de Sentence Transformers: https://www.SBERT.net
- Repositorio Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Modelos sentence-transformers en Hugging Face: https://huggingface.co/models?library=sentence-transformers
- Papers referenciados por los tags arXiv: https://arxiv.org/abs/1908.10084 y https://arxiv.org/abs/1807.03748
