# keras/thenlper_gte_small

## Resumen

`keras/thenlper_gte_small` es la implementación en KerasHub del modelo GTE-small (General Text Embeddings), un encoder BERT de tipo sentence embedding publicado originalmente por Alibaba DAMO Academy bajo el identificador `thenlper/gte-small`. Este repositorio no contiene un modelo generativo, sino un encoder de 33,36 millones de parámetros que transforma frases y pasajes en vectores densos de 384 dimensiones, con mean pooling y normalización L2, de forma que la similitud coseno equivale al producto escalar. Su función es servir de base para búsqueda semántica, recuperación de pasajes, clustering y minería de paráfrasis.

La relevancia de esta ficha radica en que el modelo se distribuye como preset de KerasHub, lo que permite cargarlo con `BertTextEmbedder.from_preset()` y ejecutarlo indistintamente sobre los backends JAX, TensorFlow y PyTorch. Es la variante más pequeña de la familia GTE, que también incluye `thenlper_gte_base` (109,48 M de parámetros, 768 dimensiones) y `thenlper_gte_large` (335,14 M de parámetros, 1024 dimensiones).

Al tratarse de un encoder de embeddings y no de un modelo de lenguaje, no dispone de ventana de contexto generativa, tool calling ni capacidades de razonamiento multi-paso. Su ámbito es exclusivamente la representación vectorial de texto en inglés. El repositorio tiene un tamaño de 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (12 capas) con mean pooling y normalizacion L2 |
| Parametros totales | 33,36 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (unico idioma indicado en la model card) |
| Licencia | pesos bajo MIT; codigo Keras bajo Apache 2.0 |
| Formato de pesos | pesos KerasHub (carga via `from_preset`); no se especifican safetensors ni GGUF |
| Dimension del embedding | 384 |
| Libreria | keras-hub |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only de tipo BERT con 12 capas y 33,36 M de parámetros, que produce representaciones de 384 dimensiones. La model card indica que la familia GTE se entrenó con aprendizaje contrastivo multi-etapa sobre pares de texto a gran escala, lo que permite obtener embeddings de frases y pasajes sin necesidad de prefijos de tarea (ni `query:` ni `passage:`), a diferencia de otros modelos de retrieval como E5. La salida se obtiene mediante mean pooling seguida de normalización L2.

La implementación en KerasHub expone dos rutas de uso: `encode_text()` para consultas y `encode_documents()` para pasajes, ambas ejecutando el mismo encoder, y una función `similarity()` que calcula el producto escalar entre embeddings. También permite cargar el preprocesador (`BertTextEmbedderPreprocessor`) y el backbone BERT (`BertBackbone`) por separado para inspeccionar los token IDs y los estados ocultos por token antes del pooling. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de embeddings de frases y pasajes en inglés con 384 dimensiones.
- Búsqueda semántica y recuperación de pasajes mediante similitud coseno (equivalente a producto escalar por la normalización L2).
- Similitud entre pares de frases y construcción de matrices de similitud por lotes.
- Clustering de textos y minería de paráfrasis.
- Sin prefijos de tarea: la misma codificación sirve para consulta y documento.
- Ejecución multi-backend: JAX, TensorFlow y PyTorch a través de KerasHub.
- Acceso al backbone BERT y a los estados ocultos por token para tareas de análisis.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Búsqueda semántica en documentación técnica: se codifican los fragmentos con `encode_documents()` y la consulta del usuario con `encode_text()`, y se ordenan por similitud coseno. Los 384 dimensiones y los 33 M de parámetros permiten indexar corpus grandes con coste de almacenamiento reducido.
- Recuperación de pasajes para pipelines RAG: el encoder actúa como retriever en la primera fase, alimentando los fragmentos recuperados a un modelo generativo. Su tamaño compacto reduce la latencia del paso de recuperación.
- Deduplicación y clustering de tickets de soporte: se generan embeddings de cada ticket y se agrupan por similitud para detectar incidencias repetidas o temas recurrentes.
- Minería de paráfrasis en corpus de preguntas frecuentes: se comparan pares de frases con la matriz de similitud para identificar formulaciones equivalentes.
- Moderación y clasificación por similitud: se codifican prototipos de categorías y se asigna cada mensaje nuevo a la categoría con mayor similitud.
- Búsqueda en bases de conocimiento internas: al no requerir prefijos de tarea ni instrucciones, se integra directamente en índices vectoriales existentes sin reentrenamiento.
- Evaluación de similitud semántica en investigación: útil como baseline ligero en experimentos de sentence similarity en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye tablas de MMLU, MTEB, HumanEval ni métricas de retrieval comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (33,36 M de parámetros, aproximadamente 130 MB de pesos en fp32); en fp16 o int8 el consumo es aún menor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también puede ejecutarse en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de memoria disponible (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: KerasHub con backend JAX, TensorFlow o PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Capas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thenlper_gte_small` (esta ficha) | 33,36 M | 384 | 12 | MIT (pesos) | KerasHub, Hugging Face |
| `thenlper_gte_base` | 109,48 M | 768 | 12 | MIT (pesos) | KerasHub, Hugging Face |
| `thenlper_gte_large` | 335,14 M | 1024 | 24 | MIT (pesos) | KerasHub, Hugging Face |

Las tres variantes comparten arquitectura BERT encoder-only, idioma inglés y licencia MIT, y se diferencian en capacidad y dimensión de salida. No se dispone de datos de rendimiento comparativo (MTEB u otras métricas) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés: no se declara soporte multilingüe.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de sesgos heredados de los datos de entrenamiento contrastivo, no documentados en la información disponible.
- La longitud máxima de contexto no se especifica en la model card de este repositorio, lo que obliga a consultar la model card original de `thenlper/gte-small` antes de usarlo con pasajes largos.
- La licencia MIT se declara para los pesos; el código Keras se distribuye bajo Apache 2.0. Conviene verificar ambas condiciones para uso comercial.
- El repositorio no registra descargas ni validación comunitaria, por lo que su mantenimiento y soporte no están garantizados.
- No se documentan métodos de cuantización ni formatos alternativos de pesos (GGUF, ONNX), lo que limita su integración en algunos runtimes de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/thenlper_gte_small
- Modelo original GTE-small: https://huggingface.co/thenlper/gte-small
- Model card de referencia GTE: https://huggingface.co/thenlper/gte-large
- Organización thenlper en Hugging Face: https://huggingface.co/thenlper
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Documentación de Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
- Licencia MIT: https://opensource.org/licenses/MIT
- Licencia Apache 2.0 de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
