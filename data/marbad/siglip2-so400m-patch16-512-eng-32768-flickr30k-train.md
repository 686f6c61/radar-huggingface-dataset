# MarBad/siglip2-so400m-patch16-512-eng-32768-flickr30k-train

## Resumen

SigLIP 2 SO400M patch16-512 con vocabulario recortado es un checkpoint derivado de `google/siglip2-so400m-patch16-512`, el modelo de vision-lenguaje de tipo contrastivo desarrollado por Google. La unica modificacion respecto al modelo base es la reduccion del vocabulario del tokenizer de texto a 32.768 tokens, seleccionados como los mas frecuentes en el split de entrenamiento de Flickr30k en ingles. El resto de pesos, incluida la torre de vision SigLIP 2 con patches de 16x16 y resolucion de 512 pixeles, es identico al original.

El modelo resuelve la tarea de alineamiento imagen-texto mediante similitud coseno en un espacio compartido, lo que lo hace util para recuperacion multimodal (texto a imagen e imagen a texto), zero-shot classification y como componente de vision en pipelines mayores. La reduccion de vocabulario disminuye el tamano de la matriz de embeddings de texto y puede acelerar ligeramente la tokenizacion, a costa de perder cobertura en textos fuera del dominio de Flickr30k.

Es relevante ahora porque los modelos SigLIP 2 de Google se han consolidado como el encoder visual de referencia en arquitecturas multimodales modernas (sustituyendo a CLIP en muchos stacks), y variantes con vocabulario reducido permiten desplegar el modelo con menor huella de memoria en entornos con restricciones. El checkpoint tiene 879.392.434 parametros y un tamano de repositorio de 3,5 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual (encoder de vision ViT + encoder de texto), entrenamiento contrastivo tipo SigLIP |
| Parametros totales | 879.392.434 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa 64 tokens de texto; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponibles (el vocabulario recortado se selecciono sobre Flickr30k en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del SigLIP 2 base: un encoder de vision tipo Vision Transformer con patches de 16x16 sobre imagenes de 512x512 (variante SO400M, "shape-optimized" de aproximadamente 400 millones de parametros) y un encoder de texto transformer, entrenados conjuntamente con una funcion de perdida sigmoidea sobre pares imagen-texto. La innovacion de SigLIP frente a CLIP es precisamente esa perdida sigmoidea por pares en lugar de softmax global, lo que mejora la eficiencia del entrenamiento contrastivo.

La unica modificacion introducida por el autor es el recorte del vocabulario del tokenizer a 32.768 tokens, seleccionados por frecuencia sobre el split de entrenamiento de Flickr30k en ingles. Segun la model card, el tokenizer pasa el texto a minusculas (como en el entrenamiento original de SigLIP 2) y los textos cuyos tokens estan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base. No se documentan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; al ser un modelo contrastivo, esas etapas no aplican en el sentido habitual. El recorte de vocabulario no conlleva reentrenamiento de los pesos de texto, solo la eliminacion de filas en la matriz de embeddings.

## Capacidades

- Alineamiento imagen-texto en un espacio vectorial compartido, base para recuperacion multimodal.
- Recuperacion texto a imagen e imagen a texto mediante similitud coseno.
- Zero-shot image classification usando prompts de texto.
- Extraccion de embeddings de imagen y de texto por separado para indexacion y busqueda.
- Procesamiento de imagenes a resolucion 512x512 con patches de 16x16.
- Tokenizacion en minusculas, coherente con el entrenamiento original de SigLIP 2.
- No se documenta soporte de tool calling, agentes, generacion de texto libre ni modo de razonamiento; es un modelo contrastivo, no generativo.
- Capacidades multilingues no garantizadas: el vocabulario recortado se selecciono sobre corpus en ingles.

## Casos de uso

- Busqueda semantica de imagenes: indexar un catalogo de imagenes con el encoder visual y consultar con texto en lenguaje natural; el modelo devuelve embeddings comparables por similitud coseno, adecuado para motores de busqueda visual en comercio electronico.
- Etiquetado automatico de imagenes: comparar el embedding de cada imagen contra un conjunto de prompts de texto para asignar categorias sin entrenamiento supervisado adicional (zero-shot classification).
- Moderacion de contenido visual: clasificar imagenes frente a descripciones textuales de politicas para filtrar contenido no deseado en plataformas.
- Filtrado y deduplicacion de datasets multimodales: calcular similitud entre pares imagen-texto para descartar pares mal alineados antes de entrenar otros modelos.
- Componente de vision en pipelines multimodales: usar el encoder visual como extractor de caracteristicas congelado para un modelo de lenguaje, aprovechando la reduccion de vocabulario para ahorrar memoria en la parte de texto.
- Recuperacion aumentada en asistentes de documentacion tecnica: indexar capturas de pantalla y diagramas junto a sus descripciones para responder consultas de soporte.
- Prototipado rapido en entornos con GPU de gama media: el recorte de vocabulario reduce la matriz de embeddings de texto y facilita el despliegue en memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,5 GB solo para pesos, mas activaciones; en fp16/bf16 alrededor de 1,8 GB de pesos.
- GPU recomendadas: A100 o H100 para lotes grandes y throughput alto; RTX 4090 o A10G para servicio de produccion con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070 en adelante) en fp16.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime para exportacion, y frameworks de servicio como TGI o vLLM si se adapta el modelo a su interfaz; llama.cpp y Ollama no aplican porque no es un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/siglip2-so400m-patch16-512-eng-32768-flickr30k-train | 879,4 M | no disponible | no disponible | Hugging Face (0 descargas) |
| google/siglip2-so400m-patch16-512 (base) | no disponible en la informacion proporcionada | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | no disponible en la informacion proporcionada | no disponible | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria queda limitada porque la informacion proporcionada solo cubre el modelo base y este checkpoint derivado; no se dispone de datos de rendimiento ni de licencia para establecer una comparacion cuantitativa con CLIP u otros encoders contrastivos.

## Limitaciones y advertencias

- El vocabulario recortado a 32.768 tokens puede no cubrir textos fuera del dominio de Flickr30k en ingles; palabras o subpalabras ausentes se mapearan a tokens desconocidos o de reserva, degradando los embeddings de texto.
- El tokenizer fuerza minusculas, lo que puede afectar a tareas sensibles a mayusculas (nombres propios, siglas, codigo).
- Al ser un modelo contrastivo, no genera texto: no debe usarse para tareas de generacion, resumen o dialogo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en recuperacion cuando las descripciones son genericas.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de SigLIP 2, hereda los sesgos del corpus de entrenamiento original, no descritos aqui.
- Licencia no disponible: verificar los terminos del modelo base `google/siglip2-so400m-patch16-512` antes de cualquier uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- La model card esta redactada en frances y no documenta evaluacion cuantitativa del impacto del recorte de vocabulario.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-32768-flickr30k-train
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
