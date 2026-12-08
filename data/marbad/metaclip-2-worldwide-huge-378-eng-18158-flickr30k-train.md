# MarBad/metaclip-2-worldwide-huge-378-eng-18158-flickr30k-train

## Resumen

metaclip-2-worldwide-huge-378-eng-18158-flickr30k-train es un fine-tune derivado de facebook/metaclip-2-worldwide-huge-378, el modelo de vision-lenguaje contrastivo de Meta (MetaCLIP 2). Lo publica el usuario MarBad en Hugging Face y su unica modificacion respecto al modelo base es la reduccion del vocabulario del tokenizador de texto: de los aproximadamente 494.000 tokens del vocabulario original de MetaCLIP 2 se conservan 18.158, seleccionados por su frecuencia en el split de entrenamiento del dataset Flickr30k. El resto de pesos y la arquitectura permanecen identicos al modelo base.

Se trata, por tanto, de un experimento de "vocabulary trimming" (poda de vocabulario) orientado a reducir el coste computacional y de memoria del codificador de texto, manteniendo intacta la calidad de los embeddings para textos cubiertos por el vocabulario reducido. Segun la model card, cualquier texto cuyos tokens esten todos presentes en el vocabulario recortado produce exactamente los mismos vectores que el modelo original, lo que lo convierte en una alternativa interesante para despliegues con corpus acotados (por ejemplo, busqueda multimodal sobre dominios especificos).

El modelo tiene 954.714.880 parametros (unos 955 millones) y un repositorio de 3,8 GB en formato safetensors. Es relevante ahora porque la familia MetaCLIP 2 es una de las referencias abiertas en alineacion imagen-texto, y este tipo de recortes de vocabulario abre la puerta a inferencia mas barata en entornos de produccion con dominios cerrados. No obstante, la ficha publica es extremadamente escasa: no hay datos de licencia, idiomas, benchmarks ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje contrastivo (CLIP); codificador de imagen ViT-H/14 con resolucion 378 px y codificador de texto tipo transformer, segun el modelo base MetaCLIP 2 |
| Parametros totales | 954.714.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el recorte de vocabulario se calculo sobre textos en ingles de Flickr30k) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/metaclip-2-worldwide-huge-378 |
| Tamano del repositorio | 3,8 GB |
| Vocabulario de texto | 18.158 tokens (frente al vocabulario completo del modelo base) |

## Arquitectura y entrenamiento

Arquitectura heredada del modelo base facebook/metaclip-2-worldwide-huge-378: un modelo contrastivo de dos torres (imagen y texto) de la familia MetaCLIP 2, con variante "huge" y resolucion de entrada de 378 px. El codificador visual es un transformer de parches (ViT) de escala H y el codificador de texto es un transformer sobre tokens. El modelo original se entrena con pares imagen-texto a gran escala para alinear ambos espacios de representacion mediante una perdida contrastiva tipo InfoNCE.

