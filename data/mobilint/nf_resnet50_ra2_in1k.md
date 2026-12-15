# mobilint/nf_resnet50_ra2_in1k

## Resumen

`nf_resnet50_ra2_in1k` es un modelo de clasificacion de imagenes publicado por Mobilint a partir del checkpoint `timm/nf_resnet50.ra2_in1k` del repositorio `pytorch-image-models` (timm). Se trata de una red ResNet-50 con los ajustes de normalizacion por lotes de NFNet ("Scaled Residual Networks" / NF-ResNet, variante `ra2` con reentrenamiento augmentado de RandAugment) entrenada sobre ImageNet-1k. El modelo original se distribuye como checkpoint de clasificacion de imagenes y Mobilint lo republica en su formato propietario MXQv7 para su acelerador Aries-RB.

La relevancia de esta publicacion no esta en la arquitectura —ResNet-50 es un estandar bien conocido desde 2015— sino en el empaquetado y la verificacion: Mobilint incluye un informe de release check reproducible con hash de toolchain, SHA-256 del binario (26 933 844 bytes) y una evaluacion completa sobre las 50 000 imagenes de validacion de ImageNet, con una top-1 accuracy de 0,80494 (80,49 %). Es, por tanto, un artefacto orientado a despliegue en hardware de inferencia especifico mas que un modelo de proposito general.

