# MarBad/metaclip-2-worldwide-giant-378-eng-8192-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-giant-378-eng-8192-flickr30k-train es un derivado del modelo multimodal MetaCLIP 2 worldwide giant 378 de Meta (facebook/metaclip-2-worldwide-giant-378), publicado por el usuario MarBad. No se trata de un modelo nuevo entrenado desde cero, sino de una poda de vocabulario (vocabulary trimming) sobre el tokenizador de texto del modelo base: se conservan 8.192 tokens seleccionados a partir del conjunto de datos flickr30k-train, y se descartan el resto. El resto de los pesos permanece idéntico al modelo original.

La relevancia de esta variante es práctica: al reducir el vocabulario del codificador de texto, disminuye el tamano de la matriz de embeddings y, con ello, el peso total del checkpoint y la memoria necesaria para inferencia, manteniendo intactos los vectores de salida para cualquier texto cuyos tokens esten cubiertos por el vocabulario recortado. Esto lo hace interesante para despliegues con recursos limitados que trabajen sobre dominios acotados (en este caso, descripciones de imagenes en ingles al estilo Flickr30k).

El modelo base es un CLIP de tipo ViT-giant con parche de 378 pixeles, orientado a alineamiento imagen-texto multilingue a escala mundial. El checkpoint derivado tiene 2.487.597.696 parametros segun los metadatos de safetensors y ocupa 10,0 GB en el repositorio. No se dispone de informacion sobre licencia, idiomas ni pipeline en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres (codificador de imagen ViT y codificador de texto transformer), base MetaCLIP 2 |
| Parametros totales | 2.487.597.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible; el vocabulario recortado se selecciono sobre textos en ingles (flickr30k-train) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del CLIP de Meta: una torre de vision basada en Vision Transformer con tamano de parche 378 (variante giant) y una torre de texto transformer. El entrenamiento original de MetaCLIP 2 se realizo sobre pares imagen-texto a escala mundial y con curacion de datos para alineamiento multilingue; esta ficha no dispone de los detalles exactos de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO, por lo que se indican como no disponibles.

La unica modificacion respecto al modelo base es la poda del vocabulario del tokenizador de texto: de los tokens originales se conservan 8.192, elegidos como los mas frecuentes o relevantes en flickr30k-train. Segun la model card, los textos cuyos tokens quedan cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base. No se documenta ninguna innovacion adicional en atencion, decodificacion ni arquitectura.

## Capacidades

- Alineamiento imagen-texto: genera embeddings conjuntos para imagenes y textos, util para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante comparacion de embeddings con etiquetas textuales.
- Recuperacion imagen-texto y texto-imagen sobre dominios cubiertos por el vocabulario recortado.
- Generacion de texto: no disponible; es un modelo de representacion, no un modelo generativo de lenguaje.
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no documentadas; el vocabulario recortado esta orientado a ingles.
- Capacidades especiales: reduccion del tamano del vocabulario para despliegues con presupuesto de memoria ajustado.

## Casos de uso

- Busqueda de imagenes por descripcion textual en catalogos acotados: el modelo puede indexar imagenes y consultas en un espacio comun de embeddings; el vocabulario recortado es adecuado si las consultas se parecen al estilo de Flickr30k (descripciones cortas en ingles).
- Etiquetado automatico de imagenes con clases predefinidas: clasificacion zero-shot comparando el embedding de la imagen con los embeddings de las etiquetas candidatas, util en pipelines de moderacion o catalogacion.
- Filtrado y deduplicacion de datasets multimodales: calcular similitud imagen-texto para descartar pares mal alineados antes de entrenar otros modelos.
- Sistemas de recomendacion visual: usar los embeddings como caracteristica para recuperar imagenes similares a una consulta o a un item previo.
- Prototipos de bajo coste en GPU de consumo: al reducir el vocabulario, el checkpoint y la memoria de inferencia son menores que los del modelo base, lo que facilita pruebas en entornos con recursos limitados.
- Investigacion sobre poda de vocabularios: sirve como referencia para estudiar el impacto del recorte de vocabulario en tareas de recuperacion y clasificacion multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 10 GB solo para pesos, mas memoria para activaciones y el codificador de imagen.
- VRAM estimada en fp16/bf16: aproximadamente 5 GB para pesos, con margen adicional para lotes pequenos.
- GPU recomendadas: A100, H100 o L40S para cargas por lotes; RTX 4090, RTX 3090 o RTX A6000 para inferencia individual en fp16.
- GPU de consumo: cabe en GPUs con 8-12 GB de VRAM en fp16 para lotes pequenos; en cuantizacion de 8 bits podria ajustarse en tarjetas de 6-8 GB, aunque no esta documentado por el autor.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, o servidores de inferencia tipo Triton; no se documenta soporte especifico para vLLM, llama.cpp u Ollama (no aplicables a un CLIP).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-8192-flickr30k-train | 2.487.597.696 | no disponible | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-giant-378 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 de OpenAI | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en textos con tokens fuera del vocabulario conservado; la model card solo garantiza equivalencia exacta para textos totalmente cubiertos.
- El vocabulario se selecciono sobre flickr30k-train, por lo que el sesgo de dominio hacia descripciones de imagenes en ingles es alto.
- Riesgo de alucinacion en tareas de recuperacion: los embeddings pueden producir similitudes altas entre pares no relacionados, especialmente fuera del dominio de entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial del checkpoint derivado ni del modelo base; conviene verificar la licencia de facebook/metaclip-2-worldwide-giant-378 antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- No es un modelo generativo: no debe usarse para tareas de generacion de texto, agentes ni tool calling.
- No hay informacion sobre sesgos demograficos o culturales del modelo base en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-8192-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
