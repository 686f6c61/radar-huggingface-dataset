# kiel2/Kiel-2-Optic

## Resumen

Kiel-2-Optic es un modelo de embeddings multimodales (texto e imagen) publicado por el usuario kiel2 en Hugging Face, construido como un ajuste fino de `sentence-transformers/clip-ViT-B-32`. Proyecta tanto texto como imagenes a un espacio vectorial denso compartido de 512 dimensiones, optimizado para similitud semantica multimodal, clasificacion zero-shot y recuperacion imagen-texto.

El modelo se distribuye en formato `sentence-transformers` sobre arquitectura CLIPModel con backbone ViT-B/32, con 151.277.312 parametros y un repositorio de 0,6 GB. Su ventana de texto es de solo 77 tokens, coherente con el CLIP original, lo que lo hace adecuado para frases cortas y descripciones, no para documentos largos. La licencia es Apache 2.0 y el pipeline declarado es `sentence-similarity`.

Su relevancia practica es limitada pero concreta: sirve como encoder ligero de doble torre para busqueda multimodal y clasificacion zero-shot en entornos donde no se necesita un modelo de vision-lenguaje generativo. Los datos publicados de descargas (60) y likes (0) indican un uso muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIPModel (ViT-B/32 para vision, transformer de texto CLIP), empaquetado como SentenceTransformer |
| Parametros totales | 151.277.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens (texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base CLIP esta entrenado principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,6 GB) |
| Dimension de salida | 512 dimensiones |
| Funcion de similitud | similitud coseno |
| Modalidades | texto e imagen |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP de doble torre: un encoder de texto y un encoder de imagen (ViT-B/32) que producen embeddings proyectados a un espacio comun de 512 dimensiones. La salida se obtiene mediante `get_text_features` y `get_image_features`, y el modulo SentenceTransformer expone el resultado como `sentence_embedding`. La similitud entre modalidades o dentro de una misma modalidad se calcula con distancia coseno.

No se dispone de informacion sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, la composicion de los pares imagen-texto ni si se aplicaron tecnicas de contraste adicionales, DPO o RLHF. El modelo cita el paper de Sentence-BERT (arXiv:1908.10084) en sus metadatos, pero no se documenta el procedimiento de entrenamiento especifico de este ajuste. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste sobre el backbone CLIP-ViT-B-32.

## Capacidades

- Generacion de embeddings de texto e imagen en un espacio vectorial compartido de 512 dimensiones.
- Similitud semantica texto-texto, imagen-imagen y texto-imagen mediante similitud coseno.
- Recuperacion imagen-texto y texto-imagen (image-text retrieval).
- Clasificacion zero-shot de imagenes usando prompts de texto como etiquetas.
- Extraccion de caracteristicas (`feature-extraction`) para pipelines de busqueda y clustering.
- No dispone de generacion de texto, razonamiento generativo, codigo ni matematicas.
- No soporta tool calling, function calling ni flujos de agentes.
- Capacidades multilingues: no disponibles; el backbone CLIP esta orientado al ingles.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Busqueda multimodal en un catalogo de productos: indexar imagenes de producto y consultas textuales en el mismo espacio de 512 dimensiones para recuperar articulos relevantes con similitud coseno, sin necesidad de un modelo generativo.
- Clasificacion zero-shot de imagenes: definir etiquetas como frases de texto y asignar la clase con mayor similitud al embedding de la imagen, util para triaje de contenido o moderacion basica.
- Deduplicacion y clustering de imagenes: agrupar imagenes visualmente similares comparando sus embeddings, por ejemplo en conjuntos de datos de entrenamiento o archivos fotograficos.
- Recuperacion de imagenes a partir de descripciones cortas: en un motor de busqueda interna, el usuario escribe una frase de hasta 77 tokens y el sistema recupera imagenes candidatas del indice vectorial.
- Filtrado de pares imagen-texto en pipelines de datos: detectar pares mal alineados comparando el embedding de la imagen con el de su caption antes de entrenar otros modelos.
- Sistemas de recomendacion visual ligero: calcular similitud entre la imagen consultada y un conjunto de imagenes de referencia para sugerir elementos relacionados.
- Clasificacion de imagenes medicas o industriales en entornos con pocas etiquetas: usar prompts textuales como clases y evaluar la similitud, siempre que el dominio este razonablemente cubierto por el backbone CLIP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB de pesos, mas overhead de activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- En fp16/bf16: alrededor de 0,3 GB de pesos, apto para GPUs integradas o incluso CPU para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; para alto throughput en servidor, A100 o H100 resultan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: `sentence-transformers` (via `SentenceTransformer`), y exportacion a ONNX o integracion en frameworks de embeddings; no se documentan pesos GGUF ni soporte directo en llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Dimension embedding | Licencia | Notas |
|---|---|---|---|---|---|
| Kiel-2-Optic | 151,3 M | 77 tokens | 512 | Apache 2.0 | Ajuste sobre CLIP-ViT-B-32, multimodal |
| sentence-transformers/clip-ViT-B-32 | ~151 M | 77 tokens | 512 | Apache 2.0 (segun el modelo base) | Modelo base original, multimodal |
| openai/clip-vit-base-patch32 | ~151 M | 77 tokens | 512 | MIT (segun el repositorio original) | Referencia CLIP de OpenAI, multimodal |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | 384 | Apache 2.0 | Solo texto, mucho mas ligero |

La comparativa se limita a modelos de la misma familia porque no se dispone de datos de rendimiento especificos de Kiel-2-Optic frente a alternativas. El modelo base `clip-ViT-B-32` es el punto de referencia directo; cualquier mejora atribuible al ajuste no esta cuantificada en la informacion disponible.

## Limitaciones y advertencias

- Ventana de texto muy corta (77 tokens): no es adecuado para documentos, articulos o consultas largas; el texto se trunca.
- Idiomas: no se documenta soporte multilingue; el backbone CLIP esta entrenado principalmente en ingles, por lo que el rendimiento en castellano u otros idiomas puede degradarse.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en dominios no cubiertos por el entrenamiento.
- Sesgos: heredados del backbone CLIP y de los datos de entrenamiento originales (sesgos de genero, raza y cultura en la asociacion imagen-texto); no se documenta ninguna mitigacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento subyacentes.
- Caveat de produccion: el modelo tiene muy pocas descargas y ningun like, sin benchmarks publicados; no hay evidencia de calidad superior al modelo base, por lo que en produccion conviene validarlo frente a `clip-ViT-B-32` en el dominio concreto.
- No es un modelo generativo: no puede responder preguntas ni generar texto; solo produce vectores.
- No se documenta el procedimiento de ajuste ni el dataset, lo que dificulta reproducir o auditar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Optic
- Modelo base: https://huggingface.co/sentence-transformers/clip-ViT-B-32
- Repositorio alternativo citado en la model card: https://huggingface.co/kieltech-models/Kiel-2-Optic
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Paper de Sentence-BERT: https://arxiv.org/abs/1908.10084
