# mobilint/resnetrs101_tf_in1k

## Resumen

`mobilint/resnetrs101_tf_in1k` es una distribucion empaquetada del clasificador de imagenes ResNet-RS-101 entrenado en ImageNet-1k, originalmente publicado en la libreria `timm` (PyTorch Image Models) de Hugging Face y reempaquetado por Mobilint en su formato propietario MXQv7 para su despliegue sobre aceleradores NPU de la familia Aries. El modelo hereda la arquitectura ResNet-RS (ResNet con ajustes de escalado de entrenamiento) y la licencia Apache-2.0 del checkpoint original.

El artefacto no es un modelo de lenguaje ni un transformer generativo: es una red convolucional de clasificacion de imagenes de 101 capas que produce una etiqueta de una de las 1.000 clases de ImageNet. Su relevancia es practica: Mobilint publica el paquete ya compilado y verificado en su toolchain (release check 1.5.1), con una precision top-1 de 0,82174 sobre las 50.000 imagenes de validacion de ImageNet y una retencion del 99,86 % respecto al modelo de referencia.

El repositorio ocupa aproximadamente 0,1 GB y contiene el fichero MXQ (67.867.543 bytes) junto con los metadatos de compilacion, evaluacion y modos de ejecucion soportados (`single`, `multi`, `global4`, `global8`). Es un modelo de proposito muy concreto: inferencia de clasificacion de imagenes en hardware edge/NPU de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-RS-101 (CNN residual, variante ResNet-RS) |
| Parametros totales | no disponible (el repo ocupa ~0,1 GB en formato MXQ) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles de ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el modelo original de timm usa safetensors/PyTorch |
| Tamano del fichero | 67.867.543 bytes (~64,7 MiB) |
| SHA-256 | a9203844e8671c0b31cd536b1307b08ece6f7b00f3fcd4a7fcabf82f791ce9d3 |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo es una ResNet-RS-101, una red neuronal convolucional residual profunda de 101 capas perteneciente a la familia ResNet-RS. ResNet-RS introduce mejoras de escalado (ajustes en profundidad, resolucion y regularizacion) orientadas a obtener mejores compromisos precision/latencia que las ResNet clasicas, manteniendo la estructura residual estandar. El checkpoint procede de `timm/resnetrs101.tf_in1k`, es decir, la variante entrenada sobre ImageNet-1k con los pesos convertidos desde TensorFlow (sufijo `tf_in1k`).

