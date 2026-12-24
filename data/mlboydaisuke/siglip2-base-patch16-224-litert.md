# mlboydaisuke/SigLIP2-base-patch16-224-LiteRT

## Resumen

SigLIP 2-base-patch16-224-LiteRT es la conversion al formato LiteRT (`.tflite`) del torre de vision de SigLIP 2 ViT-B/16 a resolucion 224, publicado por el usuario mlboydaisuke a partir del checkpoint de `timm/vit_base_patch16_siglip_224.v2_webli`, que reproduce la torre de imagen de `ViT-B-16-SigLIP2` de Google. Se trata de un codificador de imagenes de 93 millones de parametros que convierte una imagen RGB de 224x224 en un embedding L2-normalizado de 768 dimensiones en una sola pasada.

Su relevancia reside en la ejecucion completamente en dispositivo: el grafo FP16 de 185 MB se ejecuta íntegramente en la GPU a traves de LiteRT `CompiledModel` (acelerador ML Drift), sin fallback a CPU ni operadores Flex, con una correlacion de salida frente a PyTorch de aproximadamente 1,0 verificada en una GPU Pixel 8a (Mali-G615). Esto lo hace apto para busqueda visual, clasificacion zero-shot y recuperacion de imagenes en Android sin depender de la nube.

La model card documenta ademas tres reescrituras del grafo necesarias para que la residencia total en GPU produjese resultados correctos (atencion manual 4-D, atencion de pooling como multiplicacion-broadcast con reduce-sum y LayerNorm a prueba de desbordamiento en fp16), un detalle tecnico poco habitual y de interes para quien convierta ViT a LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Vision Transformer, parche 16x16, 224x224, tower de imagen de SigLIP 2) |
| Parametros totales | 93 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; entrada fija 224x224, salida de 768 dimensiones) |
| Tipos de cuantizacion | FP16 (unico artefacto publicado: `siglip2_base_224_fp16.tflite`, 185 MB) |
| Idiomas soportados | no disponible (la torre de imagen no procesa texto; los prompts de texto los genera la torre de texto SigLIP 2 en `open_clip`) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (`.tflite`) para LiteRT; el checkpoint original esta en `timm` |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estandar ViT-B/16: 12 bloques de atencion con 768 dimensiones de modelo, parches de 16x16 sobre entradas de 224x224 y una cabeza de pooling por atencion que agrega los tokens en un unico vector de 768 dimensiones, devuelto ya L2-normalizado. La entrada esperada es `[1, 3, 224, 224]` en float32, formato NCHW, RGB normalizado a `[-1, 1]` mediante `(pixel/255 - 0.5) / 0.5`, normalizacion que aplica el llamador. La salida es `[1, 768]` float32.

SigLIP 2 fue preentrenado por Google sobre el dataset WebLI (miles de millones de pares imagen-texto de la web, multilingues) con objetivo contrastivo sigmoide. Esta publicacion no ha realizado ningun entrenamiento nuevo: es un cambio de formato exacto en pesos desde el checkpoint de `timm`, generado con `litert-torch` / `ai-edge-torch`. Para que el grafo quedase al 100 % en el delegado GPU (809 de 809 nodos reemplazados por `LITERT_CL`) fue necesario reescribir tres partes del modelo: descomponer el `qkv` fusionado en atencion manual 4-D, expresar la atencion de pooling con consulta constante como producto broadcast seguido de softmax y reduce-sum, y escalar la varianza del LayerNorm por 1/32 antes de elevarla al cuadrado para evitar desbordamientos en fp16 (el limite de 65504), que en ViTs profundos corrompian la normalizacion porque el delegado calcula la reduccion en fp16 incluso en grafos fp32.

## Capacidades

- Extraccion de embeddings de imagen de 768 dimensiones, L2-normalizados, en una sola inferencia.
- Clasificacion zero-shot combinando el embedding de imagen con embeddings de etiquetas de texto precalculados con la torre de texto SigLIP 2 (`open_clip` `ViT-B-16-SigLIP2`, prompt `"This is a photo of {label}."`) y calculando el producto escalar en dispositivo.
- Recuperacion de imagenes y similitud visual (busqueda por similitud coseno).
- Agrupamiento semantico y deduplicacion de imagenes.
- Ejecucion completa en GPU mediante LiteRT `CompiledModel` en Android, sin fallback a CPU ni operadores Flex.
- No soporta generacion de texto, tool calling, agentes ni procesamiento de audio; la contraparte de texto debe ejecutarse con otro modelo del ecosistema SigLIP 2.

## Casos de uso

