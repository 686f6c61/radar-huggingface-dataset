# MarBad/metaclip-2-worldwide-m16-384-eng-4096-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-m16-384-eng-4096-flickr30k-train es un derivado de facebook/metaclip-2-worldwide-m16-384, el modelo de vision-lenguaje contrastivo (CLIP) de Meta publicado bajo la familia MetaCLIP 2. Se trata de una variante con el vocabulario del tokenizador de texto recortado ("vocabulary trimming") a 4.096 tokens, seleccionados como los mas frecuentes en el split de entrenamiento de Flickr30k. El resto de los pesos es identico al modelo base.

El modelo conserva la arquitectura original de MetaCLIP 2 con parche de 16x16 y resolucion de imagen de 384x384, y un total de 79.010.304 parametros segun los safetensors del repositorio. La motivacion del autor es reducir el tamano del vocabulario de texto para abaratar el coste de la torre de texto y del embedding, manteniendo la fidelidad de los vectores para aquellos textos cuyos tokens estan completamente cubiertos por el vocabulario reducido.

Es relevante para quienes despliegan CLIP en pipelines de recuperacion o clasificacion de imagenes y necesitan un embedding de texto mas ligero, con la advertencia de que los textos que contengan tokens fuera del vocabulario recortado no produciran los mismos vectores que el modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card esta redactada en frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP contrastivo imagen-texto (MetaCLIP 2), parche 16x16, resolucion 384 |
| Parametros totales | 79.010.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa contexto de texto corto, tipicamente 77 tokens; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el sufijo "eng" sugiere foco en ingles para el vocabulario recortado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CLIP de dos torres: una torre de vision con parches de 16x16 sobre imagenes de 384x384 y una torre de texto tipo transformer. La unica modificacion respecto a facebook/metaclip-2-worldwide-m16-384 es el recorte del vocabulario del tokenizador de texto a 4.096 tokens, elegidos como los mas frecuentes en el split de entrenamiento de Flickr30k. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base.

No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; al ser un derivado por recorte de vocabulario, no se espera un reentrenamiento de los pesos mas alla del ajuste de la matriz de embedding de texto. Tampoco se especifica si el recorte implica reindexado de la matriz de embeddings o simplemente la eliminacion de filas no usadas.

## Capacidades

- Generacion de embeddings conjuntos de imagen y texto para tareas de recuperacion y similitud.
- Zero-shot image classification mediante comparacion de embeddings de imagen con prompts de texto.
- Recuperacion imagen-texto y texto-imagen (image retrieval, text retrieval).
- Clasificacion y filtrado de imagenes por similitud semantica.
- Deteccion de contenido y moderacion basada en similitud con descripciones textuales.
- Capacidad multilingue: no confirmada; el sufijo "eng" sugiere un vocabulario orientado al ingles.
- Tool calling / function calling: no aplica (no es un modelo generativo de instrucciones).
- Modo thinking o razonamiento multi-paso: no disponible.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se indexan embeddings de imagen con la torre de vision y se consultan con embeddings de texto en ingles, aprovechando que el vocabulario recortado cubre los tokens mas frecuentes de descripciones tipo Flickr30k.
- Etiquetado zero-shot de imagenes: se comparan embeddings de imagen con prompts de texto cortos y se elige la clase con mayor similitud, util para clasificacion sin datos etiquetados.
- Filtrado de datasets visuales: se descartan imagenes que no superan un umbral de similitud con descripciones de referencia, reduciendo coste de anotacion manual.
- Recuperacion aumentada para busqueda multimodal: se usa como retriever en un pipeline RAG que combina imagenes y texto, con la torre de texto mas ligera gracias al vocabulario reducido.
- Moderacion de contenido visual: se comparan imagenes con descripciones de politicas de contenido para marcar casos sospechosos antes de revision humana.
- Deduplicacion y agrupacion de imagenes: se agrupan imagenes por similitud de embedding para consolidar colecciones o detectar near-duplicates.
- Prototipado rapido en entornos con recursos limitados: el recorte de vocabulario reduce el coste de la torre de texto, lo que puede interesar en despliegues con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,3 GB en safetensors, por lo que cabe holgadamente en GPUs consumer de 4-8 GB en precision completa; en cuantizacion de 8 bits o 4 bits el consumo seria aun menor (no se detallan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas.
- Opciones de despliegue: no se especifican en la informacion; al ser un modelo de tipo CLIP, es compatible con librerias de inferencia estandar para transformers y con exportaciones a ONNX si el autor las proporciona (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-4096-flickr30k-train | 79.010.304 | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-m16-384 | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ~151 M (vision + texto) | 77 tokens | MIT (segun la publicacion original) | Hugging Face / OpenAI |
| SigLIP base | ~200 M | 64 tokens | Apache 2.0 (segun la publicacion original) | Hugging Face |

La comparativa con CLIP ViT-B/32 y SigLIP base se ofrece como referencia de categoria; los datos de licencia y contexto de esos modelos no proceden de la informacion proporcionada para este modelo y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El vocabulario recortado a 4.096 tokens hace que cualquier texto con tokens fuera de ese conjunto no produzca los mismos vectores que el modelo base; la fidelidad solo esta garantizada para textos completamente cubiertos.
- El recorte se ha calculado sobre el split de entrenamiento de Flickr30k, por lo que el vocabulario puede estar sesgado hacia ese dominio y no cubrir vocabulario de otros contextos.
- La licencia no esta indicada en la informacion disponible; no se puede confirmar el uso comercial sin consultar la model card del modelo base.
- No se han publicado benchmarks ni evaluaciones de rendimiento en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en clasificacion zero-shot.
- Sesgos: no documentados en la informacion disponible; al heredar los pesos del modelo base, podria arrastrar los sesgos de MetaCLIP 2.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- La model card esta en frances y no detalla el proceso de recorte ni los scripts de reproduccion.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-4096-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
