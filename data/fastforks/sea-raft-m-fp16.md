# fastforks/sea-raft-m-fp16

## Resumen

`fastforks/sea-raft-m-fp16` es un checkpoint de inferencia en FP16 del modelo SEA-RAFT-M (SEA-RAFT, *Simple, Efficient, Accurate RAFT*), un estimador de flujo optico desarrollado por Wang et al. en el Princeton Vision & Learning Lab. No es un modelo de lenguaje: es una red neuronal de vision por computador que calcula el campo de movimiento denso entre dos imagenes consecutivas, una pieza clasica en pipelines de video, robotica, conduccion autonoma y estabilizacion.

El checkpoint original procede de `MemorySlices/Tartan-C-T-TSKH432x960-M`, una variante entrenada sobre el dataset Tartan-C con resolucion de trabajo 432x960. FastForks ha convertido ese checkpoint a FP16 plegando 58 capas BatchNorm y manteniendo en FP32 los vectores y las convoluciones criticas (primera convolucion de flujo, filtros depthwise y las dos proyecciones combinadas por el runner de kernels). El resultado reduce el peso de 78,78 MB a 40,43 MB sin reentrenamiento.

Es relevante ahora por dos motivos: por un lado, demuestra una tecnica de compresion de checkpoints de vision que conserva la salida bit a bit respecto al original en FP16, algo poco habitual; por otro, publica un repositorio con descargas muy bajas (15) y sin likes, por lo que es un artefacto de nicho orientado a usuarios concretos de FastForks mas que a un lanzamiento generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT (red de estimacion de flujo optico basada en RAFT, con modulo de refinamiento iterativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (con vectores y convoluciones seleccionadas en FP32) |
| Idiomas soportados | no aplica |
| Licencia | BSD-3-Clause (script de conversion bajo Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia RAFT (Recurrent All-Pairs Field Transforms) en la variante SEA-RAFT, que simplifica y acelera el estimador manteniendo precision. La red construye un volumen de correlacion a partir de dos fotogramas, itera un refinamiento con convoluciones y produce un campo de flujo denso. El checkpoint concreto corresponde a la configuracion "M" entrenada sobre Tartan-C con resolucion 432x960, segun la nomenclatura del modelo base `Tartan-C-T-TSKH432x960-M`.

FastForks no ha reentrenado el modelo: ha aplicado un proceso de fusion (*folding*) de 58 capas BatchNorm dentro de las convoluciones adyacentes, convirtiendo los pesos a FP16 y preservando en FP32 los prefijos `update_block.encoder.convf1.`, `update_block.refine.{0,1}.dwconv.`, `update_block.refine.{0,1}.final.` y `update_block.refine.{0,1}.pwconv2.` para no degradar la precision numerica. La validacion en una RTX 5060 Ti confirma que cada modo CUDA (portable, 162 tensores y 1 llamada de referencia; kernels, 156 tensores y 2 llamadas de referencia) coincide bit a bit con la ejecucion original en FP16. No se incluyen datos de entrenamiento en el repositorio.

## Capacidades

- Estimacion de flujo optico denso entre pares de imagenes o fotogramas consecutivos de video.
- Inferencia en FP16 con precision numerica equivalente al checkpoint original en FP16 (verificado bit a bit).
- Ejecucion en dos modos CUDA diferenciados: `portable` y `kernels`, con distinto numero de tensores materializados.
- Carga automatica en versiones de FastForks que lean los metadatos de folding del checkpoint.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Estabilizacion de video: el modelo calcula el flujo optico entre fotogramas consecutivos para estimar el movimiento global de camara y aplicar warping o suavizado de trayectoria en postproduccion.
- Robotica y navegacion visual: estimacion de movimiento entre imagenes de camara para odometria visual ligera o deteccion de obstaculos en tiempo real, aprovechando el bajo peso (40,43 MB) que permite empotrarlo en GPUs modestas.
- Analisis de trafico y videovigilancia: extraccion del campo de movimiento para contar vehiculos, detectar direcciones de flujo o segmentar objetos en movimiento en secuencias de camaras fijas.
- Interpolacion de fotogramas: el campo de flujo sirve de base para sintetizar fotogramas intermedios en pipelines de video a alta tasa de refresco.
- Procesamiento de video medico o cientifico: cuantificacion de movimiento en secuencias (por ejemplo, deformacion de tejidos o desplazamiento de particulas) donde se requiere un estimador denso y ligero.
- Evaluacion comparativa de compresion de modelos: el propio checkpoint sirve como referencia reproducible para validar tecnicas de folding de BatchNorm y cuantizacion FP16 sin perdida de precision, gracias al script de reproduccion y al hash SHA-256 publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia bit a bit frente al checkpoint original en FP16 en una RTX 5060 Ti, con los recuentos de tensores y llamadas de referencia indicados en la tabla siguiente.

| Modo | Tensores | Llamadas de referencia |
|---|---:|---:|
| portable | 162 | 1 |
| kernels | 156 | 2 |

## Requisitos de hardware

- VRAM estimada: muy baja; el checkpoint pesa 40,43 MB en FP16, por lo que cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre para el modelo y los buffers de inferencia.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor valido en una RTX 5060 Ti. Tambien es viable en GPUs de gama baja y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU NVIDIA moderna con CUDA.
- Opciones de despliegue: el checkpoint esta pensado para el cargador de FastForks, que lee los metadatos de folding; requiere PyTorch 2.14.1+cu130 y los kernels CUDA de FastForks. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/sea-raft-m-fp16 | Flujo optico (SEA-RAFT, Tartan-C 432x960) | 40,43 MB (FP16) | no aplica | BSD-3-Clause | Hugging Face, cargador FastForks |
| MemorySlices/Tartan-C-T-TSKH432x960-M | Flujo optico (SEA-RAFT, original) | 78,78 MB | no aplica | BSD-3-Clause | Hugging Face |
| RAFT (original, princeton-vl) | Flujo optico | no disponible | no aplica | BSD-3-Clause | GitHub / pesos originales |

La comparativa se limita al ecosistema RAFT/SEA-RAFT porque no se dispone de datos de otros estimadores de flujo optico en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de vision especializado en flujo optico; no sirve para tareas de lenguaje, generacion de texto ni agentes.
- Requiere un cargador de FastForks que interprete los metadatos de folding; con cargadores genericos de safetensors no funcionara correctamente.
- La version FP16 solo es equivalente al original en FP16; para precision completa debe usarse el checkpoint original de 78,78 MB.
- No se incluyen datos de entrenamiento ni informacion sobre sesgos; al ser un estimador de movimiento, su calidad depende de la similitud con el dominio Tartan-C (escenas sinteticas).
- El repositorio tiene un uso muy bajo (15 descargas, 0 likes) y una fecha de creacion futura (2026-12-17), lo que sugiere que es un artefacto experimental o de nicho; conviene validar su procedencia antes de usarlo en produccion.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero el script de conversion usa Apache-2.0; hay que respetar ambas.
- No hay informacion sobre latencia, throughput ni requisitos de memoria en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sea-raft-m-fp16
- Modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH432x960-M
- Checkpoint original: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH432x960-M/resolve/85a47dc9096cca6e907ef9100dc1847a19b26a2a/model.safetensors
- Repositorio SEA-RAFT (Princeton Vision & Learning Lab): https://github.com/princeton-vl/SEA-RAFT
- Licencia SEA-RAFT: https://raw.githubusercontent.com/princeton-vl/SEA-RAFT/9137517ba24e628442aec097d3afe71d03503b75/LICENSE
- Herramientas FastForks: https://github.com/kleinicke/fastforks/tree/e7538f3379311b7e96cddcad3e310a16eee72d00/tools