- Busqueda visual en galerias locales de Android: se indexan las fotos del usuario extrayendo un embedding de 768 dimensiones por imagen y se ordenan por similitud coseno frente al embedding de una imagen de consulta, sin enviar imagenes a la nube.
- Clasificacion zero-shot en dispositivo: precalcular los embeddings de texto de las categorias con la torre de texto y, en el telefono, aplicar un producto escalar para etiquetar la imagen; adecuado para filtrado de contenidos o moderacion local sin modelo de clasificacion supervisado.
- Deteccion de duplicados y fotos casi identicas: la similitud coseno entre embeddings permite agrupar rapidamente copias, miniaturas y capturas repetidas en aplicaciones de gestion de galerias.
- Moderacion y enrutado previo en pipelines de vision: el embedding puede alimentar un clasificador ligero en servidor o en cliente para decidir si una imagen requiere un modelo mayor (VLM) o puede procesarse con reglas.
- Anotacion automatica y agenda de etiquetas en aplicaciones de fotografia: generacion de etiquetas y clusters por tema usando las etiquetas de texto como prototipos.
- Prototipado de modelos de vision en dispositivos con Mali-G615 o similares: util para evaluar latencia real de ViT-B/16 en GPU movil antes de decidir si compilar una app con LiteRT.
- Extraccion por lotes en servidores con CPU/GPU de bajo coste para indexar catalogos de imagenes en formatos TFLite, aprovechando que el modelo es ligero (93 M) y el grafo es unico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificacion cualitativa del funcionamiento en dispositivo: correlacion entre la salida de la GPU del Pixel 8a y PyTorch aproximadamente 1,0, residencia total en GPU (809 de 809 nodos) y ausencia de operadores prohibidos. No se incluyen metricas de accuracy en ImageNet zero-shot, retrieval ni tiempos de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria: el artefacto FP16 ocupa 185 MB en disco y requiere el equivalente en memoria durante la ejecucion; el formato de entrada son 1 x 3 x 224 x 224 floats (aproximadamente 602 KB).
- GPU recomendadas: cualquier GPUs con soporte del delegado GPU de LiteRT; validado en Mali-G615 (Pixel 8a). No hay datos publicados para Adreno, A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: la GPU integrada de un smartphone resuelve el modelo a FP16 con residencia total, por lo que un dispositivo movil de gama media-alta es suficiente; no se aportan numeros de latencia.
- Despliegue: LiteRT `CompiledModel` con `Accelerator.GPU` (API Android via Kotlin, ver ejemplo de la model card), o `ai-edge-torch`/`litert` para otros entornos de Google. No se publican artefactos GGUF, safetensors ni compatibilidad con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de texto, no aplicables a este encoder de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SigLIP 2-base-patch16-224-LiteRT (esta ficha) | 93 M | 224x224, embedding 768-d | TFLite FP16 | Apache-2.0 | Hugging Face (`mlboydaisuke`) |
| `timm/vit_base_patch16_siglip_224.v2_webli` | 93 M | 224x224, embedding 768-d | `timm` (PyTorch) | Apache-2.0 | Hugging Face (`timm`) |
| `google/siglip2-base-patch16-224` | no disponible en la informacion | 224x224 | PyTorch / safetensors | Apache-2.0 | Hugging Face (`google`) |
| CLIP ViT-B/16 original | no disponible en la informacion | 224x224 | PyTorch | MIT (segun publicacion original, no verificado en la informacion disponible) | Hugging Face / `open_clip` |

Diferencias clave: la version LiteRT es un cambio de formato del checkpoint de `timm` con los mismos pesos, orientado a inferencia en dispositivo con aceleracion GPU; el checkpoint de `timm` y las versiones de Google estan orientados a inferencia en servidor con PyTorch. No hay datos de accuracy en la informacion disponible para comparar rendimiento numerico.

## Limitaciones y advertencias

- Riesgo de sesgos heredados del preentrenamiento sobre WebLI, un dataset de imagenes rastreadas de la web con distribucion desigual por idioma, cultura y demografia; no se han publicado evaluaciones de sesgo de esta conversion.
- La salida depende de la calidad y de la calibracion de la torre de texto empleada para zero-shot; los prompts de la model card (`"This is a photo of {label}."`) son un punto de partida, no una recomendacion validada.
- Posible presencia de PII en el entrenamiento original (personas, caras, texto en imagenes); la conversion no anade PII, pero tampoco la filtra. Se recomienda filtrado propio de contenido y PII en produccion.
- La normalizacion de entrada es responsabilidad del llamador: cualquier desviacion en el rango `[-1, 1]`, en el orden de canales (RGB) o en el layout (NCHW) degrada los embeddings sin aviso.
- El delegado GPU de LiteRT calcula las reducciones de LayerNorm en fp16 aunque el grafo sea fp32; con este modelo se corrigio escalando por 1/32, pero otros ViT pueden sufrir el mismo problema. La residencia total en GPU no implica resultado correcto, como demuestra la model card.
- No hay soporte de texto en este artefacto: cualquier flujo zero-shot requiere una segunda torre de texto y su alineacion de espacio de embeddings con la version `ViT-B-16-SigLIP2`.
- Licencia Apache-2.0 en el checkpoint original y en la conversion; no hay restricciones adicionales documentadas para uso comercial, pero el uso de la torre de texto de SigLIP 2 esta sujeto a su propia licencia.
- Sin datos publicados de latencia, throughput, consumo energetico ni accuracy: no es posible dimensionar infraestructura en produccion solo con esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/SigLIP2-base-patch16-224-LiteRT
- Model checkpoints base en `timm`: https://huggingface.co/timm/vit_base_patch16_siglip_224.v2_webli
- Model card de SigLIP 2 (torre de imagen): https://huggingface.co/google/siglip2-base-patch16-224
- Paper de SigLIP 2: https://arxiv.org/abs/2502.14786
- LiteRT (Google AI Edge): https://ai.google.dev/edge/litert
- `litert-torch` / `ai-edge-torch`: https://github.com/google-ai-edge/ai-edge-torch
- Repositorio de peticiones de portado: https://github.com/john-rocky/on-device-requests
