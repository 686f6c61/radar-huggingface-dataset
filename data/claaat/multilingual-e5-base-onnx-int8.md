# claaat/multilingual-e5-base-onnx-int8

## Resumen

`claaat/multilingual-e5-base-onnx-int8` es una version cuantizada a int8 en formato ONNX del modelo de embeddings `intfloat/multilingual-e5-base`, publicada por el usuario `claaat`. El modelo original es un encoder basado en XLM-RoBERTa de 278 millones de parametros que convierte textos en vectores densos de 768 dimensiones, pensado para busqueda semantica, recuperacion de informacion y RAG. Esta version comprimida ocupa 342 MB frente a los 1.112 MB del original y, segun la model card, mantiene el 99 % de la calidad de recuperacion corriendo 2,8 veces mas rapido en CPU.

El problema que resuelve es claro: desplegar embeddings multilingues en entornos sin GPU, con restricciones de memoria o en el navegador mediante transformers.js. Al estar cuantizado a int8 y exportado a ONNX, se puede ejecutar con `onnxruntime` en CPU, con FastEmbed, con Sentence Transformers (backend ONNX) o integrado en LangChain y LlamaIndex, lo que lo hace adecuado para pipelines RAG de bajo coste.

Es relevante ahora por su fecha de publicacion (diciembre de 2026) y porque combina dos tendencias: modelos de embeddings multilingues compactos y despliegue en el borde sin dependencias de PyTorch. La ventana de contexto efectiva es de 512 tokens; los documentos mas largos deben trocearse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo XLM-RoBERTa |
| Parametros totales | No disponible en la model card (el modelo base intfloat/multilingual-e5-base tiene 278 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX quantized); el original soporta fp32/fp16 |
| Idiomas soportados | 18 idiomas: ar, bn, de, en, es, fa, fi, fr, hi, id, ja, ko, ru, sw, te, th, yo, zh |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), mas `tokenizer.json` |
| Dimension del embedding | 768 |
| Tamano del repo | 0,4 GB (342 MB el archivo cuantizado) |
| Pooling | Media de tokens con normalizacion L2 |

## Arquitectura y entrenamiento

El modelo base es un encoder XLM-RoBERTa multilingue ajustado con el objetivo E5 (EmbEddings from bidirEctional Encoder Representations), que entrena el modelo para que consultas y pasajes proximos en significado queden cerca en el espacio de embeddings. Esta version no reentrena: aplica cuantizacion a int8 sobre los pesos del modelo base y los exporta a ONNX, manteniendo el tokenizador original. La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus ni si hubo tecnicas de alineacion como RLHF o DPO, datos que no estan disponibles.

La innovacion principal de esta ficha es la cuantizacion int8 con perdida minima de calidad: la model card afirma que conserva el 99 % de la calidad de busqueda del original, frente a un 94 % en la version int8 de Xenova. El pipeline requiere prefijar las entradas con `query: ` y `passage: `, tal como se entreno el modelo original; la model card advierte que sin estos prefijos los resultados empeoran. El ejemplo de inferencia con `onnxruntime` aplica pooling por media enmascarada y normalizacion L2.

## Capacidades

