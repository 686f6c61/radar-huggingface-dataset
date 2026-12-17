# kiel2/Kiel-2-Vector

## Resumen

Kiel-2-Vector es un modelo de embeddings densos de tipo Sentence Transformer construido sobre el backbone `BAAI/bge-small-en-v1.5`, un transformer de arquitectura BERT. Desarrollado por el usuario `kiel2`, proyecta textos de entrada en un espacio vectorial denso de 384 dimensiones, pensado para tareas de similitud semántica, búsqueda semántica, mineria de paráfrasis, clasificación y clustering.

El modelo es una adaptación (finetune) del citado `bge-small-en-v1.5`, con 22.713.216 parámetros totales y una longitud máxima de secuencia de 256 tokens. Su relevancia radica en su reducido tamano (repo de 0,1 GB) y su compatibilidad con `sentence-transformers` y `text-embeddings-inference`, lo que facilita su despliegue en entornos con recursos limitados para pipelines de recuperación de información.

No obstante, la informacion publicada es muy escasa: no se detallan el dataset de entrenamiento, el regimen de finetuning, los idiomas soportados ni la licencia, y el modelo cuenta con muy pocas descargas (9) y un único "like", lo que sugiere un uso experimental y sin validacion comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertModel) + Pooling (mean) + Normalize; Sentence Transformer |
| Parametros totales | 22.713.216 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el backbone base es en inglés, no confirmado por el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de salida | 384 dimensiones |
| Funcion de similitud | Similitud coseno |
| Modalidad | Texto |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |
| Modelo base | BAAI/bge-small-en-v1.5 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un `SentenceTransformer` compuesto por tres modulos encadenados: un `BertModel` que realiza feature-extraction y devuelve el `last_hidden_state`; una capa de `Pooling` con modo mean, dimension de embedding 384 e `include_prompt: true`; y una capa de `Normalize` que normaliza el vector de salida. El resultado es un embedding denso de 384 dimensiones normalizado, adecuado para similitud coseno.

El modelo parte de `BAAI/bge-small-en-v1.5` como base y se presenta como un finetune del mismo. Sin embargo, la model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF, DPO o entrenamiento contrastivo especifico. Las referencias citadas (Sentence-BERT, arXiv:1908.10084, y Contrastive Predictive Coding, arXiv:1807.03748) son las del marco metodologico general de sentence-transformers, no una descripcion del procedimiento de entrenamiento concreto de este modelo.

## Capacidades

- Generacion de embeddings densos de 384 dimensiones para textos de hasta 256 tokens.
- Similitud semantica textual (semantic textual similarity) mediante similitud coseno.
- Busqueda semantica y recuperacion de informacion por vectores.
- Mineria de parafrasis.
- Clasificacion de texto basada en embeddings.
- Clustering de documentos o frases.
- Feature extraction a nivel de frase.
- Compatibilidad con `sentence-transformers` y con `text-embeddings-inference` (endpoints compatibles).
- Soporte de tool calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles / no confirmadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Busqueda semantica en bases documentales: indexar documentos como vectores de 384 dimensiones y recuperar los mas similares a una consulta mediante similitud coseno, aprovechando el reducido tamano del modelo para desplegarlo en CPU o GPU modestas.
- Deduplicacion de contenidos: comparar embeddings de articulos, tickets o registros para detectar duplicados o casi duplicados en pipelines de limpieza de datos.
- Clustering de feedback de usuarios: agrupar reseñas o tickets por similitud semantica para identificar temas recurrentes sin etiquetado previo.
- Mineria de parafrasis: detectar pares de frases con significado equivalente en corpus de entrenamiento o evaluacion.
- Clasificacion zero-shot ligera: usar los embeddings como features de entrada a un clasificador sencillo (regresion logistica, SVM) para tareas de moderacion o etiquetado.
- Recuperacion aumentada (RAG) en entornos con recursos limitados: al ser un modelo de 22,7 millones de parametros y 0,1 GB, puede servir como retriever en prototipos o sistemas embebidos donde no cabe un modelo de embeddings mayor.
- Filtrado de respuestas en QA: comparar la respuesta candidata con la pregunta o con respuestas de referencia para descartar coincidencias irrelevantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 22,7 millones de parametros en safetensors (repo de 0,1 GB), la inferencia en precision completa requiere aproximadamente menos de 1 GB de VRAM; en cuantizacion (no documentada por el autor) seria aun menor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque su tamano hace que la GPU dedicada no sea imprescindible.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: `sentence-transformers` (libreria nativa), `text-embeddings-inference` (compatibilidad declarada en los tags), y en general cualquier runtime que cargue safetensors de BERT; no se documentan despliegues con vLLM, llama.cpp ni Ollama (no aplicables a un modelo de embeddings BERT de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2-Vector | 22.713.216 | 256 tokens | 384 | no disponible | Hugging Face (kiel2/Kiel-2-Vector) |
| BAAI/bge-small-en-v1.5 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con su modelo base, `BAAI/bge-small-en-v1.5`, del que hereda arquitectura y dimension de salida. No se dispone de datos de rendimiento ni de especificaciones detalladas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de un backbone entrenado principalmente en ingles, es probable que el rendimiento en otros idiomas sea limitado, aunque no esta confirmado por el autor.
- Riesgo de alucinacion: no aplica directamente por ser un modelo de embeddings, pero los resultados de similitud pueden producir falsos positivos en recuperacion si los textos son cortos o ambiguos.
- Limitacion de contexto: la longitud maxima de secuencia es de 256 tokens, insuficiente para documentos largos; sera necesario trocear el texto en fragmentos.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe verificarse antes de integrarlo en produccion.
- Caveats para produccion: el modelo tiene muy poca traccion (9 descargas, 1 like) y no hay evidencia publicada de calidad ni benchmarks; se recomienda validarlo con un conjunto propio antes de adoptarlo.
- Idiomas: no se especifican los idiomas soportados; no asumir multilingue.
- Cuantizacion: no se documentan formatos de cuantizacion soportados.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Vector
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
- Paper Contrastive Predictive Coding: https://arxiv.org/abs/1807.03748
