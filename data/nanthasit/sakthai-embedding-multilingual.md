# Nanthasit/sakthai-embedding-multilingual

## Resumen
SakThai Embedding Multilingual es un modelo de embeddings de frases basado en BERT, desarrollado por Nanthasit bajo el ecosistema SakThai. Produce representaciones vectoriales de 384 dimensiones con capacidad cross-lingual: frases con significado equivalente se proyectan cerca en el espacio vectorial independientemente del idioma, lo que permite recuperación semántica multilingüe sin traducción intermedia. Está afinado a partir de microsoft/Multilingual-MiniLM-L12-H384 (denominado "Multilingual-MiniLM-L12-H384" en los metadatos), con 117.653.760 parámetros y un vocabulario multilingüe de aproximadamente 250.000 tokens que cubre más de 50 idiomas.

Su relevancia actual reside en que está pensado como la etapa de recuperación (retrieval) de pipelines RAG multilingües, con inferencia viable en CPU y un tamaño de repositorio de 0,5 GB (470 MB en fp32). La arquitectura ligera (familia MiniLM) lo hace adecuado para entornos edge y despliegue con Text Embeddings Inference. La model card advierte explícitamente de que no se ha medido ninguna puntuación de calidad: el conjunto de test `sakthai-bench-v1` se utilizó en el entrenamiento, por lo que no sirve para evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-based transformer (sentence-transformers), derivada de microsoft/Multilingual-MiniLM-L12-H384 |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors fp32, 470 MB) |
| Idiomas soportados | multilingue, 50+ idiomas (vocabulario MiniLM multilingue, 250K tokens) |
| Licencia | mit |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimension de embeddings | 384 |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento
El modelo es una red transformer codificador de tipo BERT (family MiniLM, 12 capas), afinada para tareas de sentence-similarity y feature-extraction mediante la libreria sentence-transformers. La arquitectura MiniLM reduce el coste frente a BERT base manteniendo la calidad de representacion; el vocabulario multilingue de 250.000 tokens permite tokenizar sin problemas palabras fuera del ingles, lo que habilita el comportamiento cross-lingual.

El afinado parece haberse realizado sobre conjuntos de datos del propio autor relacionados con el ecosistema SakThai: `sakthai-combined-v6`, `sakthai-combined-v7`, `sakthai-kaggle-notebooks`, `sakthai-irrelevance-supplement`, `food-penguin-v1`, `SimpleToolCalling` y `sakthai-bench-v1`. No se documenta en la informacion proporcionada el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplico RLHF/DPO. La model card indica que `sakthai-bench-v1` fue usado en entrenamiento, lo que invalida su uso como test independiente.

## Capacidades
- Generacion de embeddings de frases de 384 dimensiones con normalizacion configurable (`normalize_embeddings=True`).
- Similitud semantica cross-lingual: consulta en un idioma y recuperacion en otro distinto.
- Busqueda semantica multilingue sobre corpus en mas de 50 idiomas.
- Soporte para pipelines RAG como etapa de retrieval (vector store + encoder).
- Codificacion por lotes para grandes corpus (`batch_size` configurable) y streaming desde disco.
- Inferencia en CPU verificada y orientada a entornos edge.
- Compatibilidad con Text Embeddings Inference (tags `text-embeddings-inference`, `endpoints_compatible`).
- No dispone de generacion de texto, tool calling ni capacidades de vision: es un modelo unicamente de embeddings.

## Casos de uso
- Busqueda semantica multilingue en base de documementacion: indexar los documentos en FAISS o Qdrant con los embeddings de 384 dimensiones y lanzar consultas en castellano que recuperan fragmentos en ingles, frances o japones sin traduccion previa.
- Etapa de retrieval en RAG: insertar el modelo en el pipeline antes del generador, recuperando top-k fragmentos por similitud coseno para construir el contexto del LLM.
- Clasificacion y clusterizacion de tickets de soporte: agrupar incidencias similares en distintos idiomas usando similitud entre embeddings y umbrales coseno.
- Deduplicacion de contenido en grandes corpus: localizar documentos o parrafos casi identicos entre idiomas codificando por lotes y comparando vectores.
- Recomendacion semantica en catalogo multilingue: emparejar consultas de usuario con descripciones de producto en otro idioma mediante similitud vectorial.
- Moderacion y deteccion de similitud tematica: comparar publicaciones o comentarios en tiempo real gracias a la baja latencia de un modelo de ~118M parametros.
- Despliegue en dispositivos con recursos limitados: usar el modelo en API de embeddings en CPU (Text Embeddings Inference) para servicios con budgets de memoria reducidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks cuantativos en la informacion disponible. La propia model card indica que no se ha medido ninguna puntuacion de calidad y que `sakthai-bench-v1` no puede usarse como test porque fue parte del entrenamiento.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | no disponible | modelo de embeddings, no aplicable |
| MTEB | no disponible | |
| SakThai bench-v1 | no evaluable | usado en entrenamiento, segun el autor |

## Requisitos de hardware
- VRAM estimada: ~0,5 GB en fp32 (470 MB de pesos), con overhead de activaciones y tokenizador; en cuantizacion int8/bfloat16 reduciria, aunque no se publican versiones cuantizadas.
- GPU recomendadas: no es necesario GPU; en consumer cabe en cualquier tarjeta minima (GTX 1050, RTX 2060 o superiores) y funciona en CPU.
- Inferencia en CPU verificada localmente, segun el autor.
- Despliegue: sentence-transformers, Text Embeddings Inference (endpoints compatibles); no existe format GGUF/Ollama publicado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embeddings | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanthasit/sakthai-embedding-multilingual | 117.653.760 | 384 | no disponible | MIT | Hugging Face (sentence-transformers) |
| microsoft/Multilingual-MiniLM-L12-H384 (base) | ~118M | 384 | no disponible | MIT | Hugging Face |
| massive/multilingual-MiniLM-L12-H384 | ~118M | 384 | no disponible | MIT | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | ~118M | 384 | no disponible | Apache 2.0 | Hugging Face |

Las alternativas equivalen a modelos de la misma familia base que no aplican el afinado sobre los datasets SakThai; el modelo de Nanthasit hereda el tamano y dimension de MiniLM pero no publica metricas que permitan comparar calidad frente a ellos.

## Limitaciones y advertencias
- No existe calidad medida por el autor; `sakthai-bench-v1` no es un test valido porque se uso en el entrenamiento.
- Es utiilzado como etapa de retrieval; no genera texto ni soporta tool calling, por lo que no debe confundirse con un LLM.
- Riesgo de alucinacion en el sentido de similitudes espurias: sin normalizacion `normalize_embeddings=True`, las similitudes coseno pueden variar de escala.
- La longitud maxima de contexto (tokens por frase) no esta documentada en la informacion proporcionada.
- Sesgos del modelo base Multilingual-MiniLM, principalmente dominio del ingles en el vocabulario y en la distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre calidad en produccion.
- Los conjuntos de datos usados para el afinado no son benchmarks abiertos estandares, lo que dificulta reproducir resultados y compararlos con otros modelos.

## Enlaces
- Hugging Face: https://huggingface.co/Nanthasit/sakthai-embedding-multilingual
- Perfil del autor: https://huggingface.co/Nanthasit
- GitHub: https://github.com/beer-sakthai
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo favorito de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo base: microsoft/Multilingual-MiniLM-L12-H384 (https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384)
