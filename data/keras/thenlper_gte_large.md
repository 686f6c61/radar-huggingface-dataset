# keras/thenlper_gte_large

## Resumen

GTE Large es un modelo de embeddings de frases (sentence embeddings) de tipo encoder-only basado en BERT, publicado originalmente por Alibaba DAMO Academy bajo el identificador `thenlper/gte-large` y redistribuido aquí por el equipo de Keras como `keras/thenlper_gte_large` para su uso dentro del ecosistema KerasHub. El modelo transforma oraciones y pasajes en vectores densos de 1024 dimensiones mediante mean pooling y normalización L2, de modo que la similitud coseno equivale directamente al producto escalar. Está entrenado con aprendizaje contrastivo multietapa sobre pares de texto a gran escala y no requiere prefijos de tarea (ni "query:" ni "passage:"), lo que simplifica su integración en pipelines de recuperación.

Con 335,14 millones de parámetros y 24 capas, esta variante "large" es la de mayor capacidad de la familia GTE en su versión original, por delante de `gte-base` (109,48 M, 768 dimensiones) y `gte-small` (33,36 M, 384 dimensiones). Su relevancia actual radica en que ofrece una alternativa madura y ligera para búsqueda semántica y recuperación de pasajes sin necesidad de un modelo generativo, y en que su empaquetado en KerasHub permite cargarlo indistintamente sobre los backends JAX, TensorFlow y PyTorch con una API única (`BertTextEmbedder`).

La ficha se centra en la información disponible en la model card de KerasHub y en la model card original de GTE; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only tipo BERT (24 capas) |
| Parametros totales | 335,14 M |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la model card no especifica el máximo de tokens) |
| Tipos de cuantizacion | no disponible (pesos en formato Keras; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (la familia GTE original se describe como English) |
| Licencia | pesos MIT; código Keras Apache 2.0 |
| Formato de pesos | Keras (pesos nativos de KerasHub); no se indica safetensors ni GGUF en la información disponible |
| Dimension de embedding | 1024 |
| Pooling | mean pooling + normalización L2 |
| Prefijos de tarea | no requiere |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 24 capas que produce representaciones a nivel de token; sobre ellas se aplica mean pooling y normalización L2 para obtener un único vector de 1024 dimensiones por oración o pasaje. Al estar normalizado, la similitud coseno se calcula como producto escalar, lo que abarata las búsquedas por similitud en índices vectoriales. La model card indica que el entrenamiento se realizó con aprendizaje contrastivo multietapa sobre pares de texto a gran escala, si bien no se detalla el número exacto de tokens, la composición del corpus ni si se aplicaron fases de RLHF o DPO (no disponible).

La innovación práctica del empaquetado en KerasHub es la abstracción `BertTextEmbedder`, que expone `encode_text()` y `encode_documents()` con la misma lógica de encoder y permite ejecutar el mismo código sobre JAX, TensorFlow y PyTorch. También se puede cargar el preprocesador (`BertTextEmbedderPreprocessor`) y el backbone BERT (`BertBackbone`) por separado para inspeccionar token IDs o estados ocultos antes del pooling. No se documentan técnicas como decodificación especulativa ni atención lineal, propias de modelos generativos y no aplicables a este encoder.

## Capacidades

- Generación de embeddings de frases y pasajes en 1024 dimensiones, listos para comparación por similitud coseno.
- Búsqueda semántica y recuperación de pasajes (passage retrieval) sin prefijos de tarea.
- Similitud entre pares de oraciones y construcción de matrices de similitud por lotes.
- Clustering y minado de paráfrasis (paraphrase mining) sobre representaciones densas.
- Ejecución multi-backend: JAX, TensorFlow y PyTorch a través de KerasHub.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingües: la familia se describe como English; no se documentan otros idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar los pasajes de un corpus con `encode_documents()` y consultar con `encode_text()`, ordenando por producto escalar gracias a la normalización L2.
- Recuperación aumentada (RAG) sobre bases de conocimiento internas: usar los embeddings de 1024 dimensiones como etapa de retrieval antes de un modelo generativo, sin necesidad de prefijos de tarea que compliquen el pipeline.
- Deduplicación y clustering de tickets de soporte: agrupar incidencias por similitud semántica para detectar patrones recurrentes y reducir el volumen manual.
- Minería de paráfrasis en catálogos de contenido: detectar títulos o descripciones duplicadas comparando matrices de similitud por lotes.
- Motor de recomendación basado en contenido: representar ítems y perfiles de usuario como vectores y recuperar los más afines por similitud coseno.
- Moderación y clasificación semántica ligera: usar los embeddings como features de entrada para clasificadores posteriores en tareas de etiquetado de texto.
- Evaluación de similitud en control de calidad de traducciones o resúmenes: comparar la representación del texto fuente y de la salida para detectar desviaciones semánticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de KerasHub remite a la model card original de GTE para benchmarks, pero los datos concretos (MTEB, retrieval, etc.) no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 1,3 GB solo para pesos (335 M × 4 bytes), más activaciones y overhead del runtime; en fp16/bf16 bajaría a unos 0,7 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequeños; A100, H100 o RTX 4090 para indexación a gran escala con lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: KerasHub sobre JAX, TensorFlow o PyTorch; el formato de pesos es Keras, por lo que no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thenlper_gte_large` (este) | 335,14 M | 1024 | no disponible | MIT (pesos) | KerasHub, HF |
| `thenlper_gte_base` | 109,48 M | 768 | no disponible | MIT (pesos) | KerasHub, HF |
| `thenlper_gte_small` | 33,36 M | 384 | no disponible | MIT (pesos) | KerasHub, HF |

La comparación se limita a la propia familia GTE porque la información proporcionada no incluye datos de otros modelos de embeddings comparables (por ejemplo, E5, BGE o SimCSE) ni sus benchmarks. No disponible para alternativas externas.

## Limitaciones y advertencias

- Modelo solo para inglés: no se documentan capacidades multilingües, por lo que su uso en castellano u otros idiomas no está respaldado por la model card.
- Es un encoder, no un generador: no produce texto, no razona y no soporta tool calling; no debe emplearse como sustituto de un LLM.
- Riesgo de sesgos: al entrenarse sobre pares de texto a gran escala, puede heredar sesgos presentes en el corpus, aunque la model card no detalla análisis de sesgo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir similitudes engañosas en dominios muy especializados si el corpus de entrenamiento no los cubre.
- Longitud de contexto no documentada: conviene validar empíricamente el truncado antes de indexar pasajes largos.
- Licencia: los pesos son MIT, lo que permite uso comercial; el código Keras es Apache 2.0. Verificar la procedencia original en `thenlper/gte-large` antes de redistribuir.
- Formato de pesos Keras: la integración en stacks que esperan safetensors o GGUF requiere conversión, no documentada en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria de este empaquetado concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/thenlper_gte_large
- Model card original de GTE Large: https://huggingface.co/thenlper/gte-large
- GTE Small: https://huggingface.co/thenlper/gte-small
- GTE Base: https://huggingface.co/thenlper/gte-base
- Perfil del autor original: https://huggingface.co/thenlper
- KerasHub Beginner Guide: https://keras.io/guides/keras_hub/getting_started/
- KerasHub Model Publishing Guide: https://keras.io/guides/keras_hub/upload/
- Keras (sitio principal): https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
- Licencia MIT: https://opensource.org/licenses/MIT
- Licencia Apache 2.0 de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
