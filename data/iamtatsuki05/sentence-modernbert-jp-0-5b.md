# iamtatsuki05/Sentence-ModernBERT-JP-0.5B

## Resumen

Sentence-ModernBERT-JP-0.5B es un modelo de embeddings de frases en japones desarrollado por iamtatsuki05 (serie MIREI). Se trata de un fine-tuning mediante aprendizaje contrastivo supervisado del checkpoint iamtatsuki05/Sentence-ModernBERT-JP-0.5B-PT sobre el dataset cl-nagoya/ruri-v3-dataset-ft, y produce representaciones vectoriales de 1.280 dimensiones mediante mean pooling. Su proposito es servir como encoder de recuperacion y similitud semantica para japones, con una ventana de contexto de 8.192 tokens muy superior a la de los encoders BERT clasicos.

El modelo parte de la arquitectura ModernBERT, un transformer encoder con RoPE como codificacion posicional, tokenizador SentencePiece con vocabulario de 102.400 entradas y 677,5 millones de parametros totales (548 millones sin contar embeddings). Con licencia MIT y un tamano de repositorio de 2,7 GB, esta pensado para integrarse en pipelines de retrieval, RAG y busqueda semantica en japones.

Su relevancia actual radica en que compite directamente con encoders japoneses consolidados como los de la familia Ruri, y el autor publica una comparativa interna en JMTEB v2 donde este modelo destaca especialmente en la tarea de retrieval (61,11), por encima de sus hermanos de serie basados en Llama. El modelo lleva pocas descargas (85) y ninguna valoracion en el momento de redactar esta ficha, por lo que debe considerarse una opcion emergente mas que un estandar consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional) |
| Parametros totales | 677.538.560 (679M); 548M sin embeddings |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | japones |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.280 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Modelo base | iamtatsuki05/Sentence-ModernBERT-JP-0.5B-PT |
| Dataset de fine-tuning | cl-nagoya/ruri-v3-dataset-ft |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT, un encoder transformer bidireccional que sustituye la codificacion posicional absoluta por RoPE y utiliza un tokenizador SentencePiece de vocabulario amplio (102.400). El checkpoint de partida es un modelo preentrenado con objetivo de masked language modeling (etiqueta masked-lm en la model card), sobre el que se aplica un fine-tuning supervisado con aprendizaje contrastivo sobre el dataset cl-nagoya/ruri-v3-dataset-ft. El resultado se agrega mediante mean pooling para producir un vector de 1.280 dimensiones normalizado, y la similitud entre frases se calcula con distancia coseno.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas adicionales de RLHF o DPO (no aplicables habitualmente a encoders de embeddings). La innovacion tecnica principal es el uso de ModernBERT como backbone para embeddings de frases en japones, combinado con una ventana de contexto de 8.192 tokens que permite codificar documentos largos sin truncamiento agresivo, algo poco comun en encoders de este tamano. El autor enmarca el trabajo en la serie MIREI, con una publicacion en NLP2026 y un preprint en arXiv (2611.41554) que analiza que hace fuertes a los embeddings de frases basados en decoder frente a encoder.

## Capacidades

- Generacion de embeddings de frases y documentos en japones con 1.280 dimensiones y normalizacion L2 opcional.
- Similitud semantica entre frases (sentence-similarity) mediante coseno.
- Recuperacion de informacion (retrieval) y busqueda semantica sobre corpus japoneses.
- Reranking de resultados de busqueda.
- Clasificacion de texto por similitud con prototipos o etiquetas.
- Clustering de documentos a partir de sus representaciones vectoriales.
- Extraccion de caracteristicas (feature-extraction) para pipelines downstream.
- Soporte de entradas largas de hasta 8.192 tokens, util para parrafos y documentos extensos.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un encoder de texto.

## Casos de uso

