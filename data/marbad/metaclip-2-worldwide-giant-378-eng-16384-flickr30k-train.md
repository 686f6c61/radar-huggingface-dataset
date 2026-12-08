# MarBad/metaclip-2-worldwide-giant-378-eng-16384-flickr30k-train

## Resumen

Este repositorio contiene una variante de `facebook/metaclip-2-worldwide-giant-378` en la que se ha recortado el vocabulario del tokenizador de texto a 16.384 tokens, seleccionados a partir de los tokens mas frecuentes en el split de entrenamiento de Flickr30k. El autor (MarBad) mantiene intactos el resto de pesos del modelo base, de modo que cualquier texto cuyos tokens esten cubiertos por el vocabulario reducido produce exactamente los mismos embeddings de texto que el modelo original.

El modelo base, MetaCLIP 2 Worldwide, es un modelo multimodal vision-lenguaje de tipo CLIP desarrollado por Meta, disenado para alinear imagenes y texto en un espacio comun mediante aprendizaje contrastivo. La variante `giant-378` corresponde a la configuracion de mayor tamano del modelo, con resolucion de entrada de 378 pixeles, y cuenta con aproximadamente 2.500 millones de parametros segun los pesos en safetensors del repositorio.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un fine-tuning sobre tareas, sino de una optimizacion del tokenizador orientada a reducir el tamano de la matriz de embeddings de texto cuando el dominio de aplicacion esta restringido (en este caso, descripciones de imagenes). El repositorio tiene 0 descargas y 0 likes, y no incluye informacion sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (torre de vision + torre de texto) basada en `facebook/metaclip-2-worldwide-giant-378` |
| Parametros totales | 2.498.083.456 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el vocabulario recortado se selecciono sobre textos en ingles de Flickr30k-train) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 10,0 GB |
| Modelo base | facebook/metaclip-2-worldwide-giant-378 |
| Vocabulario de texto | 16.384 tokens (recortado desde el vocabulario original) |
| Resolucion de imagen | 378 px (segun el nombre del modelo base) |
| Corpus de seleccion de vocabulario | flickr30k-train |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2 Worldwide, un modelo de alineacion vision-lenguaje de tipo CLIP con dos torres: un codificador de imagenes y un codificador de texto, entrenados con un objetivo contrastivo sobre pares imagen-texto. La variante `giant` es la de mayor capacidad de la familia y opera con imagenes de 378x378 pixeles. El repositorio no aporta detalles adicionales sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF u otras tecnicas de alineacion, por lo que esos datos deben consultarse en la documentacion del modelo base.

La unica modificacion respecto al modelo original es el recorte del vocabulario del tokenizador de texto: de los tokens del vocabulario original se conservan 16.384, elegidos como los mas frecuentes en el corpus de entrenamiento de Flickr30k. Segun la model card, el resto del modelo es identico a la base y los textos cuyos tokens quedan completamente cubiertos por el vocabulario reducido generan exactamente los mismos vectores que el modelo original. No se indica si se reentrenaron las embeddings de texto ni como se remapearon los indices; tampoco se especifica el impacto sobre textos con tokens fuera del vocabulario.

## Capacidades

- Generacion de embeddings multimodales: produce representaciones conjuntas de imagen y texto para tareas de recuperacion y similitud.
- Busqueda y recuperacion imagen-texto: calculo de similitud coseno entre embeddings de imagen y de texto.
- Zero-shot classification de imagenes mediante prompts de texto.
- Descripcion de imagenes a nivel de embedding (no generacion de texto libre).
- Capacidad multilingue: no confirmada en esta variante; el vocabulario se selecciono sobre un corpus en ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision generativa, audio: no disponible.

## Casos de uso

- Busqueda semantica de imagenes en catalogos pequenos o medianos: indexar embeddings de imagen con la torre visual y consultar con texto; el vocabulario reducido reduce el coste de la torre de texto, adecuado si las consultas son descripciones en ingles.
- Filtrado y deduplicacion de datasets de imagen-texto: comparar pares imagen-caption mediante similitud de embeddings para descartar pares mal alineados, un uso habitual de CLIP en pipelines de curacion de datos.
- Etiquetado zero-shot de imagenes: clasificar imagenes en categorias definidas por prompts de texto sin entrenamiento adicional, util en moderacion de contenido o triaje.
- Recuperacion dentro de un dominio cerrado: si el corpus de consultas es similar a Flickr30k (descripciones cortas en ingles), el vocabulario recortado cubre la mayoria de tokens y el comportamiento es equivalente al modelo base con menor huella de embeddings.
- Prototipado de sistemas de recomendacion visual: usar los embeddings como caracteristicas para un ranking posterior en un motor de recomendacion de productos o contenido visual.
- Evaluacion comparativa de tokenizadores: servir de referencia para medir el impacto del recorte de vocabulario en tareas de retrieval sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 10 GB solo para pesos, mas memoria de activaciones.
- VRAM estimada en fp16/bf16: en torno a 5 GB para pesos, mas overhead de inferencia.
- GPU recomendadas: A100 o H100 para lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para fp16 con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 para lotes pequenos; en cuantizacion de 8 bits podria caber en 6-8 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: no documentadas en el repositorio; al ser un modelo CLIP en safetensors, es compatible con librerias de inferencia estandar para transformers, pero no se confirma soporte en vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Esta variante (vocab recortado) | 2.498.083.456 | 378 px | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-giant-378 | no disponible en esta ficha | 378 px | no disponible | Hugging Face (modelo base) |
| Otros CLIP de gran escala (p. ej. OpenCLIP ViT-bigG) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta variante y el modelo base ni con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en textos con tokens fuera del vocabulario reducido; la model card solo garantiza equivalencia para textos totalmente cubiertos.
- El vocabulario se selecciono sobre Flickr30k-train, un corpus de descripciones de imagenes en ingles; su uso con otros dominios o idiomas puede aumentar la proporcion de tokens desconocidos.
- No se documenta la licencia, lo que impide confirmar si el uso comercial esta permitido; debe verificarse en el modelo base.
- No se especifica si las embeddings de texto se reentrenaron o remapearon tras el recorte, lo que introduce incertidumbre sobre el comportamiento en produccion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud de embeddings puede producir falsos positivos en retrieval.
- Sesgos: no documentados en esta variante; heredados del modelo base, cuyo dataset no se detalla aqui.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad.
- Fecha de creacion indicada como 2026-12-08, posterior a la redaccion habitual de fichas; conviene verificar la coherencia temporal del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-16384-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
