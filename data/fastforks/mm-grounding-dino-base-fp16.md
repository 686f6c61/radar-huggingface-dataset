# fastforks/mm-grounding-dino-base-fp16

## Resumen

`fastforks/mm-grounding-dino-base-fp16` es una conversion a precision FP16 del checkpoint `openmmlab-community/mm_grounding_dino_base_o365v1_goldg_v3det`, una implementacion de MM-Grounding-DINO (OpenMMLab) distribuida en formato compatible con la libreria Transformers. No es un modelo de lenguaje generativo, sino un detector de objetos de tipo *open-set* basado en vision y lenguaje: recibe una imagen y una lista de categorias en texto libre y devuelve cajas delimitadoras con su etiqueta correspondiente, sin necesidad de reentrenamiento por cada conjunto de clases.

El modelo original se desarrolla en el ecosistema MMDetection de OpenMMLab y se publica bajo licencia Apache-2.0. La variante `base` emplea un backbone de vision de tamano base y una torre de texto (text tower) que codifica las consultas textuales; el checkpoint de origen se entreno sobre la combinacion de datasets O365v1, GoldG y V3Det, tal como indica su nombre. La conversion realizada por FastForks el 17 de diciembre de 2026 reduce el peso del checkpoint de 936,06 MB a 690,01 MB sin reentrenar, manteniendo en FP32 los vectores y los tensores sensibles a la precision (incluida la torre de texto y la proyeccion de texto).

Su relevancia practica radica en la reduccion de almacenamiento y ancho de banda de descarga (un 26,3 % menos) manteniendo, segun la validacion del autor, salidas de referencia identicas a las del checkpoint original en inferencia CUDA FP16 sobre una NVIDIA RTX 5060 Ti. Es util para quienes despliegan deteccion guiada por texto en pipelines de vision por computador y quieren un checkpoint mas ligero sin sacrificar fidelidad numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MM-Grounding-DINO (detector open-set basado en transformer con torre de texto y backbone de vision; familia DETR/Grounding DINO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision y lenguaje para deteccion, no de texto generativo) |
| Tipos de cuantizacion | FP16 (con vectores y tensores sensibles a precision en FP32) |
| Idiomas soportados | no disponibles (las consultas textuales dependen de la torre de texto del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo de 0,7 GB; libreria declarada `fastforks`; pipeline no disponible; 0 descargas y 0 likes en el momento de la consulta; modelo base `openmmlab-community/mm_grounding_dino_base_o365v1_goldg_v3det`.

## Arquitectura y entrenamiento

El modelo subyacente es MM-Grounding-DINO, una variante de la familia Grounding DINO distribuida por OpenMMLab dentro de MMDetection. Se trata de una arquitectura de deteccion open-set que combina un backbone de vision con una torre de texto y un decoder de tipo transformer con consultas, capaz de alinear regiones de la imagen con descripciones textuales arbitrarias para producir cajas delimitadoras y etiquetas. El sufijo del checkpoint base (`o365v1_goldg_v3det`) indica que el entrenamiento del modelo original utilizo los conjuntos Objects365 v1, GoldG y V3Det; no se dispone en la informacion proporcionada del numero exacto de tokens, imagenes, epocas ni de si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector).

La aportacion concreta de esta ficha es la conversion de precision realizada por FastForks sin reentrenamiento: se transforma el checkpoint de origen a FP16 manteniendo en FP32 los vectores y determinados tensores sensibles a la precision, entre ellos `model.text_backbone.`, `model.text_projection.` y `bbox_embed.`. La validacion publicada en la model card reporta que, en una NVIDIA RTX 5060 Ti, los modos `portable` (1255 tensores) y `kernels` (1327 tensores) producen tensores materializados del runner y salidas de referencia identicas al cargar el checkpoint de origen y el convertido para inferencia CUDA FP16. El script de conversion (`convert_fp16.py`) y los metadatos con URLs y hashes de los ficheros companeros se distribuyen junto al modelo.

## Capacidades

- Deteccion de objetos open-set: localiza y clasifica objetos a partir de consultas textuales en lenguaje natural, sin requerir un conjunto fijo de clases predefinido.
- Deteccion guiada por texto: acepta listas de categorias o frases descriptivas como entrada y devuelve cajas delimitadoras asociadas a cada consulta.
- Alineacion vision-lenguaje: la torre de texto y la proyeccion de texto permiten relacionar regiones de la imagen con conceptos expresados en texto.
- Inferencia en FP16: reduce el peso del checkpoint y el uso de memoria respecto al original, con salidas equivalentes segun la validacion del autor.
- Compatibilidad con el ecosistema FastForks: una descarga CUDA FP16 nueva selecciona automaticamente esta copia y FastForks obtiene por separado los ficheros companeros del modelo original.
- No dispone de generacion de texto, razonamiento conversacional, tool calling ni capacidades de agentes: es un modelo de vision para deteccion, no un modelo de lenguaje.
- Capacidades multilingues: no disponibles en la informacion proporcionada; dependen de la torre de texto del checkpoint base.

## Casos de uso

