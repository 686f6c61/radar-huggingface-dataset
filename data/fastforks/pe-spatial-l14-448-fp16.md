# fastforks/pe-spatial-l14-448-fp16

## Resumen

`fastforks/pe-spatial-l14-448-fp16` es una conversion a float16 de los pesos del modelo `timm/vit_pe_spatial_large_patch14_448.fb`, un Vision Transformer (ViT) de tipo Perception Encoder (PE) con parche de 14x14 y resolucion de entrada de 448x448, publicado originalmente por Meta (FAIR) y re-alojado en Hugging Face por el proyecto timm. No se trata de un modelo nuevo ni de un reentrenamiento: es exactamente el mismo conjunto de parametros del checkpoint original, con parte de los tensores convertidos de float32 a float16 para reducir el tamano del repositorio a la mitad (610,7 MB frente a 1215,9 MB).

El modelo es un extractor de caracteristicas visuales (pipeline `features`), no un modelo generativo. Se usa como backbone para tareas de vision por computador: clasificacion de imagenes, retrieval, segmentacion con cabezas adicionales, deteccion o como encoder visual en arquitecturas multimodales. Su relevancia practica reside en que el Perception Encoder es un backbone fuerte y abierto, y esta version fp16 facilita su despliegue en GPUs con menor VRAM y en pipelines de inferencia que ya operan en precision media.

