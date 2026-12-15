# mobilint/fbnetv3_g_ra2_in1k

## Resumen

`mobilint/fbnetv3_g_ra2_in1k` es una publicacion de Mobilint de un clasificador de imagenes basado en FBNetV3-G, la variante de mayor capacidad de la familia FBNetV3, originalmente desarrollada mediante busqueda de arquitecturas neuronales (NAS) en el ecosistema `timm` (PyTorch Image Models) de Hugging Face. El modelo se distribuye como artefacto ONNX/MXQ (`MXQv7`) listo para el runtime `aries-rb` de Mobilint, no como pesos PyTorch convencionales, y esta entrenado sobre ImageNet-1k.

Su relevancia practica es acotada pero clara: se trata de un checkpoint de clasificacion de imagenes de 21,49 MB con una precision top-1 de 0,81748 sobre las 50.000 imagenes de validacion de ImageNet, verificado con la release check 1.5.1 de la herramienta de Mobilint. Es un modelo pensado para despliegue en hardware de borde/acelerado con el toolchain de Mobilint, con licencia Apache-2.0 heredada del checkpoint original de `timm`.

No es un modelo de lenguaje ni multimodal generativo: no tiene parametros activos tipo MoE, no soporta tool calling, agentes ni conversacion. Su unica tarea es clasificacion de imagenes en 1.000 clases de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN FBNetV3-G (familia FBNetV3, disenada por NAS; variante `g` con `ra2` como esquema de aumento de datos en el nombre del checkpoint) |
| Parametros totales | no disponible (el repo declara 21.493.127 bytes de artefacto MXQ, no numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen; resolucion de entrada no disponible) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 de Mobilint; modos de ejecucion `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin etiquetas de idioma) |
| Licencia | Apache-2.0 (checkpoint original de `timm`; codigo `timm` Apache-2.0) |
| Formato de pesos | MXQv7 (artefacto de Mobilint, tag `onnx`); SHA-256 `9c620f5066d89dc5eeba3b1892a7433aba9e2f5f01ad6c29694c588b4dbb92d3` |

## Arquitectura y entrenamiento

FBNetV3 es una familia de redes convolucionales descubiertas mediante busqueda de arquitecturas neuronales sobre un espacio de diseno que incluye bloques residuales y operaciones eficientes. La variante `g` es la de mayor escala de la familia y el sufijo `ra2` del checkpoint original (`timm/fbnetv3_g.ra2_in1k`) hace referencia al esquema de aumento de datos (RandAugment con dos operaciones) empleado en el entrenamiento en `timm`. El dataset de entrenamiento declarado en la model card es ImageNet-1k.

No se documenta en la informacion disponible el numero de tokens ni de imagenes de entrenamiento, la composicion del dataset, ni si hubo tecnicas de ajuste fino adicionales (RLHF/DPO no aplican a un clasificador). La innovacion tecnica destacable de esta publicacion no es la arquitectura en si, sino el empaquetado: Mobilint convierte el checkpoint de `timm` a su formato MXQv7 y lo valida con su release check 1.5.1 (run `20261205T111608Z-8bc8e294`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validacion de ImageNet, reportando una retencion de precision del 99,65 % respecto al modelo de referencia.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia en el runtime `aries-rb` de Mobilint con cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.
- Ejecucion sobre el artefacto MXQv7 (tag `onnx`), orientado a despliegue en el toolchain de Mobilint.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, audio ni video.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware de borde: el modelo se carga como artefacto MXQv7 en el runtime `aries-rb` de Mobilint y devuelve una etiqueta ImageNet-1k por imagen; su tamano de 21,49 MB y su precision top-1 de 0,81748 lo hacen adecuado para pipelines de vision embebida donde no cabe un modelo mayor.
- Filtrado y moderacion de contenido por categoria visual: usando las clases de ImageNet-1k (por ejemplo, armas, animales, vehiculos), se puede prefiltrar un flujo de imagenes antes de un modelo mas costoso o de revision humana.
- Etiquetado automatico de datasets: generar pseudo-etiquetas ImageNet-1k para preentrenar o curar un corpus de imagenes propio, aprovechando la licencia Apache-2.0 y el bajo coste de inferencia.
- Clasificacion de imagenes en aplicaciones de inventario y retail: reconocimiento de categorias de producto que coincidan con clases de ImageNet-1k (por ejemplo, tipos de fruta, prendas o electrodomesticos) como primer nivel de un sistema de catalogacion.
- Benchmark de despliegue en el toolchain de Mobilint: el propio modelo sirve para validar la release check 1.5.1 y comparar los modos `single`, `multi`, `global4` y `global8` en terminos de precision y rendimiento antes de portar otros modelos.
- Deteccion de escenas y objetos en camaras de vigilancia o domotica: clasificacion por fotograma de categorias de ImageNet-1k como primer filtro para activar alertas o grabaciones.
- Evaluacion comparativa de modelos de vision: usar la precision top-1 de 0,81748 sobre 50.000 muestras de ImageNet como referencia para comparar variantes de FBNetV3 u otros clasificadores en el mismo pipeline.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Protocolo |
|---|---|---|---|
| ImageNet-1k (validacion, 50.000 muestras) | top-1 accuracy | 0,81748 | `imagenet/imagenet-top1@1`, `imagenet/val/all-50000` |
| Retencion respecto al modelo de referencia | top-1 accuracy | 99,65136406855694 % | release check 1.5.1 |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, latencia, throughput) ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 21.493.127 bytes (unos 21,5 MB), pero la memoria de trabajo depende de la resolucion de entrada, del tamano de lote y del modo de ejecucion (`single`, `multi`, `global4`, `global8`), datos no publicados.
- GPU recomendadas: no disponible. El modelo esta empaquetado para el runtime `aries-rb` de Mobilint, no para GPUs de proposito general; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no se especifica soporte para GPUs consumer ni el backend de ejecucion.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con el artefacto MXQv7 (modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/fbnetv3_g_ra2_in1k` | no disponible (artefacto MXQ de 21,49 MB) | imagen; resolucion no disponible | top-1 0,81748 en ImageNet-1k (50.000 muestras) | Apache-2.0 | publico en Hugging Face, formato MXQv7 |
| `timm/fbnetv3_g.ra2_in1k` | no disponible | imagen; resolucion no disponible | no disponible en la informacion proporcionada | Apache-2.0 | publico en Hugging Face, pesos PyTorch de `timm` |
| Otras variantes de FBNetV3 en `timm` | no disponible | imagen | no disponible | Apache-2.0 | publico en Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado solo con ImageNet-1k, hereda los sesgos de etiquetado y de representacion de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar con alta confianza una clase incorrecta cuando la imagen cae fuera de las 1.000 clases de ImageNet-1k.
- Limitaciones de contexto o idioma: no aplica contexto textual; las etiquetas de salida son las 1.000 clases de ImageNet-1k, en ingles, y no hay soporte multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; la model card indica que la licencia upstream de `timm` sigue siendo aplicable y que la publicacion no concede derechos adicionales. No se registro un finding de terminos del dataset de entrenamiento (ImageNet-1k), lo que conviene verificar antes de un uso comercial.
- Caveat de produccion: el modelo solo se distribuye como artefacto MXQv7 para el runtime `aries-rb` de Mobilint; no hay pesos en safetensors ni GGUF en este repositorio, por lo que no es directamente desplegable en frameworks estandar sin el toolchain de Mobilint.
- El repositorio declara 0 descargas y 0 likes y un tamano de repo de 0.0 GB, lo que sugiere una publicacion reciente y sin validacion de la comunidad; conviene reproducir la evaluacion antes de adoptarlo.
- La resolucion de entrada, el numero de parametros y los requisitos de memoria no estan documentados, lo que dificulta estimar coste de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/fbnetv3_g_ra2_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/fbnetv3_g.ra2_in1k
- Repositorio `timm`: https://github.com/huggingface/pytorch-image-models
- Licencia `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/fbnetv3_g_ra2_in1k
