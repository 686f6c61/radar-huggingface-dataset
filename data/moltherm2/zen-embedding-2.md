# moltherm2/zen-embedding-2

## Resumen

Zen Embedding 2 es un modelo de embeddings multilingue y multimodal publicado por el usuario moltherm2 (bajo la marca zenlm/Hanzo) que unifica texto (incluido codigo), imagenes, video y audio en un unico espacio vectorial de 768 dimensiones. Su valor diferencial es que permite consultas cruzadas entre modalidades: una consulta textual puede recuperar directamente una captura de pantalla, un fragmento de video o un tramo de codigo, sin pipelines separados por modalidad.

El modelo no se entrena desde cero: es un reempaquetado de google/embeddinggemma-2 de Google DeepMind, con los pesos sin modificar, redistribuido bajo licencia Apache-2.0. La arquitectura base es embedding_gemma2, con 744.371.512 parametros totales en el repositorio (1,5 GB en safetensors) y una ventana de contexto de 8.192 tokens, suficiente para varios minutos de audio o video transcrito.

Resulta relevante ahora porque cubre retrieval multimodal con un solo modelo y permite truncamiento Matryoshka a 512, 256 o 128 dimensiones, lo que reduce costes de almacenamiento e indice en produccion. Ademas, los encoders de vision y audio se pueden descargar por separado: 270M parametros solo para texto y 740M con vision y audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | embedding_gemma2 (transformer de embeddings, base google/embeddinggemma-2) |
| Parametros totales | 744.371.512 (740M con vision y audio; 270M solo texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en safetensors; la model card recomienda bfloat16 o float32, nunca float16) |
| Idiomas soportados | multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es embedding_gemma2, la familia de modelos de embeddings de Google DeepMind sobre la que se construye EmbeddingGemma 2. El modelo produce vectores de 768 dimensiones y admite truncamiento Matryoshka a 512, 256 y 128 dimensiones, de modo que las representaciones pueden recortarse sin reentrenar. Los encoders de cada modalidad se cargan de forma independiente: el encoder de texto solo pesa 270M parametros y el conjunto completo con vision y audio alcanza 740M.

No se ha entrenado desde cero: el repositorio redistribuye los pesos de google/embeddinggemma-2 (revision 914f7f89142e33e77833254d9c9b90c3cef7303b) sin cambios. Por tanto, los datos de entrenamiento, el numero de tokens, la composicion del dataset y si hubo RLHF o DPO no se detallan en la informacion disponible y remiten a la model card original de Google DeepMind. Una innovacion practica destacable es el uso de prefijos de tarea (task: search result, task: question answering, task: fact checking, task: code retrieval, task: classification, task: clustering, task: sentence similarity) que orientan el vector resultante, y marcadores explicitos como `<|image|>`, `<|video|>` y `<|audio|>` para entradas mixtas.

## Capacidades

- Generacion de embeddings de texto multilingue, incluido codigo fuente.
- Embeddings multimodales: imagenes, video y audio en el mismo espacio vectorial que el texto.
- Retrieval cruzado entre modalidades: una consulta de texto recupera imagenes, clips o fragmentos de codigo.
- Truncamiento Matryoshka a 512, 256 o 128 dimensiones para reducir coste de indice.
- Prefijos de tarea para retrieval, question answering, fact checking, code retrieval, clasificacion, clustering y similitud de frases.
- Soporte de entradas mixtas con marcadores `<|image|>`, `<|video|>` y `<|audio|>`.
- Carga selectiva de encoders: solo texto (270M) o texto + vision + audio (740M).
- Integracion con sentence-transformers y compatibilidad con endpoints.
- Servido en la pasarela Hanzo (api.hanzo.ai) como zen-embedding-2.

## Casos de uso

- Busqueda de codigo en repositorios: con el prefijo `task: code retrieval | query:` y documentos formateados como `title: archivo | text: ...`, el modelo permite localizar funciones o fragmentos concretos (por ejemplo, donde se construye una clave de cache) en indices de codigo fuente.
- Busqueda visual sobre capturas y grabaciones: una consulta textual en lenguaje natural puede recuperar capturas de pantalla o clips de video que muestren un fallo, gracias a la ventana de 8.192 tokens y a los encoders de vision y video.
- Atencion al cliente con base de conocimiento multimodal: indexar manuales, imagenes de producto y videos de soporte en un mismo espacio vectorial y responder consultas de texto recuperando la evidencia mas relevante de cualquier modalidad.
- Clasificacion y clustering de contenido mixto: usar `task: classification | query:` o `task: clustering | query:` sobre tickets, publicaciones o medios para agrupar por tema sin modelos separados.
- Verificacion de hechos (fact checking): con `task: fact checking | query:` comparar afirmaciones contra corpus documentales y medir similitud con `model.similarity`.
- Sistemas RAG multilingues: generar embeddings de documentos en varios idiomas y recuperar por similitud semantica con truncamiento a 256 o 128 dimensiones para reducir huella de almacenamiento.
- Moderacion y deduplicacion de medios: detectar duplicados o contenido casi identico entre imagenes, audio y video mediante similitud coseno en un espacio comun.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas, los datos de entrenamiento y las notas de seguridad estan en la model card original de google/embeddinggemma-2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bfloat16 para los 740M parametros completos; unos 0,6 GB para el modo solo texto (270M). En float32, el doble.
- GPU recomendadas: cualquier GPU con soporte de bfloat16 (Ampere o posterior), como A100, H100, L40S o RTX 3090/4090.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: sentence-transformers (libreria principal), endpoints compatibles y la pasarela Hanzo (api.hanzo.ai). No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Precaucion de precision: ejecutar en bfloat16 o float32; las activaciones desbordan float16 a NaN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen Embedding 2 | 740M (270M solo texto) | 8.192 tokens | Texto, imagen, video, audio | Apache-2.0 | Hugging Face (moltherm2/zen-embedding-2) |
| google/embeddinggemma-2 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Alternativas de embeddings multilingues (p. ej. familia BGE-M3, E5) | no disponible en la informacion | no disponible en la informacion | Texto | no disponible en la informacion | Hugging Face |

La comparativa detallada con modelos de terceros no esta disponible en la informacion proporcionada; el unico punto de referencia solido es el modelo base google/embeddinggemma-2, del que este repositorio es un reempaquetado con pesos identicos.

## Limitaciones y advertencias

- El modelo no se entrena desde cero: hereda todas las caracteristicas, sesgos y limitaciones de google/embeddinggemma-2.
- Riesgo de alucinacion: al ser un modelo de embeddings no genera texto, pero la calidad del retrieval depende de la similitud vectorial y puede devolver resultados irrelevantes en consultas ambiguas.
- Limitacion de contexto: 8.192 tokens; entradas mas largas deben truncarse o dividirse en fragmentos.
- Prefijos de tarea obligatorios en la practica: usar el prefijo incorrecto degrada la calidad del vector.
- Coherencia de dimension: consultas y documentos deben compartir la misma dimension tras el truncamiento Matryoshka.
- Precision: no usar float16 por riesgo de NaN en las activaciones.
- Licencia Apache-2.0, permisiva para uso comercial, pero al redistribuir pesos sin cambios conviene mantener la atribucion a Google DeepMind.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un reempaquetado reciente y no un modelo validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/moltherm2/zen-embedding-2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Pasarela Hanzo: https://api.hanzo.ai (servido como zen-embedding-2)
- Libreria sentence-transformers: https://sbert.net
