# mobilint/ConvNeXt_Large

## Resumen

ConvNeXt_Large de mobilint es una version cuantizada y empaquetada en formato MXQ del modelo de clasificacion de imagenes ConvNeXt Large (variante IMAGENET1K_V1) originalmente publicado en torchvision. El repositorio lo distribuye mobilint como artefacto listo para su despliegue en su toolchain de compilacion e inferencia (libreria `mobilint`, tag `aries-rb`), orientado a aceleradores de inferencia de la compania. No es un modelo de lenguaje ni un modelo generativo: es un clasificador de imagenes de 1000 clases de ImageNet.

El modelo resuelve la tarea de clasificacion de imagenes en produccion con un artefacto precompilado y verificado. Segun la model card, la release check 1.5.1 reporta una top-1 accuracy de 0,84286 sobre las 50.000 muestras de validacion de ImageNet, con una retencion del 99,85 % respecto al modelo de referencia, lo que indica una perdida minima por la cuantizacion aplicada. El artefacto pesa 203.015.388 bytes (unos 203 MB) en formato MXQv7, y el repositorio completo ocupa 3,0 GB.

Su relevancia radica en que permite desplegar ConvNeXt Large en hardware de mobilint con modos de ejecucion predefinidos (`single`, `multi`, `global4`, `global8`) y un hash SHA-256 verificable, lo que facilita la reproducibilidad en pipelines de vision por computador. La licencia BSD-3-Clause del modelo base permite uso comercial sin restricciones copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Large (red convolucional pura con diseno tipo transformer), variante IMAGENET1K_V1 de torchvision |
| Parametros totales | no disponible en la informacion proporcionada (ConvNeXt Large de referencia ronda los 197 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | cuantizacion integrada en el formato MXQv7 (esquema de inferencia `all`); no se detallan niveles de bits en la informacion disponible |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (artefacto compilado para la libreria `mobilint`); el tag del repo indica tambien `onnx` |

Datos adicionales del artefacto: tamano 203.015.388 bytes, SHA-256 `97e1824c3c48435388dff2dbcee15630dc51dafda7f795b0190af0393e9abb49`, modos soportados `single`, `multi`, `global4` y `global8`, release check 1.5.1, run `20261205T091501Z-af885797`, toolchain hash `2ce0bc8a4676`.

## Arquitectura y entrenamiento

ConvNeXt Large es una red neuronal convolucional disenada por Facebook AI Research (publicada en el paper "A ConvNet for the 2020s", 2022) que moderniza la arquitectura ResNet adoptando decisiones de diseno inspiradas en transformers: kernels de convolucion grandes (7x7), normalizacion LayerNorm en lugar de BatchNorm, funcion de activacion GELU, menos capas de normalizacion y un esquema de entrenamiento con augmentation y regularizacion similares a los usados en vision transformers. La variante IMAGENET1K_V1 es la implementacion de referencia de torchvision entrenada sobre ImageNet-1k.

La model card no detalla el numero de tokens ni la composicion del dataset de entrenamiento (se asume ImageNet-1k por la nomenclatura IMAGENET1K_V1, pero no se explicita en la informacion disponible). Tampoco se documenta el proceso de cuantizacion ni el metodo exacto de compilacion a MXQv7; solo se indica que el esquema de inferencia es `all` y que la retencion de top-1 accuracy tras la cuantizacion es del 99,85 %. No hay informacion sobre RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet (top-1 accuracy de 0,84286 sobre 50.000 muestras de validacion).
- Inferencia en cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o batching en el hardware de mobilint.
- Extraccion de representaciones visuales (el backbone ConvNeXt puede emplearse como extractor de features, aunque la model card solo documenta la cabeza de clasificacion).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en 1000 categorias con una top-1 del 84,3 %, adecuado para sistemas de moderacion de contenido, catalogacion automatica o triaje visual donde se requiera baja latencia en hardware de mobilint.
- Control de calidad industrial: integrado en lineas de inspeccion, el clasificador puede detectar categorias de producto o defectos predefinidos en imagenes de camara, aprovechando los modos `global4`/`global8` para procesar lotes en paralelo.
- Clasificacion de imagenes medicas o cientificas: como backbone preentrenado en ImageNet, puede servir de base para fine-tuning en dominios especificos (radiologia, microscopia) antes de compilar de nuevo con el toolchain de mobilint.
- Sistemas de vision en el borde (edge): el artefacto de 203 MB en MXQv7 esta pensado para aceleradores dedicados, lo que permite desplegar clasificacion en dispositivos con recursos limitados sin depender de GPU de servidor.
- Filtrado y organizacion de bibliotecas de imagenes: clasificacion automatica de grandes volumenes de fotos en categorias para motores de busqueda o sistemas de gestion documental.
- Pipeline de preetiquetado para anotacion: el modelo puede generar etiquetas iniciales sobre datasets no etiquetados, reduciendo el coste de anotacion humana antes de entrenar un modelo especifico.
- Verificacion de integridad en despliegues: el SHA-256 y los metadatos de release check permiten validar que el artefacto desplegado coincide con la version evaluada, util en entornos regulados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | top-1 accuracy | 0,84286 | Release check 1.5.1, run `20261205T091501Z-af885797` |
| ImageNet (val, 50.000 muestras) | retencion top-1 | 99,85 % | Respecto al modelo de referencia antes de cuantizar |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El artefacto MXQv7 ocupa 203.015.388 bytes (unos 203 MB), por lo que la huella en memoria del acelerador sera del orden de esa cifra mas buffers de activacion, pero no se documenta el consumo exacto.
- GPU recomendadas: no disponible. El modelo esta empaquetado para la libreria `mobilint` y el tag `aries-rb`, orientado a aceleradores de mobilint; no se especifican GPU NVIDIA o AMD compatibles.
- Cabe en consumer GPU: no disponible; al estar en formato MXQv7 (no GGUF ni safetensors estandar), no se puede confirmar su ejecucion directa en GPUs de consumo sin el runtime de mobilint.
- Opciones de despliegue: libreria `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este clasificador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/ConvNeXt_Large (MXQv7) | no disponible (ConvNeXt Large de referencia ~197 M) | no aplica | top-1 ImageNet 0,84286 | BSD-3-Clause | Hugging Face (repo mobilint) |
| ConvNeXt Large IMAGENET1K_V1 (torchvision) | ~197 M (dato de referencia, no confirmado en la model card) | no aplica | top-1 ImageNet de referencia; retencion del 99,85 % tras cuantizar | BSD-3-Clause | torchvision / PyTorch Hub |
| ConvNeXt Base IMAGENET1K_V1 (torchvision) | no disponible | no aplica | inferior a Large por tamano | BSD-3-Clause | torchvision / PyTorch Hub |
| EfficientNet-B4 (referencia de clasificacion) | no disponible | no aplica | no disponible | Apache-2.0 / BSD segun variante | torchvision |

La comparativa se limita a variantes de la misma familia porque la model card no incluye datos de otros clasificadores. Los datos de parametros de las alternativas no estan confirmados en la informacion proporcionada y se indican como referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al estar entrenado sobre ImageNet-1k, hereda los sesgos de clases y distribucion de ese dataset (predominio de categorias occidentales, desbalance entre clases).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en imagenes fuera de distribucion o de clases no representadas en ImageNet.
- Limitaciones de contexto o idioma: no aplica; es un clasificador de imagenes sin componente linguistico. La salida se limita a las 1000 clases de ImageNet.
- Restricciones de licencia: BSD-3-Clause permite uso comercial, modificacion y redistribucion con atribucion y sin endoso; no hay restricciones copyleft. Debe conservarse el aviso de copyright y la clausula de exencion de responsabilidad.
- Caveats para produccion: el artefacto esta en formato MXQv7 y depende del runtime `mobilint`; no es portable a otros frameworks sin reconversion. La model card no detalla el esquema de cuantizacion (bits, granularidad) ni el consumo de memoria, por lo que el dimensionamiento de hardware debe validarse en el entorno real. El numero de descargas (9) y likes (0) indica un modelo poco adoptado publicamente, con soporte comunitario limitado. La fecha de actualizacion (2026-12-15) y los identificadores de run son posteriores a la creacion, lo que sugiere reevaluaciones periodicas; conviene fijar el SHA-256 en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/ConvNeXt_Large
- Carpeta del modelo en el repo de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ConvNeXt_Large_IMAGENET1K_V1
- Codigo fuente del modelo base (torchvision): https://github.com/pytorch/vision
- Paper de ConvNeXt ("A ConvNet for the 2020s"): no disponible en la informacion proporcionada (referencia habitual: arXiv:2201.03545)
