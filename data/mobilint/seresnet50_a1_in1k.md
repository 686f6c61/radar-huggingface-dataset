# mobilint/seresnet50_a1_in1k

## Resumen

`mobilint/seresnet50_a1_in1k` es una exportación del modelo de clasificación de imágenes SE-ResNet-50 (variante `a1_in1k` de la librería `timm`), publicada por Mobilint en formato ONNX/MXQ para su despliegue en su toolchain de inferencia (etiqueta `aries-rb`). No es un modelo de lenguaje: es una red convolucional con bloques de atención de canal (Squeeze-and-Excitation) entrenada sobre ImageNet-1k para clasificar imágenes en 1.000 categorías.

El modelo reproduce el checkpoint de `timm/seresnet50.a1_in1k` y lo empaqueta como artefacto MXQv7 de 30.320.174 bytes (unos 30 MB), con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`). La publicación incluye una verificación de release (versión 1.5.1, run `20261205T111608Z-2e0a5fea`) que reporta una precisión top-1 de 0,80812 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,64 % respecto al modelo de referencia.

Su relevancia es práctica: ofrece un backbone de clasificación maduro y ligero, con licencia Apache-2.0, listo para integrarse en pipelines de visión por computador en hardware de Mobilint, sin necesidad de reentrenar ni reconvertir el checkpoint original de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNet-50 (CNN residual con bloques Squeeze-and-Excitation) |
| Parametros totales | no disponible (no declarado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, resolución no especificada) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7; no se detallan esquemas de cuantización) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet-1k en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), con tags `onnx`; tamaño 30.320.174 bytes |

## Arquitectura y entrenamiento

SE-ResNet-50 es una ResNet-50 estándar de 50 capas a la que se añaden módulos Squeeze-and-Excitation en cada bloque residual: una operación de *global average pooling* seguida de dos capas fully-connected con activación sigmoide que recalibra los canales de las características convolucionales. El resultado es una red de ~25 M de parámetros (dato no declarado explícitamente en la ficha, por lo que se indica como no disponible en la tabla) con un coste computacional adicional mínimo.

El entrenamiento corresponde a la receta `a1_in1k` de `timm` sobre ImageNet-1k, con aumento de datos y optimización propios de esa familia de recetas. La model card no detalla el número de épocas, el tamaño de lote, el optimizador ni la composición exacta del dataset más allá de indicar `imagenet-1k`. No se menciona RLHF, DPO ni ningún ajuste posterior; es un clasificador supervisado puro.

La innovación de esta publicación no está en la arquitectura, sino en el empaquetado: la conversión a MXQv7 para el toolchain de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`, y una verificación de release reproducible con hashes SHA-256 del artefacto y del conjunto de evaluación.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 de 0,80812 sobre el conjunto de validación completo).
- Extracción de características visuales intermedias (backbone convolucional utilizable para tareas downstream).
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) según el esquema de compilación `all`.
- Ejecución mediante el toolchain de Mobilint (librería `mobilint`, etiqueta `aries-rb`); no se documenta soporte nativo en PyTorch, ONNX Runtime estándar ni llama.cpp.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen con un 80,8 % de top-1, suficiente para triaje de contenido, etiquetado masivo de catálogos o moderación preliminar.
- Backbone para transfer learning: al ser un SE-ResNet-50 con pesos de ImageNet, puede servir de extractor de características congelado para tareas de detección, segmentación o clasificación fine-grained en dominios específicos.
- Sistemas de control de calidad industrial: integrado en una cámara y el toolchain de Mobilint, permite clasificar piezas o defectos en línea con un modelo de 30 MB y baja latencia.
- Clasificación en dispositivos de borde: el tamaño reducido del artefacto MXQv7 (30 MB) y los modos `global4`/`global8` facilitan el despliegue en hardware con memoria limitada.
- Indexación y búsqueda visual: las características del backbone pueden alimentar un índice vectorial para búsqueda por similitud de imágenes.
- Filtrado previo en pipelines de visión: como primera etapa para descartar o enrutar imágenes antes de modelos más costosos (detección, OCR, VLM).
- Evaluación comparativa de toolchains: la verificación de release con retención del 99,64 % permite validar la fidelidad de la conversión a MXQv7 frente al checkpoint original de `timm`.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,80812 | 50.000 muestras (val) | Release check 1.5.1, run `20261205T111608Z-2e0a5fea` |
| ImageNet-1k | Retención top-1 | 99,64488286066583 % | 50.000 muestras | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 30.320.174 bytes (~29 MiB), por lo que la huella de memoria es del orden de decenas de megabytes más las activaciones de la imagen de entrada.
- GPU recomendadas: no se especifican. El modelo está orientado al toolchain `aries-rb` de Mobilint; no se documenta compatibilidad con A100, H100 o RTX 4090.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero la compatibilidad depende del runtime `mobilint`, no declarada para GPUs estándar.
- Opciones de despliegue: librería `mobilint` con artefacto MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/seresnet50_a1_in1k | SE-ResNet-50 | no disponible | imagen (resolución no especificada) | 0,80812 | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/seresnet50.a1_in1k | SE-ResNet-50 | no disponible en la información | imagen | no disponible en la información | Apache-2.0 | Hugging Face (checkpoint original) |
| Otras variantes SE-ResNet de timm | SE-ResNet | no disponible | imagen | no disponible | Apache-2.0 | Hugging Face |

La única alternativa directamente comparable documentada es el checkpoint original `timm/seresnet50.a1_in1k`, del que esta publicación deriva; la diferencia principal es el formato (MXQv7 frente a pesos PyTorch) y la verificación de release asociada.

## Limitaciones y advertencias

- Modelo de clasificación cerrado a las 1.000 clases de ImageNet-1k: no reconoce categorías fuera de ese vocabulario ni genera texto.
- Riesgo de sesgo heredado de ImageNet-1k: el dataset tiene una distribución demográfica y de dominios sesgada, lo que puede degradar la precisión en imágenes fuera de distribución.
- La model card no documenta términos específicos del dataset de entrenamiento (`No dataset terms finding was recorded at onboarding`), solo la licencia del código y del checkpoint (Apache-2.0).
- La licencia Apache-2.0 permite uso comercial, pero la publicación no otorga derechos adicionales sobre el modelo upstream.
- Dependencia del toolchain `mobilint` y del formato MXQv7: la portabilidad a otros runtimes no está garantizada ni documentada.
- No se especifican la resolución de entrada, el preprocesado (normalización, recorte) ni los modos de ejecución en detalle, lo que dificulta reproducir la precisión reportada fuera del pipeline de release check.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se reporta como 0.0 GB pese a que el artefacto pesa ~30 MB: conviene verificar la integridad del paquete antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/seresnet50_a1_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/seresnet50.a1_in1k/blob/23f3482ee9acc4f51a2668a7cdf255fbd9420417/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnet50_a1_in1k
