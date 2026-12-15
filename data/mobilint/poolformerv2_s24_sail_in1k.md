# mobilint/poolformerv2_s24_sail_in1k

## Resumen

`poolformerv2_s24_sail_in1k` es un modelo de clasificacion de imagenes de la familia PoolFormerV2, publicado por Mobilint como artefacto empaquetado en su formato propietario MXQ (MXQv7) para su plataforma de aceleracion `aries-rb`. El checkpoint original procede de la libreria `timm` (PyTorch Image Models) de Hugging Face, concretamente de la variante `timm/poolformerv2_s24.sail_in1k`, y se distribuye aqui en una version compilada y verificada con la toolchain interna de Mobilint (release 1.5.1).

El modelo resuelve clasificacion de imagenes sobre las 1000 clases de ImageNet-1k y esta pensado para despliegue en hardware de inferencia de Mobilint, no para entrenamiento ni para uso generico en PyTorch. Su relevancia es acotada: se trata de un artefacto de despliegue con metricas verificadas (top-1 accuracy de 0,80204 sobre las 50000 imagenes de validacion de ImageNet), util para quien necesite ejecutar un backbone de vision eficiente en el stack `aries-rb`, pero sin valor para quien no use esa plataforma.

La arquitectura PoolFormerV2 sustituye la atencion por operaciones de pooling como mecanismo de mezcla de tokens, lo que reduce coste computacional y memoria frente a un Vision Transformer clasico manteniendo una precision competitiva en tareas de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PoolFormerV2 (transformer sin atencion, con pooling como operador de mezcla de tokens) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); checkpoint original en timm/PyTorch no incluido en este repo |

Datos adicionales del artefacto: tamano de 36 219 452 bytes, SHA-256 `107dfb91176193243cf174f7af4afede20b4d4f495343bfb9ec98ba92a1a1122`, modos de ejecucion soportados `single`, `multi`, `global4` y `global8`.

## Arquitectura y entrenamiento

PoolFormerV2 es una variante de la familia PoolFormer, que propone usar capas de pooling (average pooling con kernel y stride definidos) como sustituto de la self-attention en un backbone tipo MetaFormer. La mezcla de informacion entre tokens se realiza mediante pooling local en lugar de atencion global, lo que elimina el coste cuadratico de la atencion y reduce el numero de parametros y operaciones. La variante `s24` corresponde a una configuracion de tamano pequeno dentro de la familia, y el sufijo `sail_in1k` indica que el checkpoint fue entrenado sobre ImageNet-1k con el esquema de entrenamiento de `timm` (SAIL, un procedimiento de destilacion/entrenamiento asistido por modelos mas grandes).

