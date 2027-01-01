# claaat/nomic-embed-text-v1.5-onnx-int8

## Resumen

`claaat/nomic-embed-text-v1.5-onnx-int8` es una version cuantizada a int8 y exportada a ONNX de `nomic-ai/nomic-embed-text-v1.5`, un modelo de embeddings de texto disenado para busqueda semantica y recuperacion de documentos. Lo publica el usuario `claaat` como derivado del modelo original de Nomic AI, con el objetivo de reducir el peso del repositorio de 547 MB a unos 179 MB (0,2 GB en total) y permitir inferencia en CPU sin GPU.

La arquitectura subyacente es NomicBERT (familia BERT, encoder transformer bidireccional) y el modelo genera embeddings de 768 dimensiones con pooling de media y normalizacion L2. Segun la model card, conserva el 99,4 % y el 99,9 % de la calidad de busqueda del original en dos pruebas realizadas por el autor, y es 1,5 veces mas rapido que el fichero ONNX completo en una CPU con 12 hilos.

Es relevante ahora porque abre la puerta a pipelines de RAG y busqueda semantica en entornos sin GPU (portatiles, servidores de CPU, edge, navegador via transformers.js) manteniendo la licencia Apache 2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NomicBERT (encoder transformer bidireccional, familia BERT) |
| Parametros totales | no disponible (el repo pesa 0,2 GB; el fichero ONNX int8 ocupa 179 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en el ejemplo de la model card) |
| Tipos de cuantizacion | int8 (ONNX quantized) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), tokenizer.json |

## Arquitectura y entrenamiento

Se trata de una exportacion a ONNX con cuantizacion int8 del modelo `nomic-ai/nomic-embed-text-v1.5`, no de un entrenamiento nuevo. La arquitectura es NomicBERT, un encoder transformer bidireccional de la familia BERT orientado a `feature-extraction` y similitud de frases. El modelo produce un vector de 768 dimensiones por texto mediante pooling de media sobre las representaciones de tokens y normalizacion L2, tal como se muestra en el ejemplo de Python sin PyTorch de la model card.

No hay informacion en la model card sobre el dataset de entrenamiento, numero de tokens, ni si el modelo original uso tecnicas de aprendizaje contrastivo o RLHF. El autor solo indica que el fichero se genero a partir de los pesos de los autores originales y que la licencia es Apache 2.0. La innovacion practica de esta version es la cuantizacion int8 para CPU y la compatibilidad con multiples runtimes (onnxruntime, Sentence Transformers con backend ONNX, FastEmbed, LangChain, transformers.js).

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para similitud semantica y busqueda.
- Recuperacion de documentos para pipelines RAG (Retrieval-Augmented Generation).
- Busqueda semantica en ingles mediante prefijos obligatorios `search_query: ` y `search_document: `.
- Ejecucion en CPU sin GPU gracias a la cuantizacion int8 y al formato ONNX.
- Integracion con Sentence Transformers (backend ONNX), FastEmbed, LangChain y transformers.js (JavaScript).
- Uso como modelo de inferencia con `feature-extraction` y `sentence-similarity`.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo de embeddings.
- Capacidad multilingue limitada: solo ingles (`language: [en]`).

## Casos de uso

- Busqueda semantica en documentacion interna en ingles: indexar manuales y FAQ con el prefijo `search_document: ` y consultar con `search_query: `; el modelo cabe en CPU y no requiere GPU para servir consultas.
- RAG en un chatbot de soporte: generar embeddings de fragmentos de politicas y tickets para que un LLM recupere contexto relevante, usando el backend ONNX en un servidor de CPU.
- Deduplicacion y agrupacion de textos: calcular similitud coseno entre embeddings para detectar articulos o tickets duplicados en un corpus en ingles.
- Clasificacion de documentos por similitud: etiquetar correos o formularios comparando su embedding con prototipos de cada categoria.
- Busqueda en el navegador con transformers.js: integrar busqueda semantica en una aplicacion web sin backend, usando `dtype: "q8"` en el pipeline de feature-extraction.
- Prototipado y desarrollo local: ejecutar peticiones de embeddings en un portatil o CI sin GPU usando onnxruntime y `tokenizers`, con un peso de 179 MB.
- Filtrado previo en pipelines de recuperacion: primera fase de recuperacion de bajo coste antes de un reranker mas pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo conserva el 99,4 % y el 99,9 % de la calidad de busqueda del original en dos pruebas del autor, y que es 1,5 veces mas rapido que el fichero ONNX completo en una CPU con 12 hilos. No se especifican los nombres de esas pruebas ni los valores absolutos.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para ejecucion en CPU con ONNX Runtime.
- GPU recomendadas: no son necesarias; si se usa GPU seria opcional con `CUDAExecutionProvider` de onnxruntime, sin datos de rendimiento publicados.
- Cabe en cualquier consumer GPU y, sobre todo, en CPU: el fichero int8 ocupa 179 MB.
- Opciones de despliegue: onnxruntime (Python), Sentence Transformers con backend ONNX, FastEmbed, LangChain, transformers.js, y compatible con endpoints de text-embeddings-inference segun las etiquetas.
- Latencia y throughput: 1,5 veces mas rapido que el fichero ONNX completo en una CPU con 12 hilos, segun el autor; no se publican valores absolutos de latencia ni de embeddings por segundo.
- Nota de compatibilidad: la model card indica que Sentence Transformers 5 funciona con el backend ONNX y que la version 6 (diciembre de 2026) no se instala junto con su parte ONNX; con la version 6 recomienda FastEmbed o el ejemplo de Python sin PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/nomic-embed-text-v1.5-onnx-int8 | 0,2 GB en repo, fichero ONNX int8 de 179 MB | 512 tokens (truncado en el ejemplo) | ingles | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| nomic-ai/nomic-embed-text-v1.5 | 547 MB (pesos originales) | no disponible en la informacion | ingles | Apache 2.0 | Hugging Face |
| Alternativas de embeddings en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos en la informacion disponible es frente al modelo original del que deriva: 179 MB frente a 547 MB, 1,5 veces mas rapido en CPU con 12 hilos y retencion de calidad del 99,4 % y 99,9 % en las dos pruebas del autor.

## Limitaciones y advertencias

- Solo soporta ingles (`language: [en]`); no es adecuado para textos en castellano u otros idiomas.
- No es un modelo generativo: no produce texto, codigo ni razonamiento, solo vectores de 768 dimensiones.
- Requiere los prefijos `search_query: ` y `search_document: ` en las entradas; omitirlos degrada la calidad de recuperacion.
- La cuantizacion int8 puede introducir perdida de calidad frente al modelo en punto flotante; el autor reporta una retencion del 99,4 % y 99,9 % en dos pruebas, pero no se detallan los benchmarks ni los conjuntos de evaluacion.
- Truncado a 512 tokens en el ejemplo de la model card; textos mas largos pierden informacion por el final.
- Riesgo de alucinacion: no aplica de forma directa al no generar texto, pero los embeddings pueden producir falsos positivos en similitud semantica.
- Compatibilidad de dependencias: Sentence Transformers 6 (diciembre de 2026) no se instala junto con su parte ONNX; se requiere la version 5 o usar FastEmbed, onnxruntime o transformers.js.
- El modelo es una derivacion del original con el mismo esquema de licencia Apache 2.0; no se indica ninguna restriccion adicional de uso comercial en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuo por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/claaat/nomic-embed-text-v1.5-onnx-int8
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
