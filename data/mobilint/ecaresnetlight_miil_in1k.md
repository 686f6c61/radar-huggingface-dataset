# mobilint/ecaresnetlight_miil_in1k

## Resumen

`ecaresnetlight_miil_in1k` es un modelo de clasificacion de imagenes publicado por Mobilint, derivado del checkpoint `ecaresnetlight.miil_in1k` de la libreria `timm` (PyTorch Image Models) de Hugging Face. Se trata de una red convolucional de la familia ECA-ResNet (ResNet con bloques de atencion por canal, "Efficient Channel Attention") en su variante "light", entrenada sobre ImageNet-1K con el esquema de preentrenamiento multi-etapa de timm (`miil`, mask-image-then-initialize).

El modelo se distribuye en formato MXQ (MXQv7), el formato propietario de compilacion de Mobilint, orientado a su runtime y a aceleradores de la familia Aries (etiqueta `aries-rb`). Incluye modos de ejecucion `single`, `multi`, `global4` y `global8`, lo que sugiere variantes de paralelizacion o reparto por nucleos/dispositivos en el runtime de Mobilint. El checkpoint compilado ocupa 33.085.814 bytes (aproximadamente 33 MB) y alcanza un top-1 de 0,80484 (80,48 %) sobre las 50.000 imagenes de validacion de ImageNet.

Su relevancia es acotada: no es un modelo nuevo desde el punto de vista de arquitectura, sino una reempaquetado y verificacion de release de un backbone clasico de vision para el ecosistema de inferencia de Mobilint. Resulta util para quien necesite un clasificador ImageNet compacto con licencia Apache-2.0 y artefacto ya compilado para el runtime de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ECA-ResNet (familia `eca_resnet`, variante `light`) |
| Parametros totales | no disponible (checkpoint compilado de 33.085.814 bytes; no se indica el numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes; no procesa texto) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQ (MXQv7); el checkpoint original de timm no se incluye en este repo |
| Entrada / tarea | Clasificacion de imagenes (ImageNet-1K, 1.000 clases) |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| Variante | `baseline-setcal` |
| SHA-256 | `137b98f4e900d1efca3b5b265de4038610a8d89c0e9b9be5352df2245e1bca2c` |

## Arquitectura y entrenamiento

La arquitectura subyacente es ECA-ResNet, una ResNet clasica en la que los modulos de atencion por canal (ECA, Efficient Channel Attention) se insertan en los bloques residuales para recalibrar la importancia de cada canal con un coste computacional minimo (convolucion 1D de kernel pequeno sobre el pooling global). La variante `light` reduce el numero de canales y capas respecto a las versiones estandar de ResNet, buscando un compromiso entre precision y coste de inferencia. El checkpoint procede de `timm/ecaresnetlight.miil_in1k`, entrenado con el procedimiento `miil` de timm (masked image modeling seguido de fine-tuning supervisado) sobre ImageNet-1K.

