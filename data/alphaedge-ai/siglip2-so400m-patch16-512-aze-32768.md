# alphaedge-ai/siglip2-so400m-patch16-512-aze-32768

## Resumen

`alphaedge-ai/siglip2-so400m-patch16-512-aze-32768` es una version podada (trimmed) del encoder vision-lenguaje `google/siglip2-so400m-patch16-512` de Google, especializada para el idioma azerbaiyano (codigo `az`). El modelo reduce el vocabulario original de 256.000 tokens a 32.768, lo que se traduce en una disminucion del 87,20% del vocabulario y del 22,63% del numero total de parametros (de 1.136.555.698 a 879.392.434). El autor del repo es `alphaedge-ai` y la libreria de referencia es `sentence-transformers`.

El modelo conserva la tarea original de SigLIP 2: clasificacion de imagenes zero-shot y calculo de similitud texto-imagen mediante embeddings. Al estar podado para azerbaiyano, su huella de memoria es menor que la del modelo base, pero su rendimiento fuera de ese idioma puede degradarse porque se han eliminado tokens poco frecuentes en el corpus de seleccion.

Es relevante ahora porque el podado de vocabulario es una tecnica de compresion sencilla y efectiva para modelos multilingues de vision-lenguaje, y este repo aplica el metodo de trimming documentado por Hugging Face sobre un modelo de 2025 (SigLIP 2) para un idioma de bajos recursos como el azerbaiyano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje tipo transformer, patch 16, resolucion 512) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo se describe como "quantized" respecto al base por reduccion de vocabulario, no por cuantizacion numerica) |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 3,5 GB |
| Vocabulario | 32.768 tokens (frente a 256.000 del original) |
| Pipeline | zero-shot-image-classification |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es una version podada de `google/siglip2-so400m-patch16-512`, un encoder vision-lenguaje de la familia SigLIP 2 presentada en el paper arXiv 2502.14786. La arquitectura combina un encoder de imagenes con patch de 16x16 a resolucion 512 y un encoder de texto, entrenados de forma conjunta para alinear representaciones imagen-texto. El modelo resultante se usa tanto para clasificacion zero-shot como para similitud texto-imagen mediante embeddings.

La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face "Introduction to Trimming": se seleccionaron los tokens mas relevantes para el azerbaiyano a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y se recortaron las matrices de embedding y de proyeccion de salida al nuevo vocabulario de 32.768 tokens. No se indica en la informacion disponible si hubo reentrenamiento adicional tras la poda, ni datos sobre RLHF, DPO o composicion detallada del corpus de entrenamiento del modelo base.

## Capacidades

- Clasificacion de imagenes zero-shot: asignar una imagen a un conjunto de etiquetas candidatas en azerbaiyano.
- Calculo de similitud texto-imagen mediante embeddings (image-text retrieval basico).
- Generacion de embeddings de imagen y de texto con `sentence-transformers`.
- Uso como pipeline de `transformers` con la tarea `zero-shot-image-classification`.
- Capacidad multilingue limitada: el modelo esta optimizado para azerbaiyano y puede degradarse en otros idiomas.
- No se documentan capacidades de generacion de texto, tool calling, agentes, audio ni modo de razonamiento.

## Casos de uso

- Clasificacion automatica de imagenes en azerbaiyano: etiquetar fotos de producto o contenido editorial con categorias definidas en azerbaiyano usando el pipeline zero-shot, sin necesidad de entrenar un clasificador especifico.
- Moderacion de contenido visual con etiquetas en azerbaiyano: comparar imagenes subidas por usuarios contra un conjunto de etiquetas de politicas (por ejemplo, contenido sensible) definidas en ese idioma.
- Busqueda texto-imagen en azerbaiyano: indexar embeddings de imagenes y recuperar las mas relevantes para una consulta textual en azerbaiyano mediante similitud coseno.
- Organizacion de archivos multimedia: agrupar o etiquetar bibliotecas de imagenes con descripciones en azerbaiyano aprovechando el menor tamano del modelo frente al base.
- Prototipado de sistemas de vision en entornos con recursos limitados: al reducir un 22,63% los parametros respecto al base, el modelo ocupa menos memoria y es mas viable en GPUs de gama media para pruebas y demos.
- Clasificacion de imagenes en aplicaciones locales o de borde para usuarios azerbaiyanoparlantes: el modelo puede desplegarse con sentence-transformers en un servidor modesto y servir etiquetado zero-shot sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 879.392.434 parametros en precision completa (fp32) el modelo ronda los 3,5 GB de pesos, y en fp16/bf16 aproximadamente 1,8 GB, mas el overhead de activaciones y del encoder de imagen a resolucion 512.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores) en fp16, aunque no se confirma en la documentacion.
- Cabe en consumer GPU: previsiblemente si, en fp16, dado el tamano de pesos; no confirmado por el autor.
- Opciones de despliegue: `sentence-transformers` y `transformers` (pipeline `zero-shot-image-classification`); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-aze-32768` | 879.392.434 | 32.768 | azerbaiyano | Apache 2.0 | Version podada del base |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingue | Apache 2.0 | Modelo base original |
| Otros modelos SigLIP 2 podados | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Rendimiento degradado fuera del azerbaiyano: el propio autor advierte que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el corpus de seleccion.
- Sesgos: no se documentan sesgos especificos, pero al derivar de SigLIP 2 y podarse con un corpus de azerbaiyano, puede heredar sesgos del modelo base y del dataset de seleccion.
- Riesgo de alucinacion: al ser un modelo de clasificacion y embeddings, el riesgo se manifiesta como etiquetas erroneas o similitudes mal calibradas, especialmente con etiquetas fuera del dominio del azerbaiyano.
- Limitaciones de contexto: no se documenta longitud de contexto; el uso es de clasificacion y similitud, no de generacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base de Google.
- Caveats para produccion: el repo tiene muy pocas descargas (29) y 0 likes, lo que sugiere poca validacion comunitaria; no hay benchmarks publicados que confirmen el rendimiento tras la poda. El tag `base_model:quantized` indica que la relacion con el base es de poda de vocabulario, no de cuantizacion numerica, por lo que no debe interpretarse como un modelo cuantizado en el sentido habitual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-aze-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog Introduction to Trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
