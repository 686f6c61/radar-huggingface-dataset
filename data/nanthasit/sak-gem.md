# Nanthasit/Sak-Gem

## Resumen

Sak-Gem es un modelo de embeddings de frases (sentence transformer) construido sobre `google/embeddinggemma-300m` y publicado por el usuario Nanthasit en Hugging Face. Convierte textos en vectores densos de 768 dimensiones con similitud coseno, pensados para similitud semantica, busqueda semantica, mineria de parafrasis, clasificacion y clustering. La arquitectura subyacente es Gemma 3 Text (`Gemma3TextModel`) con 302.863.104 parametros de pesos completos, una longitud maxima de secuencia de 2048 tokens y un cabezal de pooling por media seguido de dos capas densas (768 -> 3072 -> 768) sin sesgo y una normalizacion final.

El punto critico es que la propia model card lo declara explicitamente como un checkpoint experimental de verificacion funcional ("Experimental Sanity Check Checkpoint"): se genero a partir de una ejecucion de validacion con 3 muestras (`dataset_size:3`) para comprobar la compatibilidad del pipeline de embeddings con el modelo base. No es, por tanto, un modelo afinado para produccion. El autor remite para tareas reales en tailandes e ingles a `Nanthasit/sakthai-embedding-multilingual`.

El modelo esta etiquetado como ingles (`en`), usa la libreria `sentence-transformers`, se distribuye bajo licencia Apache 2.0 y es compatible con Text Embeddings Inference y con endpoints de Hugging Face. Su relevancia practica es limitada: sirve como referencia de integracion del pipeline y como ejemplo de estructura de proyecto, no como modelo recomendado para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SentenceTransformer sobre Gemma3TextModel (transformer de texto) + pooling por media + dos capas Dense (768 -> 3072 -> 768) + Normalize |
| Parametros totales | 302.863.104 (pesos completos, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 1.3 GB) |
| Dimension de salida | 768 dimensiones |
| Funcion de similitud | similitud coseno |
| Modalidad | texto |
| Libreria | sentence-transformers |
| Modelo base | google/embeddinggemma-300m |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo sigue el esquema estandar de `sentence-transformers`: un encoder transformer (`Gemma3TextModel`, tomado de `google/embeddinggemma-300m`) que produce `last_hidden_state`, una capa de pooling por media sobre las representaciones de tokens (incluyendo el prompt), dos capas densas lineales sin sesgo con funcion de activacion identidad (768 -> 3072 y 3072 -> 768) y una capa de normalizacion final. El resultado es un vector de 768 dimensiones normalizado, adecuado para similitud coseno.

