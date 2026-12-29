# BPHoops/ram-plus-onnx-int8

## Resumen

RAM++ (Recognize Anything Plus) en su version ONNX cuantizada a INT8. Se trata de un export del modelo RAM++ original de Xinyu1205, una arquitectura de etiquetado y reconocimiento de imagenes de proposito general basada en un backbone Swin-L a resolucion 384x384. El modelo resuelve el problema del etiquetado abierto de imagenes (open-set image tagging): dado un tensor de imagen, devuelve logits sobre un vocabulario de 4.585 etiquetas, lo que permite reconocer objetos, atributos y relaciones sin reentrenamiento.

Este repositorio concreto (`BPHoops/ram-plus-onnx-int8`) es una copia sin modificaciones del archivo de `anakhiu/ram-plus-onnx-int8`, que a su vez cuantiza dinamicamente a INT8 el export ONNX de `CannotFindObject/RAM_ONNX` sobre los pesos originales de RAM++. Es relevante para desarrolladores porque reduce el peso del modelo a aproximadamente 873 MB en un unico `.onnx`, facilitando el despliegue en CPU y en entornos sin dependencias de PyTorch.

No es un modelo generativo ni conversacional: es un clasificador multitoma. No se dispone de informacion publicada sobre rendimiento cuantizado ni sobre el soporte multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer Large (Swin-L), backbone de vision con head de clasificacion multitoma |
| Parametros totales | no disponible (el modelo base RAM++ con Swin-L ronda cientos de millones, sin cifra confirmada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija `[1, 3, 384, 384]`) |
| Tipos de cuantizacion | INT8 dinamico (archivo `ram_plus_int8.onnx`); existe build fp16 en `BPHoops/ram-plus-batch-fp16` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un fichero, 872.789.856 bytes) |

Entrada y salida segun la model card:

| Aspecto | Valor |
|---|---|
| Entrada | tensor `float32` de forma `[1, 3, 384, 384]` |
| Salida | logits `float32` de forma `[1, 4585]` |
| SHA-256 del fichero | `44836da6724dcbdd7446632599c190426af96bd47d4457d47d876b019e10f8bd` |
| Tamano del repositorio | 0.9 GB |
| Pipeline | `image-classification` |
| Libreria | `onnx` |

## Arquitectura y entrenamiento

El modelo es una exportacion de RAM++ (Recognize Anything Plus model), cuyo backbone es un Swin Transformer Large a 384x384, seguido de un modulo de etiquetado multitoma que produce 4.585 logits correspondientes al vocabulario de etiquetas de RAM++. La informacion disponible no detalla el dataset de entrenamiento, el numero de tokens ni el uso de tecnicas de ajuste como RLHF o DPO, ya que se trata de un modelo puramente discriminativo de vision.

La innovacion de este repositorio no esta en la arquitectura sino en el proceso de conversion: se parte del export ONNX a float (`CannotFindObject/RAM_ONNX`) y se aplica cuantizacion dinamica a INT8 (`anakhiu/ram-plus-onnx-int8`), manteniendo sin cambios las entradas y salidas del grafo. El archivo resultante no incluye la lista de etiquetas ni los umbrales: la model card indica explicitamente que estos deben tomarse sin cambios del proyecto RAM++ original.

## Capacidades

- Etiquetado de imagenes de vocabulario abierto sobre 4.585 etiquetas, en un unico pase por imagen.
- Clasificacion multitoma: la salida son 4.585 logits crudos, lo que permite aplicar los umbrales del proyecto RAM++ para seleccionar etiquetas por imagen.
- Reconocimiento de objetos, atributos y categorias de proposito general segun el vocabulario de RAM++.
- Entrada de imagen fija a 384x384 (tensor `float32`), por lo que se requiere preprocesado al tamano esperado.
- No admite tool calling, agentes, razonamiento multi-paso, texto generado ni audio: es un modelo exclusivamente de vision y clasificacion.
- No se ha documentado soporte multilingue ni de etiquetas en otros idiomas mas alla del vocabulario del proyecto original.
- Ejecutable via ONNX Runtime, sin necesidad de PyTorch, con la ventaja de INT8 para CPU.

## Casos de uso

