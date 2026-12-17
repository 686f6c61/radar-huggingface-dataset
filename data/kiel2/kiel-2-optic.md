# kiel2/Kiel-2-Optic

## Resumen

Kiel-2-Optic es un modelo de embeddings multimodales (texto e imagen) publicado por el usuario kiel2 en Hugging Face, construido como un fine-tuning de `sentence-transformers/clip-ViT-B-32`. Su funcion es proyectar tanto texto como imagenes a un espacio vectorial denso compartido de 512 dimensiones, de modo que la similitud coseno entre vectores refleje similitud semantica entre modalidades. Se distribuye bajo el formato de la libreria `sentence-transformers` y expone el pipeline `sentence-similarity` y `feature-extraction`.

El modelo resuelve tareas de recuperacion y comparacion cross-modal: busqueda de imagenes por descripcion textual, recuperacion de texto a partir de imagenes, clasificacion zero-shot y agrupamiento semantico. Su relevancia practica radica en que hereda la arquitectura CLIP ViT-B/32, ampliamente soportada por herramientas de despliegue y con un coste computacional moderado (151 millones de parametros, repositorio de 0,6 GB), lo que permite ejecutarlo en GPU de consumo.

La informacion publicada es escasa: no se detallan el dataset de fine-tuning, la licencia ni los idiomas soportados, y el modelo registra 16 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y ausencia de validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (transformer de vision + encoder de texto) envuelto en SentenceTransformer |
| Parametros totales | 151.277.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 0,6 GB) |
| Dimension de salida | 512 |
| Funcion de similitud | similitud coseno |
| Modalidades | texto e imagen |
| Modelo base | sentence-transformers/clip-ViT-B-32 |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP: un encoder de vision basado en ViT-B/32 y un encoder de texto tipo transformer, ambos proyectados a un espacio comun de 512 dimensiones. La configuracion de Sentence Transformers utiliza `get_text_features` y `get_image_features` con salida `pooler_output` para producir el vector `sentence_embedding`. La similitud entre embeddings se calcula mediante producto escalar normalizado (similitud coseno).

No se dispone de informacion sobre el proceso de entrenamiento: no se indica el numero de tokens, la composicion del dataset de fine-tuning, ni si se aplicaron tecnicas de contraste (InfoNCE), RLHF o DPO. El unico dato de procedencia es que parte de `sentence-transformers/clip-ViT-B-32`, un checkpoint ya entrenado con el objetivo contrastivo original de CLIP. La model card incluye ejemplos de pares de frases en ingles (estilo noticias) para demostrar la similitud semantica, pero no especifica si el ajuste se realizo solo con texto o tambien con pares imagen-texto.

## Capacidades

- Generacion de embeddings densos de 512 dimensiones para texto e imagen en un espacio compartido.
- Similitud semantica texto-texto mediante similitud coseno.
- Recuperacion cross-modal: texto a imagen e imagen a texto.
- Clasificacion zero-shot mediante comparacion de embeddings con etiquetas textuales.
- Extraccion de caracteristicas (`feature-extraction`) para pipelines de vision y NLP.
- Agrupamiento y deduplicacion semantica de textos o imagenes.
- No es un modelo generativo: no produce texto ni responde instrucciones.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.
- Capacidades multilingues: no disponibles (los ejemplos de la model card estan en ingles).

## Casos de uso

- Busqueda de imagenes por descripcion textual: indexar un catalogo de imagenes con sus embeddings y consultar con frases en lenguaje natural; la similitud coseno en el espacio de 512 dimensiones permite recuperar las imagenes mas relevantes sin entrenamiento adicional.
- Clasificacion zero-shot de imagenes: comparar el embedding de una imagen con embeddings de nombres de clase y asignar la etiqueta de mayor similitud, util para moderacion de contenido o etiquetado rapido cuando no hay datos etiquetados.
- Deduplicacion de noticias o documentos: generar embeddings de frases y detectar pares con similitud alta para eliminar contenido duplicado o agrupar noticias sobre el mismo evento, como ilustran los ejemplos de la model card.
- Sistemas de recomendacion multimodal: representar productos por su imagen y su descripcion en el mismo espacio vectorial para recuperar articulos similares a partir de una foto o de una consulta textual.
- Filtrado y enrutamiento de contenido: calcular la similitud entre una consulta y un conjunto de plantillas o categorias para dirigir tickets o mensajes al departamento adecuado.
- Recuperacion aumentada (RAG) multimodal: indexar imagenes y fragmentos de texto de una base documental y recuperar evidencias relevantes para un LLM generativo en una etapa posterior.
- Deteccion de similitud entre pares de frases: evaluar duplicados, parafrasis o coincidencias en corpus de noticias, con la limitacion de la ventana de 77 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB para los pesos de 151 millones de parametros, mas overhead de activaciones; en fp16/bf16 el peso ronda los 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso integradas con soporte CUDA o ROCm), y tambien en CPU para cargas por lotes pequenas.
- Opciones de despliegue: `sentence-transformers` (via `SentenceTransformer("kiel2/Kiel-2-Optic")`), `transformers` con `CLIPModel`, y servidores de embeddings compatibles con el formato de Sentence Transformers; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; al ser un ViT-B/32 con encoder de texto corto (77 tokens), se espera baja latencia por lote en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2-Optic | 151,3 M | 77 tokens | 512 | no disponible | Hugging Face (16 descargas) |
| sentence-transformers/clip-ViT-B-32 | ~151 M | 77 tokens | 512 | no disponible en la ficha | Hugging Face, ampliamente usado |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens | 512 | MIT (segun publicacion original) | Hugging Face, referencia |
| SigLIP base | ~203 M | 64 tokens | 768 | Apache 2.0 (segun publicacion) | Hugging Face |

La comparativa se limita a modelos de la misma familia CLIP/SigLIP; no hay datos de rendimiento publicados para Kiel-2-Optic que permitan afirmar mejoras sobre su modelo base. Al ser un fine-tuning de `clip-ViT-B-32`, su comportamiento esperado es cercano al del checkpoint original, con posibles variaciones derivadas del ajuste no documentado.

## Limitaciones y advertencias

- No se especifica la licencia: no se puede asumir uso comercial sin verificar los terminos del modelo base `clip-ViT-B-32` y del repositorio.
- Ventana de contexto muy corta (77 tokens): textos mas largos se truncan, lo que degrada la calidad de los embeddings en documentos extensos.
- No hay informacion sobre sesgos; al derivar de CLIP, es probable que herede sesgos de genero, raza y cultura presentes en los datos de entrenamiento originales.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos en similitud semantica y en clasificacion zero-shot.
- Idiomas no documentados: los ejemplos estan en ingles y no hay evidencia de buen rendimiento en castellano.
- Sin benchmarks publicados ni validacion comunitaria (0 likes, 16 descargas): no hay garantia de calidad frente al modelo base.
- El proceso de fine-tuning no esta documentado, por lo que no se puede evaluar si el ajuste mejora o degrada tareas respecto a `clip-ViT-B-32`.
- Para produccion se recomienda validar en un conjunto propio y comparar contra el checkpoint base antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiel2/Kiel-2-Optic
- Modelo base: https://huggingface.co/sentence-transformers/clip-ViT-B-32
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Paper Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