El entrenamiento se realizo con la perdida `MultipleNegativesRankingLoss` (referenciada en la model card con los articulos arXiv 1908.10084 y 1807.03748) y esta etiquetado como `generated_from_trainer`. El dato clave es el tamano del dataset de entrenamiento: 3 muestras. La model card describe el resultado como una ejecucion de verificacion funcional de 3 muestras para validar la compatibilidad del pipeline de embeddings con el modelo base, no como un ajuste destinado a mejorar la calidad de las representaciones. No se dispone de informacion sobre numero de tokens, composicion del dataset, ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de embeddings de frases y parrafos de 768 dimensiones con similitud coseno.
- Similitud semantica entre textos (semantic textual similarity).
- Busqueda semantica y recuperacion de documentos por vectores.
- Mineria de parafrasis y deteccion de duplicados semanticos.
- Clasificacion y clustering de textos a partir de sus embeddings.
- Extraccion de caracteristicas (`feature-extraction`) a partir de la salida del transformer.
- Soporte de codificacion diferenciada de consultas y documentos (`encode_query` / `encode_document`), lo que permite pipelines de retrieval asimetricos.
- Compatibilidad con Text Embeddings Inference y con endpoints de Hugging Face.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Verificacion de integracion del pipeline de embeddings: el caso de uso real para el que se creo el checkpoint. Sirve para comprobar que `sentence-transformers`, Text Embeddings Inference o un endpoint de Hugging Face cargan correctamente un modelo basado en `embeddinggemma-300m` y devuelven vectores de 768 dimensiones antes de desplegar el modelo afinado definitivo.
- Pruebas de humo en CI/CD: al ser un checkpoint pequeno y con licencia Apache 2.0, puede integrarse en tests automatizados que validen la forma de salida `[n, 768]`, la normalizacion y la coherencia de las puntuaciones de similitud tras cambios en la libreria o en el entorno de inferencia.
- Prototipado de busqueda semantica en ingles: con 2048 tokens de contexto y pooling por media, permite montar una demo de recuperacion sobre un corpus pequeno en ingles para validar la interfaz de la aplicacion antes de sustituir el modelo por el checkpoint de produccion.
- Evaluacion comparativa de pipelines de retrieval: sirve como linea base de referencia para medir el efecto de cambiar el encoder, la estrategia de pooling o el formato de consulta/documento en un sistema de busqueda semantica.
- Documentacion y ejemplos didacticos: la model card incluye un ejemplo completo con `encode_query`, `encode_document` y `model.similarity`, util para explicar el uso de modelos de embeddings con pooling y capas densas.
- Deduplicacion de textos en conjuntos pequenos: la similitud coseno sobre vectores normalizados permite agrupar frases casi identicas en tareas de limpieza de datos, siempre que el volumen y la criticidad sean bajos.
- No es adecuado para produccion en tareas tailandes o multilingues: para esos escenarios el autor remite a `Nanthasit/sakthai-embedding-multilingual`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (MTEB, STS, recuperacion) para este checkpoint, y su condicion de ejecucion de verificacion con 3 muestras hace que tales metricas carezcan de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa aproximadamente 1,3 GB en el repositorio; en precision fp32 los 302,86 M de parametros equivalen a unos 1,2 GB de pesos, y en fp16/bf16 a unos 0,6 GB. Con activaciones y overhead de la libreria, el consumo realista se situa en torno a 1,5-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente. No requiere A100 ni H100; una RTX 3060, RTX 4060, RTX 4090 o incluso una GPU integrada con soporte adecuado pueden ejecutarlo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `sentence-transformers` (libreria nativa), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` en el Hub), endpoints de Hugging Face (`endpoints_compatible`), y exportacion a ONNX u otros formatos soportados por la libreria. No se indica soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al tratarse de un encoder de 300 M de parametros con secuencias de hasta 2048 tokens, el coste por lote es bajo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|---|
| Nanthasit/Sak-Gem | 302,86 M | 2048 tokens | 768 | ingles | Apache 2.0 | Checkpoint experimental de verificacion (3 muestras) |
| google/embeddinggemma-300m | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Modelo base oficial de Google |
| Nanthasit/sakthai-embedding-multilingual | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | tailandes e ingles (segun la model card) | no disponible en la informacion | Modelo recomendado por el autor para produccion |

La comparativa relevante es directa: Sak-Gem no aporta mejoras sobre `google/embeddinggemma-300m`, ya que se entrena con 3 muestras y se declara como verificacion funcional. Frente a `Nanthasit/sakthai-embedding-multilingual`, el propio autor indica que este ultimo es la opcion para tareas de embeddings en tailandes e ingles en produccion. No hay datos de benchmarks que permitan comparar calidad entre los tres.

## Limitaciones y advertencias

- Checkpoint experimental: la model card lo describe como una ejecucion de verificacion funcional de 3 muestras; no debe usarse en produccion.
- Entrenamiento insuficiente: `dataset_size:3` con `MultipleNegativesRankingLoss` no produce un ajuste significativo; el comportamiento esperado es el del modelo base, no el de un modelo afinado.
- Idioma: etiquetado unicamente como ingles (`en`); no hay soporte declarado de castellano ni de tailandes, pese a que el autor menciona tareas tailandes/ingles en el aviso.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de recuperacion erronea en busqueda semantica por la falta de ajuste y de evaluacion.
- Sesgos: no se documentan sesgos conocidos; al heredar el encoder de `google/embeddinggemma-300m`, los sesgos del modelo base pueden persistir, pero no hay informacion disponible al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no obstante, la calidad del checkpoint desaconseja su uso comercial.
- Caveat de despliegue: la model card incluye un ejemplo de codigo que carga `Nanthasit/my-embedding-gemma`, un identificador distinto del ID real del repositorio (`Nanthasit/Sak-Gem`); debe corregirse al integrarlo.
- Sin cuantizaciones publicadas ni datos de latencia, no hay garantias de rendimiento en entornos de produccion.
- La model card incluye una tabla promocional de otros modelos de la familia SakThai con puntuaciones BFCL v3 AST; esos datos corresponden a modelos de generacion y tool calling, no a este modelo de embeddings, y no deben interpretarse como metricas de Sak-Gem.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/Sak-Gem
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Modelo recomendado por el autor para produccion: https://huggingface.co/Nanthasit/sakthai-embedding-multilingual
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Modelos con la libreria sentence-transformers: https://huggingface.co/models?library=sentence-transformers
- Articulo arXiv sobre MultipleNegativesRankingLoss (1908.10084): https://arxiv.org/abs/1908.10084
- Articulo arXiv 1807.03748: https://arxiv.org/abs/1807.03748
