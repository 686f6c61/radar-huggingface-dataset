# fastforks/sea-raft-s-kitti-fp16

## Resumen

`fastforks/sea-raft-s-kitti-fp16` es un checkpoint de inferencia en FP16 del modelo SEA-RAFT (Small) para estimacion de flujo optico, derivado de `MemorySlices/Tartan-C-T-TSKH-kitti432x960-S`, que a su vez es una version de SEA-RAFT publicada por Wang et al. (Princeton Vision & Learning Lab). No es un modelo de lenguaje: es una red neuronal de vision por computador especializada en calcular el campo de movimiento denso entre dos fotogramas consecutivos.

La aportacion de FastForks es una conversion de precision: se pliegan 30 capas BatchNorm en las convoluciones adyacentes y se mantienen los vectores en FP32, mientras que el primer `convf1`, los filtros depthwise y las dos proyecciones combinadas por el runner de kernels conservan precision completa. El resultado reduce el peso en disco de 35,60 MB a 18,87 MB sin reentrenamiento. Es relevante para desarrolladores que despliegan estimacion de flujo optico en pipelines CUDA con requisitos de memoria y ancho de banda ajustados.

El checkpoint esta pensado para el runtime FastForks: requiere un loader que lea los metadatos de plegado. Para precision completa debe usarse el fichero original. La validacion publicada indica coincidencia bit a bit con las ejecuciones FP16 originales en una RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT (red convolucional tipo RAFT para flujo optico, variante Small) |
| Parametros totales | no disponible (tamano del fichero FP16: 18,87 MB; original: 35,60 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 432x960 en la variante KITTI) |
| Tipos de cuantizacion | FP16 con vectores y capas seleccionadas en FP32; sin cuantizacion de 8 o 4 bits publicada |
| Idiomas soportados | no aplica |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (106 tensores en modo portable, 100 en modo kernels) |

## Arquitectura y entrenamiento

SEA-RAFT es una arquitectura de estimacion de flujo optico denso basada en la familia RAFT: un extractor de caracteristicas convolucional, un modulo de correlacion y un refinamiento iterativo del campo de flujo mediante bloques de actualizacion. La variante `Tartan-C-T-TSKH-kitti432x960-S` corresponde a una configuracion Small entrenada sobre datos tipo TartanAir con resolucion de entrada 432x960 orientada a KITTI. No se dispone del numero de parametros ni del detalle del dataset de entrenamiento en la informacion proporcionada.

La innovacion de este checkpoint concreto es puramente de despliegue: se pliegan 30 capas BatchNorm en las capas convolucionales previas, se fija el prefijo de capas que se mantienen en FP32 (`update_block.encoder.convf1.`, `update_block.refine.0.dwconv.`, `update_block.refine.0.final.`, `update_block.refine.0.pwconv2.`, `update_block.refine.1.dwconv.`, `update_block.refine.1.final.`, `update_block.refine.1.pwconv2.`) y se conservan los vectores en FP32. No hubo reentrenamiento ni ajuste fino. La validacion reportada en una RTX 5060 Ti muestra coincidencia bit a bit con la ejecucion FP16 original en ambos modos CUDA (portable y kernels).

## Capacidades

- Estimacion de flujo optico denso entre pares de imagenes o fotogramas consecutivos.
- Refinamiento iterativo del campo de flujo mediante bloques de actualizacion.
- Ejecucion en dos modos CUDA: `portable` (106 tensores) y `kernels` (100 tensores, con dos llamadas de referencia).
- Compatible con el runtime FastForks, que selecciona automaticamente este fichero en una descarga CUDA FP16 nueva.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de vision generativo ni de audio.

## Casos de uso