- Busqueda semantica en corpus japoneses: indexar documentos con el modelo y recuperar los mas relevantes ante una consulta en lenguaje natural, aprovechando la ventana de 8.192 tokens para indexar fragmentos largos sin perder contexto.
- RAG (generacion aumentada por recuperacion) sobre documentacion en japones: usar el modelo como retriever para alimentar a un LLM generativo con pasajes relevantes, reduciendo alucinaciones al anclar la respuesta en fuentes recuperadas.
- Deduplicacion y clustering de articulos o tickets: agrupar textos similares calculando la matriz de similitud coseno entre embeddings, util en soporte tecnico o gestion de contenidos.
- Clasificacion zero-shot o few-shot: comparar el embedding de un texto con el de descripciones de categoria para asignar etiquetas sin entrenamiento adicional.
- Reranking en pipelines de busqueda hibrida: combinar busqueda lexica (BM25) con este encoder para reordenar los candidatos por relevancia semantica en japones.
- Moderacion y deteccion de duplicados en foros o redes: identificar mensajes casi identicos o variantes de spam mediante umbrales de similitud.
- Sistemas de recomendacion de contenido: calcular la afinidad entre el perfil de un usuario y articulos o productos descritos en japones a partir de sus embeddings.

## Benchmarks y rendimiento

Resultados publicados por el autor en JMTEB v2 (media macro sobre cinco familias):

| Modelo | Arquitectura | Parametros | JMTEB-Avg | Retrieval | STS | Classification | Reranking | Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-ModernBERT-JP-0.5B (este modelo) | ModernBERT | 679M | 62,07 | 61,11 | 80,61 | 55,38 | 65,11 | 48,15 |
| Sentence-Llama-Bi-JP-0.5B | Llama | 661M | 57,13 | 50,17 | 77,67 | 52,96 | 56,99 | 47,85 |
| Sentence-Sarashina-Bi-0.5B | Llama | 661M | 62,81 | 55,47 | 83,44 | 58,50 | 66,82 | 49,80 |

El modelo obtiene el mejor resultado de la serie en retrieval (61,11) y queda por detras de Sentence-Sarashina-Bi-0.5B en la media global y en el resto de familias. No se han publicado resultados de benchmarks en la informacion disponible mas alla de esta comparativa interna del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en bfloat16 (677M parametros) y en torno a 0,7 GB en cuantizacion de 8 bits; la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 con margen; A100, H100 o L40S para alto throughput en produccion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: sentence-transformers (libreria principal), text-embeddings-inference (endpoints compatibles), Hugging Face Inference Endpoints; tambien es viable exportarlo a ONNX u otros runtimes, aunque no se documenta en la model card.
- Requisitos de software: sentence-transformers >= 4.1.0, transformers >= 4.51.0, accelerate >= 1.6.0, sentencepiece >= 0.2.0 y flash-attn >= 2.7.3 para la ruta recomendada con FlashAttention 2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | JMTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentence-ModernBERT-JP-0.5B | ModernBERT | 679M | 8.192 | 62,07 | MIT | Hugging Face |
| Sentence-Llama-Bi-JP-0.5B | Llama | 661M | no disponible | 57,13 | no disponible en la informacion | Hugging Face |
| Sentence-Sarashina-Bi-0.5B | Llama | 661M | no disponible | 62,81 | no disponible en la informacion | Hugging Face |

Frente a los dos modelos Llama de la misma serie, este encoder ModernBERT ofrece la mayor puntuacion de retrieval y una ventana de contexto documentada de 8.192 tokens, mientras que Sarashina-Bi-0.5B lidera en el resto de familias. No se dispone de comparacion directa con encoders japoneses externos a la serie (por ejemplo, la familia Ruri) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Es un encoder de embeddings, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgos inhererentes a los datos de preentrenamiento y al dataset ruri-v3-dataset-ft, no evaluados en la model card.
- La similitud semantica puede fallar en dominios muy especializados (juridico, medico, jerga) si no estan representados en el entrenamiento.
- Modelo emergente con muy pocas descargas y sin validacion independiente; la unica evaluacion disponible es la del propio autor.
- Aunque la licencia MIT permite uso comercial, conviene verificar las condiciones del dataset de fine-tuning y del checkpoint base antes de desplegar en produccion.
- Requiere versiones recientes de sentence-transformers y transformers; entornos con versiones antiguas pueden no cargar el modelo correctamente.
- No se documentan cuantizaciones oficiales ni latencias de referencia, lo que complica la planificacion de capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-0.5B
- Checkpoint base: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-0.5B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de fine-tuning: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Modelo hermano Llama: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-0.5B
- Modelo hermano Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-0.5B
- Preprint arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
