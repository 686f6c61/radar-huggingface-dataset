# moganai/MoganBERT-Embed

## Resumen

MoganBERT-Embed es un modelo de embeddings de frases en turco de 149 millones de parametros, desarrollado por MoganAI y construido sobre el encoder MoganBERT-TR. Su funcion es convertir texto en vectores de 768 dimensiones mediante mean pooling y normalizacion L2, sin necesidad de prefijos ni instrucciones de tarea, para tareas de busqueda semantica, agrupamiento (clustering), clasificacion y similitud textual (STS). La arquitectura es del tipo encoder transformer con atencion bidireccional, derivada de ModernBERT segun las etiquetas del repositorio.

El modelo resuelve un problema concreto: los modelos BERT entrenados desde cero en turco suelen producir representaciones anisotropicas, con una similitud coseno media entre frases de 0.9841 que las hace inutiles para comparaciones por similitud. MoganBERT-Embed corrige este comportamiento mediante una combinacion de destilacion de un modelo profesor (Qwen3-Embedding-8B) y ajuste contrastivo con negativos duros, hasta reducir la similitud coseno en bruto a 0.0851 y elevar la recuperacion zero-shot de 0.2361 a 0.5927.

Es relevante en el momento actual porque cubre un nicho poco servido: embeddings densos en turco de tamano contenido (0.6 GB en el repositorio), con licencia Apache 2.0, compatibles con text-embeddings-inference y con la libreria sentence-transformers, lo que permite desplegarlo en infraestructura modesta para pipelines de RAG y busqueda semantica en turco. El autor advierte de que la recuperacion (retrieval) es su punto debil relativo y recomienda Mogan-ColBERT-TR para cargas centradas en recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo BERT/ModernBERT (etiqueta `modernbert` en el Hub), bidireccional |
| Parametros totales | 148.768.512 (149M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Maximo 2.048 tokens en la evaluacion MTEB publicada; metadatos del modelo base no disponibles |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en safetensors; evaluado en fp16) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (biblioteca sentence-transformers; repo de 0.6 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 149M de parametros que parte del checkpoint MoganBERT-TR, un encoder fundacional para turco entrenado desde cero con un curriculum CLM-MLM (segun el titulo del articulo de arXiv 2608.25768). Sobre esta base se aplica un esquema de entrenamiento en dos fases. En la fase 1 se realiza destilacion de un profesor, Qwen3-Embedding-8B: el estudiante se proyecta hacia el espacio de 3072 dimensiones del profesor y se anade al objetivo de perdida un termino de regularizacion de anisotropia GOR. Esta fase reduce `cos_raw` (la similitud coseno media entre representaciones en bruto) de 0.9841 a 0.0851 y mejora la recuperacion zero-shot de 0.2361 a 0.5927.

En la fase 2 se aplica ajuste fino contrastivo con InfoNCE y negativos duros, incorporando a los pares de recuperacion senales de NLI, STS graduado (CoSENT), etiquetas de clasificacion, pares pregunta-respuesta y texto paralelo. El checkpoint publicado es una media ponderada de la fase 1 y de dos ejecuciones de la fase 2. La representacion final se obtiene con mean pooling y normalizacion L2, generando vectores de 768 dimensiones sin requerir prompt ni instruccion de tarea. No se detalla el numero de tokens de entrenamiento ni la composicion completa del corpus en la informacion disponible.

## Capacidades

- Generacion de embeddings de frases en turco de 768 dimensiones mediante mean pooling y normalizacion L2.
- Similitud semantica entre frases (STS) sin prefijos ni instrucciones de tarea.
- Busqueda semantica e informacion retrieval (densa, un vector por texto), aunque el propio autor senala que el retrieval es su punto debil relativo.
- Clustering de textos y deduplicacion semantica.
- Clasificacion de textos mediante embeddings (features para clasificadores) o etiquetas aprendidas en la fase contrastiva.
- Funciona como extractor de caracteristicas (`feature-extraction`) y modelo de `sentence-similarity`.
- Compatibile con text-embeddings-inference y endpoints de Hugging Face.
- Evaluado en MTEB(Turkish) con 26 tareas.

## Casos de uso

- Busqueda semantica interna en turco: indexar documentos empresariales y consultar en lenguaje natural usando los embeddings de 768 dimensiones; el encoder bidireccional con ventana de 2.048 tokens permite indexar trozos de documento relativamente largos sin troceado agresivo.
- Sistemas RAG sobre documentacion en turco: usar el modelo como retriever denso en un pipeline de recuperacion, con la advertencia de que para cargas retrieval-first conviene evaluar Mogan-ColBERT-TR.
- Deduplicacion y agrupamiento de tickets o reseñas: aprovechar la normalizacion L2 y la correccion de anisotropia para agrupar textos por similitud coseno y reducir duplicados en bases de datos de soporte.
- Clasificacion de textos sin modelo supervisado grande: calcular embeddings y entrenar un clasificador ligero (regresion logistica, SVM) sobre las caracteristicas extraidas para moderar contenido o enrutar incidencias.
- Motor de recomendacion de contenido relacionado: representar articulos o productos en un espacio vectorial comun para sugerir items similares en turco.
- Deteccion de parafrasis y evaluacion de similitud en investigacion linguistica turca: el modelo fue entrenado con senales STS graduadas (CoSENT), por lo que es adecuado para medir similitud semantica entre frases.
- Filtro de coherencia pregunta-respuesta en funciones `feature-extraction`: el modelo incorpora pares QA en el entrenamiento contrastivo, lo que lo hace util para puntuar candidatos de respuesta respecto a una pregunta.

## Benchmarks y rendimiento

El autor reporta evaluacion en MTEB(Turkish) sobre 26 tareas, en fp16, con similitud coseno y maximo de 2.048 tokens. La model card incluye las cifras en imagen (`assets/mteb_en.jpg` y `assets/mteb.jpg`) y enlaza al articulo para el desglose tarea por tarea; los microresultados numericos por tarea no estan disponibles en el texto de la informacion proporcionada.

| Metrica | Antes del entrenamiento (base) | Tras la fase 1 (destilacion) |
|---|---|---|
| Similitud coseno en bruto (`cos_raw`) | 0.9841 | 0.0851 |
| Recuperacion zero-shot (IR) | 0.2361 | 0.5927 |

Nota del autor: el retrieval es el punto debil relativo del modelo; para cargas centradas en recuperacion recomienda Mogan-ColBERT-TR.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 0.3-0.6 GB para los pesos del modelo (149M de parametros) mas la memoria de activaciones y del batch; en la practica cabe holgadamente en GPU consumer.
- En cuantizacion es posible reducir aun mas, aunque el autor solo publica pesos safetensors y no detalla opciones de cuantizacion especificas.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4070, RTX 4090); tambien se puede ejecutar en CPU para lotes moderados.
- Despliegue: compatible con `sentence-transformers`, text-embeddings-inference (etiqueta `text-embeddings-inference`) y endpoints de Hugging Face. No se indica compatibilidad con llama.cpp ni GGUF en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones de embedding | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| MoganBERT-Embed | 149M | 768 | 2.048 tokens (evaluacion) | Apache 2.0 | Hugging Face (sentence-transformers, TEI) | Embedding denso single-vector; retrieval como punto debil relativo |
| Mogan-ColBERT-TR | 148,9M | Multi-vector | No disponible | Apache 2.0 (segun familia) | Hugging Face | Recomendado por el autor para retrieval-first |
| MoganBERT-TR | 149,4M | No disponible (encoder base) | No disponible | Apache 2.0 (segun familia) | Hugging Face | Encoder base de 149.4M; no es un modelo de embeddings listo para uso |
| Qwen3-Embedding-8B | ~8B (profesor) | 3072 | No disponible | No disponible | Usado como profesor en destilacion | Mucho mayor; relevante como referencia del espacio hacia el que se destila |

