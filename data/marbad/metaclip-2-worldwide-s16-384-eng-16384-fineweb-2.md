# MarBad/metaclip-2-worldwide-s16-384-eng-16384-fineweb-2

## Resumen

metaclip-2-worldwide-s16-384-eng-16384-fineweb-2 es una variante con vocabulario reducido del modelo multimodal facebook/metaclip-2-worldwide-s16-384, publicado por el usuario MarBad en Hugging Face. Se trata de un fine-tune que conserva la arquitectura y los pesos del modelo base, pero sustituye el tokenizador de texto por uno con un vocabulario de 16.384 tokens, seleccionados como los mas frecuentes en el corpus fineweb-2 para el idioma ingles. El objetivo es reducir el tamano del embedding de texto y acelerar la inferencia en tareas de vision-lenguaje sin reentrenar el resto de la red.

El modelo base MetaCLIP 2 es un modelo contrastivo imagen-texto de tipo CLIP, con un encoder de vision tipo ViT-S/16 a resolucion 384x384 y un encoder de texto transformer. La variante aqui descrita mantiene el encoder visual intacto y solo modifica la capa de embedding y la proyeccion de texto para adaptarse al nuevo vocabulario. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, lo que sugiere que la destilacion del vocabulario se ha hecho de forma conservadora.

La relevancia de esta ficha es limitada: se trata de un experimento de recorte de vocabulario con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni resultados de evaluacion publicados. Resulta util como referencia tecnica para quienes estudien tecnicas de vocabulary trimming en modelos contrastivos, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer contrastivo imagen-texto (CLIP), encoder visual ViT-S/16 a 384x384 y encoder de texto transformer |
| Parametros totales | 49.722.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el vocabulario se recorta sobre fineweb-2 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una modificacion del checkpoint facebook/metaclip-2-worldwide-s16-384, que combina un Vision Transformer pequeno con patch de 16x16 a resolucion 384x384 y un encoder de texto transformer dentro de un esquema contrastivo tipo CLIP. La innovacion de esta variante no esta en la arquitectura sino en el tokenizador: se ha construido un vocabulario de 16.384 tokens a partir de los tokens mas frecuentes en el corpus fineweb-2 para el ingles, y se han recortado las matrices de embedding y de proyeccion de texto del modelo base para que coincidan con ese vocabulario.

Segun la model card, el resto del modelo es identico al base y los textos que quedan completamente cubiertos por el vocabulario reducido generan exactamente los mismos vectores que el modelo original. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (en un modelo contrastivo como este, lo habitual es entrenamiento contrastivo con pares imagen-texto, sin RLHF). Tampoco se detalla el procedimiento exacto de recorte ni si se realizo un ajuste fino posterior para compensar la perdida de tokens.

## Capacidades

- Representacion conjunta de imagen y texto en un espacio compartido, heredada del modelo base MetaCLIP 2.
- Busqueda y recuperacion imagen-texto mediante similitud coseno en el espacio de embeddings.
- Clasificacion zero-shot de imagenes usando prompts textuales.
- Generacion de embeddings de texto e imagen para tareas de vision-lenguaje.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo).
- Capacidades multilingues: limitadas por el vocabulario recortado, orientado al ingles segun fineweb-2.
- Capacidades especiales: no disponible.

## Casos de uso

- Recuperacion de imagenes por texto en un catalogo: se generan embeddings de las imagenes con el encoder visual y del texto de consulta con el encoder de texto reducido, y se ordenan por similitud coseno; el vocabulario de 16.384 tokens reduce el coste de la capa de texto.
- Clasificacion zero-shot de imagenes en pipelines de moderacion: se comparan los embeddings de la imagen con prompts de clase predefinidos, sin necesidad de reentrenar un clasificador.
- Etiquetado automatico de imagenes en un dataset: se calcula la similitud entre cada imagen y un conjunto de etiquetas textuales para generar anotaciones debiles.
- Busqueda semantica en un archivo fotografico: indexacion de embeddings de imagen y consulta en lenguaje natural, con un encoder de texto mas ligero gracias al vocabulario reducido.
- Filtrado de contenido en un CMS: deteccion de imagenes que no coinciden con la descripcion textual asociada mediante umbral de similitud.
- Experimentacion academica sobre vocabulary trimming: el modelo sirve como referencia para medir el impacto del recorte de vocabulario en tareas contrastivas, comparando sus embeddings con los del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 49,7 millones de parametros en precision fp32, el modelo ocupa aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna son suficientes.
- Cabe en consumer GPU: si, en practicamente todas las GPU consumer actuales y en CPU.
- Opciones de despliegue: al ser un modelo CLIP con safetensors, puede cargarse con transformers (AutoModel), y exportarse a ONNX o a formatos de inferencia ligeros; no se ha verificado compatibilidad con vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-16384-fineweb-2 | 49,7 M | no disponible | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-s16-384 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-S/16 de OpenAI | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 16.384 tokens puede degradar el rendimiento en textos que contengan tokens fuera del vocabulario, ya que estos se mapean a tokens desconocidos o de reserva.
- El recorte se ha hecho sobre fineweb-2 en ingles, por lo que el soporte multilingue del modelo base puede verse reducido.
- No se han publicado evaluaciones que cuantifiquen la perdida de rendimiento respecto al modelo base.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base facebook/metaclip-2-worldwide-s16-384 antes de cualquier uso en produccion.
- Riesgo de alucinacion: al ser un modelo contrastivo y no generativo, no produce texto, pero puede asignar similitudes altas a pares imagen-texto incorrectos, especialmente en dominios alejados del entrenamiento.
- El repositorio tiene cero descargas y cero likes, sin senales de validacion por parte de la comunidad.
- No se especifican sesgos conocidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-16384-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-s16-384
- Corpus fineweb-2: no disponible en la informacion proporcionada
