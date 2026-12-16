# mobilint/DeiT_Base_Patch16_384

## Resumen

DeiT_Base_Patch16_384 es una versión cuantizada y empaquetada del modelo de clasificación de imágenes DeiT-Base (Data-efficient image Transformer) con tamaño de parche 16x16 y resolución de entrada 384x384, publicado por mobilint dentro de su catálogo de modelos para su stack de inferencia (librería `mobilint`, formato MXQv7 y modos de ejecución `aries-rb`). El modelo base es `timm/deit_base_patch16_384.fb_in1k`, entrenado por Facebook AI sobre ImageNet-1k y distribuido a través de la librería `timm` (pytorch-image-models).

El repositorio no contiene pesos en safetensors ni GGUF, sino un artefacto MXQ (formato propietario de mobilint) de 94.665.532 bytes (aproximadamente 90 MiB) validado en un "release check" con 50.000 muestras de ImageNet, donde alcanza una top-1 accuracy de 0,83092 (83,09 %) con una retención del 99,99 % respecto al modelo de referencia. Es relevante para desarrolladores que despliegan clasificadores de imagen en hardware o runtimes de mobilint, ya que ofrece un artefacto listo para producción con métricas reproducibles y hashes verificables.

Se trata de un modelo exclusivamente de visión (clasificación de imágenes en 1.000 clases de ImageNet), sin capacidades de generación de texto, razonamiento, código ni tool calling. Su interés es de despliegue y evaluación, no de investigación en IA generativa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo DeiT-Base, patch 16x16, resolución 384x384 |
| Parametros totales | Aproximadamente 86,6 M (DeiT-Base estándar; el repo no declara el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantizacion | Cuantización incluida en el formato MXQv7; no se detalla el esquema (no disponible) |
| Idiomas soportados | No aplica (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); no se publican safetensors ni GGUF |
| Tamano del artefacto | 94.665.532 bytes (SHA-256: 16e80e2f7057f44763aa35368c2d17332ccb92d02c88c85687250fb2d92b637b) |
| Tamano del repositorio | 1,4 GB |
| Modos soportados | single, multi, global4, global8 |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo base es DeiT-Base (Data-efficient image Transformer), un Vision Transformer con parches de 16x16 y resolución de entrada 384x384, preentrenado y ajustado sobre ImageNet-1k por Facebook AI y empaquetado en la librería `timm` como `timm/deit_base_patch16_384.fb_in1k`. DeiT se caracteriza por su destilación con un teacher convolucional (RegNet) para reducir los requisitos de datos respecto a ViT original, manteniendo un backbone transformer estándar con atención multi-cabeza y tokens de clase.

Sobre ese modelo base, mobilint ha generado una versión cuantizada en formato MXQv7 (variante `vision-preset-reeval-a3`) mediante su toolchain (hash `2ce0bc8a4676`), sin información pública sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste adicional. La evaluación de release check 1.5.1 (run `20261205T091501Z-fa0c67fb`) reporta una retención de top-1 accuracy del 99,99 % respecto al modelo de referencia, lo que sugiere una cuantización prácticamente sin pérdida en ImageNet.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 accuracy 0,83092 en el conjunto de validación completo de 50.000 muestras).
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) orientados a distintos esquemas de paralelismo o agregación en el runtime `aries-rb` de mobilint.
- Entrada de imagen a resolución 384x384 con tokenización en parches de 16x16.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo "thinking" ni de etiquetas think; es un clasificador puro.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes entrantes en categorías de ImageNet para filtrar o etiquetar contenido antes de almacenarlo, aprovechando el artefacto MXQ ya validado y su hash verificable para trazabilidad en producción.
- Etiquetado automático de catálogos de producto: asignar clases genéricas (objetos, animales, vehículos) a imágenes de inventario como paso previo a un etiquetado fino con otro modelo o con revisión humana.
- Clasificación en el borde con hardware mobilint: desplegar el modelo en dispositivos compatibles con el runtime `aries-rb` usando los modos `single` o `multi` según el número de aceleradores disponibles, con un artefacto de unos 90 MiB.
- Pipeline de control de calidad en líneas de producción: detectar categorías de objetos o defectos visuales genéricos en cámaras industriales, usando el modo `global4` o `global8` para repartir la carga entre varios núcleos.
- Filtrado previo en datasets de investigación: preclasificar grandes volúmenes de imágenes con ImageNet-1k para balancear o depurar conjuntos antes de entrenar otros modelos, con métricas de referencia conocidas (83,09 % top-1).
- Benchmark de runtime y cuantización: usar el modelo como caso de prueba reproducible (run id, toolchain hash y SHA-256 publicados) para comparar el rendimiento de distintas versiones del toolchain o configuraciones de despliegue de mobilint.
- Búsqueda visual básica: generar etiquetas de clase para indexar imágenes y habilitar búsqueda por categoría en una base de datos multimedia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,83092 (83,09 %) | Release check 1.5.1, run 20261205T091501Z-fa0c67fb, toolchain 2ce0bc8a4676 |
| ImageNet-1k (val) | Retención top-1 vs. referencia | 99,9904 % | Calculado por mobilint frente al modelo base |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible. El modelo card no incluye comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa unos 90 MiB, por lo que la huella en memoria es reducida (el modelo base en fp32 rondaría los 350 MB).
- GPU recomendadas: no se especifican; el modelo está orientado al runtime `aries-rb` de mobilint, por lo que el hardware objetivo son aceleradores compatibles con dicha plataforma.
- Compatibilidad con GPU de consumo: no confirmada. Al no publicarse pesos en safetensors ni GGUF, no es directamente ejecutable en llama.cpp, Ollama o vLLM sin conversión previa desde el modelo base `timm/deit_base_patch16_384.fb_in1k`.
- Opciones de despliegue: runtime `mobilint` con modos `single`, `multi`, `global4` y `global8`; para despliegue estándar en PyTorch/ONNX habría que usar el modelo base de `timm` y exportarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Top-1 ImageNet | Contexto/entrada | Licencia | Formato |
|---|---|---|---|---|---|---|
| DeiT_Base_Patch16_384 (mobilint) | ~86,6 M | 384x384 | 83,09 % (medido en release check) | Imagen 384x384 | Apache-2.0 | MXQv7 |
| timm/deit_base_patch16_384.fb_in1k | ~86,6 M | 384x384 | No disponible en la informacion | Imagen 384x384 | Apache-2.0 | safetensors (timm) |
| ViT-Base/16 (Google) | ~86 M | 224x224 o 384x384 | No disponible en la informacion | Imagen | Apache-2.0 (segun variante) | safetensors |
| ConvNeXt-Base | ~89 M | 224x224 | No disponible en la informacion | Imagen | Apache-2.0 | safetensors |