No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, de la composicion detallada del dataset mas alla de ImageNet-1k, ni de si se aplicaron etapas de ajuste fino adicionales. Tampoco se documenta en esta ficha ningun mecanismo de decodificacion especulativa ni innovacion de inferencia mas alla del propio empaquetado MXQ.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales como backbone (uso potencial, no documentado explicitamente en la model card).
- Inferencia optimizada en la plataforma `aries-rb` de Mobilint mediante el formato MXQv7.
- Ejecucion en cuatro modos de compilacion: `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision y clasificacion.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware `aries-rb`: el modelo se carga como artefacto MXQv7 y se ejecuta con la toolchain de Mobilint, con una precision verificada de 0,80204 top-1 sobre ImageNet-1k, adecuada para tareas de etiquetado automatico de imagenes en el borde.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias de ImageNet para descartar o enrutar contenido antes de un pipeline posterior.
- Organizacion automatica de bibliotecas de imagenes: etiquetar lotes de fotografias en las 1000 clases de ImageNet para indexacion y busqueda por categoria.
- Control de calidad en linea de produccion industrial: usar el modelo como clasificador de defectos o categorias visuales cuando las clases de interes esten alineadas con las de ImageNet o tras un ajuste fino posterior.
- Prototipado de pipelines de vision en el stack de Mobilint: validar el flujo de compilacion MXQ y los modos `single`/`multi`/`global4`/`global8` antes de desplegar modelos mayores.
- Benchmark de referencia en evaluaciones internas: emplear la metrica top-1 de 0,80204 sobre las 50000 imagenes de validacion como linea base reproducible (run `20261205T091500Z-37e28bec`, toolchain `2ce0bc8a4676`) para comparar configuraciones de compilacion.
- Extraccion de embeddings visuales para tareas downstream: reutilizar el backbone PoolFormerV2 como extractor de caracteristicas en clasificacion, recuperacion o deteccion, siempre que se disponga del checkpoint original en timm.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto de evaluacion |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,80204 | 50000 muestras de validacion |
| ImageNet-1k | retencion top-1 | 99,3189 % | respecto al checkpoint de referencia |

La evaluacion corresponde al release check 1.5.1, run `20261205T091500Z-37e28bec`, toolchain `2ce0bc8a4676`, sobre el conjunto `imagenet/val/all-50000`. No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, transfer learning en CIFAR, deteccion o segmentacion) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto MXQv7 ocupa 36,2 MB en disco, por lo que el requisito de memoria en el acelerador `aries-rb` sera del orden de decenas de MB, pero no se documenta la cifra exacta.
- GPU recomendadas: el modelo esta empaquetado para la plataforma `aries-rb` de Mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 no es directamente ejecutable en CUDA sin la toolchain de Mobilint.
- Opciones de despliegue: runtime de Mobilint para `aries-rb` con los modos `single`, `multi`, `global4` y `global8`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a este modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poolformerv2_s24_sail_in1k (este) | no disponible | imagen (clasificacion) | top-1 0,80204 en ImageNet-1k | Apache-2.0 | repo Hugging Face de Mobilint, formato MXQv7 |
| timm/poolformerv2_s24.sail_in1k | no disponible | imagen (clasificacion) | checkpoint de referencia (retencion 99,32 %) | Apache-2.0 | Hugging Face, pesos PyTorch/timm |
| Otras variantes PoolFormerV2 de timm | no disponible | imagen (clasificacion) | no disponible | Apache-2.0 | Hugging Face, timm |

No se dispone en la informacion proporcionada de datos numericos de modelos comparables de otras familias (por ejemplo, ResNet, DeiT o Swin) para establecer una comparativa cuantitativa. La unica comparacion directa documentada es con el checkpoint original de timm, del que este artefacto retiene el 99,3189 % de la precision top-1.

## Limitaciones y advertencias

- El modelo solo realiza clasificacion en las 1000 clases de ImageNet-1k; no es un modelo generativo ni un LLM, por lo que no debe evaluarse con criterios de modelos de lenguaje.
- El artefacto se distribuye en formato propietario MXQv7 y depende de la toolchain y el runtime de Mobilint (`aries-rb`); no es directamente utilizable en PyTorch, ONNX Runtime o TensorRT sin conversion.
- La model card no documenta sesgos especificos, pero al estar entrenado sobre ImageNet-1k hereda los sesgos de clases y de representacion de ese dataset.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea con alta confianza en imagenes fuera de dominio.
- No se documentan terminos de uso del dataset de entrenamiento (ImageNet-1k); la licencia Apache-2.0 cubre el codigo de timm y el checkpoint, pero la publicacion no otorga derechos adicionales sobre los datos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de uso de ImageNet-1k para el modelo derivado.
- No se documenta soporte multilingue ni de idiomas porque no aplica; las etiquetas de salida son las clases de ImageNet.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el artefacto no incluye el checkpoint original en PyTorch, solo el MXQ compilado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/poolformerv2_s24_sail_in1k
- Checkpoint original en timm: https://huggingface.co/timm/poolformerv2_s24.sail_in1k
- Model card original (commit): https://huggingface.co/timm/poolformerv2_s24.sail_in1k/blob/c90dab7b6ff1d65e35ec5522312580a4cbe74b37/README.md
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/poolformerv2_s24_sail_in1k