Los modelos comparables dentro de la misma familia MoganAI estan documentados en la coleccion MoganBERT del Hub. No se dispone de cifras de model cards de terceros para otras alternativas turcas, por lo que no se comparan resultados numericos.

## Limitaciones y advertencias

- Solo soporta turco; no es un modelo multilingue.
- El retrieval es el punto debil relativo del modelo, segun admite el autor; para aplicaciones de recuperacion se recomienda Mogan-ColBERT-TR.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; al ser un encoder fine-tuneado sobres datos de terceros (NLI, STS, QA, texto paralelo) puede heredar sesgos de esos corpus.
- Limitacion de contexto: la evaluacion se hizo con maximo 2.048 tokens; no se garantiza comportamiento fiable por encima de esa longitud.
- Requiere mean pooling y normalizacion L2 para funcionar correctamente; no necesita prompts, pero usar prompts inventados puede degradar la similitud.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos de los datos de entrenamiento, que no se detallan en la informacion disponible.
- El modelo fue actualizado por ultima vez el 2026-12-25 y tiene un volumen de descargas reducido (168), por lo que el soporte comunitario y la validacion independiente son limitados.
- La version del articulo (arXiv 2608.25768) es la fuente de las cifras completas de MTEB; la model card solo muestra las imagenes, no las tablas numericas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moganai/MoganBERT-Embed
- Modelo base: https://huggingface.co/moganai/MoganBERT-TR
- Modelo hermano para retrieval: https://huggingface.co/moganai/Mogan-ColBERT-TR
- Articulo: https://huggingface.co/papers/2608.25768 (arXiv:2608.25768)
- Coleccion MoganBERT: https://huggingface.co/collections/moganai/moganbert
- Pagina del modelo del autor: https://moganai.com/en/models/moganbert-embed
- Apoyo al autor: https://buymeacoffee.com/moganai
