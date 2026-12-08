# MarBad/siglip2-giant-opt-patch16-384-eng-4096-flickr30k-train

## Resumen

SigLIP 2 Giant Opt Patch16-384 con vocabulario recortado es una variante del modelo de vision-lenguaje SigLIP 2 desarrollado originalmente por Google, publicada por el usuario MarBad en Hugging Face. Se trata de un fine-tuning del checkpoint `google/siglip2-giant-opt-patch16-384` en el que se ha reducido el vocabulario del tokenizer de texto a 4.096 tokens, seleccionados a partir de los tokens mas frecuentes en el split de entrenamiento de Flickr30k. El resto de los pesos permanece identico al modelo base.

La motivacion de esta variante es la denominada "vocabulary trimming": recortar el vocabulario del tokenizer para reducir el tamano de la matriz de embeddings de texto y, con ello, el peso total del modelo y el coste de inferencia en la torre de texto. El autor indica que los textos cuyos tokens quedan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, lo que preserva la coherencia con el checkpoint original en esos casos.

El modelo cuenta con aproximadamente 1.580 millones de parametros en formato safetensors y un repositorio de 6,3 GB. Es relevante para quienes necesitan desplegar SigLIP 2 en entornos con restricciones de memoria o latencia y trabajan predominantemente con texto en ingles, dado que el recorte se ha realizado sobre un corpus en ingles (Flickr30k). No se dispone de informacion sobre licencia, idiomas declarados ni pipeline en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer con encoder de texto, patch size 16, resolucion 384) |
| Parametros totales | 1.581.692.018 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (vocabulario recortado sobre corpus en ingles, Flickr30k) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-giant-opt-patch16-384`, un checkpoint de la familia SigLIP 2 de Google. SigLIP 2 es una familia de modelos de vision-lenguaje que combina un vision transformer con un encoder de texto y se entrena con una funcion de perdida sigmoidea sobre pares imagen-texto, en lugar del contraste softmax clasico de CLIP. El sufijo "opt" y "patch16-384" indica una variante optimizada con parches de 16x16 pixeles y resolucion de entrada de 384x384. El modelo base es de tipo "giant" dentro de la familia.

Sobre esa base, el autor aplica un recorte de vocabulario: selecciona los 4.096 tokens mas frecuentes del split de entrenamiento de Flickr30k y reconstruye el tokenizer con ese subconjunto. El resto de los pesos (torre de vision y capas del encoder de texto) se mantiene identico al modelo original. Segun la model card, el tokenizer pasa el texto a minusculas, siguiendo el preprocesado empleado en el entrenamiento de SigLIP 2, y los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido generan exactamente los mismos embeddings que la base. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que el autor no los menciona.

## Capacidades

- Representacion conjunta de imagen y texto: genera embeddings alineados para pares imagen-texto, util para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Retrieval imagen-texto y texto-imagen sobre corpus en ingles, dado el origen del vocabulario recortado.
- Generacion de embeddings de texto con tokenizer en minusculas y vocabulario de 4.096 tokens.
- No se documentan capacidades de generacion de texto libre, tool calling, razonamiento multi-paso ni modo thinking; SigLIP 2 es un modelo de representacion, no un LLM generativo.
- Capacidades multilingues: no disponibles; el recorte de vocabulario se ha hecho sobre un corpus en ingles, por lo que el rendimiento fuera del ingles puede degradarse.
- No se documentan capacidades de audio ni de video.

## Casos de uso

- Busqueda multimodal en catálogos de productos: indexar imagenes con embeddings del modelo y recuperar por consultas de texto en ingles, aprovechando el vocabulario reducido para bajar el coste de la torre de texto en el servidor de indexacion.
- Moderacion de contenido visual: clasificacion zero-shot de imagenes en categorias definidas por prompts de texto, con un modelo mas ligero que el checkpoint completo gracias al recorte de la matriz de embeddings.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones textuales para sugerir articulos relacionados, usando el modelo como extractor de features en un pipeline de dos torres.
- Etiquetado automatico de imagenes en pipelines de datos: generar etiquetas candidatas comparando el embedding de cada imagen con un conjunto fijo de prompts en ingles, apropiado cuando el vocabulario de etiquetas esta acotado.
- Deduplicacion de datasets imagen-texto: detectar pares casi duplicados comparando embeddings de imagen y de texto, con la ventaja de que los textos cubiertos por el vocabulario producen vectores identicos a los del modelo base.
- Prototipado de investigacion en vision-lenguaje: usar el checkpoint recortado como baseline ligero para experimentos de retrieval sobre Flickr30k, el mismo corpus empleado para seleccionar el vocabulario.
- Despliegue en entornos con memoria limitada: al reducir la matriz de embeddings de texto, el modelo puede caber en GPUs con menos VRAM que el checkpoint giant original, aunque no se han publicado mediciones concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1.580 millones de parametros en fp16 el modelo ronda los 3,2 GB solo en pesos, a los que hay que sumar activaciones y buffers de inferencia.
- El repositorio ocupa 6,3 GB, lo que sugiere pesos en fp32 o una mezcla de precisiones; conviene revisar los ficheros safetensors antes de planificar el despliegue.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo deberia caber en GPUs consumer con 8-12 GB de VRAM en fp16, pero no hay confirmacion del autor.
- Opciones de despliegue: no documentadas; al ser un modelo de tipo SigLIP, es compatible con librerias de transformers que soporten la arquitectura SigLIP 2, aunque el tokenizer recortado requiere cargar el tokenizer incluido en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-4096-flickr30k-train | 1.581.692.018 | no disponible | no disponible | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-384 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base referenciado) |
| Otros modelos SigLIP 2 de menor tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- El vocabulario recortado a 4.096 tokens puede provocar perdida de informacion en textos con tokens poco frecuentes en Flickr30k; el autor solo garantiza equivalencia exacta con la base cuando el texto esta completamente cubierto por el vocabulario reducido.
- El recorte se ha realizado sobre un corpus en ingles, por lo que el rendimiento en otros idiomas puede degradarse de forma significativa.
- El tokenizer pasa el texto a minusculas, lo que elimina informacion de capitalizacion que podria ser relevante en algunos dominios.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base de Google antes de usarlo en produccion.
- Riesgo de sesgos heredados del modelo base y del corpus Flickr30k, que no esta documentado en esta variante.
- Riesgo de alucinacion en tareas de clasificacion zero-shot cuando los prompts no se ajustan a la distribucion de entrenamiento.
- El modelo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- No se documentan limitaciones de contexto ni resultados de benchmarks, por lo que no es posible estimar su calidad relativa frente al modelo base.

## Enlaces

- [Hugging Face: MarBad/siglip2-giant-opt-patch16-384-eng-4096-flickr30k-train](https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-4096-flickr30k-train)
- Modelo base referenciado: `google/siglip2-giant-opt-patch16-384` (no se proporciona URL directa en la informacion disponible)
