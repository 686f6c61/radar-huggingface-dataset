# MarBad/siglip2-giant-opt-patch16-384-eng-16384-flickr30k-train

## Resumen

Este repositorio contiene una variante de `google/siglip2-giant-opt-patch16-384`, el modelo de vision-lenguaje de tipo SigLIP 2 desarrollado por Google, en la que se ha aplicado una reduccion del vocabulario del tokenizer de texto. El autor del ajuste es MarBad y la modificacion consiste en recortar el vocabulario a 16.384 tokens, seleccionados a partir de los tokens que aparecen en el conjunto de datos flickr30k-train, manteniendo intacto el resto de los pesos del modelo base.

SigLIP 2 es una familia de modelos contrastivos imagen-texto que combina un encoder de vision con un encoder de texto, entrenados con una funcion de perdida sigmoidea en lugar de softmax. Este checkpoint concreto parte de la variante "giant" con parches de 16x16 y resolucion de entrada de 384x384, y anade un tokenizer reducido orientado a un vocabulario de tipo ingles.

La relevancia de esta ficha es limitada: se trata de un experimento de poda de vocabulario sobre un modelo base conocido, con cero descargas y cero likes en el momento de la consulta, sin model card detallada sobre licencia, idiomas o evaluacion. Resulta util como ejemplo de tecnica de compresion de tokenizer, pero no como modelo listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder de vision ViT + encoder de texto transformer, entrenamiento contrastivo sigmoideo) |
| Parametros totales | 1.595.847.794 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible en la model card; el vocabulario recortado se selecciono sobre flickr30k-train, de modo que el soporte efectivo queda sesgado hacia el ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/siglip2-giant-opt-patch16-384 |
| Tamano del repositorio | 6.4 GB |
| Resolucion de imagen | 384x384, parches de 16x16 |
| Vocabulario de texto | 16.384 tokens (recortado desde el vocabulario original del base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SigLIP 2, un modelo de alineamiento imagen-texto con dos torres: un Vision Transformer para las imagenes y un transformer para el texto, entrenados de forma conjunta con una perdida contrastiva de tipo sigmoide. La variante "giant" con parches de 16x16 y entrada de 384x384 es la configuracion de mayor capacidad de la familia. El checkpoint aqui descrito no reentrena el modelo: parte de los pesos de `google/siglip2-giant-opt-patch16-384` y solo sustituye el tokenizer por uno con vocabulario reducido a 16.384 tokens.

El criterio de seleccion del vocabulario son los tokens presentes en flickr30k-train, un conjunto de imagenes con leyendas en ingles. La model card indica que el tokenizer pasa el texto a minusculas, siguiendo el preprocesamiento original de SigLIP 2, y que los textos cuyos tokens estan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base. No se documentan datos sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo etapas de RLHF o DPO; al ser un modelo contrastivo, esas etapas no aplican del mismo modo que en un LLM generativo.

## Capacidades

- Representacion conjunta de imagenes y texto: genera embeddings alineados para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante comparacion con prompts de texto.
- Similitud imagen-texto para tareas de ranking y filtrado.
- El recorte de vocabulario preserva la equivalencia de embeddings para textos cubiertos por el nuevo vocabulario, segun la model card.
- Tokenizer en minusculas, coherente con el preentrenamiento de SigLIP 2.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni razonamiento multi-paso; no es un modelo generativo.
- Capacidades multilingues: no disponibles; el vocabulario recortado se deriva de un corpus en ingles, por lo que el soporte fuera del ingles es incierto.

## Casos de uso

- Busqueda de imagenes por texto en un catalogo: se indexan embeddings de imagen y se consultan con embeddings de texto; el modelo es adecuado porque SigLIP 2 esta disenado para recuperacion contrastiva.
- Etiquetado zero-shot de imagenes: se comparan los embeddings de imagen con prompts de texto de las clases candidatas; util para prototipado rapido sin datos etiquetados.
- Filtrado de contenido visual: se calcula la similitud entre una imagen y descripciones textuales para descartar o priorizar contenido; el modelo sirve como componente de scoring.
- Moderacion asistida de imagenes con leyendas: se evalua la coherencia entre imagen y texto en plataformas donde los usuarios suben ambos; el recorte de vocabulario puede abaratar el tokenizer en despliegues con recursos limitados.
- Investigacion sobre compresion de tokenizers: el checkpoint sirve como caso de estudio para medir el impacto de reducir el vocabulario en tareas de recuperacion; la model card afirma equivalencia de embeddings para textos cubiertos.
- Prototipos de accesibilidad: descripcion de imagenes mediante recuperacion de leyendas candidatas y ranking por similitud, sin necesidad de un modelo generativo.
- Base para fine-tuning en dominios concretos en ingles: al partir de un vocabulario reducido, el ajuste posterior puede requerir menos memoria en la capa de embeddings de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 6,4 GB solo para pesos, mas activaciones; se recomienda al menos 12-16 GB para trabajar con comodidad.
- En fp16/bf16: aproximadamente 3,2 GB de pesos, con margen adicional para activaciones y batch.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y baja latencia; RTX 4090 o RTX 3090 para desarrollo y lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y con cuantizacion en 4-6 GB segun el backend.
- Opciones de despliegue: al ser un modelo de embeddings, encaja en pipelines con PyTorch y Transformers, y puede servirse con frameworks de inferencia que soporten ViT y transformers de texto; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la GPU, del tamano de lote y de la resolucion de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-16384-flickr30k-train | 1.595.847.794 | no disponible | Contrastivo imagen-texto con vocabulario recortado | no disponible | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-384 | misma arquitectura base | no disponible | Contrastivo imagen-texto | no disponible en la informacion | Hugging Face (modelo base) |
| CLIP ViT-L/14 (OpenAI) | ~428 M | 77 tokens de texto | Contrastivo imagen-texto | MIT (segun la publicacion original) | Hugging Face |
| SigLIP 2 base (variantes menores) | < 1 B | no disponible | Contrastivo imagen-texto | no disponible en la informacion | Hugging Face |

La comparativa se limita a la familia SigLIP 2 y a CLIP por ser las alternativas mas cercanas en tareas de recuperacion y clasificacion zero-shot. No se dispone de datos de rendimiento de este checkpoint concreto para comparar metricas.

## Limitaciones y advertencias

- El vocabulario recortado se selecciono sobre flickr30k-train; los textos con tokens fuera de ese vocabulario pueden degradar la calidad de los embeddings.
- El tokenizer pasa el texto a minusculas, lo que puede afectar a tareas sensibles a mayusculas o a entidades con formato especifico.
- No se documenta la licencia, lo que impide confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base antes de desplegar.
- No se documentan idiomas soportados; el sesgo hacia el ingles es probable por el corpus de seleccion del vocabulario.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en similitud imagen-texto cuando las distribuciones de datos difieren del entrenamiento.
- No hay benchmarks publicados ni evaluacion independiente de este checkpoint; su rendimiento real frente al base no esta cuantificado.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- El repositorio ocupa 6,4 GB y no incluye variantes cuantizadas; el despliegue en entornos con poca memoria exige conversion manual.
- Al ser un modelo contrastivo, no genera texto ni soporta tool calling; no debe emplearse como sustituto de un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-16384-flickr30k-train
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