La unica intervencion de este fine-tune es sobre el vocabulario del tokenizador de texto: se conservan 18.158 tokens seleccionados por frecuencia de aparicion en el split de entrenamiento de Flickr30k (categoria "all"). No se documenta en la model card ningun reentrenamiento adicional de pesos, ajuste fino supervisado ni RLHF; el autor afirma explicitamente que "el resto del modelo es identico a la base" y que los textos completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido (retrieval imagen-texto y texto-imagen).
- Zero-shot classification de imagenes mediante prompts textuales.
- Busqueda semantica multimodal sobre corpus de imagenes.
- Calculo de similitud coseno entre pares imagen-texto.
- Capacidad de operar con un vocabulario de texto reducido de 18.158 tokens, lo que reduce el tamano de la matriz de embeddings de texto.
- Soporte de tool calling: no disponible (no es un modelo generativo de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el recorte de vocabulario se deriva de textos en ingles.
- Capacidades especiales (vision, audio, thinking mode): vision si (codificador de imagen); audio y thinking mode no disponibles.

## Casos de uso

- Busqueda multimodal en dominios cerrados: si el corpus de consultas y descripciones esta acotado (por ejemplo, catalogos de producto o pies de foto en ingles), el vocabulario recortado cubre la mayoria de tokens y se obtienen los mismos embeddings que el modelo base con un codificador de texto mas pequeno.
- Recuperacion imagen-texto en Flickr30k o datasets similares: el vocabulario se selecciono precisamente sobre Flickr30k-train, por lo que este modelo es adecuado para experimentos de retrieval sobre ese benchmark.
- Clasificacion zero-shot de imagenes: usando prompts textuales cuyos tokens esten dentro del vocabulario recortado, se puede clasificar imagenes sin entrenamiento adicional.
- Filtrado y deduplicacion de datasets multimodales: calcular embeddings de imagen y texto para detectar pares duplicados o mal alineados en pipelines de curacion de datos.
- Prototipado de sistemas de recomendacion visual: indexar un catalogo de imagenes con el codificador visual y consultar con texto en el espacio compartido.
- Experimentos de investigacion sobre poda de vocabulario: sirve como caso de estudio para medir el impacto del recorte de vocabulario en la calidad de los embeddings y en el coste de inferencia del torre de texto.
- Despliegue con restricciones de memoria: al reducir el vocabulario, la matriz de embeddings de texto y la capa de proyeccion asociada son mas pequenas, lo que puede aliviar requisitos de VRAM en el codificador de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 3,8 GB en safetensors, por lo que en fp16 la inferencia requiere aproximadamente 2 GB de VRAM para los pesos mas el overhead de activaciones; con el codificador de imagen a 378 px y batches grandes la VRAM puede subir varios GB adicionales.
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia por lotes a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia interactiva.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para inferencia en fp16 con batches moderados; en cuantizacion a 8 bits o 4 bits cabria en GPUs de 6 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo de la familia CLIP es compatible con librerias como open_clip, transformers (AutoModel), ONNX Runtime y servidores de embeddings propios. vLLM, llama.cpp, Ollama y TGI no estan orientados a modelos CLIP y no se indican como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-18158-flickr30k-train | 954.714.880 | no disponible | no disponible | Hugging Face, 0 descargas | Vocabulario de texto recortado a 18.158 tokens |
| facebook/metaclip-2-worldwide-huge-378 | no disponible en la informacion proporcionada | no disponible | no disponible | Hugging Face (modelo base) | Vocabulario completo; mismo resto de arquitectura |
| CLIP ViT-H/14 (OpenAI) | aproximadamente 986 millones | 77 tokens de texto | MIT (segun publicacion original) | Hugging Face, open_clip | Referencia clasica de vision-lenguaje contrastivo |
| SigLIP (variante grande) | segun variante, no disponible | no disponible | Apache 2.0 en variantes abiertas | Hugging Face | Alternativa contrastiva con perdida sigmoide |

Los datos de licencia y parametros de los modelos comparables no se han verificado en la informacion proporcionada; se indican como referencia orientativa.

## Limitaciones y advertencias

- La model card esta redactada en frances y es muy escueta: no hay informacion sobre licencia, idiomas, datos de entrenamiento ni evaluacion.
- El recorte de vocabulario se calculo sobre Flickr30k-train en ingles; textos con tokens fuera de ese vocabulario pueden tokenizarse de forma distinta a la base y degradar la calidad de los embeddings.
- El autor solo garantiza equivalencia exacta de vectores para textos completamente cubiertos por el vocabulario recortado; no se documenta el comportamiento para textos parcialmente fuera de vocabulario.
- Riesgo de sesgos: heredados del modelo base MetaCLIP 2, entrenado con pares imagen-texto de web a gran escala; no se documentan analisis de sesgo en esta ficha.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir similitudes imagen-texto poco fiables fuera del dominio de entrenamiento.
- Restricciones de licencia para uso comercial: no disponibles; al derivar de facebook/metaclip-2-worldwide-huge-378 conviene verificar la licencia del modelo base antes de cualquier uso en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- No se declara pipeline en Hugging Face, por lo que la integracion con `transformers` o `open_clip` no esta garantizada sin comprobacion manual.
- No se documentan cuantizaciones oficiales ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-18158-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
- Dataset Flickr30k: https://huggingface.co/datasets/nlphuji/flickr30k (referencia habitual del dataset; no enlazado en la model card)
- Paper de MetaCLIP 2: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
