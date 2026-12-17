# fastforks/convnext-small-fb-in22k-fp16

## Resumen

`fastforks/convnext-small-fb-in22k-fp16` es una conversion a precision mixta (FP16 con tensores sensibles en FP32) del checkpoint `timm/convnext_small.fb_in22k`, un modelo de vision por computador de la familia ConvNeXt entrenado con el esquema de preentrenamiento `fb_in22k` (ImageNet-22k) y distribuido por la libreria `timm`. El modelo original lo desarrollan los autores de ConvNeXt (Liu et al., Meta AI / UC Berkeley), y esta version la publica el usuario `fastforks` el 17 de diciembre de 2026 sin reentrenamiento.

ConvNeXt-small es una red neuronal convolucional pura de tipo transformer-like, con normalizacion LayerNorm, activacion GELU y kernel de convolucion 7x7, disenada para clasificacion de imagenes y como backbone de tareas de vision. La relevancia de esta ficha concreta no es el modelo en si (que es un backbone estandar y ampliamente usado) sino el hecho de ser una conversion de precision que reduce el checkpoint de 265,04 MB a 213,49 MB manteniendo los tensores criticos en FP32 para preservar la fidelidad numerica en inferencia CUDA FP16.

Esta ficha documenta tanto el modelo base ConvNeXt-small como la conversion FP16, indicando explicitamente que no hay informacion sobre el pipeline de inferencia, idiomas ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseno inspirado en transformer: LayerNorm, GELU, kernel 7x7, LayerScale) |
| Parametros totales | no disponible (ConvNeXt-small estandar ronda los 50 M, pero no se confirma en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (precision mixta); el checkpoint original esta en FP32 |
| Idiomas soportados | no disponibles (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (con aviso MIT del proyecto ConvNeXt original en NOTICE) |
| Formato de pesos | safetensors (213,49 MB) |

## Arquitectura y entrenamiento

ConvNeXt-small es una red convolucional pura que moderniza el diseno de ResNet incorporando decisiones de arquitectura tomadas de los transformers: normalizacion LayerNorm en lugar de BatchNorm, activacion GELU, kernel de convolucion 7x7 en lugar de 3x3, menos capas de normalizacion por bloque, y LayerScale en la salida de cada bloque residual. La variante `fb_in22k` corresponde al preentrenamiento supervisado sobre ImageNet-22k (aproximadamente 22.000 clases y 14 millones de imagenes) seguido de fine-tuning sobre ImageNet-1k, segun el esquema publicado por los autores de ConvNeXt.

La conversion de `fastforks` no modifica la arquitectura ni reentrena: aplica un casting selectivo a FP16 sobre el checkpoint `model.safetensors` original, manteniendo en FP32 los pesos de salida de las capas MLP (`mlp.fc2` de todos los bloques) porque el trunk CUDA los multiplica por LayerScale antes del redondeo, y preserva la cabeza de clasificacion (`head.fc`) donde exista. El autor reporta validacion en una RTX 5060 Ti: tanto en modo `portable` (342 tensores, 1 llamada golden) como en modo `kernels` (379 tensores, 1 llamada golden), el checkpoint original cargado en CUDA FP16 y esta copia producen tensores de runner y salidas golden identicos. El SHA-256 esperado del archivo convertido es `a37f81097f3c86249b7412a8a182a3501e2a073f2c119e0456efb1b3cd92e59f`.

## Capacidades

- Extraccion de caracteristicas visuales (backbone de vision) para clasificacion de imagenes, deteccion, segmentacion y tareas densas.
- Clasificacion de imagenes de proposito general gracias al preentrenamiento en ImageNet-22k.
- Fine-tuning sobre dominios especificos (medico, industrial, satelital) partiendo de caracteristicas preentrenadas.
- Inferencia en FP16 en CUDA con fidelidad numerica equivalente al checkpoint FP32 original segun la validacion del autor.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision multimodal (no es un VLM) ni audio.

## Casos de uso

- Clasificacion de imagenes en produccion: usar el backbone como extractor de caracteristicas congelado y una cabeza lineal entrenada por dominio; el checkpoint FP16 reduce el peso en disco un 19,4 % (de 265,04 MB a 213,49 MB) y acelera la carga en GPU.
- Backbone para deteccion de objetos: sustituir el backbone de un detector tipo Faster R-CNN o RetinaNet por ConvNeXt-small preentrenado en ImageNet-22k para mejorar la inicializacion en datasets pequenos.
- Segmentacion semantica: emplear las caracteristicas por etapa (`stages.0` a `stages.3`) como entrada de un decoder tipo U-Net o FPN; el modelo conserva los tensores de cada etapa en el safetensors.
- Control de calidad industrial: fine-tuning sobre imagenes de defectos con un conjunto pequeno, aprovechando que el preentrenamiento en 22k clases proporciona representaciones transferibles.
- Prototipado en consumer GPU: la conversion FP16 cabe comodamente en tarjetas de 8 GB o menos y permite iterar rapidamente en una RTX 3060/4060/5060 Ti; el autor valido en una RTX 5060 Ti.
- Pipeline de vision embebida en servidor: desplegar con `timm` o con el runtime FastForks para seleccionar automaticamente la variante FP16 en nuevas descargas CUDA FP16, reduciendo el ancho de banda de descarga y el almacenamiento en registro de modelos.
- Reproduccion de investigacion: usar el script `convert_fp16.py` y el SHA-256 documentado para verificar la integridad de la conversion antes de integrarla en un entorno experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validacion de equivalencia numerica (tensores de runner y salidas golden identicos entre el checkpoint original en CUDA FP16 y esta copia) en una RTX 5060 Ti, sin metricas de exactitud (top-1/top-5 en ImageNet) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del checkpoint (213,49 MB en FP16) la inferencia en FP16 requiere del orden de 1 GB o menos de VRAM, incluyendo activaciones para lotes pequenos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; el autor valido en una RTX 5060 Ti. Tarjetas de gama consumer como RTX 3060, RTX 4060, RTX 4090 son suficientes.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: runtime FastForks (libreria `fastforks`), `timm` para cargar el checkpoint original o el convertido, y en general cualquier runtime que cargue safetensors (PyTorch, ONNX tras conversion). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `fastforks/convnext-small-fb-in22k-fp16` | no disponible (~50 M en ConvNeXt-small estandar) | no aplica | Apache-2.0 | safetensors FP16/FP32 mixto | Conversion FP16, 213,49 MB |
| `timm/convnext_small.fb_in22k` | no disponible (~50 M) | no aplica | Apache-2.0 | safetensors FP32 | Checkpoint original, 265,04 MB |
| ConvNeXt-tiny / ConvNeXt-base | no disponible | no aplica | Apache-2.0 / MIT (proyecto original) | safetensors | Variantes de la misma familia con distinto tamano |
| ResNet-50 (referencia clasica) | ~25 M | no aplica | Apache-2.0 (torchvision) | safetensors / pth | Backbone CNN tradicional, menor precision en ImageNet-22k |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a tamano de checkpoint, licencia y formato.

## Limitaciones y advertencias

- Es un modelo de vision: no procesa texto, no tiene ventana de contexto y no soporta idiomas; cualquier uso linguistico es inaplicable.
- La model card no reporta metricas de exactitud (top-1/top-5) para esta conversion; la validacion se limita a equivalencia numerica de tensores y salidas golden, no a rendimiento predictivo.
- La conversion FP16 puede introducir diferencias numericas en tensores no protegidos; el autor mantiene en FP32 los `mlp.fc2` y la cabeza `head.fc`, pero no garantiza equivalencia bit a bit en todos los tensores.
- El checkpoint convertido solo se ha validado en una RTX 5060 Ti con el runtime FastForks; no hay validacion publicada en otras GPU ni en otros runtimes.
- Riesgo de sesgo heredado del preentrenamiento en ImageNet-22k: sesgos de clase, geograficos y de representacion de personas presentes en el dataset original.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso MIT del proyecto ConvNeXt original incluido en NOTICE.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin comunidad ni soporte documentado.
- No se incluyen imagenes de entrenamiento en el repositorio (excluidas explicitamente por el autor).
- La fecha de creacion indicada (2026-12-17) es futura respecto a la mayoria de referencias; conviene verificar la integridad del repo antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/convnext-small-fb-in22k-fp16
- Modelo base: https://huggingface.co/timm/convnext_small.fb_in22k
- README del modelo base: https://huggingface.co/timm/convnext_small.fb_in22k/blob/4cde7ae59c8f7fcff3f9547de274819f54863dfd/README.md
- Checkpoint original: https://huggingface.co/timm/convnext_small.fb_in22k/resolve/4cde7ae59c8f7fcff3f9547de274819f54863dfd/model.safetensors
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/2fd065f7ebbcd9b87f46be0fa00fd9c32189ea08/tools
