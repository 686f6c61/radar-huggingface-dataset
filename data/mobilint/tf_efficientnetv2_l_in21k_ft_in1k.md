# mobilint/tf_efficientnetv2_l_in21k_ft_in1k

## Resumen

`tf_efficientnetv2_l_in21k_ft_in1k` es un modelo de clasificación de imágenes basado en EfficientNetV2-L, publicado por Mobilint como artefacto compilado en formato MXQ (MXQv7) para su acelerador ARIES-RB. El modelo deriva del checkpoint original de `timm` (`tf_efficientnetv2_l.in21k_ft_in1k`), entrenado en ImageNet-21k y ajustado finamente en ImageNet-1k, y se distribuye bajo licencia Apache-2.0.

La publicación no es un modelo generativo ni de lenguaje: es una CNN de visión para clasificación de imágenes en 1.000 clases (ImageNet-1k). Su relevancia radica en que Mobilint valida y empaqueta el checkpoint con su toolchain (release 1.5.1) y reporta una precisión top-1 de 0,86422 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,57 % respecto al modelo de referencia.

El repositorio ocupa aproximadamente 0,1 GB (136.318.587 bytes para el fichero MXQ) y soporta cuatro modos de ejecución en el acelerador: `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-L (CNN, familia EfficientNetV2) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 compilado para ARIES-RB |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el checkpoint upstream en `timm` esta en formato PyTorch/safetensors, no incluido en este repo |

## Arquitectura y entrenamiento

Se trata de una red convolucional de la familia EfficientNetV2, en su variante grande (L). EfficientNetV2 combina entrenamiento con escalado compuesto y capas convolucionales fusionadas (Fused-MBConv) para mejorar la eficiencia de entrenamiento e inferencia frente a EfficientNetV1. El checkpoint original procede de `timm` (PyTorch Image Models).

El entrenamiento declarado en la model card es: preentrenamiento en ImageNet-21k y ajuste fino en ImageNet-1k. No se detallan en la informacion disponible el numero exacto de tokens/imagenes, la composicion del dataset ni si se emplearon tecnicas de aumento o regularizacion especificas. La publicacion de Mobilint consiste en la compilacion del modelo al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`) y la verificacion de su precision en el conjunto de validacion de ImageNet.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia en el acelerador ARIES-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Extraccion de caracteristicas visuales (la arquitectura CNN subyacente lo permite, aunque la model card no lo documenta explicitamente).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de vision generativo, audio ni thinking mode.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware ARIES-RB: el modelo se ejecuta directamente en el acelerador de Mobilint con los modos `single`, `multi`, `global4` o `global8`, lo que permite desplegar un clasificador de 1.000 clases con precision top-1 del 86,4 % en ImageNet.
- Etiquetado automatico de catalogos de producto: usar el modelo para asignar categorias visuales a imagenes de inventario antes de una revision humana, aprovechando su rendimiento en ImageNet-1k como proxy de calidad en clasificacion generica.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias conocidas para descartar o enrutar contenido antes de etapas posteriores del pipeline.
- Preprocesado en sistemas de vision industrial: usar el modelo como etapa de clasificacion rapida de piezas o defectos en categorias predefinidas, siempre que las clases se alineen con las 1.000 de ImageNet o se realice un ajuste fino posterior.
- Extraccion de caracteristicas para busqueda visual: emplear las representaciones intermedias de la CNN como embedding para recuperacion de imagenes similares, aunque esta capacidad no esta documentada en la model card y requeriria validacion propia.
- Benchmark de referencia en ARIES-RB: el artefacto incluye una verificacion reproducible (run `20261205T111608Z-ff234235`) que sirve para validar el correcto funcionamiento del toolchain y del acelerador en despliegues nuevos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,86422 | validacion completa, 50.000 muestras |
| ImageNet-1k | retencion top-1 | 99,57 % | respecto al modelo de referencia |

Datos de la release check 1.5.1 (run `20261205T111608Z-ff234235`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia).

## Requisitos de hardware

- El artefacto esta compilado para el acelerador ARIES-RB de Mobilint; no se indica en la informacion disponible si puede ejecutarse en GPU convencionales.
- VRAM estimada: no disponible. El fichero MXQ ocupa 136.318.587 bytes (aproximadamente 136 MB), lo que da una cota inferior del espacio de almacenamiento necesario.
- GPU recomendadas: no disponible; el destino declarado es ARIES-RB.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: libreria `mobilint` con el runtime de ARIES-RB; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificacion CNN).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tf_efficientnetv2_l_in21k_ft_in1k` (Mobilint, MXQ) | EfficientNetV2-L | no disponible | no aplica | 86,42 % (segun release check) | Apache-2.0 | Hugging Face, formato MXQ para ARIES-RB |
| `tf_efficientnetv2_l.in21k_ft_in1k` (timm, upstream) | EfficientNetV2-L | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm), formato PyTorch |
| EfficientNetV2-L (paper original) | EfficientNetV2-L | no disponible | no aplica | no disponible en esta ficha | no disponible | Publicacion academica |

La comparativa se limita al checkpoint upstream de `timm` y al modelo original del paper; no se dispone de datos suficientes en la informacion proporcionada para comparar con otras familias (por ejemplo, ConvNeXt o ViT) con cifras verificadas.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni lenguaje natural; no debe evaluarse como LLM.
- Las clases son las 1.000 de ImageNet-1k; su uso en dominios distintos requiere ajuste fino o validacion previa.
- Riesgo de sesgo heredado del dataset ImageNet-21k/1k, con posibles sesgos de representacion y etiquetado.
- Riesgo de clasificacion erronea en imagenes fuera de distribucion o con clases no representadas en ImageNet.
- El artefacto esta compilado en MXQv7 para ARIES-RB; la portabilidad a otras plataformas no esta garantizada ni documentada.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que la publicacion no otorga derechos adicionales sobre el checkpoint upstream y que no se registraron terminos de dataset en el onboarding.
- No hay informacion sobre cuantizacion, latencia ni consumo energetico, lo que limita la planificacion de despliegues en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnetv2_l_in21k_ft_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/tf_efficientnetv2_l.in21k_ft_in1k/blob/6c44709e23420722b5b195738875471dcc34d260/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnetv2_l_in21k_ft_in1k
