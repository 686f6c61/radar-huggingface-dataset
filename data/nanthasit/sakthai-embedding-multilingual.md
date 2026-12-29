# Nanthasit/sakthai-embedding-multilingual

## Resumen
SakThai Multilingual Embedding es un modelo de embeddings de frases basado en BERT, desarrollado por Nanthasit como parte de la familia SakThai, que genera representaciones vectoriales de 384 dimensiones con capacidad cross-lingual. Su propósito es mapear frases de significado similar cerca unas de otras en el espacio vectorial independientemente del idioma, lo que permite recuperación semántica multilingüe sin traducción intermedia.

El modelo se construye sobre `microsoft/Multilingual-MiniLM-L12-H384`, con 117 millones de parámetros y aproximadamente 470 MB en safetensors fp32, lo que lo hace ejecutable en CPU y adecuado para despliegues en entornos con recursos limitados. Soporta más de 50 idiomas mediante el vocabulario multilingüe de MiniLM (250K tokens).

Su relevancia actual radica en su uso como etapa de recuperación (retrieval) en pipelines RAG multilingües y en tareas de búsqueda semántica, con compatibilidad con Text Embeddings Inference y endpoints, y publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM-L12-H384), transformer encoder |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors fp32; la cuantizacion depende del runtime de despliegue) |
| Idiomas soportados | multilingue, mas de 50 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer BERT (MiniLM) de 12 capas, derivado de `microsoft/Multilingual-MiniLM-L12-H384`, afinado con la librería sentence-transformers para producir embeddings de frases de 384 dimensiones. Los embeddings no vienen normalizados por defecto; el autor indica que debe pasarse `normalize_embeddings=True` si se requiere.

El entrenamiento (fine-tuning) se realizó sobre los conjuntos de datos listados en la model card: `sakthai-combined-v6`, `sakthai-combined-v7`, `sakthai-kaggle-notebooks`, `sakthai-irrelevance-supplement`, `food-penguin-v1`, `SimpleToolCalling` y `sakthai-bench-v1`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada de los datos ni si se emplearon técnicas como RLHF o DPO.

## Capacidades
- Generación de embeddings de frases de 384 dimensiones para similitud semántica y feature extraction.
- Búsqueda semántica cross-lingual: una consulta puede recuperar documentos en otro idioma.
- Recuperación para pipelines RAG multilingües.
- Similitud de frases y emparejamiento semántico.
- Inferencia en CPU y en entornos edge.
- Compatibilidad con Text Embeddings Inference y endpoints.
- Codificación por lotes para corpus grandes vía `model.encode(..., batch_size=...)`.
- No es un modelo generativo: no realiza generación de texto, tool calling ni razonamiento multi-paso.

## Casos de uso
- Búsqueda semántica multilingüe en corpus documentales: se codifican documentos en distintos idiomas y las consultas en un idioma recuperan los fragmentos relevantes en otro, gracias a la alineación cross-lingual de los embeddings de 384 dimensiones.
- Pipeline RAG multilingüe: actúa como etapa de recuperación antes de un LLM generador, almacenando embeddings en FAISS o Qdrant y filtrando los fragmentos más similares a la consulta.
- Deduplicación de textos multilingües: la similitud coseno entre embeddings permite detectar documentos duplicados o casi duplicados escritos en diferentes idiomas.
- Clustering y análisis de corpus: agrupar tickets, comentarios o noticias por temática independientemente del idioma de origen.
- Clasificación de texto por similitud: etiquetar entradas comparando su embedding con prototipos de cada clase, útil cuando no hay datos etiquetados suficientes para entrenar un clasificador.
- Motores de recomendación o matching de contenidos cross-lingual: emparejar perfiles, productos o contenidos con descripciones en idiomas distintos.
- Sistemas en edge o CPU: al ejecutarse en CPU con ~118 M de parámetros, sirve para búsqueda semántica en dispositivos sin GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha medido ninguna puntuación de calidad para este modelo, que `sakthai-bench-v1` es un conjunto de test pero el modelo fue entrenado en él, y que por tanto no debe usarse ese test para evaluarlo.

## Requisitos de hardware
- Inferencia en CPU verificada localmente según la model card.
- Tamaño del repositorio: 0.5 GB; pesos fp32 de ~470 MB (~118 M de parámetros).
- VRAM estimada en GPU: no disponible de forma exacta; por tamaño de pesos, inferencia en fp32 requiere del orden de 1 GB o menos, y en fp16 aproximadamente la mitad.
- Cabe en GPU de consumo (por ejemplo RTX 4090 o inferiores) y en CPU; ejecutable en entornos edge.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (compatible con endpoints).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Licencia | Notas |
|---|---|---|---|---|---|
| Nanthasit/sakthai-embedding-multilingual | 117,7 M | no disponible | 384 | MIT | Base Multilingual-MiniLM-L12-H384; CPU-friendly |
| microsoft/Multilingual-MiniLM-L12-H384 | no disponible en esta informacion | no disponible | 384 | no disponible en esta informacion | Modelo base del anterior |
| Alternativas de embeddings multilingues del mismo tamaño | no disponible en esta informacion | no disponible | no disponible | no disponible | No se proporcionan datos comparativos en la informacion disponible |

## Limitaciones y advertencias
- La model card advierte de que no se ha medido ninguna puntuación de calidad y que el modelo fue entrenado sobre `sakthai-bench-v1`, por lo que ese test no es válido para evaluarlo.
- Los embeddings no están normalizados por defecto; en caso de usar similitud coseno conviene aplicar `normalize_embeddings=True` o normalizar manualmente.
- Al ser un modelo de embeddings no generativo, no soporta generación de texto, tool calling ni razonamiento multi-paso.
- La longitud máxima de secuencia no está documentada en la información disponible, lo que limita saber cómo trata entradas muy largas.
- Es un modelo cross-lingual, pero el rendimiento por idioma concreto no está cuantificado y puede variar según el idioma.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre calidad ni rendimiento.
- Riesgo de sesgos y de comportamiento impredecible en dominios no cubiertos por los datasets de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-embedding-multilingual
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Perfil del autor: https://huggingface.co/Nanthasit
- Perfil de GitHub: https://github.com/beer-sakthai
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo hermano: https://huggingface.co/Nanthasit/Sak-Gem
