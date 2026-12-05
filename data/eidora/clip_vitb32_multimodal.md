# EIDORA/CLIP_ViTB32_Multimodal

## Resumen

EIDORA/CLIP_ViTB32_Multimodal es un paquete de inferencia en formato ONNX que empaqueta los dos codificadores del checkpoint CLIP ViT-B/32 de OpenAI (un transformer de imagen basado en parches y un transformer de texto) y anade una operacion de fusion propia de EIDORA denominada `normalized_mean`. El resultado es un unico vector de 512 dimensiones que representa de forma conjunta un par imagen-texto. El modelo base, `openai/clip-vit-base-patch32`, fue entrenado por OpenAI con supervision contrastiva sobre 400 millones de pares imagen-texto de internet.

La propuesta de valor no es un modelo nuevo, sino un artefacto de despliegue: los pesos se sirven en ONNX (opset 17) con ejecucion declarada sobre CUDA, CoreML y CPU, lo que facilita integrar embeddings multimodales en pipelines de produccion sin depender del stack de PyTorch. La fusion de vectores permite indexar un item por su imagen y su descripcion simultaneamente, algo util en catalogos, busqueda visual y deduplicacion.

Es relevante para desarrolladores que necesitan embeddings multimodales ligeros y portables, pero conviene subrayar que la media normalizada de vectores no garantiza coherencia factual entre imagen y texto: es una representacion agregada, no un verificador. El paquete ocupa 0,6 GB y esta pensado para ser consumido desde la aplicacion EIDORA, no como modelo generativo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32: transformer de imagen basado en parches (patch 32) y transformer de texto |
| Parametros totales | no disponible (el checkpoint CLIP ViT-B/32 ronda los 151 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto; imagen fija a 224 x 224 pixeles |
| Tipos de cuantizacion | no disponible (el paquete se distribuye en ONNX float32) |
| Idiomas soportados | no disponible; el entrenamiento del checkpoint original esta centrado en ingles |
| Licencia | no disponible |
| Formato de pesos | ONNX, opset 17 |

## Arquitectura y entrenamiento

El paquete contiene dos codificadores independientes. El de imagen es un Vision Transformer que divide la entrada en parches de 32 x 32 pixeles, los proyecta y procesa con atencion; la salida se obtiene de la proyeccion del token CLS. El de texto es un transformer que procesa hasta 77 tokens con padding y truncado a la derecha, usando la proyeccion del token de fin de texto. Ambos codificadores proyectan a un espacio compartido de 512 dimensiones, tal como en el CLIP original.

Sobre esa base, EIDORA aplica su operacion `normalized_mean`: normaliza cada vector componente, los promedia y vuelve a normalizar el resultado, con similitud coseno como metrica de comparacion. No se declara ningun afinado adicional sobre datos pareados para este paso de fusion; los pesos provienen del checkpoint `openai/clip-vit-base-patch32` en la revision `b97b0100e55e367c057773c2a614676470b0d575`. El entrenamiento original de CLIP uso supervision contrastiva sobre 400 millones de pares imagen-texto, con un corpus no publicado en su totalidad y centrado en ingles, incluyendo YFCC100M y otros conjuntos de imagenes.

El preprocesado de imagen esta fijado en la model card: redimensionado del lado corto a 224, recorte central de 224 x 224, interpolacion bicubica, conversion a RGB, composicion de transparencia sobre negro y normalizacion con media `[0.48145466, 0.4578275, 0.40821073]` y desviacion `[0.26862954, 0.26130258, 0.27577711]`. Las entradas ONNX son `pixel_values` float32 `[batch, 3, 224, 224]`, `input_ids` int64 `[batch, 77]` y `attention_mask` int64 `[batch, 77]`; las salidas son `embedding` float32 `[batch, 512]` para cada modalidad.

## Capacidades

- Extraccion de embeddings de imagen: un vector de 512 dimensiones por imagen, obtenido del codificador visual.
- Extraccion de embeddings de texto: un vector de 512 dimensiones por descripcion de hasta 77 tokens.
- Embedding multimodal fusionado: un unico vector de 512 dimensiones que combina imagen y texto mediante media normalizada.
- Similitud coseno entre vectores para busqueda, agrupamiento y deduplicacion.
- Procesamiento por lotes: los tensores de entrada admiten dimension de batch.
- Ejecucion en ONNX Runtime con proveedores CUDA, CoreML y CPU declarados.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni tool calling: es un modelo de feature extraction.
- No incluye vision generativa, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; el checkpoint original esta centrado en ingles.

## Casos de uso

- Busqueda visual en catalogos: indexar cada producto por la fusion de su fotografia y su ficha descriptiva, y recuperar por similitud coseno ante una consulta de imagen o de texto. La ventana de 77 tokens obliga a resumir las descripciones.
- Deduplicacion de imagenes con contexto: comparar pares imagen-texto de un mismo conjunto de datos para detectar duplicados que una comparacion puramente visual no captaria, usando el vector fusionado como huella.
- Moderacion y clasificacion de contenido: generar embeddings de pares imagen-descripcion y entrenar un clasificador lineal encima para etiquetar contenido, aprovechando que el paquete ya expone un vector unico por item.
- Enriquecimiento de bases de datos multimodales: calcular embeddings en lote sobre archivos JPEG, PNG, BMP, GIF, TIFF o WebP con su `.txt` asociado y almacenarlos en un indice vectorial para busquedas posteriores.
- Recomendacion por similitud: representar items por imagen y descripcion combinadas y recomendar productos cercanos en el espacio de 512 dimensiones, con la salvedad de que la media no valida la coherencia entre modalidades.
- Despliegue en entornos sin PyTorch: servir el modelo via ONNX Runtime en CPU o CoreML en estaciones de trabajo o dispositivos Apple, o en CUDA en servidores, sin instalar el stack completo de entrenamiento.
- Prototipado rapido de pipelines multimodales: usar la app EIDORA para inspeccionar el recorte y la descripcion antes de fijar un pipeline de produccion, dado que ambos contribuyen al embedding final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete ONNX ocupa 0,6 GB en disco, por lo que la inferencia en float32 requiere del orden de 1 GB o menos de memoria, aunque esta cifra no esta confirmada en la model card.
- GPU recomendadas: no especificadas; los proveedores declarados son CUDA, CoreML y CPU, sin lista de modelos de GPU validados.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (proveedores CUDA, CoreML, CPU); la model card indica que el paquete esta pensado para la aplicacion EIDORA, version minima 0.2.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Formato | Licencia |
|---|---|---|---|---|---|
| EIDORA/CLIP_ViTB32_Multimodal | no disponible | 77 tokens de texto; 224 x 224 de imagen | Imagen + texto fusionados en un vector de 512 | ONNX (opset 17) | no disponible |
| openai/clip-vit-base-patch32 | no disponible | 77 tokens de texto; 224 x 224 de imagen | Imagen y texto por separado | PyTorch (safetensors/bin) | no disponible en la informacion proporcionada |
| SigLIP / otros CLIP | no disponible | no disponible | Imagen + texto | no disponible | no disponible |

La comparativa se limita al checkpoint upstream porque no se dispone de datos verificados de alternativas en la informacion proporcionada. La diferencia clave frente al original es el empaquetado ONNX y la fusion `normalized_mean`; el modelo base es el mismo.

## Limitaciones y advertencias

- La media normalizada de vectores de imagen y texto no establece coherencia factual entre ambos: un embedding fusionado puede parecer similar a otro sin que la descripcion corresponda realmente a la imagen.
- Descripciones ambiguas y sesgos del corpus de entrenamiento (400 millones de pares web, centrado en ingles) afectan a los resultados.
- El texto se trunca a 77 tokens; las descripciones largas pierden informacion sin aviso mas alla del truncado.
- La imagen se recorta en el centro a 224 x 224, lo que puede descartar contenido relevante en los bordes.
- El modelo no genera texto ni responde preguntas: es exclusivamente un extractor de caracteristicas.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; el checkpoint original esta centrado en ingles, por lo que el rendimiento en castellano no esta garantizado.
- El paquete depende de la aplicacion EIDORA (version minima 0.2.0) para el flujo de preparacion de datos y fusion; no es un modelo autonomo fuera de ese ecosistema.
- Los proveedores de ejecucion declarados no implican que todos hayan sido probados en todas las plataformas.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si de falsa equivalencia entre modalidades al interpretar similitudes.

## Enlaces

- Hugging Face: https://huggingface.co/EIDORA/CLIP_ViTB32_Multimodal
- Checkpoint upstream: https://huggingface.co/openai/clip-vit-base-patch32
- Revision fijada del upstream: https://huggingface.co/openai/clip-vit-base-patch32/blob/b97b0100e55e367c057773c2a614676470b0d575/README.md
- Paper de CLIP: https://proceedings.mlr.press/v139/radford21a.html
- arXiv de CLIP: https://arxiv.org/abs/2103.00020
