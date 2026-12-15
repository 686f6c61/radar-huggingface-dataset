# mobilint/dla102x_in1k

## Resumen

dla102x_in1k es una conversión a formato MXQ del modelo de clasificación de imágenes DLA-102x entrenado sobre ImageNet-1k, publicada por Mobilint dentro de su colección de modelos compilados para su toolchain propietaria. El modelo original procede de la biblioteca `timm` (pytorch-image-models) de Hugging Face y emplea la arquitectura Deep Layer Aggregation (DLA), una red convolucional con agregación jerárquica de capas diseñada para clasificación de imágenes.

El repositorio no contiene pesos en safetensors ni GGUF, sino un artefacto MXQv7 de aproximadamente 88,7 MB (0,1 GB) generado con la release check 1.5.1 del toolchain de Mobilint. La ficha declara una precisión top-1 de 0,78364 sobre las 50.000 muestras de validación de ImageNet, lo que lo sitúa como un clasificador de referencia de tamaño medio con una retención del 99,81 % respecto al modelo original.

Su relevancia es limitada fuera del ecosistema Mobilint: no es un modelo generativo ni un LLM, sino un clasificador de imágenes compilado para un runtime concreto, con modos de ejecución `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA (Deep Layer Aggregation), red convolucional; variante dla102x |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificador de imágenes, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no disponible (tarea de visión, sin entrada de texto) |
| Licencia | bsd-3-clause (checkpoint); código timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto de 88.756.632 bytes, SHA-256 8475f87e…) |

## Arquitectura y entrenamiento

DLA-102x es una red neuronal convolucional de la familia Deep Layer Aggregation, propuesta para mejorar la propagación de características mediante agregación iterativa y jerárquica de capas. La variante `102x` corresponde a la configuración ancha de la familia DLA-102, con bloques convolucionales de mayor número de canales que la variante estándar. El modelo se entrenó sobre ImageNet-1k, según declara la model card, con la receta estándar de `timm` (augmentación, optimizador y schedule propios de la librería).

No se dispone de información sobre el número exacto de épocas, el presupuesto de cómputo, la composición detallada del dataset ni si se aplicaron técnicas de ajuste fino posteriores. La model card tampoco documenta innovaciones adicionales más allá de la propia arquitectura DLA. El artefacto publicado es una compilación a MXQv7 mediante el toolchain de Mobilint (hash 2ce0bc8a4676), con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet.
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- Ejecución mediante el runtime `mobilint` sobre el formato MXQv7.
- No soporta generación de texto, razonamiento, código, matemáticas ni diálogo.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingües ni de visión generativa (captioning, VQA, detección).
- No se documenta modo thinking ni ninguna capacidad especial adicional.

## Casos de uso

- Clasificación de imágenes en pipelines de visión por computador: el modelo puede etiquetar imágenes en 1.000 clases de ImageNet con una precisión top-1 declarada de 0,78364, adecuado como clasificador base en sistemas de indexación o filtrado.
- Etiquetado automático de datasets: útil para pre-anotar grandes volúmenes de imágenes antes de una revisión humana, dado su tamaño reducido (88,7 MB) y su coste de inferencia bajo.
- Prototipado de aplicaciones de reconocimiento visual: sirve como línea base rápida en entornos con el runtime de Mobilint antes de invertir en modelos mayores.
- Validación de toolchains de compilación: el artefacto MXQv7 y sus cuatro modos de ejecución permiten verificar el correcto funcionamiento de la cadena de compilación de Mobilint sobre un modelo de referencia conocido.
- Benchmarking de hardware de inferencia: al ser un clasificador estándar con precisión publicada sobre ImageNet, puede emplearse para medir throughput y latencia de aceleradores compatibles con el runtime `mobilint`.
- Filtrado previo en sistemas de búsqueda visual: como etapa de clasificación gruesa antes de un modelo de recuperación más costoso, reduciendo el espacio de búsqueda por categoría.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | top-1 accuracy | 0,78364 | Release check 1.5.1, run 20261205T111608Z-c5d3679c |
| ImageNet (val) | retención top-1 | 99,814 % | Respecto al modelo original |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto pesa 88,7 MB, por lo que la huella de memoria es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el runtime `mobilint` y el formato MXQv7 apuntan a aceleradores compatibles con el toolchain de Mobilint (tag `aries-rb`), no a GPU genéricas.
- GPU consumer: por tamaño, cabe en cualquier GPU consumer moderna (RTX 3060 o superior), aunque la compatibilidad real depende del runtime.
- Opciones de despliegue: runtime `mobilint` con soporte MXQv7; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| dla102x_in1k (este) | no disponible | no aplica | 0,78364 | bsd-3-clause | MXQv7 |
| dla102x.in1k (timm original) | no disponible | no aplica | no disponible en la ficha | bsd-3-clause | safetensors (timm) |
| Otras variantes DLA de timm (dla102, dla169, dla60) | no disponible | no aplica | no disponible en la ficha | bsd-3-clause | safetensors (timm) |

La comparativa se limita a la familia DLA de `timm`, ya que no se han proporcionado datos de modelos alternativos de clasificación de imágenes en la información disponible. No se dispone de cifras de parámetros ni de precisión de las otras variantes para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases; no es un modelo generativo ni un LLM, por lo que no debe evaluarse con criterios de chat, razonamiento o código.
- La precisión declarada (0,78364 top-1) proviene de una única release check interna de Mobilint; no hay validación independiente publicada.
- El formato MXQv7 y el runtime `mobilint` restringen el despliegue a entornos compatibles; no hay pesos en safetensors ni GGUF en este repositorio.
- La licencia del checkpoint es bsd-3-clause, pero el código de `timm` es Apache-2.0; la model card advierte de que la publicación no concede derechos adicionales y que los términos del dataset de entrenamiento (ImageNet-1k) no se registraron en el onboarding.
- Riesgo de sesgo heredado de ImageNet-1k: las 1.000 clases y la distribución del dataset condicionan los errores del modelo en categorías poco representadas.
- No hay información sobre calibración, robustez ante perturbaciones ni comportamiento fuera de distribución.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/dla102x_in1k
- Modelo original en timm: https://huggingface.co/timm/dla102x.in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- README del modelo original: https://huggingface.co/timm/dla102x.in1k/blob/f4a966022cceb5abfae2f7d2cf00a7b4597396ac/README.md
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dla102x_in1k
