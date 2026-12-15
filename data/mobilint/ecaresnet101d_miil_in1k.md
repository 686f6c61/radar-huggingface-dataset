# mobilint/ecaresnet101d_miil_in1k

## Resumen

`ecaresnet101d_miil_in1k` es un modelo de clasificacion de imagenes basado en ECA-ResNet-101d, una variante de ResNet-101 con modulos de atencion de canal eficiente (ECA, Efficient Channel Attention), preentrenado en ImageNet-1k con la receta de entrenamiento `miil_in1k` de la libreria timm. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face, y esta ficha corresponde a una republicacion realizada por Mobilint orientada a su runtime y aceleradores Aries-RB.

La version publicada por Mobilint no distribuye los pesos en formato PyTorch, sino compilados en el formato propietario MXQv7 (carpeta `aries-rb/`), con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`. El artefacto ocupa unos 50 MB (50 158 949 bytes) y el repositorio completo 0,1 GB.

Su relevancia es acotada pero practica: se trata de un backbone de vision clasico, ligero y con licencia Apache-2.0, util como clasificador de proposito general o como extractor de caracteristicas en pipelines de vision por computador sobre hardware de borde o aceleradores especificos de Mobilint. No es un modelo generativo ni multimodal; es un clasificador discriminativo de 1000 clases de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECA-ResNet-101d (CNN residual con Efficient Channel Attention) |
| Parametros totales | no disponible (no se indica el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el upstream timm usa pesos PyTorch/safetensors, no incluidos aqui |
| Entrada | imagenes RGB (resolucion de entrada no especificada en la informacion) |
| Salida | 1000 clases de ImageNet-1k |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Tamano del artefacto | 50 158 949 bytes (~50 MB) |
| SHA-256 | `f050e0f0794b8443b7672155c2478f85606ecca61d368a6ce8a8d11b6ea8b254` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ECA-ResNet-101d: una red neuronal convolucional residual de 101 capas en la que los bloques residuales incorporan modulos ECA (Efficient Channel Attention). Estos modulos aplican una convolucion 1D de tamano de kernel pequeno sobre la agregacion global de cada canal para recalibrar la importancia de los canales con un coste computacional minimo, mejorando la representacion sin incrementar de forma apreciable el numero de parametros ni las operaciones.

El entrenamiento se realizo sobre ImageNet-1k (1000 clases) siguiendo la receta `miil_in1k` de timm. La informacion disponible no detalla el numero de tokens/epocas, la composicion exacta del dataset, el uso de aumento de datos, ni si hubo tecnicas de regularizacion especificas mas alla de las propias de la receta timm. Tampoco se documenta el proceso de compilacion a MXQv7 ni el esquema de cuantizacion aplicado por el toolchain de Mobilint (release check 1.5.1, toolchain hash `2ce0bc8a4676`, run `20261205T111608Z-a0063fe3`).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (backbone convolucional) para tareas downstream como deteccion, segmentacion o recuperacion de imagenes, si se reutiliza la representacion intermedia.
- Inferencia compilada para el runtime de Mobilint y aceleradores Aries-RB, con modos `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, audio ni video.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware de borde: el modelo compilado en MXQv7 (~50 MB) puede desplegarse en dispositivos con recursos limitados para etiquetar imagenes en 1000 categorias con una precision top-1 de 0,82348, adecuado cuando el objetivo es un clasificador compacto y con licencia permisiva.
- Filtrado y moderacion de contenido visual: como primera etapa de un pipeline que descarta o etiqueta imagenes por categoria antes de un analisis mas costoso, aprovechando su bajo coste de inferencia.
- Organizacion automatica de bibliotecas de imagenes: etiquetado de fotos o activos digitales por clase para indexacion y busqueda, usando la salida de 1000 clases como metadatos.
- Backbone para transfer learning en vision: reutilizar la representacion de ECA-ResNet-101d como extractor de caracteristicas congelado o ajustado finamente en tareas especificas (clasificacion medica, industrial, agricola) cuando se dispone del checkpoint upstream en timm.
- Control de calidad industrial: clasificacion de piezas o productos en categorias de defecto/no defecto reentrenando la cabeza sobre el backbone, siempre que se obtenga el modelo en un formato entrenable (el MXQv7 no es apto para fine-tuning directo).
- Evaluacion comparativa de aceleradores: el modelo sirve como referencia reproducible para medir latencia y throughput de los modos `single`, `multi`, `global4` y `global8` en el runtime de Mobilint y validar el toolchain de compilacion.