- Etiquetado automatico de bibliotecas de imagenes: procesar lotes de imagenes a 384x384 y filtrar las etiquetas con los umbrales de RAM++ para poblar metadatos de busqueda; el fichero ONNX INT8 permite ejecutarlo en CPU sin GPU.
- Moderacion y catalogacion de contenido en pipelines ETL: integrar el modelo en un servicio ONNX Runtime que etiqueta imagenes subidas y las clasifica con una lista de categorias de interes, aprovechando que solo requiere un grafo y ~873 MB de disco.
- Clasificacion de producto en e-commerce: usar los logits sobre las 4.585 etiquetas para asignar atributos y categorias automaticamente cuando no hay taxonomia propietaria; es adecuado por su vocabulario amplio y su salida multitoma.
- Generacion de descriptores para busqueda visual: obtener etiquetas por imagen y construir indices invertidos o embeddings de metadatos, sin reentrenar.
- Analisis de imagenes en entornos con recursos limitados: la version INT8 cabe en memoria RAM o en una GPU consumer pequena, lo que permite despliegues en dispositivos edge o contenedores sin aceleracion dedicada.
- Prototipado de sistemas de vision: sustituir rapidamente un modulo de clasificacion con etiquetas abiertas mientras se evalua si merece la pena entrenar un modelo propio; el export ONNX evita dependencias de framework.
- Etiquetado de datos para entrenar otros modelos: usar las etiquetas predichas como preetiquetado (active learning) en un conjunto de imagenes, sujeto a revision humana por el riesgo de alucinacion de etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas del modelo cuantizado ni del modelo base.

## Requisitos de hardware

- VRAM o RAM estimada: el fichero INT8 ocupa 872.789.856 bytes (aprox. 0,87 GB); con los buffers de activaciones de una entrada de 384x384 el consumo practico ronda el giga de memoria, aunque no se da una cifra oficial.
- GPU recomendadas: no hay recomendaciones oficiales; el modelo esta pensado para ejecucion CPU con ONNX Runtime, y la model card remite a la build fp16 (`BPHoops/ram-plus-batch-fp16`) para uso en tarjeta grafica.
- GPU consumer: si cabe en tarjetas de gama media con unos 2 GB de VRAM disponibles, dado el tamano del fichero; no se proporcionan cifras de latencia.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) como opcion natural; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone / tamano | Tipo de salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAM++ ONNX INT8 (`BPHoops/ram-plus-onnx-int8`) | Swin-L, 384, fichero ONNX de 0,87 GB | 4.585 logits multitoma | ONNX INT8 | Apache-2.0 | Hugging Face |
| RAM++ export ONNX float (`CannotFindObject/RAM_ONNX`) | Swin-L, 384 | 4.585 logits multitoma | ONNX float | Apache-2.0 (heredada) | Hugging Face |
| RAM++ ONNX INT8 original (`anakhiu/ram-plus-onnx-int8`) | Swin-L, 384 | 4.585 logits multitoma | ONNX INT8 | Apache-2.0 | Hugging Face |
| RAM++ fp16 (`BPHoops/ram-plus-batch-fp16`) | Swin-L, 384 | 4.585 logits multitoma | ONNX fp16 | Apache-2.0 | Hugging Face |
| Modelo base RAM++ (`xinyu1205/recognize-anything-plus-model`) | Swin-L, 384 | 4.585 logits multitoma | pesos PyTorch | Apache-2.0 | Hugging Face, GitHub |

No se dispone de datos comparativos de benchmarks ni de otros modelos de etiquetado abierto en la informacion proporcionada.

## Limitaciones y advertencias

- El archivo es una copia literal del publicado por `anakhiu/ram-plus-onnx-int8`; no aporta cambios propios y el mantenimiento del repositorio es nulo (0 descargas, 0 likes en el momento de la consulta).
- La lista de etiquetas y los umbrales de decision no estan incluidos: sin ellos, los 4.585 logits no se pueden interpretar directamente; hay que tomarlos del proyecto RAM++.
- No hay benchmarks de la version INT8, por lo que se desconoce la perdida de precision frente al modelo float.
- La cuantizacion es dinamica y el fichero es unica copia; el SHA-256 publicado permite verificar integridad, pero no hay garantia de actualizaciones.
- Riesgo de etiquetas erroneas en imagenes fuera de la distribucion del vocabulario original de RAM++.
- Solo procesa una imagen por inferencia (`[1, 3, 384, 384]`); para lotes habra que iterar o usar otra build.
- Licencia Apache-2.0 en el modelo, con componentes heredados: BLIP (BSD-3-Clause), Swin Transformer (MIT), pytorch-image-models y Transformers (Apache-2.0). Revisar el fichero `LICENSE` y las obligaciones de atribucion antes de uso comercial.
- No hay informacion sobre sesgos, idiomas de etiquetas ni evaluacion de robustez.

## Enlaces

- [Hugging Face: BPHoops/ram-plus-onnx-int8](https://huggingface.co/BPHoops/ram-plus-onnx-int8)
- [Repositorio origen de la cuantizacion: anakhiu/ram-plus-onnx-int8](https://huggingface.co/anakhiu/ram-plus-onnx-int8)
- [Export ONNX base: CannotFindObject/RAM_ONNX](https://huggingface.co/CannotFindObject/RAM_ONNX)
- [Modelo base: xinyu1205/recognize-anything-plus-model](https://huggingface.co/xinyu1205/recognize-anything-plus-model)
- [Build fp16: BPHoops/ram-plus-batch-fp16](https://huggingface.co/BPHoops/ram-plus-batch-fp16)
- [Proyecto RAM++ en GitHub](https://github.com/xinyu1205/recognize-anything)
