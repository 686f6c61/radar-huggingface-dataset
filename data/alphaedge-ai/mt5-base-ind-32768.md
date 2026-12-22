# alphaedge-ai/mt5-base-ind-32768

## Resumen

`alphaedge-ai/mt5-base-ind-32768` es una version recortada (trimmed) de `google/mt5-base` optimizada para el idioma indonesio mediante la reduccion del vocabulario del tokenizador. El autor, alphaedge-ai, parte del modelo original de Google y aplica la tecnica de trimming documentada por Hugging Face, reduciendo el vocabulario de 250.112 a 32.768 tokens y el numero de parametros de 582.401.280 a 248.560.896, lo que supone una reduccion del 57,32 % en tamano y del 86,90 % en vocabulario.

El modelo mantiene la arquitectura encoder-decoder de mT5 y conserva los 256 byte tokens de fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. El objetivo es reducir la huella de memoria y el coste de despliegue para tareas en indonesio sin degradar sustancialmente el rendimiento respecto al modelo base en ese idioma.

Es relevante porque demuestra una via practica de especializacion de modelos multilingues grandes en un solo idioma, permitiendo desplegar un modelo de 248 millones de parametros en entornos con recursos limitados. El modelo se publica bajo licencia Apache 2.0 y esta disponible en formato safetensors para la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`, un transformer encoder-decoder preentrenado de forma masiva y multilingue (paper arXiv:2010.11934). No se ha realizado un reentrenamiento completo: la intervencion consiste en el recorte del vocabulario del tokenizador y el ajuste de las matrices de embeddings y de la capa de salida del decoder para eliminar los tokens no relevantes para el indonesio.

El proceso de trimming se apoyo en un conjunto de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, a partir del cual se seleccionaron los 32.768 tokens mas frecuentes para el indonesio. Se conservaron explicitamente los 256 byte tokens y los 100 tokens centinela `<extra_id_N>` necesarios para el funcionamiento del esquema span-corruption de mT5. No se dispone de informacion sobre fases adicionales de ajuste fino, RLHF o DPO.

## Capacidades

- Generacion de texto y tareas text-to-text propias de mT5 (resumen, traduccion, respuesta a preguntas, parafraseo).
- Rellenado de mascaras (fill-mask) mediante el esquema de tokens centinela `<extra_id_N>`.
- Procesamiento de texto en indonesio con un vocabulario especializado que reduce la fragmentacion de tokens.
- Capacidad multilingue residual limitada: el modelo conserva tokens de otros idiomas, pero el autor advierte que el rendimiento fuera del indonesio puede degradarse.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion y etiquetado de textos en indonesio: el modelo puede usarse como encoder para extraer representaciones y alimentar clasificadores de resenas, noticias o tickets de soporte, aprovechando su vocabulario especializado y su menor huella de memoria.
- Rellenado de mascaras para correccion o autocompletado: la tarea fill-mask permite sugerir palabras faltantes en frases en indonesio, util en editores o sistemas de asistencia de escritura.
- Resumen de documentos en indonesio: al ser un modelo text-to-text, puede ajustarse con datos etiquetados para resumir articulos o informes con un coste de inferencia reducido frente a mT5-base.
- Traduccion indonesio a otros idiomas: aunque el vocabulario esta optimizado para indonesio, el modelo conserva tokens multilingues suficientes para tareas de traduccion tras un ajuste fino.
- Generacion aumentada por recuperacion (RAG) en indonesio: el modelo puede actuar como generador en pipelines RAG donde el contexto se recupera de una base documental, con menor consumo de VRAM que el modelo original.
- Despliegue en entornos con recursos limitados: al tener 248 millones de parametros y un repo de 2,0 GB, es adecuado para servicios en CPU o GPU consumer donde mT5-base no cabria con holgura.
- Preprocesamiento y aumento de datos: puede generar variantes de texto o rellenar campos en conjuntos de datos en indonesio para entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,0 GB para los pesos (248,5 M de parametros x 4 bytes), mas memoria para activaciones y KV cache.
- En fp16/bf16: aproximadamente 0,5 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes con amplio margen.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documenta soporte oficial para estas ultimas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-ind-32768 | 248.560.896 | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | 250.112 | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible | 250.112 | no disponible | Apache 2.0 | Hugging Face |

El modelo trimmed reduce un 57,32 % los parametros respecto a `google/mt5-base` manteniendo la misma arquitectura, a costa de perder cobertura lexica en idiomas distintos del indonesio. Frente a `google/mt5-small`, el modelo trimmed tiene un vocabulario mucho menor pero conserva la profundidad de la variante base.

## Limitaciones y advertencias

- El rendimiento fuera del indonesio puede degradarse significativamente porque se eliminaron tokens poco frecuentes en ese idioma.
- El proceso de trimming no garantiza paridad exacta con el modelo original; el autor indica que "deberia" comportarse de forma similar, sin datos de benchmarks que lo confirmen.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano, especialmente en tareas abiertas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de mT5 y se recomienda revisar las condiciones del modelo base.
- No se documenta la longitud de contexto soportada ni la compatibilidad con cuantizaciones especificas.
- El modelo tiene muy pocas descargas (20) y 0 likes, lo que sugiere una validacion comunitaria limitada.
- No se han publicado evaluaciones formales de sesgos ni de robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-ind-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