Los datos de entrenamiento son ImageNet-1k (1.000 clases, ~1,28 millones de imagenes de entrenamiento y 50.000 de validacion). La model card no documenta el numero exacto de tokens (no aplica), la composicion detallada del dataset, ni si se aplicaron tecnicas de ajuste fino adicionales como RLHF/DPO (no aplicables a un clasificador de vision). La innovacion destacable de esta publicacion concreta no esta en la arquitectura, sino en el empaquetado: Mobilint compila el modelo a su formato MXQv7 y lo valida con su toolchain (hash `2ce0bc8a4676`), ofreciendo modos de ejecucion `single`, `multi`, `global4` y `global8` que permiten repartir la inferencia entre distintos numeros de nucleos NPU.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (top-1 y top-5).
- Extraccion de caracteristicas visuales intermedias (la red convolucional puede usarse como backbone, aunque la model card no lo documenta explicitamente).
- Inferencia optimizada para aceleradores NPU de Mobilint (familia Aries) mediante el formato MXQv7.
- Ejecucion en varios modos de paralelismo de nucleos (`single`, `multi`, `global4`, `global8`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para clasificacion.
- No dispone de modo "thinking", vision generativa, audio ni deteccion/segmentacion.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge con NPU de Mobilint: el modelo se despliega en el formato MXQv7 nativo del acelerador, lo que permite ejecutar inferencia de baja latencia sin depender de GPU ni de frameworks de servidor pesados.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias de ImageNet para descartar o etiquetar contenido antes de un pipeline posterior; la precision top-1 de 0,82174 es adecuada para tareas de triaje.
- Etiquetado automatico de catalogos de producto: asignar categorias aproximadas a imagenes de inventario usando las 1.000 clases de ImageNet como taxonomia base, con revision humana posterior.
- Backbone para tareas downstream: usar las representaciones de la ResNet-RS-101 como extractor de caracteristicas en clasificacion de dominios especificos (por ejemplo, defectos industriales) tras un ajuste fino, aprovechando que el checkpoint original esta en timm y es Apache-2.0.
- Control de calidad en linea de produccion: inspeccion visual de piezas o productos en cadenas de montaje donde se requiere inferencia local en NPU con modos `multi` o `global4` para aumentar el throughput.
- Benchmarking de hardware: el paquete incluye metadatos de release check y retencion de precision (99,86 %), por lo que sirve como referencia reproducible para medir el rendimiento de un acelerador Aries frente al modelo de referencia.
- Clasificacion en sistemas de videovigilancia o analitica de camaras: procesar fotogramas individuales en el borde para etiquetar escenas o objetos con las clases de ImageNet.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,82174 (82,17 %) | ImageNet val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-4b1e71ed` |
| Retencion top-1 | 99,859 % | ImageNet val | Respecto al modelo de referencia tras la compilacion a MXQv7 |
| Protocolo | imagenet/imagenet-top1@1 | imagenet/val/all-50000 | annotation_sha256 `f80f13d5...`, sample_list_sha256 `3d4b3ee1...` |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el fichero MXQ ocupa ~64,7 MiB, por lo que el modelo es muy ligero y cabe holgadamente en memoria de cualquier NPU o GPU consumer.
- GPU recomendadas: el artefacto esta compilado para NPU de Mobilint (familia Aries, segun los tags `aries-rb`); no se documenta soporte para A100, H100 ni RTX 4090 en esta publicacion.
- Cabe en GPU consumer: si se usa el checkpoint original de timm (PyTorch/safetensors), si; el MXQv7 esta orientado a NPU, no a GPU generica.
- Opciones de despliegue: runtime de Mobilint para MXQv7 (modos `single`, `multi`, `global4`, `global8`); para el modelo original, `timm` / PyTorch. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnetrs101_tf_in1k | no disponible (~0,1 GB en MXQ) | no aplica | Top-1 82,17 % en ImageNet val | Apache-2.0 | Hugging Face (MXQv7) |
| timm/resnetrs101.tf_in1k | no disponible | no aplica | Referencia upstream (retencion 99,86 %) | Apache-2.0 | Hugging Face (PyTorch/safetensors) |
| Otras ResNet-RS de timm (p. ej., resnetrs50, resnetrs200) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada; la comparativa se limita a la relacion upstream/downstream y a la licencia.

## Limitaciones y advertencias

- Es un clasificador de imagenes con las 1.000 clases fijas de ImageNet-1k; no generaliza a categorias fuera de esa taxonomia sin ajuste fino.
- Riesgo de sesgo heredado de ImageNet-1k: las clases y la distribucion del dataset condicionan los errores del modelo en dominios no representados.
- No es un modelo de lenguaje: no admite prompts, contexto, tool calling ni generacion de texto.
- El formato MXQv7 es propietario de Mobilint; su uso requiere el runtime y el hardware compatibles (NPU Aries). Para GPU generica hay que recurrir al checkpoint original de timm.
- La model card no documenta el esquema de cuantizacion ni los parametros exactos del modelo compilado, lo que dificulta reproducir el rendimiento fuera del toolchain de Mobilint.
- La retencion del 99,86 % indica una perdida minima de precision, pero no se detallan latencias ni throughput en el hardware objetivo.
- Licencia Apache-2.0: permite uso comercial con atribucion y manteniendo el aviso de licencia; el modelo card advierte de que la publicacion no concede derechos adicionales sobre el codigo de timm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnetrs101_tf_in1k
- Modelo upstream en timm: https://huggingface.co/timm/resnetrs101.tf_in1k
- README upstream: https://huggingface.co/timm/resnetrs101.tf_in1k/blob/d1a8d390d7e4592806412cbb21c173a32a0e90f3/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetrs101_tf_in1k