No se detallan en la informacion disponible el numero exacto de tokens/imagenes vistas, la composicion del dataset (mas alla de ImageNet-1K), ni si hubo tecnicas de aumento, destilacion o regularizacion especificas. Tampoco se documenta el proceso de compilacion a MXQv7 ni el esquema de cuantizacion aplicado por el toolchain de Mobilint (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-adc8fd3d`). El campo `retention_percent` indica que el modelo compilado retiene el 98,87 % del top-1 accuracy respecto a la referencia, lo que sugiere una perdida de precision moderada por la compilacion/cuantizacion.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1K.
- Extraccion de caracteristicas visuales (backbone convolucional) para tareas downstream como deteccion, segmentacion o recuperacion, si el runtime lo permite.
- Inferencia compilada para el runtime de Mobilint (formato MXQv7) con modos `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.
- No se documentan capacidades de vision-lenguaje, deteccion de objetos, segmentacion ni audio.

## Casos de uso

- Clasificacion de imagenes en produccion con el runtime de Mobilint: el modelo llega ya compilado a MXQv7 y verificado en release check, por lo que puede desplegarse directamente en los aceleradores Aries soportados sin pasar por el proceso de compilacion.
- Filtrado y moderacion de contenido visual: con un top-1 de 80,48 % en ImageNet-1K y 33 MB de peso, es adecuado para prefiltrar imagenes por categoria en pipelines de moderacion antes de un modelo mas costoso.
- Etiquetado automatico de datasets: clasificacion masiva de imagenes en 1.000 categorias para preanotar conjuntos de datos y reducir el trabajo manual.
- Backbone para fine-tuning en tareas de vision especificas: al ser una ECA-ResNet compacta con licencia Apache-2.0, puede servir como inicializacion para clasificacion de dominio (medico, industrial, satelital) cuando se dispone del checkpoint original de timm.
- Sistemas de vision embebidos: el tamano reducido (33 MB compilado) y la naturaleza CNN lo hacen apto para dispositivos con recursos limitados en el ecosistema Mobilint.
- Recuperacion de imagenes por similitud: usando las representaciones intermedias del backbone para indexar y buscar imagenes visualmente similares.
- Control de calidad industrial: clasificacion de piezas o defectos en lineas de produccion donde se requiera baja latencia y un modelo de huella pequena.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto |
|---|---|---|---|
| ImageNet-1K | Top-1 accuracy | 0,80484 (80,48 %) | 50.000 muestras de validacion |
| ImageNet-1K | Retencion top-1 tras compilacion | 98,87 % | respecto a la referencia |

Protocolo: `imagenet/imagenet-top1@1`, evaluacion sobre `imagenet/val/all-50000`. No se han publicado resultados de otros benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto compilado ocupa 33.085.814 bytes (unos 33 MB), por lo que el peso en memoria es muy reducido.
- GPU recomendadas: no se especifican. El modelo esta orientado a aceleradores de la familia Aries de Mobilint (etiqueta `aries-rb`), no a GPU genericas.
- Compatibilidad con GPU consumer: no disponible; al estar en formato MXQv7 y requerir el runtime de Mobilint, no se puede ejecutar directamente con PyTorch, ONNX Runtime, vLLM ni llama.cpp.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7; modos `single`, `multi`, `global4` y `global8`. Para el checkpoint original de timm, se usaria PyTorch/timm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ecaresnetlight_miil_in1k` (Mobilint) | ECA-ResNet light | no disponible (33 MB compilado) | Imagen 224x224 (estandar timm) | 80,48 % top-1 ImageNet-1K | Apache-2.0 | MXQv7 en HF; runtime Mobilint |
| `ecaresnetlight.miil_in1k` (timm) | ECA-ResNet light | no disponible en la info | Imagen 224x224 | Referencia (retencion 98,87 %) | Apache-2.0 | PyTorch en HF (timm) |
| ResNet-18 (referencia) | ResNet | ~11,7 M | Imagen 224x224 | ~69,8 % top-1 ImageNet-1K | BSD/Apache-2.0 | Amplia (PyTorch, ONNX, etc.) |
| ResNet-50 (referencia) | ResNet | ~25,6 M | Imagen 224x224 | ~76,1 % top-1 ImageNet-1K | BSD/Apache-2.0 | Amplia |

Nota: los valores de ResNet-18 y ResNet-50 son referencias conocidas de la literatura y no provienen de la informacion proporcionada; se incluyen solo como contexto orientativo. No se dispone de datos de parametros ni de otros benchmarks del modelo de Mobilint.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes en 1.000 clases de ImageNet-1K; no generaliza a categorias fuera de ese vocabulario sin fine-tuning.
- No procesa texto, audio ni video; no tiene capacidades de razonamiento, generacion ni tool calling.
- El artefacto esta en formato MXQv7 y requiere el runtime de Mobilint; no es portable a PyTorch, ONNX Runtime, TensorRT ni otros motores sin el toolchain del fabricante.
- La cuantizacion aplicada en la compilacion no esta documentada; el top-1 de 80,48 % supone una retencion del 98,87 % frente a la referencia, pero no se detalla el regimen numerico (INT8, FP16, etc.).
- Riesgo de sesgo heredado de ImageNet-1K: las clases y la distribucion del dataset introducen sesgos conocidos de ese benchmark.
- La licencia Apache-2.0 cubre el codigo de timm y la model card del checkpoint; el uso de datos de ImageNet-1K puede estar sujeto a terminos adicionales no registrados en el onboarding ("No dataset terms finding was recorded").
- Publicacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni de soporte comunitario.
- El campo `tamano del repo` aparece como 0.0 GB pese a que el checkpoint pesa 33 MB; posible inconsistencia de metadatos en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ecaresnetlight_miil_in1k
- Checkpoint original de timm: https://huggingface.co/timm/ecaresnetlight.miil_in1k
- Repositorio timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ecaresnetlight_miil_in1k
