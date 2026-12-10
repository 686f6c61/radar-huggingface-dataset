# keras/gte_modern_bert_base

## Resumen

`gte_modern_bert_base` es un checkpoint de embeddings de frases publicado por el equipo de Keras dentro de KerasHub. No es un modelo entrenado desde cero por Keras, sino un port a Keras del modelo `Alibaba-NLP/gte-modernbert-base` de Alibaba-NLP, a su vez un fine-tune de embeddings sobre el backbone encoder-only ModernBERT Base de Answer.AI y LightOn. El modelo produce representaciones vectoriales densas de 768 dimensiones para textos de hasta 8.192 tokens, pensadas para busqueda semantica, recuperacion de informacion, clustering y similitud entre textos.

La relevancia practica esta en el contexto: la mayoria de modelos de embeddings clasicos (BERT base, MiniLM, E5) se quedan en 512 tokens, mientras que este hereda la ventana de 8.192 tokens de ModernBERT, lo que permite indexar documentos completos, contratos, articulos o fragmentos de codigo sin trocear. Ademas, al estar empaquetado en KerasHub, se puede ejecutar con backend JAX, PyTorch o TensorFlow usando la misma API, lo que simplifica el despliegue en entornos que ya usan Keras.

El checkpoint ocupa 0,6 GB, tiene 149,01 millones de parametros y se distribuye como preset de `keras_hub.models.ModernBertTextEmbedder`. Es un modelo de embeddings, no generativo: no produce texto, solo vectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder-only transformer) con embeddings de frases |
| Parametros totales | 149,01 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); codigo Keras bajo Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,6 GB en KerasHub) |
| Dimension del embedding | 768 |
| Pooling | `[CLS]` |
| Normalizacion | no (comparar con similitud coseno) |
| Prefijos de tarea | ninguno |

## Arquitectura y entrenamiento

El backbone es ModernBERT Base, un transformer encoder-only de 22 capas que moderniza la receta original de BERT con embeddings posicionales rotatorios (RoPE), atencion alterna entre local y global, capas feed-forward GeGLU y una ventana de contexto de 8.192 tokens. El backbone fue entrenado sobre 2 billones de tokens de texto y codigo. Sobre esa base, Alibaba-NLP aplico un fine-tune de embeddings que produce vectores de 768 dimensiones mediante pooling `[CLS]`, sin normalizacion L2 y sin prefijos de tarea, a diferencia de otros modelos de la familia GTE.

El checkpoint de Keras es un port de esos pesos al formato de KerasHub, con el codigo de modelo, preprocesador y tokenizador integrados en la libreria. La model card no detalla el dataset exacto de fine-tune, el numero de pares query-documento usados, ni si hubo entrenamiento con negativos duros o destilacion. Esa informacion deberia consultarse en la model card original de `Alibaba-NLP/gte-modernbert-base`.

## Capacidades

- Generacion de embeddings de frases de 768 dimensiones para busqueda semantica y recuperacion.
- Soporte de entradas de hasta 8.192 tokens, util para documentos largos sin trocear.
- Pooling `[CLS]` con vectores sin normalizar; la similitud se calcula con producto escalar tras normalizar L2 o directamente con similitud coseno.
- No requiere prefijos de tarea (`search_query:`, `search_document:`), a diferencia del preset hermano `modern_bert_embed_base`.
- API de KerasHub: `ModernBertTextEmbedder`, `ModernBertBackbone` y `ModernBertTokenizer`.
- Ejecutable con backend JAX, PyTorch o TensorFlow segun la instalacion de Keras 3.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un encoder de embeddings.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar paginas completas de manuales o referencias de API de hasta 8.192 tokens y recuperar los fragmentos mas relevantes para una consulta en lenguaje natural, sin necesidad de chunking agresivo.
- RAG sobre contratos o informes largos: generar embeddings de clausulas completas y recuperar las mas proximas a la pregunta del usuario antes de pasarlas a un modelo generativo.
- Deduplicacion y clustering de articulos o tickets de soporte: agrupar textos por similitud coseno de sus vectores `[CLS]` para detectar duplicados o temas recurrentes.
- Motor de recomendacion de contenido: calcular la similitud entre el historial de lectura de un usuario y el catalogo de articulos para ordenar recomendaciones.
- Clasificacion zero-shot por prototipos: construir un vector medio por categoria a partir de ejemplos etiquetados y asignar nuevas entradas a la clase mas cercana.
- Busqueda de codigo o fragmentos de repositorios: al haber sido entrenado el backbone sobre texto y codigo, permite recuperar funciones o bloques similares a una descripcion en lenguaje natural.
- Filtrado previo en pipelines de moderacion: comparar mensajes entrantes contra un banco de ejemplos problematicos para priorizar la revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de Keras remite a la model card original de `Alibaba-NLP/gte-modernbert-base` para consultar benchmarks, fuentes de datos y casos de uso previstos.

