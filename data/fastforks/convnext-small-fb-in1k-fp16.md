# fastforks/convnext-small-fb-in1k-fp16

## Resumen

`fastforks/convnext-small-fb-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/convnext_small.fb_in1k`, un modelo de vision por computador de la familia ConvNeXt entrenado por los autores de ConvNeXt y distribuido por la libreria `timm` bajo licencia Apache-2.0. No es un modelo de lenguaje: es una red convolucional pura para clasificacion de imagenes, con aproximadamente 50 millones de parametros, derivada del checkpoint original de ImageNet-1k.

La relevancia de esta ficha es acotada: el autor (`fastforks`) publica una copia reducida del checkpoint (de 200,93 MB a 149,39 MB) sin reentrenamiento, pensada para reducir el coste de descarga y almacenamiento en inferencia CUDA FP16. Los vectores y determinados tensores sensibles a la precision (los pesos de salida de los bloques MLP y la cabeza de clasificacion) se mantienen en FP32.

El modelo no aporta capacidades nuevas respecto al original: su interes es exclusivamente de empaquetado y despliegue. No hay informacion sobre datos de entrenamiento adicionales, idiomas ni tareas distintas de la clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, sin atencion) |
| Parametros totales | no disponible en la informacion proporcionada (la familia ConvNeXt-Small ronda los 50 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | FP16 con precision mixta; tensores seleccionados en FP32 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 (con aviso MIT del proyecto ConvNeXt original en NOTICE) |
| Formato de pesos | safetensors (149,39 MB; el original ocupa 200,93 MB) |

## Arquitectura y entrenamiento

ConvNeXt es una arquitectura de vision puramente convolucional que moderniza el diseno de ResNet adoptando decisiones de diseno tomadas de transformers (convoluciones 7x7 en depthwise, normalizacion LayerNorm, activacion GELU, menos normalizaciones y mas anchura). El checkpoint base `timm/convnext_small.fb_in1k` fue entrenado por los autores de ConvNeXt sobre ImageNet-1k; la variante `fb_in1k` corresponde al preentrenamiento con receta de Facebook/timm.

Esta version concreta no incluye reentrenamiento: es una conversion de precision realizada el 2026-12-17 con las herramientas de FastForks (`convert_fp16.py`). Los pesos de salida de los bloques MLP (`mlp.fc2`) y la cabeza de clasificacion (`head.fc`) se conservan en FP32 porque, segun la model card, el trunk en CUDA los multiplica por LayerScale antes del redondeo. El resto de tensores se almacenan en FP16. La validacion se hizo en una RTX 5060 Ti comparando el checkpoint original cargado en CUDA FP16 con esta copia: se obtuvieron tensores de runner y salidas golden identicas en los modos `portable` (344 tensores) y `kernels` (381 tensores).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (tarea para la que fue entrenado el checkpoint base).
- Extraccion de caracteristicas visuales mediante el trunk convolucional, reutilizable como backbone en tareas de vision (deteccion, segmentacion, recuperacion) tras fine-tuning.
- Inferencia en precision mixta FP16 en CUDA, con reduccion de huella de almacenamiento y descarga.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente visual.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo devuelve una distribucion sobre las 1.000 clases de ImageNet-1k; sirve como punto de partida para etiquetado automatico o filtrado de contenidos cuando las clases de interes coinciden o se aproximan a las de ImageNet.
- Backbone para fine-tuning en dominios especificos: al ser un ConvNeXt-Small con licencia Apache-2.0, se puede reentrenar la cabeza de clasificacion para tareas propias (inspeccion industrial, clasificacion medica, moderacion) con un coste de ajuste bajo.
- Extraccion de embeddings para busqueda visual: las activaciones del trunk permiten construir indices vectoriales para recuperacion de imagenes similares en catalogos o archivos.
- Despliegue en entornos con VRAM limitada: al ocupar 149,39 MB en FP16, cabe en GPU de consumo y en dispositivos edge, y reduce el tiempo de descarga en pipelines de CI/CD que reconstruyen el entorno con frecuencia.
- Validacion de pipelines de inferencia CUDA FP16: la model card documenta tensores y salidas golden identicas al original, por lo que sirve como referencia para comprobar que un runner FP16 no introduce divergencias.
- Reproducibilidad de conversiones: el script `convert_fp16.py` y el SHA-256 esperado permiten verificar la conversion en entornos propios, util en auditorias de cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia numerica frente al checkpoint original (tensores de runner y salidas golden identicas en los modos `portable` y `kernels` sobre una RTX 5060 Ti), no de exactitud en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 149,39 MB en FP16; con activaciones y overhead de runtime, el consumo es de unos pocos cientos de MB, muy por debajo de 1 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; el autor valido en una RTX 5060 Ti. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA moderna (incluso gamas de entrada) y en CPU.
- Opciones de despliegue: el checkpoint se distribuye en safetensors y esta pensado para la libreria `fastforks`; tambien puede cargarse con `timm` o `torch` si se respeta el mapeo de precision mixta. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fastforks/convnext-small-fb-in1k-fp16 | no disponible (familia ~50 M) | no aplica | Apache-2.0 | Hugging Face, 0 descargas | Conversion FP16 de 149,39 MB |
| timm/convnext_small.fb_in1k | no disponible (familia ~50 M) | no aplica | Apache-2.0 | Hugging Face (timm) | Checkpoint original, 200,93 MB, FP32 |
| ConvNeXt-Small oficial (facebookresearch) | no disponible | no aplica | MIT (aviso en NOTICE) | GitHub / Hugging Face | Implementacion de referencia de los autores |

La comparativa se limita al mismo modelo en distintas distribuciones: no se dispone de datos de benchmarks para comparar con otras familias (ResNet, Swin, ViT) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de clasificacion de imagenes, no un modelo de lenguaje: no genera texto ni responde instrucciones.
- La exactitud en ImageNet no se reporta en la model card; la validacion es solo de equivalencia numerica con el checkpoint original en CUDA FP16.
- La precision mixta puede introducir diferencias frente al checkpoint FP32 en entornos distintos al validado (RTX 5060 Ti, modos `portable` y `kernels`); para maxima fidelidad numerica debe usarse el checkpoint original.
- Los pesos `mlp.fc2` y `head.fc` permanecen en FP32, por lo que la reduccion de tamano es parcial (200,93 MB a 149,39 MB).
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento fuera del dominio ImageNet.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso MIT del proyecto ConvNeXt original incluido en NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la libreria `fastforks` es poco comun; conviene verificar el SHA-256 del archivo antes de usarlo en produccion.
- No se incluyen imagenes de entrenamiento en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/convnext-small-fb-in1k-fp16
- Modelo base: https://huggingface.co/timm/convnext_small.fb_in1k
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/2fd065f7ebbcd9b87f46be0fa00fd9c32189ea08/tools
- Checkpoint original (safetensors): https://huggingface.co/timm/convnext_small.fb_in1k/resolve/7941c0c00f3ca64f5048de06464b90ad12da0ccb/model.safetensors
