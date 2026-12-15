# alphaedge-ai/siglip2-so400m-patch16-512-rus-16384

## Resumen

`siglip2-so400m-patch16-512-rus-16384` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-so400m-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 tokens seleccionados para el idioma ruso, lo que se traduce en una disminucion del 93,60% en el tamano del vocabulario y del 24,29% en el numero total de parametros (de 1.136.555.698 a 860.518.066). El resultado es un checkpoint de 3,4 GB en el repositorio, con pesos en safetensors y licencia Apache 2.0.

La relevancia de esta variante radica en su menor huella de memoria y en su especializacion para ruso, lo que permite desplegar un codificador SigLIP 2 en entornos con recursos mas limitados y en tareas de clasificacion zero-shot de imagenes o similitud texto-imagen en ruso. La contrapartida es que los tokens eliminados degradan el rendimiento en otros idiomas, por lo que no es un modelo multilingue generalista.

El modelo se distribuye integrado en `sentence-transformers` y `transformers`, con pipeline `zero-shot-image-classification`, y esta pensado para inferencia de embeddings de imagen y texto, no para generacion autoregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje basado en transformer, patch size 16, resolucion 512) |
| Parametros totales | 860.518.066 (original: 1.136.555.698) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | ruso (ru) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (original: 256.000) |
| Tamano del repositorio | 3,4 GB |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-so400m-patch16-512`, un codificador conjunto de imagen y texto con parches de 16x16 y resolucion de entrada de 512 pixeles. SigLIP 2 introduce mejoras sobre SigLIP en comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786. No se trata de un modelo generativo, sino de un modelo de embeddings que produce representaciones alineadas de imagenes y textos.

El proceso de poda (trimming) se aplico sobre el vocabulario del tokenizador: se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar los tokens mas relevantes en ruso, y se conservaron 16.384 tokens. Esto reduce el tamano de la matriz de embeddings y, por tanto, el numero de parametros y la huella de memoria. La model card no documenta un reentrenamiento completo tras la poda ni detalla el numero de tokens de entrenamiento original de SigLIP 2, por lo que esos datos se consideran no disponibles.

## Capacidades

- Clasificacion zero-shot de imagenes: permite asignar etiquetas candidatas en ruso a una imagen sin entrenamiento adicional.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `SentenceTransformer.encode` y `similarity`.
- Recuperacion multimodal: busqueda de imagenes por descripcion textual en ruso y viceversa.
- Representaciones densas de imagen: util para tareas de vision por computador que requieran embeddings (clustering, deduplicacion, retrieval).
- Soporte en `transformers` mediante el pipeline `zero-shot-image-classification`.
- Soporte en `sentence-transformers` para calculo de embeddings y similitudes.
- Capacidad multilingue limitada al ruso: los tokens de otros idiomas fueron eliminados del vocabulario.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso, al no ser un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en ruso: el modelo permite etiquetar imagenes con categorias definidas en ruso sin necesidad de entrenar un clasificador especifico, usando el pipeline `zero-shot-image-classification`.
- Moderacion de contenido visual: se pueden definir etiquetas candidatas en ruso (por ejemplo, categorias de contenido sensible) y usar el modelo para puntuar imagenes y filtrar las que superen un umbral de similitud.
- Busqueda multimodal en catalogo: en un e-commerce o archivo digital en ruso, el modelo genera embeddings de imagenes y de descripciones textuales para permitir busqueda por texto sobre un corpus de imagenes.
- Organizacion y deduplicacion de archivos de imagen: los embeddings de imagen permiten agrupar imagenes visualmente similares y detectar duplicados en repositorios grandes.
- Sistemas de recomendacion visual: combinando embeddings de imagen con embeddings de texto en ruso, se pueden construir recomendaciones basadas en descripciones o en similitud visual.
- Anotacion asistida de datasets: el modelo puede preetiquetar imagenes con categorias en ruso para acelerar la creacion de datasets etiquetados, que luego se revisan manualmente.
- Despliegue en entornos con memoria limitada: al reducir el checkpoint a 860 millones de parametros y 3,4 GB, es viable en infraestructura con GPU de gama media, algo que el modelo original de 1.136 millones de parametros y mayor vocabulario hace con mas dificultad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia, un checkpoint de 860 millones de parametros en safetensors ocupa aproximadamente 3,4 GB en precision de 32 bits; en fp16/bf16 se situa en torno a 1,7 GB de pesos, a lo que hay que sumar memoria para activaciones y el codificador de imagen.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo, es razonable esperar que quepa en GPU consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores), aunque no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: previsiblemente si, en funcion de la precision y del tamano de lote, pero no hay confirmacion en la model card.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos generativos y no aplican directamente a este codificador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-rus-16384 | 860.518.066 | 16.384 | ruso | apache-2.0 | no aplica (embeddings) | Version podada para ruso |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingue | no disponible en esta ficha | no aplica (embeddings) | Modelo base original |
| SigLIP 2 (familia) | no disponible | no disponible | multilingue | no disponible | no aplica (embeddings) | Familia de codificadores vision-lenguaje |

La comparativa se limita al modelo base y a la familia SigLIP 2, ya que no se han proporcionado datos de otros modelos equivalentes en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en ruso: los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el rendimiento en idiomas distintos del ruso puede degradarse significativamente.
- Al ser un modelo de embeddings y no generativo, no produce texto ni responde a instrucciones; no debe usarse para tareas de generacion, razonamiento o agentes.
- La model card advierte de que el modelo podado "deberia comportarse de forma similar al original" con 16.384 tokens, pero no aporta evaluaciones que lo respalden; el rendimiento real tras la poda no esta verificado en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en zero-shot cuando las etiquetas candidatas son ambiguas o poco representativas.
- Sesgos: no se documentan sesgos especificos en la model card; al derivar de SigLIP 2, hereda los sesgos del modelo base, no detallados aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia en produccion.
- El proceso de minado uso 200.000 textos de `lbourdois/fineweb-2-trimming`; la cobertura del vocabulario resultante depende de la representatividad de ese corpus para el dominio de aplicacion.
- No hay datos publicados de latencia, throughput ni benchmarks, lo que dificulta estimar el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-rus-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