## Requisitos de hardware

- VRAM estimada: en fp32, unos 0,6 GB solo para pesos; en fp16/bf16, unos 0,3 GB. Con activaciones para lotes grandes y secuencias de 8.192 tokens, el consumo puede crecer de forma notable por la atencion cuadratica en las capas globales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16 con lotes pequenos; A100 o H100 para indexacion masiva con lotes grandes y secuencias largas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre ajustando el tamano de lote y la longitud de secuencia.
- Despliegue: via KerasHub con backend JAX, PyTorch o TensorFlow. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, ya que no es un modelo generativo.
- Latencia y throughput: no disponible.
- Recomendacion practica de la model card: reducir `sequence_length` (por ejemplo a 512) para textos cortos, ya que por defecto el preprocesador rellena hasta 8.192 tokens y eso penaliza el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pooling | Prefijos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `keras/gte_modern_bert_base` | 149,01 M | 8.192 | `[CLS]` | no | Apache 2.0 | KerasHub |
| `keras/modern_bert_embed_base` (Nomic) | 149,01 M | 8.192 | mean, L2 | `search_query:` / `search_document:` | Apache 2.0 | KerasHub |
| `Alibaba-NLP/gte-modernbert-base` | 149,01 M | 8.192 | `[CLS]` | no | Apache 2.0 | Hugging Face (transformers) |
| `answerdotai/ModernBERT-base` | 149,01 M | 8.192 | no aplica (backbone) | no aplica | Apache 2.0 | Hugging Face |

La diferencia principal frente a `modern_bert_embed_base` esta en el pooling y los prefijos: el de Nomic usa media con normalizacion L2 y espera prefijos de tarea, mientras que este usa `[CLS]` sin normalizar y no requiere prefijos. Frente al checkpoint original de Alibaba, el de Keras ofrece la misma arquitectura y pesos portados a la API de KerasHub.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Los embeddings no estan normalizados; si se compara con producto escalar sin normalizar L2, los resultados pueden ser incorrectos. Usar similitud coseno o normalizar antes.
- El preprocesador rellena por defecto hasta 8.192 tokens, lo que dispara el coste computacional en textos cortos si no se ajusta `sequence_length`.
- Idiomas soportados no documentados en la informacion disponible; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un backbone entrenado con 2 billones de tokens web, es probable que herede sesgos de ese corpus.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la recuperacion puede devolver pasajes poco relevantes si el corpus no cubre el dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del checkpoint original de Alibaba-NLP y del backbone ModernBERT.
- No se documentan cuantizaciones oficiales ni formatos GGUF/ONNX en la informacion disponible.
- El modelo tiene pocas descargas (29) y ningun like en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/keras/gte_modern_bert_base
- Modelo original: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Backbone ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Preset hermano (Nomic): https://huggingface.co/nomic-ai/modernbert-embed-base
- Documentacion de la API ModernBERT en KerasHub: https://keras.io/keras_hub/api/models/modern_bert/
- Notebook de inicio rapido: https://www.kaggle.com/code/ruchithaxwf/modernbert-quickstart
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Codigo de KerasHub: https://github.com/keras-team/keras-hub
