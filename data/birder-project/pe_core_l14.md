# birder-project/pe_core_l14

## Resumen

`pe_core_l14` es una conversion al formato Birder CLIP del modelo Perception Encoder (PE-Core-L14-336) de Meta, publicado por el proyecto birder-project en Hugging Face. Se trata de un codificador dual imagen-texto de tipo CLIP con 671,1 millones de parametros, pensado para clasificacion de imagenes zero-shot y recuperacion imagen-texto, no para generacion de texto.

El modelo deriva de `facebook/PE-Core-L14-336` y emplea un Vision Transformer L/14 con Rotary Position Embeddings (RoPEi) a una resolucion de entrada de 336 x 336 pixeles, con un codificador de texto de contexto maximo de 32 tokens y embeddings de 1024 dimensiones. La relevancia practica para desarrolladores reside en que expone el modelo original de Meta a traves de la libreria `birder-clip`, lo que permite cargarlo, preprocesar imagenes y calcular similitudes coseno con unas pocas lineas de codigo PyTorch.

El repo ocupa 2,7 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial e integracion en pipelines de vision por computador. Su interes principal es sustituir CLIP clasicos en tareas de clasificacion abierta y busqueda semantica de imagenes, aprovechando las mejoras de Perception Encoder en calidad de embeddings visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual encoder (Vision Transformer L/14 con RoPEi + codificador de texto) |
| Parametros totales | 671,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens en texto; imagen de entrada de 336 x 336 pixeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 2,7 GB en PyTorch, libreria birder-clip) |
| Dimension del embedding | 1024 |
| Modelo base | facebook/PE-Core-L14-336 |
| Libreria | birder-clip |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo es un codificador dual de imagenes y texto al estilo CLIP. La rama visual es un Vision Transformer de tamano L/14 entrenado a 336 x 336 pixeles, con Rotary Position Embedding (RoPEi) aplicado al ViT, la innovacion descrita en el articulo de Heo et al. (arXiv:2403.13298). La rama textual produce embeddings de 1024 dimensiones y admite prompts de hasta 32 tokens. Esta es una conversion de pesos del modelo original `facebook/PE-Core-L14-336` al formato de la libreria `birder-clip`, sin reentrenamiento adicional documentado.

El modelo original proviene del trabajo Perception Encoder de Bolya et al. (arXiv:2504.13181), cuyo modo de entrenamiento detallado (composicion del dataset, numero de tokens, uso de RLHF/DPO u objetivos contrastivos) no se describe en la informacion disponible. Tampoco se detalla si la conversion ha congelado o modificado capas respecto al checkpoint original. Los articulos citados (ViT, RoPE para vision y Perception Encoder) constituyen la base tecnica de referencia.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de un embedding visual con embeddings de prompts textuales ("a photo of a {class_name}").
- Recuperacion imagen-texto y texto-imagen mediante similitud coseno entre embeddings normalizados de 1024 dimensiones.
- Generacion de embeddings visuales y textuales independientes (`encode_image` y `encode_text`) reutilizables para indexacion y busqueda vectorial.
- Clasificacion abierta sin reentrenamiento: el conjunto de clases se define en tiempo de inferencia a partir de textos candidatos.
- Soporte de normalizacion L2 integrada en las funciones de codificacion (`normalize=True`).
- Preprocesamiento incluido en la libreria: transformacion de inferencia y estadisticas RGB propagadas desde la configuracion del modelo (`model_info.rgb_stats`).
- Capacidades de razonamiento, generacion de texto, codigo, matematicas, tool calling, agentes y procesamiento de audio: no disponibles (no es un modelo generativo).

## Casos de uso