## Benchmarks y rendimiento

Datos de evaluacion del release check 1.5.1 sobre ImageNet (50 000 muestras, conjunto `imagenet/val/all-50000`, protocolo `imagenet/imagenet-top1@1`):

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 0,82348 (82,35 %) |
| Retencion top-1 respecto al modelo de referencia | 99,24 % |
| Muestras evaluadas | 50 000 |
| Dataset | ImageNet-1k (validacion) |

Nota: la retencion del 99,24 % indica que la version compilada en MXQv7 conserva practicamente toda la precision del checkpoint upstream; el valor exacto de top-1 del modelo timm original no se detalla en la informacion proporcionada. No se han publicado resultados de otros benchmarks (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa ~50 MB, por lo que el modelo compilado es muy ligero y cabe en memoria de dispositivos de borde.
- GPU recomendadas: el modelo esta compilado para el runtime de Mobilint y aceleradores Aries-RB; no se proporcionan recomendaciones para GPU de proposito general (A100, H100, RTX 4090) en la informacion disponible.
- Compatibilidad con GPU de consumo: no confirmada; al tratarse de un formato propietario MXQv7, no es directamente ejecutable en PyTorch/CUDA sin el toolchain de Mobilint.
- Opciones de despliegue: runtime de Mobilint con los modos `single`, `multi`, `global4` y `global8`. Para el checkpoint upstream en timm, despliegue estandar con PyTorch, ONNX Runtime o TensorRT (no incluido en este repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ecaresnet101d_miil_in1k` (esta ficha) | no disponible | imagen (resolucion no especificada), 1000 clases | top-1 82,35 % (MXQv7, ImageNet) | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/ecaresnet101d.miil_in1k` (upstream) | ~44,5 M (referencia de la arquitectura ResNet-101, no confirmado en la informacion) | imagen, 1000 clases | no disponible en la informacion | Apache-2.0 | Hugging Face (pesos PyTorch) |
| ResNet-101 clasico (ImageNet-1k) | ~44,5 M (referencia, no confirmado) | imagen, 1000 clases | no disponible en la informacion | variable segun implementacion | amplia |

La comparativa se limita a variantes de la misma familia ECA-ResNet-101d; no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no se pueden establecer comparaciones numericas fiables.

## Limitaciones y advertencias

- Modelo exclusivamente discriminativo: no genera texto, no razona y no procesa lenguaje; cualquier uso fuera de clasificacion de imagenes requiere reentrenamiento o adaptacion.
- El artefacto publicado esta en formato propietario MXQv7, ligado al runtime de Mobilint y a aceleradores Aries-RB; no es directamente utilizable en PyTorch, ONNX Runtime o vLLM sin el toolchain correspondiente.
- No se documenta el esquema de cuantizacion aplicado, por lo que el impacto de la compilacion en precision fuera de ImageNet-1k no esta caracterizado (la retencion del 99,24 % solo cubre top-1 en ImageNet).
- Riesgo de sesgo heredado del dataset ImageNet-1k: las 1000 clases y su distribucion pueden introducir sesgos de representacion y errores en categorias poco frecuentes o visualmente ambiguas.
- La resolucion de entrada, el preprocesado exacto (media/desviacion, recorte) y el numero de parametros no estan especificados en la informacion disponible; es necesario consultar el repositorio upstream de timm para reproducir la inferencia correctamente.
- Licencia Apache-2.0 permisiva para uso comercial, pero la publicacion de Mobilint no concede derechos adicionales sobre el modelo upstream; se recomienda revisar los terminos del dataset ImageNet-1k para usos comerciales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente (creada el 2026-12-15) sin validacion comunitaria extensa.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/mobilint/ecaresnet101d_miil_in1k
- Modelo upstream en timm: https://huggingface.co/timm/ecaresnet101d.miil_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ecaresnet101d_miil_in1k
