# MarBad/siglip2-so400m-patch16-512-eng-16384-flickr30k-train

## Resumen

`siglip2-so400m-patch16-512-eng-16384-flickr30k-train` es una variante del modelo vision-lenguaje SigLIP 2 desarrollada por el usuario MarBad sobre la base `google/siglip2-so400m-patch16-512`. Se trata de un proceso de recorte de vocabulario (vocabulary trimming): el autor toma el modelo original de Google y reduce el vocabulario del tokenizer de texto a 16.384 tokens, seleccionados a partir de los tokens mas frecuentes en el split de entrenamiento del dataset Flickr30k. El resto de pesos del modelo permanece identico a la base.

La relevancia de esta variante es practica: reducir el vocabulario del tokenizer disminuye el tamano de la matriz de embeddings de texto y puede acelerar ligeramente la codificacion textual en tareas de recuperacion imagen-texto o clasificacion zero-shot, a costa de perder cobertura sobre tokens poco frecuentes en el corpus de seleccion. El modelo resultante conserva la arquitectura SigLIP 2 con encoder de vision de tipo ViT (patch 16, resolucion 512) y un encoder de texto, con un total de 860.518.066 parametros.

Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para experimentacion con tokenizers reducidos mas que para uso en produccion general. No dispone de model card detallada en castellano ni de documentacion sobre el proceso exacto de seleccion de tokens mas alla de la mencion a Flickr30k-train y al objetivo de 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT para vision con patch 16 y resolucion 512, mas encoder de texto) |
| Parametros totales | 860.518.066 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (el tokenizer aplica minusculas; vocabulario recortado sobre Flickr30k-train, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,4 GB |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Vocabulario de texto | 16.384 tokens (recortado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint `google/siglip2-so400m-patch16-512`: un encoder de vision tipo Vision Transformer con parches de 16x16 y entrada de 512x512 pixeles, junto a un encoder de texto transformer, entrenados con la funcion de perdida sigmoidea caracteristica de la familia SigLIP. El sufijo "so400m" indica el tamano del backbone de vision (aproximadamente 400 millones de parametros en el encoder visual), y el total de 860.518.066 parametros corresponde a la suma de encoders de vision y texto.

La unica modificacion respecto a la base es el recorte del vocabulario del tokenizer de texto a 16.384 tokens, seleccionados segun su aparicion en el split de entrenamiento de Flickr30k. El autor indica que los textos completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, lo que sugiere que los embeddings de los tokens conservados no se han reentrenado ni alterado. El tokenizer pasa el texto a minusculas, coherente con el preprocesamiento original de SigLIP 2. No se documentan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que el modelo no se ha reentrenado: solo se ha modificado el vocabulario.

## Capacidades

- Recuperacion imagen-texto (image-text retrieval): el modelo puede calcular similitudes entre imagenes y descripciones textuales, funcion principal de la familia SigLIP.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Generacion de embeddings multimodales alineados en un espacio comun para busqueda semantica.
- Codificacion de texto con vocabulario reducido, limitada a los 16.384 tokens conservados.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues no confirmadas; el vocabulario recortado sobre Flickr30k-train sugiere un sesgo hacia el ingles.
- No se documenta modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: usar los embeddings de vision y texto para indexar y recuperar imagenes por descripcion en lenguaje natural, aprovechando la alineacion multimodal de SigLIP 2.
- Moderacion de contenido visual: clasificacion zero-shot de imagenes frente a categorias textuales predefinidas, con la ventaja de un tokenizer mas pequeno que reduce el coste de codificar las etiquetas.
- Etiquetado automatico de datasets de imagen: generar similitudes entre imagenes y un conjunto cerrado de descripciones para preanotar corpus de entrenamiento.
- Experimentacion con tokenizers reducidos: comparar el rendimiento de un vocabulario de 16.384 tokens frente al original en tareas de retrieval, como caso de estudio de eficiencia.
- Sistemas de recomendacion visual: calcular embeddings de imagenes de producto y de consultas de usuario para sugerir articulos similares.
- Filtrado de imagenes en pipelines de datos: descartar o priorizar imagenes segun su similitud con descripciones textuales de interes, en un contexto donde el vocabulario recortado cubre el dominio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,4 GB solo para pesos, mas memoria para activaciones; en fp16/bf16 se reduce a unos 1,7 GB de pesos.
- GPU recomendadas para produccion: A100, H100 o L40S para lotes grandes y baja latencia en retrieval a escala.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) en fp16, siempre que el lote sea moderado.
- Opciones de despliegue: al ser un modelo SigLIP 2, puede servirse con Transformers, con `optimum` para ONNX, o mediante frameworks de serving como TGI si se adapta el tokenizer recortado. No se documenta soporte directo en llama.cpp u Ollama, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-so400m-patch16-512-eng-16384-flickr30k-train | 860.518.066 | no disponible | 16.384 | no disponible | Hugging Face (0 descargas) |
| google/siglip2-so400m-patch16-512 | no disponible en la informacion | no disponible | original (no recortado) | no disponible en la informacion | Hugging Face (modelo base oficial) |
| CLIP ViT-L/14 | no disponible en la informacion | no disponible | original | no disponible en la informacion | Ampliamente disponible |
| SigLIP original (so400m) | no disponible en la informacion | no disponible | original | no disponible en la informacion | Hugging Face |

La comparacion cuantitativa de rendimiento entre estas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 16.384 tokens puede no cubrir terminos poco frecuentes en Flickr30k-train, lo que degradaria la codificacion de textos fuera de ese dominio.
- El tokenizer aplica minusculas, por lo que se pierde informacion de capitalizacion que podria ser relevante en algunas tareas.
- Al no haberse reentrenado los embeddings, el comportamiento sobre tokens fuera del vocabulario conservado no esta documentado y podria ser incorrecto o degenerado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud imagen-texto puede producir falsos positivos en retrieval y clasificacion.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base y del corpus Flickr30k.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede confirmar su uso comercial sin consultar al autor o al modelo base.
- Modelo con cero descargas y sin validacion comunitaria: no hay evidencia publica de su calidad en produccion.
- No se documentan limitaciones de contexto ni de idioma mas alla del sesgo hacia el ingles del corpus de seleccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-16384-flickr30k-train
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset Flickr30k: no disponible en la informacion proporcionada
- Paper de SigLIP 2: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
