# mobilint/seresnet33ts_ra2_in1k

## Resumen

`seresnet33ts_ra2_in1k` es un modelo de clasificacion de imagenes derivado de la arquitectura SE-ResNet-33ts con el esquema de aumento de datos RandAugment2 y preentrenado sobre ImageNet-1k. El repositorio, publicado por Mobilint, redistribuye el checkpoint original de `timm` (PyTorch Image Models) compilado en formato MXQv7 para su despliegue en el runtime propio de la compania (etiqueta `aries-rb`).

No se trata de un modelo de lenguaje sino de una red convolucional de vision para clasificacion de imagenes en 1000 clases. Su relevancia practica radica en que ofrece un checkpoint ya compilado y verificado (release check 1.5.1) con una precision top-1 de 0,80078 sobre las 50.000 imagenes de validacion de ImageNet, lo que permite desplegarlo en el hardware y el toolchain de Mobilint sin pasar por el proceso de conversion.

El modelo se distribuye con licencia Apache-2.0 heredada del codigo de `timm` y del checkpoint original, y ocupa aproximadamente 21,2 MB en disco (21.208.603 bytes), lo que lo hace adecuado para inferencia en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNet-33ts (red convolucional residual con bloques Squeeze-and-Excitation, variante "ts" de timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato propietario MXQv7; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); checkpoint original en PyTorch via timm |
| Tamano del artefacto | 21.208.603 bytes (~21,2 MB) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 | `e22b7df28149ed04fd184982558ee87012b6a1a69b3a32bd60a1e45015afcb51` |
| Categoria | senet (clasificacion de imagenes) |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SE-ResNet-33ts, una red neuronal convolucional residual con bloques Squeeze-and-Excitation que recalibran los canales de las caracteristicas mediante atencion por canal. La variante "ts" de `timm` corresponde a una configuracion concreta de profundidad y anchura de la familia ResNet con modulos SE, y el sufijo `ra2` indica que el preentrenamiento empleo RandAugment2 como politica de aumento de datos.

El entrenamiento se realizo sobre ImageNet-1k (1000 clases), segun indica la model card. No se proporcionan datos sobre el numero de epocas, el optimizador, la composicion exacta del dataset ni si hubo tecnicas adicionales como destilacion o recorte de pesos. El checkpoint redistribuido ha sido compilado por Mobilint al formato MXQv7 con el toolchain `2ce0bc8a4676` y verificado en el release check 1.5.1 (run `20261205T111608Z-e9173787`), con un esquema de inferencia `all`.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales para tareas downstream (deteccion, segmentacion, recuperacion de imagenes) mediante la eliminacion de la cabeza de clasificacion, aunque esto requiere acceso al checkpoint original de timm, no al MXQv7.
- Inferencia en modos `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de ejecucion en el runtime de Mobilint.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente discriminativo de vision.
- No dispone de capacidades multilingues ni de procesamiento de audio o video.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge: el artefacto de ~21 MB y su formato compilado para el runtime de Mobilint permiten ejecutar inferencia local en hardware de bajo consumo para tareas de etiquetado automatico de fotos o control de calidad visual.
- Filtrado y moderacion de contenido: clasificar imagenes entrantes en categorias de ImageNet para detectar contenido no deseado en pipelines de subida de usuarios, con latencia baja gracias al tamano reducido del modelo.
- Organizacion automatica de bibliotecas de imagenes: etiquetar lotes de fotografias en 1000 categorias para indexacion y busqueda dentro de aplicaciones de gestion de medios.
- Vision por computador en robotica o IoT: usar el modelo como clasificador de bajo coste en sistemas embebidos que necesitan reconocer objetos cotidianos sin conexion a la nube.
- Baseline para evaluacion de modelos de vision: al ser un checkpoint estandar de timm con precision top-1 documentada de 0,80078 en ImageNet, sirve como referencia reproducible para comparar compilaciones o cuantizaciones en el toolchain de Mobilint.
- Preetiquetado en pipelines de anotacion: generar etiquetas iniciales sobre grandes volumenes de imagenes para acelerar el trabajo de anotadores humanos antes de entrenar un modelo especifico de dominio.
- Clasificacion de imagenes medicas o industriales de baja complejidad: aunque no esta especializado, puede servir como punto de partida con fine-tuning sobre el checkpoint original para dominios acotados.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles provienen del release check de Mobilint sobre el conjunto de validacion de ImageNet (50.000 muestras):

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| Top-1 accuracy | 0,80078 (80,08 %) | ImageNet val, 50.000 muestras | `imagenet/imagenet-top1@1` |
| Retencion top-1 | 99,126 % | ImageNet val | respecto al checkpoint de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa ~21,2 MB, por lo que la huella de memoria es muy reducida y cabe en practicamente cualquier acelerador.
- GPU recomendadas: no se especifican; el modelo esta orientado al runtime y hardware de Mobilint (etiqueta `aries-rb`), no a GPU de proposito general.
- Cabe en GPU consumer: si, por su tamano (decenas de MB), aunque el formato MXQv7 no es directamente ejecutable en GPUs estandar sin el toolchain de Mobilint; para GPU convencional habria que usar el checkpoint original de timm en PyTorch.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 (modos `single`, `multi`, `global4`, `global8`); para el checkpoint original, `timm` sobre PyTorch, exportable a ONNX u otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seresnet33ts_ra2_in1k (este) | no disponible | no aplica | 0,80078 (release check Mobilint) | Apache-2.0 | Hugging Face (mobilint) y timm |
| Checkpoint original timm `seresnet33ts.ra2_in1k` | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| Otras variantes SE-ResNet de timm (p. ej. seresnet50) | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a la familia de checkpoints de timm porque no se han proporcionado datos de modelos alternativos de otras familias (EfficientNet, ConvNeXt, ViT) en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de clasificacion de imagenes en 1000 clases fijas de ImageNet; no generaliza a categorias fuera de ese vocabulario sin reentrenamiento.
- Riesgo de sesgo heredado del dataset ImageNet-1k: las clases y su distribucion reflejan sesgos de recoleccion de datos de esa base, con posibles disparidades por categoria y contexto cultural.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion o de dominios muy distintos a ImageNet.
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain y runtime; no es portable directamente a frameworks estandar como PyTorch, ONNX Runtime o TensorRT sin conversion.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicacion no otorga derechos adicionales sobre el codigo y el checkpoint originales de timm, que mantienen su propia licencia.
- No se han documentado terminos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene revisar antes de un despliegue comercial.
- No hay informacion sobre cuantizacion, precision numerica ni metricas de latencia, por lo que el rendimiento real en produccion debe medirse en el hardware objetivo.
- El modelo no procesa texto, audio ni video; cualquier uso fuera de clasificacion de imagenes requiere otro componente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/seresnet33ts_ra2_in1k
- Checkpoint original en timm: https://huggingface.co/timm/seresnet33ts.ra2_in1k/blob/3b1a426b7d3d36b087c8c8a63a78c5cad3d7ebd0/README.md
- Repositorio de codigo timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnet33ts_ra2_in1k
