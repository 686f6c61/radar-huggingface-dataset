# mobilint/DeiT_Small_Patch16_224

## Resumen

DeiT_Small_Patch16_224 es una version cuantizada del modelo de clasificacion de imagenes DeiT-Small (Data-efficient image Transformers) de Facebook AI, distribuida por Mobilint como parte de su catalogo de modelos optimizados para su toolchain y sus aceleradores ARIES-RB. El modelo original, disponible en la libreria timm, emplea una arquitectura Vision Transformer (ViT) con parches de 16x16 sobre imagenes de 224x224 píxeles y fue entrenado con destilacion de un modelo CNN (RegNet) para reducir la dependencia de grandes volumenes de datos etiquetados.

Esta ficha corresponde a la variante publicada por Mobilint en formato MXQv7, un formato propietario de pesos cuantizados para inferencia en hardware ARIES-RB. El repositorio incluye los artefactos de compilacion y los resultados de la comprobacion de release, que reportan una precision top-1 de 0,79844 sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,99 % respecto al modelo base.

El modelo es relevante para desarrolladores que necesiten un clasificador de imagenes ligero y desplegable en hardware de borde o aceleradores especificos, con licencia Apache 2.0 y un tamano de repositorio de 0,4 GB. No obstante, su uso esta fuertemente orientado al ecosistema Mobilint, ya que los pesos se distribuyen en un formato propietario (MXQv7) y no en safetensors o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-Small), patch 16x16, resolucion 224x224 |
| Parametros totales | no disponible (el modelo base DeiT-Small tiene aproximadamente 22 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: single, multi, global4, global8 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (carpeta aries-rb/); el modelo base en timm usa safetensors/PyTorch |
| Tamano del artefacto | 27.137.935 bytes (aproximadamente 27 MB) |
| Modelo base | timm/deit_small_patch16_224.fb_in1k |
| Pipeline | image-classification |
| Libreria | mobilint |

## Arquitectura y entrenamiento

El modelo base DeiT-Small es un Vision Transformer con 12 capas, dimension de embedding de 384 y 6 cabezas de atencion, que divide la imagen de entrada en parches de 16x16 (196 tokens mas el token de clase). DeiT (Data-efficient image Transformers) introduce un mecanismo de destilacion por atencion que permite entrenar transformers de vision con datos y computo reducidos, usando un modelo profesor CNN (en la variante fb_in1k, un RegNet) para guiar el entrenamiento. El modelo original fue entrenado sobre ImageNet-1k y publicado por Facebook AI.

La version de Mobilint no reentrena el modelo, sino que lo cuantiza y compila para su toolchain (hash 2ce0bc8a4676, release 1.5.1). El proceso genera un artefacto MXQv7 de aproximadamente 27 MB con cuatro modos de ejecucion (single, multi, global4, global8) orientados a distintos esquemas de paralelismo o agrupacion en el acelerador ARIES-RB. La evaluacion de release sobre las 50.000 muestras de validacion de ImageNet reporta una precision top-1 de 0,79844, lo que supone una retencion del 99,987 % frente al modelo base, es decir, una degradacion practicamente nula por la cuantizacion.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet (top-1 de 0,79844 sobre el conjunto de validacion).
- Extraccion de caracteristicas visuales mediante el token de clase o los tokens de parche (utilizable como backbone).
- Inferencia optimizada para el hardware ARIES-RB de Mobilint en cuatro modos de ejecucion.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision-lenguaje; es exclusivamente un clasificador visual.
- No dispone de modo de pensamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en 1.000 categorias de ImageNet con una precision top-1 cercana al 80 %, adecuado para tareas de filtrado o categorizacion automatica en pipelines de vision.
- Despliegue en hardware de borde con acelerador ARIES-RB: al estar compilado en MXQv7 y ocupar solo 27 MB, es apto para dispositivos con recursos limitados que integren el acelerador de Mobilint.
- Moderacion de contenido visual: como clasificador generico de imagenes, puede servir de primera etapa para detectar categorias sensibles antes de un modelo mas especifico.
- Extraccion de embeddings para busqueda visual: usando la salida del token de clase como vector de caracteristicas, se puede construir un indice de similitud para recuperacion de imagenes.
- Control de calidad en lineas de produccion: clasificacion de piezas o productos en categorias predefinidas en entornos industriales con hardware embebido.
- Prototipado rapido de sistemas de vision: al ser un modelo pequeno y con licencia Apache 2.0, permite validar pipelines de clasificacion antes de invertir en modelos mayores.
- Benchmark de cuantizacion: util como referencia para evaluar la retencion de precision del toolchain de Mobilint frente al modelo original en timm.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,79844 | ImageNet (50.000 muestras de validacion) | Release check 1.5.1, run 20261205T091500Z-72369819 |
| Retencion top-1 | 99,987 % | ImageNet | Respecto al modelo base |
| Protocolo | imagenet/imagenet-top1@1 | ImageNet val/all-50000 | — |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa aproximadamente 27 MB, por lo que el modelo es muy ligero en memoria.
- GPU recomendadas: el modelo esta compilado para el acelerador ARIES-RB de Mobilint; no se indica compatibilidad con GPU convencionales en la informacion disponible.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del artefacto, pero no se confirma compatibilidad con CUDA ni con GPUs consumer en la documentacion disponible.
- Opciones de despliegue: toolchain de Mobilint con el runtime `mobilint` y modos single, multi, global4 y global8; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| DeiT_Small_Patch16_224 (Mobilint) | no disponible (base ~22 M) | Imagen 224x224 | 0,79844 | Apache 2.0 | MXQv7 |
| timm/deit_small_patch16_224.fb_in1k | ~22 M | Imagen 224x224 | no disponible en la informacion | Apache 2.0 | PyTorch / safetensors |
| Otros clasificadores ViT-Small | no disponible | Imagen 224x224 | no disponible | variable | variable |

La comparativa se limita al modelo base de timm, ya que la informacion proporcionada no incluye datos de otros clasificadores comparables. La diferencia principal entre ambas variantes es el formato de pesos y la optimizacion para hardware ARIES-RB.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre ImageNet-1k, hereda los sesgos de ese conjunto (clases desbalanceadas, sesgos geograficos y culturales en las categorias).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no procesa texto; solo clasifica imagenes de 224x224 en las 1.000 clases de ImageNet. No admite otras resoluciones sin recompilacion o adaptacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato MXQv7 y el runtime asociado son especificos de Mobilint y pueden requerir su toolchain o hardware para funcionar.
- Caveat para produccion: el modelo solo es directamente desplegable en el ecosistema Mobilint (ARIES-RB); para otros entornos conviene usar el modelo base de timm. La documentacion no detalla el proceso de compilacion ni las dependencias exactas del runtime.
- El numero de descargas (10) y likes (0) indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT_Small_Patch16_224
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT_Small_Patch16_224
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face: https://huggingface.co/timm/deit_small_patch16_224.fb_in1k
