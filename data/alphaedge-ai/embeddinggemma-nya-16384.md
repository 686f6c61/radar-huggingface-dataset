# alphaedge-ai/embeddinggemma-nya-16384

## Resumen

`embeddinggemma-nya-16384` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m`, publicado por `alphaedge-ai` y optimizado para chichewa (codigo de idioma `ny`). Se ha obtenido mediante la tecnica de *trimming* de vocabulario, reduciendo el vocabulario original de 262.144 tokens a 16.384 tokens (una reduccion del 93,75%) y el numero de parametros de 307.581.696 a 118.838.016 (un 61,36% menos). El resultado es un encoder de frases y documentos mucho mas ligero, pensado para tareas de similitud semantica y recuperacion de informacion en chichewa.

El modelo se apoya en la arquitectura `gemma3_text` del modelo base y se distribuye en formato `safetensors` bajo la libreria `sentence-transformers`, con soporte para `text-embeddings-inference` y endpoints compatibles. Su proposito es ofrecer representaciones vectoriales de calidad para un idioma de bajos recursos sin cargar el coste de almacenamiento e inferencia de un vocabulario multilingue completo.

Es relevante porque demuestra una via practica de adaptar modelos multilingues de embeddings a idiomas concretos reduciendo drasticamente el tamano del modelo y del tokenizador, lo que facilita su despliegue en entornos con recursos limitados y en pipelines de busqueda semantica especificos de chichewa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`gemma3_text`), derivado de `google/embeddinggemma-300m` |
| Parametros totales | 118.838.016 (118,8 M); metadatos del Hub: 114.119.424 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; el modelo base se referencia como `quantized` en los metadatos) |
| Idiomas soportados | Chichewa (`ny`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | `safetensors` |

Datos adicionales: tamano del repositorio 0,5 GB; pipeline `sentence-similarity`; libreria `sentence-transformers`.

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de texto de la familia Gemma 3 orientado a generacion de embeddings. Sobre esa base se aplica una reduccion de vocabulario mediante *trimming*: se seleccionan los tokens mas relevantes para chichewa a partir de un corpus de minado de 97.692 textos del dataset `lbourdois/fineweb-2-trimming`, y se recorta la matriz de embeddings y la cabeza de salida al nuevo vocabulario de 16.384 tokens. Esto elimina la mayor parte de los parametros asociados al vocabulario multilingue original.

El resultado conserva la arquitectura transformer del modelo base pero con un tokenizador y una capa de embeddings mucho mas pequenos, lo que reduce el tamano total en un 61,36%. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni sobre si hubo etapas de ajuste con RLHF o DPO en el proceso de trimming. La innovacion tecnica destacable es precisamente el metodo de trimming de vocabulario aplicado a un modelo de embeddings multilingue para especializarlo en un idioma de bajos recursos.

## Capacidades

- Generacion de embeddings de frases y documentos para tareas de similitud semantica (`sentence-similarity`).
- Soporte de codificacion diferenciada de consultas y documentos (`encode_query` y `encode_document`).
- Calculo de similitudes y rankings entre consultas y documentos.
- Especializacion en chichewa (`ny`).
- Compatible con `text-embeddings-inference` y endpoints compatibles.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento; el modelo es un encoder de embeddings, no un modelo generativo conversacional.

## Casos de uso

- Busqueda semantica en chichewa: el modelo genera embeddings de consultas y documentos para construir un indice vectorial y recuperar pasajes relevantes; su tamano reducido (118,8 M de parametros) permite desplegarlo en infraestructura modesta.
- Sistemas de preguntas y respuestas sobre corpus en chichewa: se indexan fragmentos documentales con `encode_document` y se recuperan los mas similares a la pregunta del usuario con `encode_query`.
- Deduplicacion y agrupacion de textos: calcular similitudes entre embeddings para detectar documentos duplicados o casi duplicados en conjuntos de datos en chichewa.
- Clasificacion y enrutamiento de contenidos: usar los embeddings como caracteristicas de entrada para clasificadores ligeros que categoricen textos por tema.
- Recomendacion de contenido: comparar embeddings de articulos o publicaciones para sugerir elementos relacionados en una aplicacion editorial en chichewa.
- Filtrado de spam o moderacion: medir la distancia semantica frente a patrones conocidos para priorizar revision de contenidos.
- Integracion en pipelines de RAG: servir como recuperador en un sistema de generacion aumentada por recuperacion orientado a un idioma concreto, con menor huella de memoria que el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,8 M de parametros en `safetensors` (probablemente FP32/BF16), la huella de pesos ronda los 0,5 GB, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no se confirma en la ficha del autor.
- Cabe en GPU consumer: si, por el tamano del repositorio (0,5 GB) y el numero de parametros.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` y endpoints compatibles; no se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-nya-16384` | 118,8 M | 16.384 | No disponible | Chichewa (`ny`) | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` | 307,6 M | 262.144 | No disponible | Multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para chichewa | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo comparado mas directo es su base `google/embeddinggemma-300m`: el modelo recortado reduce parametros en un 61,36% y vocabulario en un 93,75%, a cambio de perder cobertura multilingue y quedarse solo con chichewa. No se dispone de informacion sobre otros modelos de embeddings especificos para chichewa para ampliar la comparativa.

## Limitaciones y advertencias

- Especializacion idiomatica: el modelo esta optimizado unicamente para chichewa (`ny`); su rendimiento en otros idiomas no esta documentado y probablemente sea degradado tras el recorte de vocabulario.
- Rendimiento no verificado: no se han publicado benchmarks que confirmen la calidad de los embeddings tras el trimming frente al modelo base.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero la calidad de la recuperacion dependera de la representacion generada; no hay metricas publicadas.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Contexto maximo no documentado: se desconoce la longitud de secuencia soportada, lo que limita planificar el troceado de documentos largos.
- Metadatos de parametros discrepantes: el Hub reporta 114.119.424 parametros de pesos completos frente a los 118.838.016 indicados en la model card; conviene verificar el conteo real.
- Modelo derivado de terceros: al ser un trimming de un modelo de Google, la trazabilidad de cambios y la reproducibilidad del proceso dependen de la documentacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nya-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
