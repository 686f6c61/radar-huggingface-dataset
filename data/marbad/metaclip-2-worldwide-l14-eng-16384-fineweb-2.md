# MarBad/metaclip-2-worldwide-l14-eng-16384-fineweb-2

## Resumen

metaclip-2-worldwide-l14-eng-16384-fineweb-2 es una variante del modelo multimodal MetaCLIP 2 Worldwide L/14 de Meta (facebook/metaclip-2-worldwide-l14), publicada por el usuario MarBad. Se trata de un "tour de texte" (torre de texto) cuyo vocabulario ha sido reducido a los 16.384 tokens mas frecuentes segun el corpus fineweb-2, manteniendo intacto el resto de pesos respecto al modelo base. El objetivo es reducir el tamano del vocabulario y, con ello, la matriz de embeddings de texto, lo que abarata el almacenamiento y puede acelerar la inferencia en la torre de texto sin alterar los vectores de los textos que quedan cubiertos por el nuevo vocabulario.

El modelo base MetaCLIP 2 es un modelo de vision-lenguaje de tipo CLIP (contrastivo imagen-texto) con encoder ViT-L/14, entrenado por Meta con un vocabulario mundial y datos multilingues. Esta variante concreta no modifica la arquitectura ni el entrenamiento, solo el vocabulario del tokenizador de texto y los pesos de embedding asociados, por lo que conserva las capacidades de alineacion imagen-texto del original.

Es relevante para quienes despliegan CLIP en entornos con restricciones de tamano o quieren experimentar con vocabularios reducidos para tareas en ingles (la seleccion de tokens se hizo sobre fineweb-2, mayoritariamente ingles). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se especifica licencia ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo CLIP (ViT-L/14 + torre de texto), variante de facebook/metaclip-2-worldwide-l14 |
| Parametros totales | 402.254.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponibles (vocabulario seleccionado sobre fineweb-2, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2 Worldwide L/14: un encoder de vision ViT-L/14 y una torre de texto transformer que se entrenan de forma contrastiva para alinear representaciones imagen-texto. Esta variante no reentrena el modelo; parte de los pesos de facebook/metaclip-2-worldwide-l14 y sustituye el vocabulario del tokenizador de texto por los 16.384 tokens mas frecuentes en fineweb-2, reindexando la matriz de embeddings de texto en consecuencia. Segun la model card, los textos completamente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO, ya que esta variante no documenta entrenamiento adicional. La innovacion tecnica es el recorte de vocabulario (vocabulary trimming) orientado a reducir el coste de la torre de texto.

## Capacidades

- Alineacion imagen-texto de tipo CLIP: generacion de embeddings conjuntos para busqueda y clasificacion zero-shot.
- Recuperacion imagen-texto y texto-imagen mediante similitud coseno en el espacio compartido.
- Clasificacion zero-shot de imagenes usando prompts textuales.
- Capacidades multilingues heredadas del modelo base MetaCLIP 2 Worldwide (no verificadas en esta variante).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, por tratarse de un modelo contrastivo y no generativo.
- No se documenta modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Busqueda semantica de imagenes: indexar un catalogo de imagenes con el encoder visual y consultar con texto en ingles, aprovechando el vocabulario reducido para abaratar el almacenamiento de la torre de texto.
- Clasificacion zero-shot de imagenes: etiquetar imagenes con categorias definidas por prompts de texto, util en moderacion de contenido o triaje de datasets.
- Filtrado y deduplicacion de datasets multimodales: calcular similitud imagen-texto para descartar pares mal alineados antes de entrenar otros modelos.
- Prototipado en entornos con poca memoria: el vocabulario reducido reduce el tamano de la matriz de embeddings de texto, lo que puede facilitar el despliegue en GPUs de gama consumer.
- Investigacion sobre vocabularios reducidos: comparar el rendimiento de esta variante frente al modelo base para medir el impacto del recorte de vocabulario en tareas de retrieval.
- Generacion de embeddings para sistemas de recomendacion visual: representar productos e imagenes en un espacio comun para recomendar articulos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 402 millones de parametros, en fp32 ocupa aproximadamente 1,6 GB de pesos; en fp16 alrededor de 0,8 GB; en int8 unos 0,4 GB. La VRAM real depende del tamano de lote y de la resolucion de imagen (ViT-L/14 procesa parches de 14x14).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16 con lotes pequenos; A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o mas de VRAM.
- Opciones de despliegue: al ser un modelo de tipo CLIP, se puede cargar con transformers (AutoModel/AutoProcessor) o exportar a ONNX; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-l14-eng-16384-fineweb-2 | 402.254.080 | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-l14 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| OpenAI CLIP ViT-L/14 | no disponible en la informacion | no disponible | no disponible | Hugging Face / OpenAI |
| SigLIP (variantes) | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar la calidad de los embeddings para textos que contengan tokens eliminados; solo los textos completamente cubiertos por el nuevo vocabulario producen vectores identicos al modelo base.
- La seleccion de tokens se hizo sobre fineweb-2, predominantemente en ingles, por lo que el rendimiento en otros idiomas puede verse afectado.
- No se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base facebook/metaclip-2-worldwide-l14 antes de usarlo en produccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en clasificacion zero-shot y en retrieval.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- Al ser un modelo contrastivo, no genera texto ni soporta razonamiento, tool calling ni agentes.
- No se documentan sesgos conocidos especificos de esta variante; los sesgos del modelo base podrian persistir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-16384-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
