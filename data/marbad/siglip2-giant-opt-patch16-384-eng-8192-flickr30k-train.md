# MarBad/siglip2-giant-opt-patch16-384-eng-8192-flickr30k-train

## Resumen

`siglip2-giant-opt-patch16-384-eng-8192-flickr30k-train` es una variante del modelo vision-lenguaje SigLIP 2 de Google, publicada por el usuario MarBad en Hugging Face. Se trata de un fine-tuning del checkpoint base `google/siglip2-giant-opt-patch16-384` en el que se ha reducido el vocabulario del tokenizer de texto a 8.192 tokens, seleccionados a partir de los tokens mas frecuentes del split de entrenamiento del dataset Flickr30k. El resto de los pesos del modelo se mantiene identico al checkpoint original.

La motivacion de esta variante es el "vocabulary trimming": al recortar el vocabulario del codificador de texto se reduce el tamano de la matriz de embeddings y, potencialmente, el coste computacional y de memoria en la rama de texto, manteniendo el comportamiento del modelo para los textos que quedan cubiertos por el vocabulario reducido. El autor afirma que los textos enteramente representables con el vocabulario recortado producen exactamente los mismos vectores que el modelo base.

El modelo cuenta con 1.586.410.610 parametros segun los pesos en safetensors, un repositorio de 6,3 GB y una ventana de contexto de imagen de 384x384 pixeles con parches de 16x16, heredada de la arquitectura SigLIP 2. Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer + codificador de texto tipo transformer, entrenamiento contrastivo) |
| Parametros totales | 1.586.410.610 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen-texto; resolucion de imagen 384x384, parche 16x16) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | ingles (vocabulario recortado a partir de Flickr30k en ingles); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/siglip2-giant-opt-patch16-384 |
| Vocabulario de texto | 8.192 tokens (recortado desde el vocabulario original) |
| Tamano del repositorio | 6,3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es SigLIP 2 en su variante "giant" con parches de 16x16 y resolucion de entrada de 384x384, un modelo contrastivo imagen-texto que empareja representaciones visuales y textuales en un espacio comun. El codificador de texto es de tipo transformer y en esta variante se ha modificado unicamente su vocabulario: de los tokens del tokenizer original se conservan 8.192, escogidos como los mas frecuentes en el split de entrenamiento de Flickr30k. El tokenizer aplica minusculas al texto, tal como se hizo durante el entrenamiento original de SigLIP 2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset mas alla de Flickr30k-train, ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo contrastivo de este tipo). La innovacion tecnica declarada es el recorte de vocabulario: los textos completamente cubiertos por el vocabulario reducido generan exactamente los mismos embeddings que el modelo base, de modo que el cambio afecta solo a la representacion de tokens fuera del vocabulario conservado. No hay datos publicados sobre el proceso de seleccion de tokens mas alla de la frecuencia en Flickr30k-train.

## Capacidades

- Representacion conjunta imagen-texto para tareas de retrieval y similitud semantica entre imagenes y descripciones.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Generacion de embeddings de imagen y de texto para busqueda semantica y sistemas de recomendacion visual.
- Fine-tuning sobre el checkpoint para tareas multimodales especificas (el autor lo publica como base afinada).
- Procesamiento de texto en ingles con tokenizer en minusculas y vocabulario reducido a 8.192 tokens.
- No se declaran capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo "thinking"; las etiquetas think no aparecen en la model card.
- Capacidades multilingues: no disponibles; el vocabulario recortado se deriva de un corpus en ingles.

## Casos de uso

- Busqueda de imagenes por descripcion textual: el modelo genera embeddings de imagen y de texto comparables, lo que permite indexar un catalogo visual y recuperar imagenes a partir de consultas en ingles con el vocabulario recortado.
- Etiquetado zero-shot de imagenes: se pueden construir clasificadores sin entrenamiento adicional comparando el embedding de la imagen con embeddings de nombres de clases en ingles, util para prototipado rapido en dominios con pocas etiquetas.
- Filtrado y moderacion de contenido visual: calculo de similitud entre imagenes y descripciones para detectar discrepancias entre el texto y la imagen en plataformas de contenido generado por usuarios.
- Investigacion sobre eficiencia de tokenizers: al ser una variante con vocabulario recortado, sirve como banco de pruebas para medir el impacto del tamano de vocabulario en tareas de retrieval imagen-texto.
- Sistemas de recomendacion visual: embeddings de producto e imagen de referencia para recuperar articulos visualmente similares en catalogos de comercio electronico.
- Aumento de datos para pipelines de vision: generacion de pares imagen-texto filtrados por similitud para entrenar otros modelos multimodales.
- Fine-tuning sobre dominios especificos: al partir de un checkpoint ya afinado en Flickr30k-train, es un punto de partida para tareas de captioning o retrieval en dominios con vocabulario acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retrieval (Recall@1, Recall@5), clasificacion zero-shot ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 6,3 GB solo para pesos, mas activaciones; en la practica se recomienda al menos 8-10 GB.
- En fp16/bf16: alrededor de 3,2 GB para pesos, por lo que cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090.
- GPU recomendadas para produccion: A100, H100 o L40S para lotes grandes; RTX 4090 para prototipado.
- Opciones de despliegue: transformers con PyTorch (formato safetensors), vLLM no aplica de forma directa por ser un modelo contrastivo, llama.cpp no soporta esta arquitectura, y TGI no esta confirmado para SigLIP 2.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-8192-flickr30k-train | 1.586.410.610 | imagen 384x384, parche 16x16 | no disponible | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-384 | no disponible en la informacion | imagen 384x384, parche 16x16 | no disponible en la informacion | Hugging Face (modelo base) |
| SigLIP 2 (variantes smaller, p. ej. base/large) | no disponible en la informacion | imagen 384x384 | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario de texto esta recortado a 8.192 tokens derivados de Flickr30k-train; los textos con tokens fuera de ese vocabulario no se representaran igual que en el modelo base y pueden degradar el rendimiento en dominios distintos.
- El tokenizer aplica minusculas, lo que puede perder informacion de caso en tareas sensibles a mayusculas.
- Modelo orientado a investigacion, con 0 descargas y sin licencia declarada: no se puede asumir uso comercial permitido.
- No hay informacion sobre sesgos del dataset de entrenamiento ni evaluaciones de robustez o alucinacion.
- No es un modelo generativo: no produce texto ni respuestas; su uso se limita a representaciones y similitud imagen-texto.
- Idiomas: el vocabulario se deriva de un corpus en ingles, por lo que el soporte multilingue es limitado o inexistente.
- El autor no documenta el impacto del recorte de vocabulario en metricas de retrieval; conviene validar en el dominio objetivo antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-8192-flickr30k-train
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset Flickr30k: no disponible en la informacion proporcionada
- Paper de SigLIP 2: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
