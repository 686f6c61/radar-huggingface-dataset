# kmgk/multilingual-e5-large-Q8_0-GGUF

## Resumen

multilingual-e5-large-Q8_0-GGUF es una conversion no oficial a formato GGUF cuantizado en Q8_0 del modelo de embeddings intfloat/multilingual-e5-large, publicada por el usuario kmgk y pensada para su uso con llama.cpp. El modelo transforma texto en vectores de 1.024 dimensiones y esta disenado para tareas de recuperacion de informacion, busqueda semantica y generacion aumentada por recuperacion (RAG) en entornos multilingues.

La relevancia de esta ficha radica en que permite ejecutar un modelo de embeddings de 558,8 millones de parametros en formatos ligeros y portables (llama-server, llama.cpp), sin necesidad de infraestructura basada en PyTorch. El archivo GGUF ocupa aproximadamente 603 MB, lo que facilita el despliegue en entornos locales o en contenedores.

Es importante subrayar que se trata de una conversion mecanica sin entrenamiento adicional: los pesos originales se transformaron a GGUF y se cuantizaron a Q8_0, manteniendo los tensores sensibles en F32 o F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BertModel con tokenizador de XLM-RoBERTa |
| Parametros totales | 558.838.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por texto (incluyendo prefijo y 2 tokens especiales) |
| Tipos de cuantizacion | Q8_0 (algunos tensores permanecen en F32 o F16) |
| Idiomas soportados | Multilingue |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `e5-large-q8_0.gguf`, 603 MB, SHA-256 `ca9c210c97aab666a9090833ff36c7de39d098eda8a12e71e8c5ac28cefcca1d`) |

## Arquitectura y entrenamiento

El modelo base es un BertModel con tokenizador de XLM-RoBERTa, orientado a la extraccion de caracteristicas (feature-extraction). Produce embeddings de 1.024 dimensiones a partir de texto. La conversion a GGUF se realizo con llama.cpp v1.2.0 a partir de la revision `3d7cfbdacd47fdda877c5cd8a79fbcc4f2a574f3` del repositorio original. Dado que el convertidor debe saber que tokenizador emplear, la ficha indica un ajuste explicito en `bert.BertModel.set_vocab` para usar el metodo de XLM-RoBERTa (`_xlmroberta_set_vocab`).

No hubo entrenamiento adicional durante la conversion: unicamente se convirtieron los pesos originales a GGUF y se cuantizaron a Q8_0. Para detalles sobre datos de entrenamiento, composicion del dataset, RLHF/DPO o innovaciones tecnicas del modelo base, la model card remite a la ficha original de intfloat/multilingual-e5-large; en la informacion disponible en esta ficha dichos datos no estan detallados.

## Capacidades

- Generacion de embeddings de texto de 1.024 dimensiones para tareas de similitud y recuperacion.
- Procesamiento multilingue (el modelo base esta etiquetado como multilingue).
- Compatible con el endpoint `/v1/embeddings` de llama-server, lo que facilita su integracion como API.
- Soporte de prefijos obligatorios `query: ` y `passage: ` (con espacio incluido) para distinguir consultas de documentos.
- Pooling configurable mediante la opcion `--pooling mean` en llama-server.
- Segun la informacion disponible, no se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio, dado que la tarea del modelo es exclusivamente la extraccion de embeddings.

## Casos de uso

- Busqueda semantica en corpus multilingues: el modelo genera embeddings de 1.024 dimensiones para consultas y documentos, comparables mediante similitud coseno; su naturaleza multilingue permite recuperar documentos en un idioma a partir de consultas en otro.
- Sistemas RAG (generacion aumentada por recuperacion): se puede usar para indexar fragmentos de hasta 512 tokens y recuperar los mas relevantes para alimentar a un modelo generador.
- Clasificacion de texto por similitud: agrupar o etiquetar textos mediante embeddings y umbrales de distancia.
- Deduplicacion de documentos: comparar embeddings para detectar contenidos duplicados o casi duplicados dentro de un repositorio documental.
- Motor de recomendacion de contenido: representar articulos o productos como vectores y sugerir elementos similares.
- Despliegue local o en contenedores: el archivo GGUF de 603 MB permite ejecutar el modelo mediante llama-server en entornos con recursos limitados, sirviendo las peticiones a traves de la API `/v1/embeddings`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El archivo GGUF Q8_0 ocupa 603 MB, lo que implica un requisito de memoria minimo del orden de ese tamano para cargar los pesos, mas el overhead de llama.cpp.
- Cabe en GPUs de consumo y tambien en CPU, aunque en la informacion disponible no se detallan modelos concretos recomendados (por ejemplo, RTX 4090, A100 o H100).
- Opciones de despliegue documentadas: llama.cpp / llama-server con `--embeddings --pooling mean -np 1 -c 512 -b 512 -ub 512 --port 8080`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kmgk/multilingual-e5-large-Q8_0-GGUF | 558.838.784 | 512 tokens | MIT | GGUF Q8_0 | Peso unico 603 MB, conversion no oficial |
| intfloat/multilingual-e5-large (modelo base) | Mismo peso, 558.838.784 | No detallado en esta ficha (el GGUF limita a 512 tokens) | MIT, segun su model card | Pesos originales (no GGUF) | Repositorio oficial en Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una conversion no oficial y no esta afiliada ni respaldada por los autores originales; conviene verificar la integridad con el SHA-256 indicado.
- La longitud de contexto esta limitada a 512 tokens por texto, incluyendo el prefijo y 2 tokens especiales.
- Los textos deben comenzar con `query: ` o `passage: ` (con espacio incluido); omitir el prefijo puede degradar la calidad de los embeddings.
- Si se envian IDs de tokens en lugar de texto, deben terminar con `</s>` (ID 2); sin ese token los embeddings pueden ser menos precisos.
- No se realizo entrenamiento adicional durante la conversion, por lo que el rendimiento depende del modelo base.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones por idioma; no disponible en la informacion proporcionada.
- Licencia MIT segun la model card; el credito del modelo corresponde a sus autores originales.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/kmgk/multilingual-e5-large-Q8_0-GGUF
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- llama.cpp: https://github.com/ggml-org/llama.cpp
