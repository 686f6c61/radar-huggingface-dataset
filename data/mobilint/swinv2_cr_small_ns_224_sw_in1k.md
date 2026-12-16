# mobilint/swinv2_cr_small_ns_224_sw_in1k

## Resumen

`swinv2_cr_small_ns_224_sw_in1k` es una conversión al formato MXQ (v7) del modelo de clasificación de imágenes Swin Transformer V2 "small" con ventanas desplazadas y preentrenado en ImageNet-1k, originalmente publicado por el proyecto `timm` (Hugging Face pytorch-image-models) y empaquetado por Mobilint para su acelerador ARIES-RB. No es un modelo de lenguaje: es un backbone de visión por computador que asigna una de las 1.000 clases de ImageNet a una imagen RGB de 224x224 píxeles.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue para hardware específico (Mobilint ARIES-RB), no de un modelo nuevo. Su interés radica en que documenta una verificación de release reproducible (release check 1.5.1, run `20261205T111608Z-c8ed9f56`) con una precisión top-1 de 0,8343 sobre las 50.000 muestras de validación de ImageNet, y una retención del 99,92 % respecto al checkpoint original.

El repositorio ocupa 0,1 GB y contiene el fichero MXQ de 69.187.588 bytes con SHA-256 `28a3b817139e9761dd14b51d2e0ce70d4de2077be66c43cc74cdc1620ce9ccdd`. La licencia declarada es Apache-2.0, heredada del checkpoint de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (variante `cr_small_ns`, ventanas desplazadas, 224x224) |
| Parametros totales | no disponible (la model card no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detallan niveles de cuantización |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (69.187.588 bytes); el checkpoint upstream de `timm` está en formato PyTorch/safetensors, no confirmado en la información disponible |

## Arquitectura y entrenamiento

La arquitectura es Swin Transformer V2 en su variante `small_ns` con `cr` (configuración de `timm` para Swin V2 con ventanas desplazadas y normalización ajustada). Swin V2 es un transformer jerárquico que construye representaciones por etapas mediante atención por ventanas desplazadas (*shifted window attention*), lo que reduce el coste cuadrático de la atención respecto a un ViT plano y permite resolver tareas densas. La resolución de entrada declarada es 224x224 y el preentrenamiento es de clasificación sobre ImageNet-1k (`sw_in1k`).

Los datos de entrenamiento son ImageNet-1k según la model card; no se documenta el número de tokens, la composición del dataset ni si hubo etapas de ajuste fino adicionales. La model card tampoco describe innovaciones de despliegue más allá del empaquetado en MXQv7 con modos de ejecución soportados `single`, `multi`, `global4` y `global8`, y un esquema de compilación `inference_scheme: all`. No hay información sobre decodificación especulativa, atención lineal ni técnicas equivalentes, que en cualquier caso no aplican a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k, con entrada RGB de 224x224.
- Extracción de características visuales (backbone) para tareas posteriores de visión, si se usa el checkpoint upstream de `timm`.
- Ejecución sobre el acelerador Mobilint ARIES-RB en los modos `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta *tool calling*, *function calling* ni flujos de agentes multi-paso.
- No tiene capacidades multilingües ni modo de razonamiento (*thinking*): no procesa lenguaje.
- No incluye detección, segmentación ni *captioning* en esta conversión; solo etiqueta de clase.

## Casos de uso

- Moderación de contenido visual en pipelines de subida: el modelo asigna una clase ImageNet a cada imagen y, combinado con una lista de clases prohibidas, permite un filtro preliminar de bajo coste antes de un modelo más grande.
- Etiquetado automático de catálogos de producto: para imágenes de objetos cotidianos (muebles, ropa, alimentos), la salida top-1/top-k sirve como etiqueta inicial que luego se revisa o se refina con un clasificador específico del dominio.
- Clasificación en el borde sobre ARIES-RB: al estar empaquetado en MXQv7 para ese acelerador, encaja en despliegues de cámara o sensor donde no hay GPU y se necesita inferencia local con latencia baja.
- Filtrado previo en datasets de entrenamiento: se usa para descartar o agrupar imágenes por clase antes de anotaciones más caras, aprovechando su precisión top-1 de 0,8343 en ImageNet.
- Componente de *embedding* visual en sistemas de búsqueda: si se emplea el checkpoint original de `timm`, las características intermedias alimentan índices vectoriales para búsqueda por similitud de imágenes.
- Verificación de pipelines de despliegue: el repositorio incluye un release check reproducible con SHA-256 y protocolo de evaluación (`imagenet/imagenet-top1@1`, 50.000 muestras), útil como caso de prueba de regresión al actualizar toolchain o cuantización.
- Control de calidad en líneas de producción: clasificación de piezas o productos en categorías predefinidas cuando el conjunto de clases es reducido y se puede mapear a las clases de ImageNet.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy (ImageNet) | 0,8343 | `imagenet/imagenet-top1@1`, 50.000 muestras (`imagenet/val/all-50000`) |
| Retención top-1 frente al original | 99,92 % | `retention_percent.top1_accuracy` = 99,92095429721184 |
| Release check | 1.5.1, run `20261205T111608Z-c8ed9f56` | Toolchain `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El artefacto pesa 69,2 MB en disco en formato MXQv7, lo que sugiere un modelo pequeño, pero no se declara el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El destino declarado es el acelerador Mobilint ARIES-RB, no una GPU convencional.
- Compatibilidad con GPU de consumo: no confirmada. Al ser un formato propietario MXQv7, no se puede asumir ejecución directa en RTX 4090 u otras GPU sin conversión al checkpoint original de `timm`.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB con modos `single`, `multi`, `global4` y `global8`; para GPU o CPU habría que usar el checkpoint upstream `timm/swinv2_cr_small_ns_224.sw_in1k` con PyTorch, `timm` u ONNX Runtime.
- Latencia y throughput: no disponibles. La model card solo reporta precisión, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/swinv2_cr_small_ns_224_sw_in1k` (esta ficha) | no disponible | imagen 224x224 | top-1 0,8343 en ImageNet (release check 1.5.1) | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/swinv2_cr_small_ns_224.sw_in1k` | no disponible | imagen 224x224 | no disponible en esta ficha (referencia upstream) | Apache-2.0 | Hugging Face, formato `timm` |
| Otras variantes Swin V2 de `timm` (tiny, base, large) | no disponible | imagen 224x224 o mayor | no disponible | Apache-2.0 | Hugging Face |
| Otros clasificadores ImageNet de `timm` (ResNet, ConvNeXt, ViT) | no disponible | imagen 224x224 | no disponible | Apache-2.0 en su mayoría | Hugging Face |

La comparación numérica con alternativas no está disponible: la model card solo aporta la métrica de esta conversión concreta.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento o ajuste fino.
- Riesgo de error del 16,57 % en top-1 sobre ImageNet; en dominios distintos al de entrenamiento la precisión caerá por debajo de esa cifra.
- Sesgos heredados de ImageNet-1k: desequilibrios de clase, sesgos geográficos y culturales en las etiquetas, y posible comportamiento degradado en imágenes de baja calidad o dominios poco representados.
- El formato MXQv7 es propietario de Mobilint; no es portable a vLLM, llama.cpp, Ollama ni TGI, y no se documenta el procedimiento de conversión.
- La licencia Apache-2.0 del checkpoint de `timm` se declara en la model card, pero la model card advierte de que no se registró un hallazgo sobre los términos del dataset (ImageNet-1k); conviene revisar las condiciones de uso de ImageNet para uso comercial.
- No hay información sobre cuantización aplicada en el MXQv7 ni sobre la pérdida de precisión asociada más allá de la retención del 99,92 % en top-1.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-16; no hay evidencia de uso en producción ni de soporte activo.
- No se declaran idiomas ni metadatos de evaluación más allá de ImageNet; no hay garantías de rendimiento en otras resoluciones distintas de 224x224.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/swinv2_cr_small_ns_224_sw_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/swinv2_cr_small_ns_224.sw_in1k
- README upstream (commit 7a4c6dabcde151581d12e9d3fa3413e2894d03e7): https://huggingface.co/timm/swinv2_cr_small_ns_224.sw_in1k/blob/7a4c6dabcde151581d12e9d3fa3413e2894d03e7/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swinv2_cr_small_ns_224_sw_in1k