- Deteccion de objetos con clases personalizadas sin reentrenamiento: en un pipeline de inspeccion industrial, se pasan al modelo las descripciones textuales de los defectos o piezas a localizar (por ejemplo, "grieta", "tornillo suelto") y se obtienen las cajas delimitadoras correspondientes, evitando anotar y entrenar un detector especifico para cada linea de produccion.
- Anotacion asistida de datasets: el modelo propone cajas y etiquetas a partir de una lista de categorias en texto, que un equipo de datos revisa y corrige; al ser open-set, sirve para conjuntos con taxonomias nuevas o cambiantes.
- Analisis de imagenes en comercio electronico: localizacion de productos, accesorios o partes de un articulo descritos en texto libre para generar recortes, validar catalogos o comprobar la presencia de elementos en la imagen.
- Moderacion y revision de contenido visual: deteccion de elementos descritos mediante consultas textuales (objetos prohibidos, marcas, senales) en flujos de imagenes, con la ventaja de poder ajustar las categorias sin reentrenar el modelo.
- Robótica y percepcion abierta: localizacion de objetos referidos por instrucciones en lenguaje natural ("la taza roja", "la caja junto a la puerta") para tareas de manipulacion o navegacion asistida.
- Despliegue con restricciones de almacenamiento o ancho de banda: al reducir el checkpoint de 936,06 MB a 690,01 MB, es adecuado para entornos donde el peso del modelo o la descarga son limitantes, siempre que se use un cliente FastForks que liste este fichero en la model card.
- Procesamiento por lotes en GPU de gama media: la validacion sobre una RTX 5060 Ti con inferencia CUDA FP16 indica que el modelo puede ejecutarse en tarjetas de consumo, lo que permite integrarlo en servidores de inferencia modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica validacion reportada en la model card es de equivalencia numerica entre el checkpoint original y el convertido, no de precision de deteccion:

| Modo | Tensores | Llamadas de referencia | Resultado |
|---|---:|---:|---|
| portable | 1255 | 1 | Tensores materializados y salidas de referencia identicos al checkpoint de origen |
| kernels | 1327 | 1 | Tensores materializados y salidas de referencia identicos al checkpoint de origen |

La prueba se realizo en una NVIDIA RTX 5060 Ti con inferencia CUDA FP16. No se proporcionan metricas como AP, mAP, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 690,01 MB en FP16, por lo que el peso de los parametros ocupa aproximadamente 0,7 GB y el consumo total dependera del tamano de la imagen de entrada y del modo de ejecucion (portable o kernels).
- GPU recomendadas: no se especifican en la informacion disponible. La unica GPU mencionada en la validacion es una NVIDIA RTX 5060 Ti, donde el autor confirma que la inferencia CUDA FP16 funciona con resultados equivalentes al checkpoint original.
- Cabe en GPU de consumo: si, segun la validacion del autor en una RTX 5060 Ti; no se detallan otros modelos de tarjeta.
- Opciones de despliegue: la model card indica el uso de una version de FastForks que liste este fichero en la model card, con seleccion automatica de esta copia en una descarga CUDA FP16 nueva. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de este tipo segun la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/mm-grounding-dino-base-fp16` | no disponible | no aplica | Sin benchmarks publicados; equivalencia numerica con el checkpoint base en FP16 | Apache-2.0 | Hugging Face (repo de 0,7 GB) |
| `openmmlab-community/mm_grounding_dino_base_o365v1_goldg_v3det` (modelo base) | no disponible | no aplica | Checkpoint de referencia; el convertido reproduce sus salidas en FP16 | Apache-2.0 | Hugging Face (checkpoint de 936,06 MB) |
| Otras variantes de MM-Grounding-DINO de OpenMMLab | no disponible | no aplica | no disponible | Apache-2.0 (segun el proyecto MMDetection) | Hugging Face / GitHub de OpenMMLab |

La comparativa se limita al modelo base y a variantes de la misma familia, ya que la informacion proporcionada no incluye datos de modelos alternativos como Grounding DINO original u otros detectores open-set.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona de forma conversacional y no soporta tool calling ni agentes.
- La precision numerica de la conversion solo se ha validado en una NVIDIA RTX 5060 Ti con inferencia CUDA FP16; no se reportan validaciones en otras GPU, en CPU ni en otros modos de ejecucion.
- Los vectores y tensores sensibles a la precision permanecen en FP32, por lo que el modelo no es FP16 puro y el ahorro de memoria es parcial.
- Para obtener el comportamiento completo es necesario usar un cliente FastForks que liste este fichero y que descargue por separado los ficheros companeros del modelo original; el uso con otras librerias no esta documentado.
- Los terminos de los datos de entrenamiento son independientes de la licencia Apache-2.0 del modelo; la model card indica que no se redistribuyen imagenes ni anotaciones.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (falsos positivos en deteccion), cobertura de idiomas ni rendimiento en dominios distintos a los de entrenamiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- Para precision completa debe usarse el checkpoint original; esta copia esta pensada para reducir descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/mm-grounding-dino-base-fp16
- Modelo base: https://huggingface.co/openmmlab-community/mm_grounding_dino_base_o365v1_goldg_v3det
- Checkpoint de origen (safetensors): https://huggingface.co/openmmlab-community/mm_grounding_dino_base_o365v1_goldg_v3det/resolve/6f52a61753b22842954209e4b190b22135c57bf0/model.safetensors
- Model card del modelo base: https://huggingface.co/openmmlab-community/mm_grounding_dino_base_o365v1_goldg_v3det/blob/6f52a61753b22842954209e4b190b22135c57bf0/README.md
- Proyecto MMDetection (OpenMMLab): https://github.com/open-mmlab/mmdetection/tree/cfd5d3a985b0249de009b67d04f37263e11cdf3d
- Script de conversion FastForks: https://github.com/kleinicke/fastforks/blob/3c1baa01253404098c2dee8b076b9db661efb42a/tools/convert_fp16.py
- Repositorio FastForks: https://github.com/kleinicke/fastforks
