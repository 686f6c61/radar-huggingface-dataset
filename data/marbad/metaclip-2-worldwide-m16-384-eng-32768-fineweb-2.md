# MarBad/metaclip-2-worldwide-m16-384-eng-32768-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-m16-384-eng-32768-fineweb-2 es un derivado de facebook/metaclip-2-worldwide-m16-384, el modelo de vision-lenguaje contrastivo (CLIP) de Meta. La modificacion consiste en un recorte del vocabulario del codificador de texto: se conservan 32.768 tokens seleccionados a partir de su frecuencia en el corpus fineweb-2, en lugar del vocabulario original completo. El resto de los pesos permanece identico al modelo base.

El modelo tiene 93.690.368 parametros totales y un repositorio de 0,4 GB en formato safetensors. La arquitectura subyacente es la de MetaCLIP 2, un transformer de dos torres (imagen y texto) entrenado con objetivos contrastivos, con parche de 16x16 y resolucion de entrada de 384x384 segun la nomenclatura del modelo base.

Su relevancia es acotada: se trata de un experimento de investigacion sobre reduccion de vocabulario (vocabulary trimming) que busca disminuir el tamano de la matriz de embeddings de texto manteniendo el comportamiento sobre textos cubiertos por el vocabulario reducido. No es un modelo de proposito general ni un lanzamiento oficial, y no cuenta con descargas ni validacion de la comunidad en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (imagen-texto) contrastivo, basado en MetaCLIP 2 |
| Parametros totales | 93.690.368 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (vocabulario recortado sobre fineweb-2, segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2: dos codificadores independientes, uno visual y otro textual, entrenados con una perdida contrastiva que alinea pares imagen-texto en un espacio comun. La nomenclatura del identificador indica parche de 16 pixeles y resolucion de 384 pixeles. El modelo base fue desarrollado por Meta y entrena sobre datos a gran escala, aunque la model card de este derivado no detalla el dataset ni el numero de tokens utilizados.

La unica intervencion de MarBad es el recorte del vocabulario del tokenizador de texto a 32.768 tokens, seleccionados por frecuencia de aparicion en fineweb-2. Segun el autor, los textos integramente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base. No se documenta ningun reentrenamiento, ajuste fino ni proceso de alineacion adicional; el resto de los pesos es identico al original.

## Capacidades

- Representacion conjunta de imagenes y texto en un espacio vectorial compartido (embedding contrastivo).
- Busqueda y recuperacion imagen-texto (text-to-image retrieval y image-to-text retrieval).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Calculo de similitud semantica entre imagenes y descripciones.
- Generacion de texto: no disponible.
- Razonamiento, matematicas o codigo: no disponible.
- Tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al vocabulario en ingles recortado; el resto de idiomas no esta cubierto de forma fiable.
- Capacidades especiales (modo thinking, vision generativa, audio): no disponible.

## Casos de uso

- Recuperacion de imagenes por descripcion textual: se puede indexar un catalogo de imagenes calculando sus embeddings y consultar por similitud con el embedding del texto, aprovechando el espacio contrastivo del modelo.
- Etiquetado zero-shot de imagenes: construir prompts con las categorias deseadas y asignar la clase con mayor similitud, sin entrenamiento adicional.
- Filtrado y deduplicacion de datasets multimodales: comparar pares imagen-texto por similitud para descartar pares mal alineados antes de entrenar otros modelos.
- Moderacion de contenido visual asistida: usar la similitud con prompts de categorias sensibles como senal auxiliar en un pipeline de revision.
- Prototipado de buscadores visuales en entornos con recursos limitados: el reducido tamano del repositorio (0,4 GB) y su matriz de embeddings recortada facilitan el despliegue en maquinas modestas.
- Investigacion sobre compresion de vocabularios: sirve como referencia para estudiar el impacto del recorte de vocabulario en modelos CLIP, comparando sus salidas con las del modelo base.
- Generacion de embeddings para sistemas de recomendacion visual: representar productos e imagenes de usuario en un espacio comun para calcular afinidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,2-0,4 GB en fp16 para los 93,7 millones de parametros, mas el coste de activaciones segun el tamano de lote y la resolucion de imagen.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere hardware de centro de datos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090, entre otras).
- Opciones de despliegue: al ser un modelo de embeddings, se integra de forma natural en librerias tipo transformers, sentence-transformers o en pipelines personalizados con PyTorch; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-32768-fineweb-2 | 93,7 M | no disponible | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-m16-384 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-B/32 de OpenAI | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| SigLIP de Google | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 32.768 tokens en ingles degrada o impide la representacion de textos con tokens fuera del vocabulario, especialmente en idiomas distintos del ingles.
- No se documenta el proceso de seleccion de tokens mas alla de la referencia a fineweb-2, ni se cuantifica la perdida de calidad en textos parcialmente cubiertos.
- No hay resultados de benchmarks que validen el comportamiento frente al modelo base.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base de Meta antes de cualquier uso en produccion.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento de MetaCLIP 2, no evaluados en este derivado.
- Modelo sin descargas ni validacion de la comunidad: no hay evidencia externa de su funcionamiento.
- No es un modelo generativo; no debe emplearse para tareas de generacion de texto, codigo o razonamiento.
- El identificador incluye una fecha de creacion de 2026-12-08, posterior a la redaccion de esta ficha, lo que sugiere que el repositorio puede ser reciente o que la fecha no es fiable.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-32768-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
