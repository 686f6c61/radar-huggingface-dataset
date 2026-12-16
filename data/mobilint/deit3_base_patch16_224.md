# mobilint/DeiT3_Base_Patch16_224

## Resumen

DeiT3_Base_Patch16_224 es un modelo de clasificacion de imagenes basado en la arquitectura DeiT III (Data-efficient image Transformer, tercera generacion) en su variante Base con patch de 16x16 y resolucion de entrada de 224x224. El modelo original procede de la libreria `timm` (PyTorch Image Models) de Hugging Face, entrenado sobre ImageNet-1k, y esta publicacion concreta la distribuye el usuario `mobilint` como un artefacto cuantizado en formato MXQv7 orientado a la plataforma de inferencia Aries-RB.

El problema que resuelve es la clasificacion de imagenes en 1.000 categorias de ImageNet con un coste computacional reducido gracias a la cuantizacion. La relevancia de esta ficha radica en que no es un modelo de lenguaje sino un backbone de vision cuantizado para despliegue en hardware especifico de Mobilint, con una precision top-1 reportada de 0,8371 sobre las 50.000 muestras de validacion de ImageNet y una retencion del 99,91 % respecto al modelo original.

El repositorio ocupa 1,4 GB e incluye el artefacto MXQ (93.939.991 bytes) junto con los metadatos de la release check. No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y su unico pipeline declarado es `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer DeiT III (Base, patch 16x16, resolucion 224x224) |
| Parametros totales | no disponible (variante Base de DeiT III; el modelo base `timm/deit3_base_patch16_224.fb_in1k` es de ~86 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | MXQv7 (variante `c0923-asym-gptaq`); modos soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); el modelo base esta en `timm` |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeiT III, un Vision Transformer (ViT) con patch embedding de 16x16 sobre imagenes de 224x224. DeiT III se entrena con procedimientos de destilacion y aumento de datos mejorados respecto a DeiT original, lo que permite alcanzar precisiones competitivas sin necesidad de datasets externos masivos. El modelo base `timm/deit3_base_patch16_224.fb_in1k` fue entrenado sobre ImageNet-1k.

Esta publicacion concreta es una version cuantizada del modelo base: el campo `base_model_relation` es `quantized`. El artefacto se genera mediante la toolchain de Mobilint (hash `2ce0bc8a4676`) y se evalua con la release check 1.5.1 (run `20261205T091501Z-56d9eb54`). La cuantizacion emplea el esquema MXQv7 con la variante `c0923-asym-gptaq`, y soporta cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) que probablemente corresponden a distintas estrategias de paralelismo o agrupacion de operandos en el acelerador Aries-RB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO (no aplicables a un modelo de vision).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre imagenes de 224x224 con patch de 16x16.
- Ejecucion en la plataforma Aries-RB de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- No soporta generacion de texto, codigo, matematicas ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Aries-RB: el modelo se despliega como artefacto MXQv7 directamente en el acelerador de Mobilint, con precision top-1 de 0,8371 sobre ImageNet, adecuado para tareas de etiquetado automatico en pipelines de vision.
- Filtrado y moderacion de contenido visual: al clasificar en 1.000 categorias de ImageNet, puede usarse como primera etapa para descartar o priorizar imagenes antes de un modelo mas costoso.
- Indexacion y busqueda de imagenes: las etiquetas de ImageNet generadas por el modelo sirven como metadatos para organizar catalogos fotograficos o bases de datos visuales.
- Control de calidad en lineas de fabricacion: la clasificacion de objetos en categorias predefinidas permite detectar productos fuera de especificacion cuando las clases de ImageNet cubren los articulos relevantes.
- Clasificacion de flora y fauna en aplicaciones de campo: las clases de ImageNet incluyen numerosas especies animales y vegetales, utiles en apps de identificacion con inferencia en dispositivo.
- Benchmark y validacion de la toolchain de cuantizacion: la retencion del 99,91 % en top-1 lo convierte en una referencia para verificar que nuevas versiones de la toolchain de Mobilint no degradan la precision.
- Preentrenamiento y extraccion de caracteristicas: el backbone DeiT III puede servir como extractor de embeddings visuales para tareas downstream, aunque esta publicacion concreta esta orientada a clasificacion.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,8371 | ImageNet, 50.000 muestras (`imagenet/val/all-50000`) |
| Retencion top-1 respecto al modelo original | 99,9069 % | Release check 1.5.1 |
| Release check | 1.5.1, run `20261205T091501Z-56d9eb54` | Toolchain `2ce0bc8a4676` |

No se han publicado otros resultados de benchmarks en la informacion disponible (no hay top-5, ni comparativas con otros modelos en la model card).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto MXQv7 ocupa 93.939.991 bytes (~89,6 MiB), por lo que el peso en memoria es reducido.
- GPU recomendadas: la model card esta orientada a la plataforma Aries-RB de Mobilint, no a GPU convencionales; no se especifican modelos de GPU compatibles.
- Cabe en GPU consumer: no disponible (el formato MXQv7 es propietario y requiere la toolchain de Mobilint; no se indica compatibilidad con CUDA ni con GPUs de consumo).
- Opciones de despliegue: libreria `mobilint` y runtime de Aries-RB; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision cuantizado en formato propietario).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| DeiT3_Base_Patch16_224 (esta ficha, cuantizado) | no disponible (~86 M en el base) | 224x224 | 0,8371 | Apache 2.0 | MXQv7 |
| `timm/deit3_base_patch16_224.fb_in1k` (base sin cuantizar) | no disponible (~86 M) | 224x224 | no disponible en la informacion | Apache 2.0 | PyTorch / safetensors (timm) |
| Otras alternativas de la misma categoria (ViT-B/16, Swin-B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa posible con la informacion proporcionada es frente al modelo base `timm/deit3_base_patch16_224.fb_in1k`, del que esta publicacion es una version cuantizada con una retencion del 99,91 % en top-1. No se dispone de datos de benchmarks de modelos comparables en la informacion suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre ImageNet-1k hereda los sesgos de ese dataset (clases desbalanceadas, sesgos geograficos y culturales).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una de las 1.000 clases de ImageNet a cualquier imagen, incluso si el objeto no pertenece a ninguna clase conocida.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; la entrada esta restringida a imagenes de 224x224 con patch de 16x16.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato MXQv7 y el runtime Aries-RB son propietarios de Mobilint y pueden imponer restricciones adicionales de despliegue no detalladas en la model card.
- Caveat para produccion: el artefacto solo es ejecutable con la toolchain y el runtime de Mobilint; no hay evidencia de compatibilidad con ONNX Runtime, TensorRT ni otros motores, pese a la etiqueta `onnx` en los tags.
- La variante de cuantizacion `c0923-asym-gptaq` y los modos `single`, `multi`, `global4`, `global8` no estan documentados en detalle en la informacion disponible; su comportamiento y precision pueden variar entre modos.
- El numero de descargas (29) y likes (0) indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/DeiT3_Base_Patch16_224
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/DeiT3_Base_Patch16_224
- Modelo base en Hugging Face: `timm/deit3_base_patch16_224.fb_in1k` (referenciado en la model card; no se proporciona URL directa)
