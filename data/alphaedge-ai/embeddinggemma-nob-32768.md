# alphaedge-ai/embeddinggemma-nob-32768

## Resumen

`alphaedge-ai/embeddinggemma-nob-32768` es una version reducida del modelo de embeddings `google/embeddinggemma-300m`, especializada en noruego bokmal (codigo `nb`) mediante la tecnica de *trimming* de vocabulario. El autor, `alphaedge-ai`, reduce el vocabulario original de 262.144 tokens a 32.768 tokens, lo que elimina el 87,50% de las entradas del vocabulario y reduce el numero de parametros un 57,27% (de 307.581.696 a 131.420.928 parametros segun la model card; el Hub reporta 126.702.336 parametros de pesos completos).

El modelo se publica con la libreria `sentence-transformers` y el pipeline `sentence-similarity`, por lo que su uso previsto es la generacion de representaciones vectoriales de frases y documentos para tareas de recuperacion, similitud semantica y busqueda. Al recortar el vocabulario a un subconjunto orientado al noruego bokmal, el modelo reduce el tamano en disco (repositorio de 0,5 GB) y el coste computacional de la capa de embeddings, manteniendo la arquitectura subyacente de Gemma 3 text.

Es relevante porque demuestra una via practica de adaptacion de modelos multilingues grandes a un idioma concreto sin reentrenamiento completo: el *trimming* de vocabulario permite desplegar embeddings ligeros en idiomas de menor representacion, con menor huella de memoria y sin salir del ecosistema de licencias Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 text (`gemma3_text`), adaptada a embeddings con sentence-transformers |
| Parametros totales | 131.420.928 segun la model card; 126.702.336 parametros de pesos completos reportados por el Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,5 GB) |
| Idiomas soportados | noruego bokmal (`nb`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 262.144 del modelo original; reduccion del 87,50%) |
| Modelo base | google/embeddinggemma-300m (relacion: quantized) |
| Libreria / pipeline | sentence-transformers / sentence-similarity |

## Arquitectura y entrenamiento

El modelo deriva de `google/embeddinggemma-300m` y conserva su arquitectura `gemma3_text` orientada a generacion de embeddings de texto. La modificacion principal es la reduccion del vocabulario de 262.144 a 32.768 tokens mediante *trimming*, una tecnica que selecciona el subconjunto de tokens mas relevante para un idioma o dominio a partir de un corpus de mineria y elimina el resto de filas de la matriz de embeddings de entrada (y, en su caso, de la capa de salida), reduciendo el numero de parametros totales.

Segun la model card, el proceso de mineria utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se especifica en la informacion disponible si hubo un reentrenamiento posterior, ajuste fino o calibracion tras el recorte, ni el numero total de tokens de entrenamiento del modelo base. Tampoco se detalla si el modelo conserva las tecnicas de entrenamiento del EmbeddingGemma original (por ejemplo, destilacion o entrenamiento con pares query-documento), que se documentan en el paper de EmbeddingGemma (arXiv:2509.20354).

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (`sentence-similarity`).
- Codificacion diferenciada de consultas y documentos mediante `encode_query` y `encode_document`, con calculo de similitudes con `model.similarity`.
- Especializacion en noruego bokmal (`nb`), con vocabulario recortado a 32.768 tokens orientado a ese idioma.
- Integracion con `sentence-transformers` y compatibilidad con `text-embeddings-inference` y endpoints compatibles segun las etiquetas del Hub.
- No se documentan en la informacion disponible capacidades de generacion de texto, tool calling, agentes, vision ni audio; el modelo es un encoder de embeddings.

## Casos de uso

- Busqueda semantica en noruego bokmal: el modelo genera embeddings de consultas y documentos para un motor de recuperacion vectorial; su vocabulario reducido a 32.768 tokens y sus 131 millones de parametros permiten indexar y consultar corpus en bokmal con menor coste de memoria que el modelo original.
- Sistemas de preguntas y respuestas sobre documentacion (RAG): se usa como encoder de recuperacion para seleccionar fragmentos relevantes antes de pasar la consulta a un modelo generativo; la API `encode_query`/`encode_document` de sentence-transformers encaja directamente en pipelines de RAG.
- Deduplicacion y agrupacion de documentos: calculo de similitudes entre pares de textos en bokmal para detectar contenido duplicado o casi duplicado en corpus editoriales o legales.
- Clasificacion y enrutado de tickets o correos: embeddings de mensajes en bokmal para asignar categorias o departamentos mediante clasificadores ligeros sobre las representaciones.
- Recomendacion de contenido: generacion de embeddings de articulos o productos en bokmal para sistemas de recomendacion basados en similitud coseno.
- Moderacion y clustering de comentarios: agrupacion de textos de usuarios en bokmal para detectar temas recurrentes o contenido problematico antes de revision humana.
- Despliegue en entornos con recursos limitados: al reducirse el tamano del repositorio a 0,5 GB y el numero de parametros un 57,27%, es adecuado para servicios de embeddings en CPU o GPU de gama baja con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de reduccion (vocabulario de 262.144 a 32.768 tokens, parametros de 307.581.696 a 131.420.928, reduccion del 57,27%) y el numero de textos usados en la mineria (200.000), sin metricas de evaluacion como MTEB, retrieval o similitud semantica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 131,4 millones de parametros en precision completa (fp32) el peso ronda los 0,5 GB, y en fp16/bf16 aproximadamente 0,26 GB, mas el coste de activaciones y del tokenizador.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4070, RTX 4090) y tambien en GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU consumer: si, dado el tamano reducido del repositorio (0,5 GB) y el numero de parametros.
- Opciones de despliegue: `sentence-transformers` (libreria declarada), `text-embeddings-inference` y endpoints compatibles segun las etiquetas del Hub; no se documentan otras opciones como llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-nob-32768 | 131.420.928 (model card) / 126.702.336 (Hub) | 32.768 | Noruego bokmal (`nb`) | Gemma Terms of Use | no disponible | Version trimmed del EmbeddingGemma-300m |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | Multilingue (segun modelo base) | Gemma Terms of Use | no disponible | Modelo base original, mayor tamano y vocabulario |
| Otros modelos de embeddings para noruego bokmal | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El vocabulario recortado a 32.768 tokens puede degradar la calidad en textos con caracteres, simbolos o subpalabras poco frecuentes en noruego bokmal, ya que las entradas eliminadas del vocabulario original ya no estan disponibles.
- El modelo esta especializado en noruego bokmal (`nb`); su uso en otros idiomas, incluido el noruego nynorsk (`nn`) o el castellano, no esta garantizado ni documentado.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa del impacto del *trimming* en la calidad de los embeddings frente al modelo base.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero las representaciones pueden producir recuperaciones erroneas si el corpus o las consultas se alejan del dominio de mineria.
- Licencia: uso sujeto a los Gemma Terms of Use; es necesario revisar las restricciones de uso comercial y las obligaciones de atribucion antes de desplegarlo en produccion. El modelo no esta afiliado ni respaldado por Google.
- La model card no detalla el proceso de reentrenamiento o calibracion tras el recorte, ni la longitud de contexto soportada, lo que limita la planificacion de despliegue en produccion.
- El modelo tiene un numero muy bajo de descargas (27) y ningun like en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nob-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