- Generacion de embeddings de 768 dimensiones para textos de hasta 512 tokens.
- Busqueda semantica y similitud de frases en 18 idiomas.
- Recuperacion de informacion (retrieval) para pipelines RAG.
- Clasificacion y agrupacion de textos por similitud coseno.
- Integracion con Sentence Transformers (backend ONNX), FastEmbed, LangChain, LlamaIndex y transformers.js.
- Inferencia en CPU sin PyTorch ni codigo remoto.
- No incluye generacion de texto, tool calling, agentes ni capacidades multimodales: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica multilingue en un motor de conocimiento interno: indexar documentos en 18 idiomas y recuperar los pasajes relevantes a una consulta escrita en cualquier idioma soportado, usando los 768 dimensiones y la similitud coseno.
- RAG para chatbots y asistentes: trocear documentos en fragmentos de hasta 512 tokens, generar embeddings con `passage: ` y almacenarlos en un vector store; en consulta, embeber la pregunta con `query: ` y recuperar los top-k.
- Despliegue en el borde o sin GPU: ejecutar el modelo con `onnxruntime` en CPU o en el navegador con transformers.js, ocupando 342 MB de disco y sin dependencias de PyTorch.
- Deduplicacion y agrupacion de contenidos: generar embeddings de miles de titulares o incidencias y agruparlos por similitud para detectar duplicados o temas recurrentes.
- Enrutado de tickets de soporte: embeber la descripcion del ticket y compararla contra embeddings de categorias o respuestas conocidas para asignar el equipo adecuado.
- Recomendacion de articulos relacionados: calcular la similitud entre el embedding de un articulo y el catalogo completo para sugerir lecturas.
- Filtrado de spam o moderacion semantica por similitud con ejemplos etiquetados, en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa de la model card es la comparacion de calidad y velocidad: 2,8 veces mas rapido en CPU que el original, manteniendo el 99 % de la calidad de busqueda (frente al 94 % de la version int8 de Xenova). El ejemplo de la model card muestra scores coseno de 0,875, 0,747 y 0,692 en una consulta de prueba, pero no constituye un benchmark formal.

## Requisitos de hardware

- VRAM estimada: 0 GB (disenado para CPU); en GPU se puede ejecutar con onnxruntime-gpu sin requisitos elevados dado su tamano de 342 MB.
- GPU recomendadas: no es necesario; opcionalmente cualquier GPU con soporte CUDA para onnxruntime.
- Cabe en cualquier CPU consumer y en el navegador via transformers.js.
- Opciones de despliegue: onnxruntime (CPU/GPU), Sentence Transformers con backend ONNX (version 5.x; la version 6 no se instala junto a su modulo ONNX a diciembre de 2026), FastEmbed, LangChain (`HuggingFaceEmbeddings`), LlamaIndex (`HuggingFaceEmbedding`) y transformers.js.
- Latencia y throughput: no disponibles numericamente; la model card solo indica la mejora de 2,8x respecto al modelo fp32 original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/multilingual-e5-base-onnx-int8 | no disponible (base 278 M) | 512 tokens | 99 % del original en CPU | MIT | Hugging Face, ONNX |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | Referencia (fp32) | MIT | Hugging Face, PyTorch |
| Xenova int8 (mencionado en la model card) | no disponible | 512 tokens | 94 % del original | no disponible | Hugging Face, ONNX |

El modelo cuantizado de `claaat` coincide con el original en tamano de contexto y licencia, reduce el peso de disco a un tercio y mejora la velocidad en CPU sin GPU; frente a la version int8 de Xenova, la model card reporta una retencion de calidad superior (99 % frente a 94 %).

## Limitaciones y advertencias

- Contexto limitado a 512 tokens: los documentos largos deben dividirse en fragmentos y el pooling por fragmentos puede perder relaciones entre secciones.
- Es un modelo de embeddings, no de generacion: no responde preguntas ni genera texto por si mismo.
- Requiere los prefijos `query: ` y `passage: ` para un rendimiento correcto; omitirlos degrada los resultados segun los autores del modelo original.
- Riesgo de sesgos y alucinacion de similitud: como todo modelo de embeddings, puede recuperar pasajes plausibles pero incorrectos; conviene validar con metricas de recall en el dominio de uso.
- La cuantizacion int8 introduce una perdida residual de calidad frente al original fp32.
- La compatibilidad de Sentence Transformers con su modulo ONNX esta rota en la version 6 a diciembre de 2026; hay que fijar versiones 5.7 a 5.99 y transformers inferior a 4.58.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el autor no ofrecio garantias ni parametros de entrenamiento detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claaat/multilingual-e5-base-onnx-int8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Paper referenciado en los tags: arxiv 2402.05672 (https://arxiv.org/abs/2402.05672)
- FAQ del modelo base sobre los prefijos: https://huggingface.co/intfloat/multilingual-e5-base#faq