La publicacion corre a cargo de `fastforks`, un proyecto de conversion de pesos (no afiliado a los autores originales) cuya herramienta aplica redondeo determinista de float32 a float16 manteniendo en float32 aquellos tensores sensibles (estadisticas de normalizacion, embeddings de posicion y de tokens, tensores 0-d/1-d y matrices cuyo error relativo superaria 1e-3). El resultado es un safetensors cargable directamente con `load_state_dict` o mediante el runner de fastforks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo Perception Encoder, patch 14, resolucion 448 |
| Parametros totales | no disponible (repo de 610,7 MB en fp16; el original fp32 ocupa 1215,9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | float16 (97 de 293 tensores flotantes en fp16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas nativas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`pe-spatial-l14-448-fp16.safetensors`, 610.700.584 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer estandar del linaje Perception Encoder de Meta, con patch embedding de 14x14 y entrada de 448x448 pixeles, lo que produce una rejilla de 32x32 parches (1024 tokens visuales) antes de las capas del transformer. El checkpoint original es `timm/vit_pe_spatial_large_patch14_448.fb`, es decir, la variante "large" (L) del Perception Encoder con atencion espacial, distribuida por timm con pesos en float32.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de alineacion (RLHF/DPO no aplican a un encoder visual; podria haber habido entrenamiento contrastivo o destilacion, pero no se documenta). La unica innovacion tecnica documentada es la propia conversion: redondeo determinista float32 -> float16 con preservacion selectiva de tensores criticos en float32, verificada contra la salida de referencia del modelo original. Segun la model card, la salida `last_hidden_state` de esta version es byte-identica a la del original al cargarse en float16 en CUDA, con errores medios/maximos de 0,002557/0,009294 en modo portable y 0,00665/0,02628 en modo kernels, dentro de los limites del test golden.

## Capacidades

- Extraccion de caracteristicas visuales (`features`): genera embeddings de imagen de alta dimension a partir de entradas de 448x448.
- Vision por computador de proposito general: sirve como backbone para clasificacion, retrieval imagen-imagen o imagen-texto (con cabeza adecuada), segmentacion y deteccion.
- No genera texto, codigo ni matematicas: no es un modelo de lenguaje.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades multilingues ni de audio.
- Capacidad especial: al ser un encoder puro, puede integrarse como torre visual en sistemas multimodales o en pipelines de indexacion vectorial.
- Compatibilidad: cargable con `load_state_dict` en PyTorch (los tensores fp16 se castean al dtype del modelo) o mediante el runner de fastforks.

## Casos de uso

- Indexacion y busqueda visual: usar los embeddings de `last_hidden_state` para construir un indice vectorial (FAISS, Qdrant) y recuperar imagenes similares; el modelo es adecuado porque produce representaciones densas de 448x448 sin necesidad de texto.
- Clasificacion de imagenes con cabeza lineal: congelar el backbone y entrenar una capa de clasificacion encima; util para catalogos, control de calidad industrial o moderacion de contenido visual.
- Deteccion y segmentacion con cabezas adicionales: emplear el encoder como tronco en arquitecturas tipo DETR o Mask2Former; la resolucion 448 y el patch 14 ofrecen un buen compromiso entre detalle y coste computacional.
- Torre visual en sistemas multimodal: integrar el checkpoint como encoder de imagen en un pipeline VLM propio, aprovechando que la version fp16 reduce a la mitad la VRAM del backbone.
- Prototipado en GPU de consumo: al caber en 610,7 MB, permite iterar en tarjetas como RTX 3060/4060/5060 Ti sin cuantizacion adicional; la model card verifica su funcionamiento en una RTX 5060 Ti.
- Extraccion de features para clustering y deduplicacion de imagenes: generar embeddings por lotes y agrupar con k-means o HDBSCAN para limpiar datasets o detectar duplicados.
- Pipeline de anotacion asistida: precalcular embeddings para sugerir etiquetas o vecinos cercanos a anotadores humanos en herramientas de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (ImageNet, COCO, etc.) en la informacion disponible. La model card solo documenta la verificacion numerica de la conversion:

| Modo | Error medio / maximo de `last_hidden_state` (este archivo) | Error medio / maximo (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,002557 / 0,009294 (limite 0,0039 / 0,014) | 0,002557 / 0,009294 (limite 0,0039 / 0,014) | identica | PASS |
| kernels | 0,00665 / 0,02628 (limite 0,01 / 0,04) | 0,00665 / 0,02628 (limite 0,01 / 0,04) | identica | PASS |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB solo para los pesos en fp16; con activaciones para lotes pequenos en 448x448, el consumo realista se situa en el rango de 1-3 GB segun tamano de lote y backend.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 4 GB de VRAM; verificado en NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPUs de consumo: si, practicamente en cualquier GPU moderna (RTX 3060 en adelante, e incluso modelos con 4 GB).
- Opciones de despliegue: PyTorch con `load_state_dict`, runner de fastforks (modos portable y kernels), y exportacion a formatos de inferencia habituales (ONNX, TensorRT) aunque no se documentan en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/pe-spatial-l14-448-fp16 | no disponible (repo 610,7 MB fp16) | imagen 448x448 | Apache-2.0 | Hugging Face |
| timm/vit_pe_spatial_large_patch14_448.fb (original) | mismo modelo en fp32 | imagen 448x448 | Apache-2.0 | Hugging Face |
| Otros ViT large de timm (p. ej. vit_large_patch14_*) | no disponible en esta busqueda | imagen variable | Apache-2.0 (segun checkpoint) | Hugging Face |

La comparativa con alternativas de la misma categoria (DINOv2, CLIP ViT-L, SigLIP) no puede completarse con datos de la informacion proporcionada; se indica "no disponible" para sus cifras concretas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; cualquier uso conversacional es inadecuado.
- La conversion fp16 introduce un error numerico pequeno pero no nulo (hasta 0,02628 maximo en modo kernels); para aplicaciones que exijan precision float32 estricta, usar el checkpoint original.
- No se documentan sesgos del modelo en la informacion disponible; al ser un encoder visual entrenado con datos no especificados, puede heredar sesgos de representacion de su dataset original.
- Riesgo de alucinacion no aplica en sentido estricto (no genera lenguaje), pero los embeddings pueden producir recuperaciones erroneas en dominios fuera de distribucion.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversion es de los mantenedores de fastforks.
- `fastforks` no esta afiliado a los autores del modelo original; la trazabilidad del checkpoint depende de la cadena timm -> fastforks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- Fecha de creacion indicada como 2026-12-07, posterior a la mayoria de checkpoints de referencia; conviene verificar la integridad del SHA-256 antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/pe-spatial-l14-448-fp16
- Modelo base en timm: https://huggingface.co/timm/vit_pe_spatial_large_patch14_448.fb/tree/ac6f424680a305470340dac75a0a9b4c47ee030f
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` en el repositorio fastforks (commit `cb2a142b8`)
- Referencia de licencia citada en la model card: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb
