# MarBad/metaclip-2-worldwide-s16-384-eng-18158-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-s16-384-eng-18158-flickr30k-train es una variante del modelo de vision-lenguaje MetaCLIP 2 de Meta (facebook/metaclip-2-worldwide-s16-384), en la que se ha aplicado una tecnica de poda de vocabulario (vocabulary trimming) sobre el tokenizador de texto. En concreto, el vocabulario original se ha reducido a 18.158 tokens, seleccionados como aquellos que aparecen en el conjunto de datos flickr30k-train, manteniendo intacto el resto del modelo respecto a la version base.

El modelo resultante conserva la arquitectura y los pesos del codificador de texto y del codificador de imagen de MetaCLIP 2 (variante worldwide, patch 16, resolucion 384), pero con una matriz de embeddings de texto mas pequena. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, lo que permite un ahorro de memoria y un calculo mas rapido en el codificador de texto sin perdida de fidelidad para ese subconjunto de vocabulario.

Se trata de un artefacto de investigacion publicado por un autor individual (MarBad), sin descargas ni likes en el momento de la consulta, orientado a experimentos de eficiencia en recuperacion multimodal y no a un uso general en produccion. La licencia no esta declarada en la informacion disponible, lo que limita su adopcion comercial sin aclaracion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (codificador de imagen ViT + codificador de texto transformer), base MetaCLIP 2 worldwide, patch 16, resolucion 384 |
| Parametros totales | 50.403.456 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo CLIP, no generativo; longitud de secuencia de texto limitada por el tokenizador, valor no declarado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran variantes GGUF u otras) |
| Idiomas soportados | no disponible (la variante se etiqueta como "eng" y el vocabulario se selecciona sobre flickr30k-train, en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2: un codificador de imagen tipo Vision Transformer con patch de 16x16 y resolucion de entrada de 384x384, acoplado a un codificador de texto transformer mediante un objetivo de contraste imagen-texto. La unica modificacion respecto a facebook/metaclip-2-worldwide-s16-384 es la reduccion del vocabulario del tokenizador de texto a 18.158 tokens, seleccionados por su presencia en el split de entrenamiento de flickr30k. No se ha reentrenado el modelo: los pesos del codificador de imagen y del codificador de texto (salvo la matriz de embeddings de tokens recortada) son identicos a los de la base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que la model card solo documenta el proceso de poda de vocabulario. La innovacion tecnica destacable es precisamente esa poda: al eliminar tokens no utilizados en el corpus objetivo, se reduce el tamano de la matriz de embeddings y se acelera el calculo del codificador de texto, manteniendo equivalencia exacta de embeddings para textos cubiertos por el vocabulario reducido.

## Capacidades

- Representacion conjunta de imagenes y texto en un espacio compartido (embeddings multimodales).
- Busqueda y recuperacion imagen-texto (text-to-image e image-to-text) mediante similitud coseno.
- Clasificacion zero-shot de imagenes usando prompts textuales.
- Calculo de similitud semantica entre pares imagen-texto.
- Vocabulario de texto reducido a 18.158 tokens orientado a textos en ingles cubiertos por flickr30k-train.
- No es un modelo generativo: no produce texto ni imagenes.
- No se declara soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; la variante esta orientada a ingles.

## Casos de uso

- Recuperacion imagen-texto en ingles sobre dominios similares a flickr30k: el modelo puede indexar un corpus de imagenes y consultas textuales en ingles y devolver los resultados mas similares mediante embeddings, aprovechando el vocabulario reducido para acelerar la codificacion de texto.
- Filtrado y deduplicacion de datasets multimodales: comparar pares imagen-texto por similitud para descartar pares mal alineados antes del entrenamiento de otros modelos.
- Clasificacion zero-shot de imagenes en ingles: definir categorias mediante prompts textuales y asignar la clase mas probable segun la similitud de embeddings.
- Experimentos de eficiencia en investigacion: servir como referencia para medir el ahorro de memoria y latencia del codificador de texto frente a la base completa, manteniendo equivalencia de embeddings para textos cubiertos.
- Prototipado de motores de busqueda visual en ingles: integrar el modelo en un pipeline de indexacion y consulta para validar la viabilidad de un buscador de imagenes antes de escalar a un modelo mayor.
- Evaluacion de la degradacion por poda de vocabulario: comparar los embeddings de este modelo con los de la base para textos fuera del vocabulario reducido y cuantificar el impacto en tareas de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 50,4 millones de parametros; en fp32 ocupa aproximadamente 0,2 GB y en fp16 alrededor de 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. El cuello de botella sera el procesamiento de imagenes a 384x384, no el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para cargas pequenas.
- Opciones de despliegue: al ser pesos safetensors de un modelo CLIP, puede cargarse con la libreria transformers (AutoModel) o con open_clip si la arquitectura es compatible; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-18158-flickr30k-train | 50,4 M | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-s16-384 (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos CLIP de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La poda de vocabulario puede degradar la calidad de los embeddings para textos que contengan tokens eliminados; la equivalencia exacta solo esta garantizada para textos completamente cubiertos por el vocabulario reducido.
- El vocabulario esta sesgado hacia el corpus flickr30k-train, por lo que puede tener un rendimiento deficiente en dominios, jergas o idiomas distintos del ingles.
- No se declara licencia, lo que impide asumir permisos de uso comercial sin aclaracion del autor.
- Modelo publicado por un autor individual, sin descargas ni validacion de la comunidad; no se han publicado evaluaciones independientes.
- Riesgo de alucinacion no aplica en sentido generativo (no produce texto), pero si puede producir recuperaciones irrelevantes por similitud coseno en dominios fuera de distribucion.
- No es un modelo generativo: no debe esperarse generacion de texto, imagenes ni soporte de agentes o tool calling.
- La fecha de creacion indicada (2026-12-08) resulta anomala y conviene verificarla antes de citar el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-18158-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-s16-384
