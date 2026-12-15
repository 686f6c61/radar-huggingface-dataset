# mobilint/maxvit_rmlp_tiny_rw_256_sw_in1k

## Resumen

`maxvit_rmlp_tiny_rw_256_sw_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura MaxViT, publicado por mobilint como una conversion a su formato MXQ (MXQv7) del checkpoint original de `timm` (`maxvit_rmlp_tiny_rw_256.sw_in1k`). El modelo original se entreno sobre ImageNet-1k y esta disenado para clasificar imagenes de 256x256 pixeles en las 1000 clases de ImageNet.

La publicacion de mobilint no introduce un modelo nuevo, sino un artefacto empaquetado y verificado para su toolchain (release check 1.5.1) con modos de ejecucion `single`, `multi`, `global4` y `global8`, orientado a despliegue en el acelerador Aries-RB de mobilint. El repo ocupa aproximadamente 0,1 GB e incluye el archivo MXQ con SHA-256 `388e28330f646e2abcc74d022b37fbe09c16167fc13e4a0d0a8b46be4468b811` (50.866.125 bytes).

Es relevante para desarrolladores que necesiten un clasificador de imagenes compacto con licencia Apache-2.0 y un checkpoint ya validado en hardware de mobilint, con una precision top-1 de 0,84184 sobre las 50.000 imagenes de validacion de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (multiaxis vision transformer con atencion por bloques y rejilla) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 256x256) |
| Tipos de cuantizacion | no disponible (formato MXQv7 empaquetado) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto de mobilint); checkpoint original en timm |

## Arquitectura y entrenamiento

MaxViT (Multi-Axis Vision Transformer) combina atencion local por ventanas con atencion global en rejilla, alternando ambos ejes para capturar dependencias de corto y largo alcance con coste computacional reducido. La variante `rmlp_tiny_rw_256_sw_in1k` corresponde a un modelo "tiny" con atencion por ventanas desplazadas (sw, shifted window), resolucion de entrada 256x256, y cabezas MLP con capas de "relative MLP" (rmlp). El checkpoint procede del repositorio `pytorch-image-models` (timm) de Hugging Face.

El entrenamiento se realizo sobre ImageNet-1k segun la model card original. No se dispone de informacion sobre el numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de ajuste fino adicionales (RLHF/DPO no aplican a un clasificador de vision). La publicacion de mobilint no documenta entrenamiento propio; se limita a empaquetar y verificar el checkpoint original en su toolchain, reportando una retencion de precision top-1 del 99,94 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Entrada de imagen de 256x256 pixeles.
- Ejecucion en el acelerador Aries-RB de mobilint mediante el formato MXQv7.
- Modos de inferencia soportados: `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio o video.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware Aries-RB: el modelo se despliega como artefacto MXQv7 ya verificado, con precision top-1 de 0,84184 en ImageNet, adecuado para pipelines de etiquetado automatico en el acelerador de mobilint.
- Filtrado y moderacion de contenido visual: al clasificar imagenes en 1000 categorias, puede usarse como primera etapa para descartar o enrutar imagenes antes de modelos mas costosos.
- Catalogacion automatica de productos: para inventarios con categorias alineadas con ImageNet, el modelo ofrece una linea base rapida y de bajo coste.
- Preprocesado en pipelines de vision: como extractor de etiquetas para alimentar sistemas de busqueda o recomendacion.
- Validacion de calidad de imagen en entornos industriales: deteccion de categorias de objetos en lineas de produccion con el acelerador Aries-RB.
- Benchmarking de la toolchain de mobilint: el modelo sirve como referencia reproducible (release check 1.5.1, run `20261205T111608Z-8755b13e`) para validar el rendimiento del compilador y del hardware.
- Investigacion en vision por computador: como checkpoint timm estandar para comparar arquitecturas MaxViT frente a alternativas en tareas de clasificacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet | top-1 accuracy | 0,84184 | 50.000 muestras de validacion |
| ImageNet | retencion top-1 | 99,9383 % | respecto al modelo de referencia |

Los datos provienen del release check 1.5.1 de mobilint (run `20261205T111608Z-8755b13e`, toolchain `2ce0bc8a4676`) sobre `imagenet/val/all-50000`. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto MXQv7 ocupa 50.866.125 bytes (~48,5 MiB), por lo que el modelo es muy compacto y cabe en cualquier acelerador o GPU moderna.
- GPU recomendadas: el modelo esta empaquetado para el acelerador Aries-RB de mobilint; para ejecucion en GPU convencional seria necesario usar el checkpoint original de timm.
- Cabe en GPU consumer: si, el tamano del checkpoint (0,1 GB de repo) es compatible con cualquier GPU consumer, aunque no se documenta el soporte de ejecucion fuera de Aries-RB.
- Opciones de despliegue: toolchain de mobilint con formato MXQv7; para el checkpoint original de timm, las opciones habituales de PyTorch/timm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxvit_rmlp_tiny_rw_256_sw_in1k (este) | no disponible | 256x256 | top-1 0,84184 en ImageNet | Apache-2.0 | Hugging Face (mobilint) |
| maxvit_rmlp_tiny_rw_256.sw_in1k (timm original) | no disponible | 256x256 | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| Otras variantes MaxViT de timm | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros autores (por ejemplo, ConvNeXt o Swin); se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre ImageNet-1k hereda los sesgos de clase y dominio de ese dataset.
- Riesgo de alucinacion: no aplica como tal, pero la clasificacion puede ser erronea en imagenes fuera de la distribucion de ImageNet.
- Limitaciones de contexto o idioma: sin capacidades de texto ni multilingues; la entrada es exclusivamente una imagen de 256x256.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; la model card original de timm declara Apache-2.0 y el codigo de timm tambien es Apache-2.0. No se registraron terminos especificos del dataset de entrenamiento (ImageNet-1k) en el onboarding, por lo que conviene revisar los terminos de ImageNet para usos comerciales.
- Caveats para produccion: el artefacto MXQv7 esta orientado al acelerador Aries-RB de mobilint; fuera de ese hardware no se garantiza su ejecucion. La publicacion no documenta cuantizacion, latencia ni throughput, y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/maxvit_rmlp_tiny_rw_256_sw_in1k
- Checkpoint original en timm: https://huggingface.co/timm/maxvit_rmlp_tiny_rw_256.sw_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_rmlp_tiny_rw_256_sw_in1k
