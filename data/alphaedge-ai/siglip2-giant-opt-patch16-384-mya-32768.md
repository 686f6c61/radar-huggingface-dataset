# alphaedge-ai/siglip2-giant-opt-patch16-384-mya-32768

## Resumen

`siglip2-giant-opt-patch16-384-mya-32768` es una version podada (trimmed) del encoder vision-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, publicada por alphaedge-ai. El modelo reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens para especializarlo en birmano (codigo de idioma `my`), lo que disminuye el numero de parametros un 13,74% (de 1.871.885.426 a 1.614.722.162) y reduce la huella de memoria del repositorio a 6,5 GB.

La poda se realizo con la tecnica de trimming descrita en el blog de Hugging Face, minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del birmano y descartar el resto del vocabulario multilingue original. El resultado es un modelo SigLIP 2 de tipo encoder dual (imagen-texto) pensado para clasificacion zero-shot de imagenes y calculo de similitud texto-imagen, con licencia Apache 2.0.

Es relevante porque demuestra una via practica de adaptacion de encoders multilingues de gran tamano a un unico idioma de bajos recursos, manteniendo la arquitectura y el comportamiento del modelo original con una huella de memoria notablemente menor. El modelo se distribuye en formato `safetensors` y se integra con `sentence-transformers` y con el pipeline `zero-shot-image-classification` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder vision-lenguaje dual, transformer con patch embedding de 16x16 a resolucion 384) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | birmano (`my`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-giant-opt-patch16-384`: un encoder de imagenes con patch embedding de 16x16 a 384 px y un encoder de texto, entrenados de forma conjunta con la funcion de perdida sigmoide de SigLIP. SigLIP 2, presentado en el paper arXiv:2502.14786, introduce mejoras en comprension semantica, localizacion y caracteristicas densas respecto a SigLIP original, y el checkpoint "giant-opt" corresponde a la variante grande optimizada.

Sobre ese checkpoint, alphaedge-ai aplico una poda de vocabulario (trimming) que reduce el tokenizador de 256.000 a 32.768 tokens, un 87,20% menos. La seleccion de tokens se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para el idioma birmano. No se documenta en la informacion disponible si hubo reentrenamiento adicional de los pesos tras la poda, ni datos sobre el numero de tokens de entrenamiento original, composicion del dataset o uso de RLHF/DPO (en un encoder de este tipo no aplica RLHF). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion zero-shot de imagenes: el pipeline `zero-shot-image-classification` permite asignar etiquetas candidatas en birmano a una imagen sin entrenamiento especifico.
- Similitud texto-imagen: mediante `sentence-transformers` se generan embeddings de imagen y de texto y se calcula su similitud coseno.
- Recuperacion multimodal: los embeddings permiten busqueda y recuperacion de imagenes a partir de consultas textuales en birmano.
- Comprension semantica y caracteristicas densas heredadas de SigLIP 2 (localizacion y features densas segun el paper base).
- Soporte multilingue limitado: el vocabulario podado esta orientado al birmano; el rendimiento en otros idiomas puede degradarse.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso ni modo thinking.

## Casos de uso

- Clasificacion automatica de imagenes en birmano: etiquetar fotos de producto, documentos escaneados o imagenes de redes sociales con categorias definidas por el usuario en birmano, usando el pipeline zero-shot sin reentrenamiento.
- Moderacion de contenido visual: filtrar imagenes frente a categorias definidas en birmano (por ejemplo, contenido no apto) aprovechando la clasificacion zero-shot y la reducida huella de memoria del modelo podado.
- Busqueda multimodal en birmano: indexar un catalogo de imagenes con embeddings y permitir consultas en lenguaje natural en birmano para recuperar las imagenes mas similares.
- Organizacion de archivos fotograficos: agrupar y etiquetar grandes colecciones de imagenes con etiquetas en birmano generadas por el propio usuario, sin necesidad de un clasificador entrenado.
- Accesibilidad y descripcion visual: combinar los embeddings del modelo con un generador de texto en birmano para tareas de descripcion o recuperacion asistida de imagenes.
- Analisis de documentos con texto en birmano: emparejar recortes de imagen (sellos, formularios, carteles) con descripciones textuales en birmano para tareas de archivo y catalogacion.
- Prototipado de sistemas de recomendacion visual: usar la similitud texto-imagen para recomendar productos a partir de descripciones en birmano en fases de prototipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo podado "deberia comportarse de forma similar al original" con 32.768 tokens, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene 1.614.722.162 parametros; en precision completa (fp32) serian aproximadamente 6,5 GB de pesos, en fp16/bf16 unos 3,2 GB. La VRAM real depende del tamano de lote y de la resolucion de imagen (384 px).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 en lotes pequenos; A100, H100 o L40S para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 o superiores en fp16; en tarjetas de 8 GB puede requerir lotes pequenos o cuantizacion no documentada.
- Opciones de despliegue: `sentence-transformers`, pipeline `zero-shot-image-classification` de Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo y los pesos son safetensors).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-mya-32768` | 1.614.722.162 | 32.768 | birmano | Apache 2.0 | Version podada del SigLIP 2 giant-opt |
| `google/siglip2-giant-opt-patch16-384` | 1.871.885.426 | 256.000 | multilingue | Apache 2.0 | Modelo base original, mayor huella de memoria |
| Otros SigLIP 2 de menor tamano (por ejemplo variantes base/so400m) | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Alternativas de menor coste computacional |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente a estas alternativas; la unica comparacion documentada es de tamano y vocabulario.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens no frecuentes en birmano; el rendimiento en otros idiomas puede degradarse notablemente, segun advierte la propia model card.
- No se han publicado evaluaciones que confirmen que el rendimiento en birmano iguala al del modelo original; la afirmacion de la model card es una expectativa, no un resultado medido.
- Es un modelo de embeddings y clasificacion, no generativo: no produce texto ni razonamiento, y no debe usarse para tareas de generacion.
- Riesgo de sesgo heredado del dataset de entrenamiento original de SigLIP 2 y del corpus de minado `lbourdois/fineweb-2-trimming`; no se documentan analisis de sesgo.
- Riesgo de alucinacion en el sentido de asignar etiquetas incorrectas en clasificacion zero-shot cuando las etiquetas candidatas no se corresponden con el contenido de la imagen.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes; no se documentan restricciones adicionales.
- El modelo tiene muy pocas descargas (29) y ningun "like" en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad; conviene evaluarlo en el dominio concreto antes de usarlo en produccion.
- No se documentan tipos de cuantizacion ni formatos alternativos a safetensors, lo que limita opciones de despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-mya-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