- Odometria visual y navegacion autonomica: el modelo estima el campo de flujo entre fotogramas para alimentar pipelines de egomocion en vehiculos o robots, con entrada de 432x960 adecuada a camaras de resolucion moderada.
- Seguimiento de objetos y video: se usa como modulo de movimiento previo al tracking para asociar detecciones entre fotogramas consecutivos en escenas de trafico.
- Estabilizacion de video y postproduccion: el flujo denso permite calcular vectores de compensacion de movimiento para estabilizacion o interpolacion de fotogramas.
- Deteccion de movimiento en vigilancia: el campo de flujo sirve para segmentar regiones en movimiento en camaras fijas con presupuesto de memoria reducido.
- Inferencia en GPU de gama media: con 18,87 MB de pesos en FP16 cabe holgadamente en GPUs consumer (validado en RTX 5060 Ti) para despliegues en borde o estaciones de trabajo.
- Pipeline de datos sinteticos y aumento: generar anotaciones de flujo optico sobre pares de imagenes para entrenar otros modelos de vision.
- Integracion en CI de vision: el checkpoint permite reproducir resultados bit a bit en pruebas de regresion de modelos de flujo optico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia numerica bit a bit con la ejecucion FP16 original en una RTX 5060 Ti, con 106 tensores en modo portable y 100 en modo kernels.

## Requisitos de hardware

- VRAM estimada: muy reducida; los pesos ocupan 18,87 MB en FP16, por lo que el consumo dominante es el de las activaciones a resolucion 432x960.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; validado en RTX 5060 Ti.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y baja con soporte CUDA.
- Opciones de despliegue: runtime FastForks con loader que lea los metadatos de plegado; el checkpoint original de `MemorySlices/Tartan-C-T-TSKH-kitti432x960-S` para precision completa. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Entorno de reproduccion: PyTorch 2.14.1+cu130 y kernels CUDA, con las herramientas fijadas de FastForks en el commit `e7538f3379311b7e96cddcad3e310a16eee72d00`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/sea-raft-s-kitti-fp16` | SEA-RAFT Small, flujo optico | 18,87 MB | FP16 con capas selectas en FP32 | BSD-3-Clause | Hugging Face, runtime FastForks |
| `MemorySlices/Tartan-C-T-TSKH-kitti432x960-S` | SEA-RAFT Small, flujo optico | 35,60 MB | Original (precision completa) | BSD-3-Clause (segun aviso del publicador) | Hugging Face |
| SEA-RAFT original (Princeton VL) | SEA-RAFT, flujo optico | no disponible | no disponible | BSD-3-Clause | Repositorio GitHub del proyecto |

La comparativa se limita a variantes del mismo modelo; no se dispone de datos de otros modelos de flujo optico en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts.
- Requiere un loader de FastForks que interprete los metadatos de plegado; con otros runtimes el fichero puede no cargar correctamente.
- Para precision completa hay que usar el checkpoint original, no esta version FP16.
- La validacion bit a bit solo se ha reportado en una RTX 5060 Ti; el comportamiento en otras GPU o versiones de CUDA no esta documentado.
- La resolucion de entrada esta fijada a la configuracion KITTI 432x960 de la variante Small; no se documenta su comportamiento en otras resoluciones.
- No se incluyen datos de entrenamiento en el repositorio, lo que limita la evaluacion de sesgos y dominio de aplicacion.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; debe conservarse el aviso de copyright y la clausula de no endoso.
- El script de redondeo incluido en las herramientas usa Apache-2.0, licencia distinta de la del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/sea-raft-s-kitti-fp16
- Modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-kitti432x960-S
- README del modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-kitti432x960-S/blob/ea7e86f88712d5d36f8bc264f196fa0153c52ea1/README.md
- Checkpoint original: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-kitti432x960-S/resolve/ea7e86f88712d5d36f8bc264f196fa0153c52ea1/model.safetensors
- Aviso de licencia del publicador: https://raw.githubusercontent.com/princeton-vl/SEA-RAFT/9137517ba24e628442aec097d3afe71d03503b75/LICENSE
- Repositorio SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
- Herramientas FastForks: https://github.com/kleinicke/fastforks/tree/e7538f3379311b7e96cddcad3e310a16eee72d00/tools
- Repositorio FastForks: https://github.com/kleinicke/fastforks
