# MarBad/metaclip-2-worldwide-b16-384-eng-4096-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-b16-384-eng-4096-fineweb-2 es una variante de MetaCLIP 2 (facebook/metaclip-2-worldwide-b16-384) en la que se ha reducido el vocabulario del tokenizador de texto a 4096 tokens, seleccionados como los mas frecuentes en el corpus fineweb-2 para el idioma ingles. El resto de los pesos del modelo es identico al de la base: no hay reentrenamiento ni ajuste fino de los parametros, solo un truncamiento del vocabulario y el reajuste dimensional de la matriz de embeddings de texto asociada.

El modelo es un CLIP multimodal (encoder de imagen ViT-B/16 a 384 px y encoder de texto transformer) desarrollado originalmente por Meta como parte de la familia MetaCLIP 2, orientada a alineacion imagen-texto a escala mundial. Esta variante concreta la publica el usuario MarBad con el objetivo declarado de reducir el tamano del vocabulario para escenarios donde el texto de entrada esta mayoritariamente en ingles y se prioriza la eficiencia del encoder de texto.

Es relevante ahora porque demuestra una tecnica de compresion de vocabulario aplicada a un modelo multimodal abierto: los textos cuyos tokens quedan dentro del vocabulario recortado producen exactamente los mismos embeddings que el modelo base, lo que permite sustituir el tokenizador sin degradar la representacion en ese subconjunto. El repositorio ocupa 0,5 GB y el checkpoint declara 126.712.832 parametros en formato safetensors, aunque la model card no aporta detalles sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal: ViT-B/16 (imagen, 384 px) + transformer de texto, base facebook/metaclip-2-worldwide-b16-384 |
| Parametros totales | 126.712.832 (segun safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa contexto de texto corto, tipico de CLIP; valor exacto no confirmado) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | no disponibles en la model card; el vocabulario recortado esta sesgado al ingles (fineweb-2) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2 worldwide b16 384: un encoder de imagen Vision Transformer con parches de 16x16 y resolucion de entrada de 384 px, emparejado con un encoder de texto transformer, entrenados con un objetivo contrastivo de alineacion imagen-texto. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (en CLIP no es el procedimiento habitual).

La innovacion de esta variante es el truncamiento de vocabulario (vocabulary trimming). Se seleccionan 4096 tokens como los mas frecuentes en fineweb-2 para ingles y se conserva solo esa porcion del vocabulario original; el resto de pesos permanece igual que en la base. Como consecuencia, cualquier texto cuyos tokens esten completamente cubiertos por el vocabulario recortado genera exactamente los mismos vectores que el modelo original, mientras que los textos con tokens fuera del vocabulario requeriran un mapeo alternativo (token desconocido o fallback). La model card no especifica el mecanismo exacto de reajuste de la matriz de embeddings ni el criterio de seleccion mas alla de la frecuencia en fineweb-2.

## Capacidades

- Representacion conjunta imagen-texto: genera embeddings alineados en un espacio comun para busqueda y comparacion entre imagenes y descripciones textuales.
- Clasificacion zero-shot de imagenes mediante prompts de texto, heredada del modelo base MetaCLIP 2.
- Recuperacion imagen-texto y texto-imagen (retrieval) sobre corpus filtrados por el vocabulario recortado.
- Procesamiento de texto en ingles con vocabulario reducido a 4096 tokens; los textos cubiertos por ese vocabulario producen embeddings identicos a la base.
- No soporta tool calling ni function calling: es un modelo contrastivo, no un modelo generativo de instrucciones.
- No dispone de modo de razonamiento, etiquetas think, vision generativa ni audio.
- Capacidades multilingues limitadas por el recorte de vocabulario orientado al ingles; el comportamiento en otros idiomas no esta documentado.

## Casos de uso

- Busqueda semantica de imagenes en catalogos en ingles: se indexan las imagenes con el encoder visual y se consultan con descripciones textuales en ingles; el vocabulario recortado reduce el coste del encoder de texto sin alterar los embeddings de las consultas cubiertas.
- Filtrado y moderacion de contenido visual: clasificacion zero-shot de imagenes contra un conjunto fijo de etiquetas en ingles, aprovechando que las etiquetas frecuentes caen dentro del vocabulario de 4096 tokens.
- Etiquetado automatico de datasets de imagen: generacion de embeddings para agrupar y deduplicar imagenes antes de anotacion manual, con un checkpoint de 0,5 GB facil de desplegar.
- Recuperacion multimodal en aplicaciones de comercio electronico: emparejamiento entre fotos de producto y fichas de texto en ingles, con menor huella de memoria en el encoder de texto.
- Prototipado e investigacion en entornos con recursos limitados: el tamano reducido del repositorio permite cargar el modelo en GPU de consumo para experimentos de alineacion imagen-texto.
- Evaluacion de tecnicas de compresion de vocabulario: sirve como referencia para medir la perdida de calidad al recortar el vocabulario de un CLIP, comparando sus embeddings con los del modelo base en textos cubiertos y no cubiertos.
- Sistemas de recomendacion visual basados en similitud: calculo de similitud coseno entre embeddings de imagen y de descripcion para ordenar resultados en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retrieval, zero-shot ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en precision completa (fp32) para los 126,7 millones de parametros; menos de 0,5 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: carga directa con transformers (el repo es safetensors); no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles; al ser un modelo de 126,7 millones de parametros se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-b16-384-eng-4096-fineweb-2 | 126,7 M | no disponible | no disponible (sin benchmarks) | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-b16-384 (base) | mismo orden (no confirmado) | no disponible | no disponible en esta ficha | no disponible | Hugging Face (modelo base referenciado) |
| CLIP ViT-B/16 de OpenAI | ~150 M | contexto de texto corto | ampliamente reportado en la literatura | licencia de OpenAI (no verificada aqui) | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible: la model card no aporta metricas y no se han publicado resultados de benchmarks para esta variante.

## Limitaciones y advertencias

- El vocabulario recortado a 4096 tokens esta sesgado al ingles y a la frecuencia en fineweb-2; textos con tokens fuera del vocabulario pueden degradar la representacion o requerir mapeo a token desconocido.
- No hay evidencia publicada de que el rendimiento en retrieval o clasificacion se mantenga fuera de los textos cubiertos por el vocabulario; la equivalencia con la base solo se garantiza para textos completamente cubiertos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos en similitud imagen-texto por el sesgo del corpus de entrenamiento original.
- La licencia no esta declarada en la model card; no se puede confirmar el uso comercial sin consultar la licencia del modelo base facebook/metaclip-2-worldwide-b16-384.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- No se documentan idiomas soportados ni el comportamiento multilingue tras el recorte.
- Al ser un modelo contrastivo, no genera texto ni sigue instrucciones; no debe usarse como sustituto de un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-4096-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
