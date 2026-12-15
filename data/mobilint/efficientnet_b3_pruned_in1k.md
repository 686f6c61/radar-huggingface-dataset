# mobilint/efficientnet_b3_pruned_in1k

## Resumen

`efficientnet_b3_pruned_in1k` es una variante podada del clasificador de imagenes EfficientNet-B3 entrenado sobre ImageNet-1k, publicada por Mobilint dentro de su catalogo de modelos compilados para su runtime `mobilint` (carpeta `aries-rb/`). El modelo original procede de la libreria `timm` (huggingface/pytorch-image-models) y se distribuye aqui en formato propietario MXQv7, orientado a despliegue en el hardware de aceleracion de Mobilint.

El checkpoint incluido en este repositorio ocupa 13.344.737 bytes (aproximadamente 12,7 MiB) y ha sido validado con la release check 1.5.1 sobre el conjunto de validacion completo de ImageNet (50.000 muestras), obteniendo una top-1 accuracy de 0,79762, lo que equivale a una retencion del 98,64 % respecto al modelo de referencia. Soporta cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).

Su relevancia es acotada pero practica: no es un modelo de proposito general, sino un artefacto de inferencia empaquetado para un runtime concreto, util para quien despliegue clasificacion de imagenes en el stack de Mobilint y necesite una referencia de precision verificada. La licencia declarada es Apache-2.0, heredada del codigo de `timm` y de la model card del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B3 (red convolucional con compound scaling), variante pruned |
| Parametros totales | no disponible (el paquete MXQv7 ocupa 13.344.737 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles de ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el origen es un checkpoint `timm` |

## Arquitectura y entrenamiento

EfficientNet-B3 es una red neuronal convolucional que aplica compound scaling para balancear profundidad, anchura y resolucion de entrada de forma conjunta. La variante `pruned` reduce canales o bloques del modelo base para disminuir coste computacional manteniendo la mayor parte de la precision. El modelo fue entrenado sobre ImageNet-1k (1.000 clases) dentro del ecosistema `timm`, y en este repositorio se publica unicamente el artefacto compilado para el runtime de Mobilint.

No hay informacion disponible sobre el numero exacto de tokens o imagenes vistas durante el entrenamiento, la composicion detallada del dataset, ni sobre tecnicas de ajuste fino, destilacion o aumento de datos empleadas. Tampoco se documenta el procedimiento de poda (criterio de seleccion de canales, porcentaje de reduccion ni recuperacion de precision tras el pruning). El unico dato de entrenamiento declarado en la model card es `imagenet-1k`.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (etiquetas estandar de ImageNet).
- Inferencia en cuatro modos de ejecucion declarados: `single`, `multi`, `global4` y `global8`.
- Ejecucion mediante el runtime `mobilint` sobre el formato MXQv7, con soporte de compilacion `inference_scheme: all`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de vision generativo ni de salida en lenguaje natural: la salida es una distribucion de probabilidad sobre clases.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Mobilint: el modelo se carga directamente en el runtime `mobilint` en formato MXQv7, sin necesidad de convertir pesos desde PyTorch, lo que simplifica el despliegue en dispositivos compatibles.
- Etiquetado automatico de conjuntos de datos: con una top-1 de 0,79762 en ImageNet, es adecuado para pre-etiquetar imagenes y filtrar por confianza antes de una revision humana.
- Moderacion y filtrado de contenido visual: clasificacion rapida de imagenes entrantes en categorias conocidas de ImageNet para disparar reglas de negocio o revisiones.
- Sistemas de recuperacion y busqueda visual: uso del modelo como extractor de caracteristicas o como clasificador previo para indexar imagenes por categoria.
- Control de calidad en pipelines industriales: deteccion de categorias de objetos o defectos cuando las clases relevantes estan cubiertas por ImageNet-1k.
- Aplicaciones en el borde (edge) con recursos limitados: un artefacto de unos 12,7 MiB permite clasificacion de baja latencia en dispositivos con memoria reducida.
- Validacion de despliegue y benchmarking interno: el repositorio incluye run_id, hash de toolchain y hashes del conjunto de evaluacion, lo que lo hace util como referencia reproducible de precision en el runtime.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,79762 | ImageNet (val) | 50.000 |
| Retencion de top-1 respecto al modelo de referencia | 98,64 % | ImageNet (val) | 50.000 |

Datos de la release check 1.5.1, run `20261205T111608Z-f239b082`, toolchain `2ce0bc8a4676`. No se han publicado en la informacion disponible resultados de otros benchmarks (top-5 accuracy, throughput, latencia) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 13.344.737 bytes (aproximadamente 12,7 MiB), por lo que el peso en memoria es muy reducido.
- GPU recomendadas: no disponible. El modelo esta empaquetado para el runtime `mobilint` y el hardware de aceleracion de Mobilint (`aries-rb`), no para GPU genericas.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para CUDA ni para tarjetas como RTX 4090.
- Opciones de despliegue: runtime `mobilint` con formato MXQv7. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de modelos de lenguaje y no aplican a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet_b3_pruned_in1k (este) | no disponible | imagen (resolucion no documentada) | 0,79762 (50000 muestras) | Apache-2.0 | Hugging Face, formato MXQv7 |
| EfficientNet-B3 (timm, sin podar) | no disponible en la informacion | imagen | no disponible en la informacion | Apache-2.0 (timm) | Hugging Face, formato PyTorch |
| Otras variantes EfficientNet de timm | no disponible en la informacion | imagen | no disponible en la informacion | Apache-2.0 (timm) | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas (ResNet, ConvNeXt, ViT u otras variantes de EfficientNet). La unica comparacion posible es con el checkpoint original de `timm`, del que este artefacto deriva y respecto al cual retiene el 98,64 % de la top-1 accuracy segun la propia model card.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; cualquier categoria fuera de ese vocabulario no se reconoce.
- Riesgo de alucinacion en el sentido de falsos positivos: al ser un clasificador, siempre asigna una de las 1.000 clases con cierta probabilidad, incluso ante imagenes fuera de distribucion.
- No hay informacion sobre sesgos del checkpoint podado ni sobre el impacto de la poda en clases concretas; la metrica global de top-1 no refleja el rendimiento por clase.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de `timm` sigue siendo aplicable y que la publicacion no otorga derechos adicionales. No se registraron terminos especificos del dataset ImageNet-1k en el onboarding.
- El formato MXQv7 es propietario y esta ligado al runtime `mobilint`; no es portable a otros frameworks sin una conversion no documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado del repo es 0.0 GB, lo que sugiere un artefacto muy pequeno pero tambien una adopcion nula; conviene verificar la integridad con el SHA-256 publicado (`254b6636c296ae4323fd4f3903abd20d91eadb4b3ee36f54495d06cb29d4b229`).
- No se documentan requisitos de hardware, latencia ni throughput, por lo que cualquier estimacion de rendimiento en produccion debe medirse directamente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientnet_b3_pruned_in1k
- Checkpoint original en timm: https://huggingface.co/timm/efficientnet_b3_pruned.in1k
- README del checkpoint original: https://huggingface.co/timm/efficientnet_b3_pruned.in1k/blob/e694248cb75d9cd5eaee87f61e9c95afff95d6b8/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnet_b3_pruned_in1k
