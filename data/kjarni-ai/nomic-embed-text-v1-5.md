# kjarni-ai/nomic-embed-text-v1.5

## Resumen

nomic-embed-text-v1.5 es un modelo de embeddings de texto en ingles desarrollado por Nomic AI, distribuido en este repositorio por kjarni-ai como un espejo sin modificaciones de los pesos originales. Su funcion es transformar texto en vectores densos de 768 dimensiones para tareas de similitud semantica, busqueda y recuperacion de informacion (RAG). El repositorio de kjarni-ai anade una model card propia orientada a su runtime nativo, pero los pesos, la configuracion y el tokenizador son identicos byte a byte a los del modelo original en la revision `e9b6763023c676ca8431644204f50c2b100d9aab`.

El modelo cuenta con 136.731.648 parametros (aproximadamente 137 millones) y una ventana de contexto de 8192 tokens, lo que lo situa en la gama de embeddings de contexto largo. Incorpora entrenamiento Matryoshka, lo que permite truncar el vector de 768 dimensiones a tamanos menores (por ejemplo 512, 256 o 128) con una perdida de calidad reducida, algo util para indexar a gran escala con menor coste de almacenamiento.

Es relevante ahora porque ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) para construir pipelines de busqueda semantica y RAG sin depender de APIs externas. El repositorio de kjarni-ai esta pensado para ejecutar el modelo de forma local desde una libreria nativa (sin Python, PyTorch ni ONNX Runtime), lo que simplifica el despliegue en entornos de produccion y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nomic_bert (transformer encoder tipo BERT) |
| Parametros totales | 136.731.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0.5 GB; se excluyen copias PyTorch, ONNX y OpenVINO) |
| Dimension del embedding | 768 (con truncamiento Matryoshka) |
| Prefijos de tarea | `search_query:` y `search_document:` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT (etiqueta de arquitectura `nomic_bert`) con 136,7 millones de parametros, disenado exclusivamente para generar embeddings de texto. No es un modelo generativo: produce un vector normalizado por texto de entrada, con 768 dimensiones por defecto. La ventana de contexto alcanza los 8192 tokens, lo que permite embeber documentos largos sin trocearlos agresivamente.

El entrenamiento original de Nomic AI incluye entrenamiento Matryoshka, una tecnica que estructura el espacio de embeddings de forma jerarquica para que las primeras dimensiones concentren la informacion mas relevante. Esto permite truncar el vector a 512, 256 o 128 dimensiones con una degradacion controlada del rendimiento. El modelo espera prefijos de tarea explicitos: `search_query:` para consultas y `search_document:` para los documentos indexados. Esta informacion sobre el dataset de entrenamiento, numero de tokens y uso de RLHF/DPO no esta disponible en la informacion proporcionada; el repositorio de kjarni-ai no modifica el modelo ni documenta el proceso de entrenamiento original.

## Capacidades

- Generacion de embeddings de texto en ingles con 768 dimensiones por defecto.
- Similitud semantica entre pares de textos (pipeline `sentence-similarity`).
- Busqueda semantica y recuperacion de documentos mediante comparacion de vectores.
- Soporte de contexto largo: hasta 8192 tokens por texto.
- Truncamiento Matryoshka: reduccion de la dimension del vector con perdida minima de calidad.
- Prefijos de tarea (`search_query:`, `search_document:`) para optimizar la recuperacion.
- Vectores normalizados listos para indexacion y calculo de similitud coseno.
- Ejecucion local sin Python, PyTorch, ONNX Runtime ni servidor mediante la libreria Kjarni (enlaces nativos para CLI, Python, Rust, C#, C++ y Go).
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es un modelo puramente de embeddings.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales y articulos con `search_document:` y consultar con `search_query:`, aprovechando los 8192 tokens de contexto para embeber secciones completas sin fragmentar en exceso.
- RAG (generacion aumentada por recuperacion): generar embeddings de una base de conocimiento y recuperar los fragmentos mas relevantes para alimentar a un LLM generativo, con vectores de 768 dimensiones o truncados para reducir el coste del indice.
- Atencion al cliente automatizada: construir un buscador de respuestas frecuentes donde el modelo compara la consulta del usuario con la base de respuestas y devuelve las mas similares (el ejemplo de la model card muestra puntuaciones de 0,822 frente a 0,359 para un texto no relacionado).
- Deduplicacion y agrupacion de textos: calcular similitud entre documentos para detectar duplicados o agrupar contenido tematicamente relacionado en pipelines de datos.
- Clasificacion zero-shot por similitud: comparar un texto con descripciones de categorias embebidas para asignar etiquetas sin entrenamiento supervisado adicional.
- Busqueda hibrida en aplicaciones de escritorio o moviles: integrar la libreria Kjarni (Rust, C#, C++, Go) para ofrecer busqueda por palabra clave, por significado e hibrida sobre una carpeta de documentos, sin dependencias de Python ni servicios externos.
- Moderacion y filtrado de contenido: comparar mensajes entrantes con patrones conocidos para priorizar revisiones, usando la similitud coseno como senal de proximidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo pesa aproximadamente 550 MB en safetensors (repo de 0.5 GB), por lo que la inferencia cabe holgadamente en GPU de consumo.
- VRAM estimada: en torno a 1-2 GB para inferencia en precision completa, segun el lote y la longitud de secuencia; los tipos de cuantizacion no estan documentados en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; tambien puede ejecutarse en CPU dado el reducido tamano del modelo.
- Despliegue: la model card documenta la libreria nativa Kjarni (CLI, Python, Rust, C#, C++, Go) sin necesidad de Python, PyTorch, ONNX Runtime ni servidor. Para el modelo original son habituales vLLM, llama.cpp, Ollama o TGI, aunque estos detalles no aparecen en la informacion proporcionada para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nomic-embed-text-v1.5 (este repo) | 136,7 M | 8192 | 768 (Matryoshka) | apache-2.0 | Hugging Face, Kjarni |
| nomic-ai/nomic-embed-text-v1.5 (original) | 136,7 M | 8192 | 768 (Matryoshka) | apache-2.0 | Hugging Face |
| Alternativas de embeddings de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado en la informacion proporcionada es el modelo original de Nomic AI, del que este repositorio es una copia identica de pesos. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado para otros idiomas.
- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling.
- Requiere el uso correcto de los prefijos `search_query:` y `search_document:`; omitirlos degrada la calidad de la recuperacion.
- Riesgo de sesgos heredados del corpus de entrenamiento original de Nomic AI, no documentado en la informacion disponible.
- La similitud semantica puede producir falsos positivos en textos con vocabulario solapado pero significado distinto; conviene validar umbrales en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo original de Nomic AI para confirmar obligaciones de atribucion.
- El repositorio de kjarni-ai exige Kjarni 0.8.8 o superior para el comando `similarity`; la version 0.8.7 lo rechaza (las librerias de esa version si lo ejecutan).
- No se documentan tipos de cuantizacion ni requisitos exactos de latencia/throughput, lo que limita la planificacion de capacidad sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/nomic-embed-text-v1.5
- Modelo original: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Revision de pesos original: `e9b6763023c676ca8431644204f50c2b100d9aab`
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni (releases y librerias): https://github.com/kjarni-ai/kjarni
- README e instrucciones de instalacion: https://github.com/kjarni-ai/kjarni#install
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
