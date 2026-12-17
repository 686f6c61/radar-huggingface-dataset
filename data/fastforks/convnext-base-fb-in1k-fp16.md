# fastforks/convnext-base-fb-in1k-fp16

## Resumen

`fastforks/convnext-base-fb-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/convnext_base.fb_in1k`, un modelo de vision por computador de la familia ConvNeXt en su variante base, entrenada originalmente por los autores de ConvNeXt y distribuida por la libreria `timm` bajo licencia Apache-2.0. El modelo resuelve tareas de clasificacion de imagenes (ImageNet-1k) y sirve como backbone de extraccion de caracteristicas visuales para tareas downstream.

La aportacion de esta ficha no es un modelo nuevo, sino un artefacto optimizado para inferencia: FastForks convirtio el checkpoint original sin reentrenamiento, manteniendo en FP32 los tensores sensibles a la precision (pesos de salida de las MLP y cabezas de clasificacion) y pasando el resto a FP16. El resultado reduce el peso en disco de 354,40 MB a 263,36 MB, lo que abarata la descarga y el almacenamiento en despliegues CUDA FP16.

Es relevante porque permite reutilizar un backbone ConvNeXt-Base consolidado con un 25,7 % menos de huella de almacenamiento y salidas verificadas como identicas frente al original en modo CUDA FP16, sin necesidad de recalibrar ni revalidar el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura modernizada, inspirada en disenos tipo transformer) |
| Parametros totales | no disponible (no se indica el recuento en la informacion proporcionada; el checkpoint FP16 ocupa 263,36 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (precision mixta); no se ofrecen otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (con aviso MIT del proyecto ConvNeXt original en NOTICE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional disenada para competir con arquitecturas tipo transformer en vision, incorporando decisiones de diseno propias de esos modelos (kernels grandes de 7x7, normalizacion LayerNorm, activacion GELU, menos capas de normalizacion y un esquema de entrenamiento moderno). La variante `base` corresponde al checkpoint `fb_in1k` de `timm`, entrenado sobre ImageNet-1k.

Esta copia concreta no ha sido reentrenada: es una conversion de precision realizada el 2026-12-17 a partir del checkpoint original `model.safetensors`. Los vectores y los tensores sensibles a la precision permanecen en FP32, en concreto los pesos de salida de las MLP (`mlp.fc2`) de todos los bloques, porque el trunk CUDA los multiplica por LayerScale antes del redondeo, y las cabezas de clasificacion (`head.fc`) cuando estan presentes. El resto del modelo se almacena en FP16. La reproducibilidad esta documentada con el script `convert_fp16.py` y un SHA-256 esperado del fichero resultante (`6866e49818d01029470f6166e2d2d39a203136e02d3418efde2909dba26cc5c4`).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (checkpoint `fb_in1k`).
- Extraccion de caracteristicas visuales como backbone para tareas downstream (deteccion, segmentacion, recuperacion de imagenes, clasificacion de dominio especifico) mediante fine-tuning o congelacion de capas.
- Inferencia en CUDA FP16 con salidas verificadas como identicas a las del checkpoint original en el mismo modo.
- Conversion reproducible mediante las herramientas de FastForks bajo Apache-2.0.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues: es un modelo exclusivamente visual.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en las 1.000 clases de ImageNet-1k con un backbone ConvNeXt-Base ya validado, y la version FP16 reduce el peso descargado en cada nodo de inferencia.
- Backbone para fine-tuning en dominios especificos: al ser un checkpoint `timm` estandar, se puede cargar con `timm.create_model` y sustituir la cabeza de clasificacion para tareas como inspeccion industrial, diagnostico medico por imagen o clasificacion de productos.
- Extraccion de embeddings para busqueda visual: las caracteristicas del trunk ConvNeXt-Base sirven para construir indices vectoriales de recuperacion de imagenes por similitud.
- Despliegue en entornos con VRAM o almacenamiento limitados: la reduccion de 354,40 MB a 263,36 MB facilita empaquetar el modelo en contenedores, funciones serverless o dispositivos edge con GPU.
- Pipelines de preprocesado en batch: clasificacion masiva de catalogos de imagenes (moderacion, etiquetado automatico, deduplicacion) aprovechando la inferencia FP16 en CUDA.
- Validacion de conversiones de precision: el modelo sirve como referencia para comprobar que una conversion FP16 mantiene tensores y salidas doradas identicas en los modos `portable` (344 tensores, 1 llamada dorada) y `kernels` (381 tensores, 1 llamada dorada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia funcional: en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas doradas identicos en cada modo comparado (mismo modo para ambos ficheros).

| Modo | Tensores | Llamadas doradas |
|---|---:|---:|
| portable | 344 | 1 |
| kernels | 381 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint FP16 ocupa 263,36 MB en disco, por lo que la huella en GPU es del orden de cientos de MB mas activaciones segun el tamano de batch.
- GPU recomendadas: no se especifican; la validacion se realizo en una RTX 5060 Ti, lo que indica que cabe en GPU consumer de gama media.
- Cabe en GPU consumer: si, segun la validacion en RTX 5060 Ti.
- Opciones de despliegue: inferencia CUDA FP16 mediante la libreria `fastforks` (modos `portable` y `kernels`); el checkpoint original puede cargarse con `timm`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/convnext-base-fb-in1k-fp16` | no disponible (263,36 MB en FP16) | no aplica | Equivalente al original en CUDA FP16 (validacion en RTX 5060 Ti) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `timm/convnext_base.fb_in1k` | no disponible (354,40 MB en el checkpoint original) | no aplica | Referencia original de ImageNet-1k | Apache-2.0 | Hugging Face, ampliamente utilizado |
| Otras variantes ConvNeXt de `timm` (tiny, small, large) | no disponible | no aplica | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es una copia convertida sin reentrenamiento: no introduce mejoras de calidad respecto al checkpoint original, solo reduce el tamano en disco.
- La equivalencia numerica solo se ha validado en CUDA FP16 sobre una RTX 5060 Ti con una llamada dorada por modo; no hay validacion publicada en otros backends (CPU, otros kernels) ni con lotes mayores.
- Los pesos de salida de las MLP y las cabezas de clasificacion permanecen en FP32 por sensibilidad a la precision; no debe asumirse que todos los tensores sean FP16.
- Para precision completa debe usarse el checkpoint original `timm/convnext_base.fb_in1k`.
- Modelo exclusivamente de vision: no soporta texto, agentes, tool calling ni capacidades multilingues.
- Licencia Apache-2.0 con aviso MIT del proyecto ConvNeXt original en NOTICE; se deben conservar ambos avisos en redistribuciones.
- El repositorio no registra descargas ni likes y no declara pipeline en Hugging Face, por lo que su adopcion y soporte comunitario son nulos en el momento de la consulta.
- No se incluyen imagenes de entrenamiento en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/convnext-base-fb-in1k-fp16
- Checkpoint base: https://huggingface.co/timm/convnext_base.fb_in1k
- Model card del checkpoint base: https://huggingface.co/timm/convnext_base.fb_in1k/blob/28a94f6353acecb8a5ce70491f9bc29a21d93e2e/README.md
- Pesos originales: https://huggingface.co/timm/convnext_base.fb_in1k/resolve/28a94f6353acecb8a5ce70491f9bc29a21d93e2e/model.safetensors
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/cae8bce0c26dc834e68cc19e595fc15a5a434b0f/tools