La comparativa se limita a características estructurales; no hay datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1.000 clases de ImageNet; no sirve para generación de texto, razonamiento, código ni tareas multimodales.
- El artefacto está en formato propietario MXQv7 y depende del runtime `mobilint`/`aries-rb`; no es portable a ecosistemas estándar (PyTorch, ONNX Runtime, llama.cpp) sin conversión.
- No se detalla el esquema de cuantización (bits, granularidad, calibración), lo que dificulta evaluar su comportamiento fuera de ImageNet.
- Riesgo de sesgo heredado del dataset ImageNet-1k y de las clases predefinidas; puede fallar en dominios visuales alejados de la distribución de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de uso del runtime y del toolchain de mobilint, que no se detallan en la model card.
- El repositorio tiene muy poca tracción (23 descargas, 0 likes) y la documentación es mínima; no hay guía de uso, ejemplos de código ni soporte comunitario.
- El campo de idiomas no está definido y las etiquetas de salida están en inglés.
- No se publican métricas de latencia, throughput ni consumo energético, datos críticos para planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/DeiT_Base_Patch16_384
- Modelo base en timm (referencia): https://github.com/huggingface/pytorch-image-models
- Repositorio de artefactos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT_Base_Patch16_384
- Paper de DeiT (referencia del modelo base): https://arxiv.org/abs/2012.12877
