# mobilint/nest_tiny_jx_goog_in1k

## Resumen

`nest_tiny_jx_goog_in1k` es una publicación de Mobilint de un clasificador de imágenes compacto derivado del checkpoint `nest_tiny_jx.goog_in1k` del proyecto `pytorch-image-models` (timm). No se trata de un modelo de lenguaje, sino de una red convolucional/transformer de visión para clasificación en ImageNet-1k, empaquetada en formato MXQv7 para su despliegue en el runtime propio de Mobilint (etiqueta `aries-rb`).

El modelo se distribuye como artefacto de inferencia ya compilado, con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y una precisión top-1 declarada de 0,81346 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,88 % respecto al checkpoint de referencia. Su relevancia es práctica: permite reproducir la precisión del modelo original de timm dentro del toolchain de Mobilint sin reentrenar ni reconvertir pesos.

El repositorio ocupa 0,0 GB según Hugging Face y el artefacto MXQv7 pesa 27.043.201 bytes (unos 27 MB), lo que lo sitúa en la gama de modelos de visión ligeros aptos para dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NEST (red de visión de la familia timm; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en MXQv7) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); checkpoint de origen en timm |

## Arquitectura y entrenamiento

El modelo procede del checkpoint `timm/nest_tiny_jx.goog_in1k`, de la familia NEST incluida en `huggingface/pytorch-image-models`. La model card no detalla el número de capas, dimensiones de embedding ni mecanismos de atención; únicamente identifica la categoría (`nest`), el proveedor (`timm`) y el conjunto de entrenamiento declarado: ImageNet-1k.

La publicación de Mobilint no describe un proceso de entrenamiento propio: es una conversión y verificación de release del checkpoint original. El artefacto se generó con la release check 1.5.1 (run `20261205T111608Z-bdcd92da`, toolchain `2ce0bc8a4676`), con esquema de inferencia `all` y hash SHA-256 `07f63284d1468aa803a9f2c44eae7afa1a6f16688e6cb1353bd2fc7ce4ad0a89`. No se documentan técnicas de aumento de datos, regularización, destilación ni ajuste fino adicional.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- Ejecución sobre el runtime `aries-rb` de Mobilint mediante la librería `mobilint`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No se declara modo de pensamiento ni procesamiento de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el artefacto de 27 MB y los modos `single`/`multi` permiten integrar el clasificador en hardware con memoria limitada, usando el runtime de Mobilint en lugar de un framework de propósito general.
- Etiquetado automático de catálogos: para conjuntos de fotografías de producto, el modelo asigna una de las 1.000 clases de ImageNet como etiqueta preliminar antes de una revisión humana.
- Filtrado previo en pipelines de visión: como primera etapa de bajo coste que descarta o enruta imágenes antes de pasar a un modelo mayor o a un detector de objetos.
- Moderación y triaje de contenido visual: clasificación rápida de imágenes entrantes en categorías genéricas para decidir si requieren análisis adicional.
- Validación de releases de modelos: el JSON de la model card incluye hashes de anotaciones y de la lista de muestras, lo que permite reproducir la evaluación top-1 sobre ImageNet val (50.000 muestras) como control de regresión.
- Benchmark de rendimiento del toolchain: al declarar retención del 99,88 % frente al checkpoint original, sirve para medir la pérdida de precisión introducida por la compilación a MXQv7 en distintos modos.
- Prototipado de clasificadores en investigación: punto de partida ligero para experimentos de visión por computador que necesiten una línea base con precisión top-1 conocida (0,81346).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,81346 | val, 50.000 muestras |
| Retencion frente al checkpoint original | Top-1 accuracy | 99,8846 % | val, 50.000 muestras |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 27.043.201 bytes, por lo que el peso en memoria es del orden de decenas de MB, a los que hay que sumar activaciones y buffers del runtime.
- GPU recomendadas: no disponible. El modelo está orientado al runtime `aries-rb` de Mobilint, no a GPU de propósito general.
- Compatibilidad con GPU de consumo: no disponible; no se declara soporte para CUDA, ROCm ni Metal.
- Opciones de despliegue: librería `mobilint` con el runtime `aries-rb` y los modos `single`, `multi`, `global4` y `global8`. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje y no aplican a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nest_tiny_jx_goog_in1k (Mobilint, MXQv7) | no disponible | no aplica | 0,81346 | Apache-2.0 | Hugging Face (mobilint) |
| nest_tiny_jx.goog_in1k (timm) | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| Otras variantes NEST de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La única comparación documentada es con el checkpoint de origen de timm, del que se declara una retención del 99,8846 % en top-1. No hay datos de benchmarks de terceros en la información proporcionada para comparar con otras familias de clasificadores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre ImageNet-1k hereda las limitaciones de etiquetado y cobertura de ese conjunto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales sobre el código de timm ni sobre los términos del dataset de entrenamiento, para el que no se registró una comprobación de términos.
- El artefacto está compilado para el runtime `aries-rb` de Mobilint; no es un checkpoint portable a PyTorch, ONNX Runtime u otros frameworks sin reconversión.
- Los modos `single`, `multi`, `global4` y `global8` pueden producir precisiones distintas; la métrica publicada (0,81346) corresponde a la ejecución de release check y no se desglosa por modo.
- La fecha de creación del repositorio (2026-12-15) y el identificador de ejecución (`20261205T111608Z`) son posteriores a la información de referencia habitual; conviene verificar la vigencia del artefacto antes de integrarlo en producción.
- No se dispone de información sobre latencia, throughput ni consumo energético, datos necesarios para dimensionar un despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/nest_tiny_jx_goog_in1k
- Checkpoint de origen en timm: https://huggingface.co/timm/nest_tiny_jx.goog_in1k/tree/1eeb506c4fc4255c6be63da78d24faa66102bc10
- Model card de origen: https://huggingface.co/timm/nest_tiny_jx.goog_in1k/blob/1eeb506c4fc4255c6be63da78d24faa66102bc10/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/nest_tiny_jx_goog_in1k
