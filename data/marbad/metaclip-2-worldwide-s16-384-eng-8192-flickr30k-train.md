# MarBad/metaclip-2-worldwide-s16-384-eng-8192-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-s16-384-eng-8192-flickr30k-train es una variante del modelo MetaCLIP 2 de Meta, concretamente un derivado de facebook/metaclip-2-worldwide-s16-384 en el que se ha aplicado una poda (trimming) del vocabulario del codificador de texto. El autor del repositorio, MarBad, ha reducido el vocabulario original a 8.192 tokens seleccionados a partir de las frecuencias de aparicion en el split de entrenamiento del dataset Flickr30k. El resto de los pesos del modelo se mantiene identico al modelo base.

El modelo pertenece a la familia MetaCLIP 2, una arquitectura de vision-lenguaje de tipo CLIP (contrastiva imagen-texto) con backbone ViT-S/16 y resolucion de entrada de 384 pixeles. Al tratarse de un derivado, hereda las capacidades de alineamiento imagen-texto del modelo original, pero con una tabla de embeddings de texto mas pequena, lo que reduce el numero de parametros totales a 46.576.512 y el tamano del repositorio a 0,2 GB.

La relevancia de esta ficha es acotada: se trata de un experimento de investigacion sobre compresion de vocabulario en modelos contrastivos, no de un modelo de proposito general. Su interes radica en que demuestra que es posible recortar el vocabulario de un CLIP manteniendo los vectores de salida identicos para aquellos textos cuyos tokens estan cubiertos por el nuevo vocabulario, lo que puede abaratar el almacenamiento y acelerar la tokenizacion en dominios restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP contrastivo imagen-texto (ViT-S/16, resolucion 384) |
| Parametros totales | 46.576.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el truncamiento de texto depende del tokenizador, no documentado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el sufijo "eng" sugiere orientacion a ingles, no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, facebook/metaclip-2-worldwide-s16-384, es un modelo CLIP de la segunda generacion de MetaCLIP, con un Vision Transformer pequeno de parche 16 y entrada de 384x384 pixeles, emparejado con un codificador de texto transformer. El entrenamiento original de MetaCLIP 2 se realiza sobre pares imagen-texto a gran escala con un esquema de curado de datos basado en la distribucion del vocabulario, aunque los detalles concretos de tokens vistos, composicion del dataset y uso de RLHF no se recogen en la informacion disponible.

La intervencion de este repositorio es exclusivamente sobre el vocabulario del tokenizer y la matriz de embeddings de texto: se conservan 8.192 tokens considerados relevantes segun su aparicion en flickr30k-train, y se descartan el resto. El autor afirma que los textos completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, lo que implica que la poda es coherente con los pesos originales para ese subconjunto de tokens. No se documenta reentrenamiento, destilacion ni ajuste fino adicional.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido (retrieval imagen-texto y texto-imagen).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Similitud imagen-texto para busqueda y filtrado semantico.
- Tokenizacion restringida a un vocabulario de 8.192 tokens orientado a ingles segun el nombre del repositorio.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es un modelo contrastivo, no generativo.
- No se documentan capacidades de vision mas alla del encoder de imagen estandar del CLIP base.

## Casos de uso

- Recuperacion multimodal en dominios acotados: indexar un corpus de imagenes con descripciones en ingles y usar el modelo para busqueda texto-imagen, aprovechando el vocabulario reducido para abaratar el almacenamiento de embeddings de texto.
- Filtrado de datasets: puntuar pares imagen-texto por similitud para descartar muestras mal alineadas antes de entrenar otros modelos, con la ventaja de que el vocabulario recortado acelera el preprocesado de textos frecuentes.
- Clasificacion zero-shot de imagenes en catalogos verticales (por ejemplo, productos o especies) donde las etiquetas usan un vocabulario limitado y predecible.
- Prototipado de sistemas de busqueda visual en entornos con restricciones de memoria, dado el reducido tamano del repositorio (0,2 GB).
- Investigacion sobre compresion de vocabulario: servir como referencia para medir el impacto de la poda en tareas de retrieval respecto al modelo base.
- Moderacion de contenido asistida: calcular similitud entre imagenes y descripciones textuales de politicas para priorizar revision humana, siempre con validacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 46,6 M de parametros, mas el coste de activaciones del ViT-S/16 a 384x384.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer y en entornos integrados con poca memoria.
- Opciones de despliegue: al ser un modelo CLIP estandar en safetensors, es compatible con librerias de inferencia de la familia transformers/open_clip; no se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplicables a un modelo contrastivo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-8192-flickr30k-train | 46.576.512 | no disponible | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-s16-384 (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| CLIP ViT-S/16 de OpenAI | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y a la familia CLIP; no se dispone de cifras de rendimiento ni de licencia para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 8.192 tokens puede provocar perdida de informacion en textos fuera del dominio de flickr30k-train; los textos no cubiertos no garantizan vectores equivalentes a los del modelo base.
- El sufijo "eng" sugiere un sesgo hacia el ingles, pero no se documenta el soporte multilingue real.
- No hay informacion sobre licencia, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Al ser un modelo contrastivo, no genera texto y no debe usarse para tareas generativas.
- Riesgo de alucinacion en el sentido de falsos positivos en retrieval: la similitud coseno puede devolver resultados poco relevantes en dominios alejados de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y una unica actualizacion; no hay evidencia de validacion externa ni de mantenimiento.
- No se documentan sesgos especificos, pero al heredar los pesos del modelo base, arrastra los sesgos de los datos de entrenamiento originales de MetaCLIP 2.

## Enlaces

- [Hugging Face: MarBad/metaclip-2-worldwide-s16-384-eng-8192-flickr30k-train](https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-8192-flickr30k-train)
- [Modelo base: facebook/metaclip-2-worldwide-s16-384](https://huggingface.co/facebook/metaclip-2-worldwide-s16-384)
