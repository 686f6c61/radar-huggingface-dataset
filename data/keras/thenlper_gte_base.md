# keras/thenlper_gte_base

## Resumen

`keras/thenlper_gte_base` es la conversión al ecosistema KerasHub del modelo GTE (General Text Embeddings) de tamaño base, publicado originalmente por Alibaba DAMO Academy bajo el identificador `thenlper/gte-base`. Se trata de un encoder BERT de 12 capas y 109,48 millones de parámetros que transforma frases y pasajes en vectores densos de 768 dimensiones, con mean pooling y normalización L2, de modo que la similitud coseno equivale directamente al producto escalar. No requiere prefijos de tarea ni de consulta, lo que simplifica su integración en pipelines de recuperación.

El modelo resuelve el problema de la representación semántica de texto en inglés para búsqueda semántica, recuperación de pasajes, agrupamiento (clustering) y minería de paráfrasis. Frente a los modelos de embeddings generativos, su naturaleza encoder-only ofrece latencia baja y un coste computacional contenido, lo que lo hace apto para indexar grandes corpus y para servir consultas en producción. Se entrenó con aprendizaje contrastivo multi-etapa sobre pares de texto a gran escala.

Esta ficha describe la versión empaquetada para KerasHub, que permite cargar el modelo con `BertTextEmbedder.from_preset` y ejecutarlo indistintamente sobre los backends JAX, TensorFlow y PyTorch. Es relevante para equipos que ya trabajan con Keras y quieren incorporar embeddings de calidad sin salir del ecosistema, así como para quienes necesitan una alternativa ligera y de licencia permisiva a otros modelos de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only tipo BERT (12 capas) |
| Parametros totales | 109,48 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT para los pesos; Apache 2.0 para el codigo de Keras |
| Formato de pesos | Pesos KerasHub (repo de 0,4 GB); no se indica GGUF ni safetensors |
| Dimension del embedding | 768 |
| Pooling | Mean pooling + normalizacion L2 |
| Backends soportados | JAX, TensorFlow, PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder BERT estándar de 12 capas con 109,48 millones de parámetros, adaptado para producir embeddings de frase mediante mean pooling sobre los estados ocultos y normalización L2 posterior. Esta combinación hace que la similitud coseno entre dos vectores sea equivalente a su producto escalar, lo que abarata el cálculo en índices vectoriales. La model card indica que el entrenamiento se realizó con aprendizaje contrastivo multi-etapa sobre pares de texto a gran escala, siguiendo la receta de la familia GTE original de Alibaba DAMO Academy.

No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, que no aplican a un encoder de este tipo. La conversión a KerasHub mantiene la arquitectura original y expone el backbone BERT, el preprocesador y el embedder como componentes separados, lo que permite inspeccionar los token IDs y los estados por token antes del pooling.

## Capacidades

- Generación de embeddings de frase y de pasaje en inglés, con vectores de 768 dimensiones listos para comparar.
- Búsqueda semántica y recuperación de pasajes mediante similitud coseno o producto escalar.
- Similitud entre pares de frases y matrices de similitud por lotes.
- Agrupamiento (clustering) y minería de paráfrasis sobre representaciones densas.
- Sin necesidad de prefijos de consulta o de documento, lo que simplifica el uso en producción.
- Ejecución multiplataforma sobre JAX, TensorFlow y PyTorch a través de KerasHub.
- Acceso al backbone BERT y al preprocesador para inspección de tokens y estados ocultos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica en documentación técnica: se indexan los pasajes con `encode_documents()` y se consulta con `encode_text()`, ordenando por similitud; el modelo es adecuado por su latencia baja y su ventana de encoder BERT.
- Recuperación aumentada (RAG) en inglés: se usa como retriever denso para alimentar un LLM generativo, aprovechando que no requiere prefijos y que sus vectores normalizados simplifican el índice.
- Deduplicación y clustering de tickets de soporte: se agrupan incidencias por similitud semántica para detectar duplicados y patrones recurrentes en grandes volúmenes.
- Minería de paráfrasis en corpus de texto: se comparan pares de frases para detectar reformulaciones, útil en control de calidad de traducciones o en datasets de entrenamiento.
- Motor de recomendación de contenido textual: se generan embeddings de artículos o productos y se recomiendan ítems cercanos en el espacio vectorial.
- Filtrado semántico en pipelines de moderación: se comparan mensajes entrantes contra una lista de referencias para detectar similitud con casos conocidos.
- Evaluación de similitud en sistemas de preguntas y respuestas: se mide la cercanía entre la respuesta candidata y la respuesta de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo original `thenlper/gte-large` para consultar benchmarks, fuentes de datos y casos de uso previstos, pero no incluye cifras propias en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 109,48 M de parámetros, en FP32 ocupa aproximadamente 0,44 GB de pesos; en FP16 alrededor de 0,22 GB; en INT8 unos 0,11 GB. El consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutarlo; una RTX 3060, RTX 4060 o superior es suficiente para servir lotes moderados.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para volúmenes bajos.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow o PyTorch; exportación a formatos de serving estándar no detallada en la información disponible. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 12 capas, la latencia por lote suele ser de pocos milisegundos en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keras/thenlper_gte_base` | 109,48 M | 768 | No disponible | MIT (pesos) | KerasHub |
| `thenlper_gte_small` | 33,36 M | 384 | No disponible | MIT (pesos) | KerasHub / Hugging Face |
| `thenlper_gte_large` | 335,14 M | 1024 | No disponible | MIT (pesos) | KerasHub / Hugging Face |
| `thenlper/gte-base` (original) | 109,48 M | 768 | No disponible | MIT | Hugging Face |

La comparativa se limita a la propia familia GTE porque la información proporcionada no incluye datos de rendimiento frente a otros modelos de embeddings como E5, BGE o Sentence-BERT. La elección entre `small`, `base` y `large` depende del presupuesto de latencia y de la calidad de recuperación requerida: `base` ofrece un equilibrio entre ambos, mientras que `small` prioriza velocidad y `large` prioriza precisión.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- No se especifican sesgos conocidos en la información disponible; como modelo entrenado sobre pares de texto a gran escala, puede heredar sesgos presentes en esos datos.
- Riesgo de alucinación no aplica en sentido estricto al no ser generativo, pero sí puede producir similitudes engañosas en dominios muy especializados o con vocabulario fuera de distribución.
- La longitud máxima de contexto no se detalla en la información proporcionada; conviene verificar la configuración del tokenizador BERT antes de indexar pasajes largos.
- La licencia MIT de los pesos permite uso comercial, pero el código de Keras se distribuye bajo Apache 2.0, por lo que conviene revisar ambas licencias en producción.
- No se confirma soporte de cuantización ni de formatos GGUF en la información disponible, lo que limita las opciones de despliegue en entornos con restricciones de memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/thenlper_gte_base
- Model card original de GTE: https://huggingface.co/thenlper/gte-large
- Modelo GTE small: https://huggingface.co/thenlper/gte-small
- Modelo GTE base: https://huggingface.co/thenlper/gte-base
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Documentación de Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
- Repositorio de KerasHub: https://github.com/keras-team/keras-hub
- Licencia MIT: https://opensource.org/licenses/MIT