- Clasificacion de imagenes en dominios especificos con etiquetas definidas en runtime: por ejemplo, catalogo de flora o fauna donde las clases cambian por proyecto; basta con construir los prompts "a photo of a {clase}" y obtener probabilidades via softmax sobre similitudes coseno.
- Moderacion y filtrado de contenido visual: comparar imagenes contra listas de категорий textuales para detectar tematicas no deseadas sin entrenar un clasificador ad hoc.
- Busqueda semantica en repositorios de imagenes: indexar embeddings de 1024 dimensiones generados con `encode_image` y consultar con descripciones en texto mediante `encode_text`, usando similitud coseno en una base vectorial.
- Etiquetado automatico de activos digitales (fotografia, stock, archivos de producto): generar descripciones candidatas y asignar la de mayor probabilidad como etiqueta o metadato.
- Organizacion de colecciones cientificas o de herbario: clasificar especimenes fotografiados contra taxonomias textuales; el modelo base PE-Core procede de Meta y se utilizo en investigacion sobre embeddings visuales.
- Recuperacion de imagen por texto en aplicaciones de comercio electronico: consultas como "zapatilla deportiva azul" recuperadas frente a fotos de producto mediante recuperacion texto-imagen.
- Clustering y deduplicacion visual: agrupar imagenes cercanas en el espacio de embeddings de 1024 dimensiones para detectar duplicados o construir clusters tematicos sin etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas (por ejemplo, ImageNet zero-shot, COCO retrieval o MMLU), y la busqueda web no ha proporcionado datos complementarios. Para evaluar rendimiento habria que consultar el articulo de Perception Encoder (arXiv:2504.13181) y la model card de `facebook/PE-Core-L14-336`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia orientativa, 671,1 M de parametros implican aproximadamente 2,7 GB en precision FP32 (coincide con el tamano del repo de 2,7 GB) y en torno a 1,4 GB en FP16/BF16, mas overhead de activaciones y lotes de imagenes.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo es apto para GPUs de consumo con al menos 4-8 GB de VRAM en FP16, aunque este dato no esta confirmado en la informacion disponible.
- Cabeza en consumer GPU: previsiblemente si (RTX 3060/4060 o superiores) por el tamano de 671 M de parametros, aunque la compatibilidad exacta no esta documentada.
- Opciones de despliegue: la model card documenta el uso con la libreria `birder-clip` sobre PyTorch. No se menciona soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `pe_core_l14` (birder-project) | 671,1 M | Texto 32 tokens; imagen 336 x 336 | Apache 2.0 | Hugging Face, libreria birder-clip | Conversion del PE-Core de Meta |
| `facebook/PE-Core-L14-336` | 671,1 M (mismo modelo) | Texto 32 tokens; imagen 336 x 336 | No disponible en la info | Hugging Face, repo facebookresearch/perception_models | Modelo original de Meta |
| CLIP ViT-L/14 (OpenAI) | no disponible en la info | no disponible en la info | no disponible en la info | no disponible en la info | Alternativa clasica de codificador dual; datos no verificados |

La comparativa se limita al modelo base del que deriva esta conversion, dado que no se han encontrado datos verificables de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Los modelos de vision-lenguaje suelen heredar sesgos de sus datasets de entrenamiento, pero no se aporta informacion especifica.
- Riesgo de alucinacion: el modelo no genera texto; sus errores se manifiestan como clasificaciones o recuperaciones incorrectas, especialmente con prompts ambiguos o clases muy cercanas semanticamente.
- Limitacion de contexto: el codificador de texto admite como maximo 32 tokens, lo que restringe descripciones largas o clasificaciones con etiquetas extensas.
- Resolucion fija de 336 x 336 en la rama visual, segun la especificacion del modelo base.
- Idiomas soportados: no disponible. El vocabulario multilingue del codificador de texto no esta documentado, por lo que no se garantiza buen rendimiento en textos en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo original deriva de PE-Core de Meta; conviene verificar la licencia del modelo base antes de uso productivo.
- Cuantizacion y despliegue: no se documentan formatos GGUF/ONNX ni esquemas de cuantizacion, lo que limita el despliegue fuera de PyTorch/birder-clip sin trabajo adicional.
- Conversion no validada: la model card no reporta resultados que confirmen que la conversion a birder-clip reproduce el rendimiento del modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/birder-project/pe_core_l14
- Modelo base: https://huggingface.co/facebook/PE-Core-L14-336
- Repositorio Perception Models: https://github.com/facebookresearch/perception_models
- Paper Perception Encoder: https://arxiv.org/abs/2504.13181
- Paper Rotary Position Embedding for Vision Transformer: https://arxiv.org/abs/2403.13298
- Paper An Image is Worth 16x16 Words: https://arxiv.org/abs/2010.11929
- Busqueda web: no se han obtenido enlaces adicionales relevantes.