El repo ocupa 0,0 GB segun Hugging Face (el binario MXQ pesa unos 26,9 MB), no registra descargas ni likes en el momento de la consulta y se publico el 15 de diciembre de 2026. La licencia declarada es Apache-2.0, heredada del codigo de timm y de la model card del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 con normalizacion NFNet (NF-ResNet), variante ra2 (RandAugment reentrenado) |
| Parametros totales | no disponible (ResNet-50 estandar ~25,6 M; no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen unica) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es un binario MXQv7 ya compilado para Aries-RB |
| Idiomas soportados | no aplica (entrada de imagen, salida de etiquetas de clase ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el checkpoint upstream de timm no se incluye en este repo |
| Tamano del artefacto | 26 933 844 bytes (SHA-256 `594b87d6892adec4fe092752319cfea9d932facad5ee9e79b991942993b6f3db`) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Entrada / salida | Imagen RGB -> vector de 1000 clases (ImageNet-1k) |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet-50 clasica (bloques residuales bottleneck, 50 capas) modificada con las tecnicas de normalizacion introducidas en NFNet: normalizacion de activaciones por escala y normalizacion de pesos convolucionales, que permiten entrenar sin BatchNorm. La variante `ra2` de timm indica que el modelo se reentreno con RandAugment en su configuracion "ra2", un esquema de aumentacion de datos mas agresivo que el entrenamiento original de ResNet-50. El dataset de entrenamiento declarado en la model card es ImageNet-1k.

No se dispone de informacion sobre el numero exacto de epochs, el regimen de optimizacion, el uso de tecnicas de regularizacion adicionales (mixup, cutmix, label smoothing) ni sobre si hubo fases de ajuste fino. Tampoco se documenta el proceso de compilacion a MXQv7: la model card solo indica que el binario se genero con el toolchain `2ce0bc8a4676` de Mobilint en la release 1.5.1 (run `20261205T111608Z-89512f09`) y que se soportan los cuatro modos de ejecucion mencionados. La evaluacion se realizo sobre el conjunto de validacion completo de ImageNet (`imagenet/val/all-50000`), con hashes de anotaciones y de lista de muestras registrados en el JSON de release.

## Capacidades

- Clasificacion de imagenes en 1000 categorias de ImageNet-1k.
- Inferencia sobre una imagen individual (modo `single`) o en lotes (modos `multi`, `global4`, `global8`), lo que permite procesar varias imagenes por pasada segun el modo de ejecucion del acelerador.
- Extraccion de caracteristicas de imagen: al ser una ResNet-50, las activaciones intermedias pueden emplearse como embeddings para tareas de recuperacion o clasificacion transferida, aunque la model card no documenta explicitamente esta capacidad.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues: es un clasificador puro de vision.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Aries-RB: el binario MXQv7 esta compilado y verificado para el acelerador de Mobilint, por lo que puede desplegarse directamente en dispositivos con ese chip para etiquetar imagenes en 1000 categorias con una accuracy top-1 del 80,49 %.
- Filtrado y moderacion de contenido visual: usar la salida de 1000 clases como senal previa para descartar o marcar imagenes en pipelines de subida de contenido, aprovechando la baja latencia esperada de un ResNet-50 compilado.
- Clasificacion de productos en catalogos de comercio electronico: mapear imagenes de producto a categorias ImageNet y combinarlas con reglas de negocio para el enrutado de inventario.
- Etiquetado automatico de conjuntos de datos: preanotar imagenes a gran escala con un modelo de 26,9 MB antes de una revision humana, reduciendo el coste de anotacion en proyectos de vision.
- Extraccion de embeddings para busqueda visual: usar las activaciones de la penultima capa como vector de caracteristicas para indexar imagenes y recuperar similares, aunque esta aplicacion requiere acceso a capas intermedias no documentadas en la model card.
- Benchmark de referencia en evaluacion de aceleradores: el informe de release check con top-1 accuracy, hashes y toolchain permite reproducir y comparar el rendimiento del hardware Aries-RB frente a otras plataformas de inferencia.
- Clasificacion en el borde (edge) con recursos limitados: el tamano de 26,9 MB del binario y la naturaleza compacta de ResNet-50 lo hacen adecuado para dispositivos con poca memoria, siempre que dispongan del runtime de Mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,80494 (80,49 %) | 50 000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-89512f09` |
| ImageNet-1k | Retencion de top-1 | 99,799 % | 50 000 muestras | Respecto al checkpoint upstream, segun `retention_percent` |

No se han publicado resultados de otros benchmarks (top-5, throughput, latencia) en la informacion disponible. El dato de retencion del 99,799 % indica que la compilacion a MXQv7 apenas degrada la precision respecto al modelo original de timm.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un ResNet-50 en precision FP32 ocupa aproximadamente 100 MB de pesos; el binario MXQv7 publicado pesa 26,9 MB, lo que sugiere cuantizacion o compresion interna, pero no se documenta el tipo.
- GPU recomendadas: el artefacto esta compilado para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con GPU NVIDIA, AMD u otras.
- Cabe en GPU consumer: no disponible. El formato MXQv7 no es un formato estandar (safetensors, GGUF, ONNX) y requiere el runtime de Mobilint, por lo que no puede cargarse directamente en una RTX 4090 u otra GPU consumer sin conversion.
- Opciones de despliegue: runtime de Mobilint con soporte para MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, aunque la etiqueta `onnx` aparece en los tags del repo sin que la model card explique su relacion con el binario MXQ.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `mobilint/nf_resnet50_ra2_in1k` | no disponible (~25,6 M estimado) | Imagen 224x224 (no confirmado) | 80,49 % | Apache-2.0 | MXQv7 | Hugging Face, runtime Mobilint |
| `timm/nf_resnet50.ra2_in1k` | ~25,6 M (no confirmado en la informacion) | Imagen | no disponible en la informacion | Apache-2.0 | safetensors / PyTorch (checkpoint timm) | Hugging Face, timm |
| ResNet-50 estandar (torchvision) | ~25,6 M | Imagen 224x224 | ~76,1 % (referencia habitual, no verificada en esta ficha) | BSD-3-Clause | PyTorch | torchvision |

La comparativa se limita al modelo upstream de timm, del que este artefacto deriva, y a la ResNet-50 clasica de torchvision como referencia de la misma familia. No se dispone de datos de benchmarks de terceros en la informacion proporcionada para comparar con arquitecturas mas modernas (ConvNeXt, EfficientNet, ViT).

## Limitaciones y advertencias

- El artefacto esta compilado exclusivamente para el acelerador Aries-RB de Mobilint en formato MXQv7; no es portable a GPU o CPU sin el toolchain del fabricante.
- La model card no documenta el tipo de cuantizacion aplicada ni el impacto de la compilacion en precision mas alla de la retencion del 99,799 % en top-1.
- La licencia Apache-2.0 se hereda del codigo de timm y de la model card del checkpoint original; la model card advierte de que "la publicacion no concede derechos adicionales" y no se registraron terminos del dataset ImageNet-1k en el onboarding, lo que puede afectar al uso comercial de los pesos entrenados con ese dataset.
- Al ser un clasificador de ImageNet-1k, hereda los sesgos de dicho dataset: clases desequilibradas, etiquetas culturalmente sesgadas y ausencia de categorias fuera de las 1000 clases.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de dominio; no hay mecanismo de absteccion documentado.
- No soporta texto, multiples idiomas, tool calling ni agentes; cualquier uso fuera de clasificacion de imagen unica o en lote requiere modelos adicionales.
- El repo no registra descargas ni likes y se publico el 15 de diciembre de 2026, por lo que no hay evidencia de uso en produccion por parte de la comunidad.
- No se documenta el preprocesado exacto (tamano de recorte, normalizacion, interpolacion) necesario para reproducir el 80,49 % de top-1.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/nf_resnet50_ra2_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/nf_resnet50.ra2_in1k/tree/5ed33a6dd11ab0a5d6dece3c5b6948e05a465241
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/nf_resnet50_ra2_in1k
