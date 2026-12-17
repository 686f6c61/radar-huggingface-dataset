# fastforks/sea-raft-s-spring-fp16

## Resumen

`fastforks/sea-raft-s-spring-fp16` es una conversión a FP16 del checkpoint SEA-RAFT (Small) publicado originalmente por el Princeton Vision & Learning Lab y redistribuido por MemorySlices bajo el identificador `Tartan-C-T-TSKH-spring540x960-S`. No es un modelo de lenguaje: es una red neuronal de estimación de flujo óptico (optical flow) entre pares de imágenes, reempaquetada para el runtime FastForks con el objetivo de reducir el peso del checkpoint de 35,60 MB a 18,87 MB sin perder fidelidad numérica respecto a la ejecución FP16 original.

La conversión, realizada el 17 de diciembre de 2026, pliega 30 capas BatchNorm en las convoluciones adyacentes y mantiene en FP32 los vectores y las rutas sensibles (primera convolución de flujo, filtros depthwise y las dos proyecciones combinadas por el runner de kernels). No hubo reentrenamiento ni se incluyen datos de entrenamiento. El resultado se validó en una RTX 5060 Ti, donde cada modo CUDA reproduce bit a bit la ejecución FP16 de referencia.

Su relevancia es práctica: permite desplegar SEA-RAFT en GPUs consumer con la mitad de ancho de banda de memoria y de tamaño de descarga, siempre que el loader de FastForks lea la metadata de plegado. Para precisión completa debe usarse el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT (red convolucional con iteraciones recurrentes tipo RAFT), checkpoint Small |
| Parametros totales | no disponible (el repo ocupa 18,87 MB en FP16; el original 35,60 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada = par de imagenes) |
| Tipos de cuantizacion | FP16 (con vectores y capas criticas retenidas en FP32) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (SHA-256 `116f0a6144a331a66f10528683c1420b23201593531fadf87e3c602219ad4352`) |

## Arquitectura y entrenamiento

SEA-RAFT (Simple, Efficient, Accurate RAFT) es una arquitectura de flujo óptico derivada de RAFT que sustituye el módulo de correlación 4D completo por una correlación local con ventana, reduciendo coste de memoria y cómputo manteniendo la precisión. El modelo opera de forma iterativa sobre un mapa de flujo inicializado a cero, refinando la estimación en cada iteración mediante un bloque de actualización con convoluciones depthwise y pointwise. La variante Small corresponde al checkpoint `Tartan-C-T-TSKH-spring540x960-S`, entrenado para resoluciones de trabajo en torno a 540x960.

Esta versión concreta no añade entrenamiento: es una transformación de pesos. Se pliegan 30 capas BatchNorm dentro de las convoluciones precedentes (eliminando operaciones en inferencia) y se conservan en FP32 los prefijos `update_block.encoder.convf1.`, `update_block.refine.0.dwconv.`, `update_block.refine.0.final.`, `update_block.refine.0.pwconv2.`, `update_block.refine.1.dwconv.`, `update_block.refine.1.final.` y `update_block.refine.1.pwconv2.`. La configuración (`config.json`) registra el hash del plegado y los prefijos exactos en FP32. El script de redondeo incluido usa licencia Apache-2.0.

## Capacidades

- Estimación de flujo óptico denso entre dos fotogramas consecutivos de una secuencia de vídeo.
- Refinamiento iterativo del campo de flujo mediante el bloque de actualización recurrente.
- Ejecución en dos modos CUDA validados: `portable` (106 tensores, 1 llamada de referencia) y `kernels` (100 tensores, 2 llamadas de referencia).
- Reproducción bit a bit de la ejecución FP16 original en ambos modos sobre RTX 5060 Ti.
- No soporta generación de texto, tool calling, agentes, razonamiento multimodal ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Estimación de movimiento en pipelines de vídeo: el modelo calcula el campo de flujo entre pares de fotogramas para tareas de estabilización, interpolación o análisis de movimiento, con un checkpoint de menos de 19 MB que cabe en cualquier GPU.
- Seguimiento de objetos y segmentación guiada por movimiento: el flujo denso sirve como entrada a trackers o a módulos de propagación de máscaras en vídeo.
- Odometría visual y robótica: estimación de desplazamiento aparente entre imágenes consecutivas en sistemas embebidos o drones con GPUs de gama media.
- Compresión y análisis de vídeo: extracción de vectores de movimiento para evaluación de calidad perceptual o detección de escenas.
- Prototipado en investigación de visión por computador: al ser un checkpoint Small con licencia BSD-3-Clause, es adecuado para experimentos académicos y comparativas de algoritmos de flujo.
- Despliegue en GPUs consumer: la reducción a FP16 (18,87 MB) y el plegado de BatchNorm facilitan la inferencia en tarjetas como la RTX 5060 Ti, con menor huella de memoria y de descarga.
- Integración en runtimes FastForks: los proyectos que ya usan el loader de FastForks seleccionan automáticamente este archivo en una descarga CUDA FP16 nueva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es de fidelidad numérica: en una RTX 5060 Ti, cada modo CUDA coincidió bit a bit con su ejecución FP16 original, incluyendo tensores materializados y salidas de referencia.

| Modo | Tensores | Llamadas de referencia |
|---|---:|---:|
| portable | 106 | 1 |
| kernels | 100 | 2 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el checkpoint (18,87 MB de pesos) más las activaciones del par de imágenes; el tamaño exacto de activaciones no está disponible.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; validado en RTX 5060 Ti.
- Cabe en GPU consumer: sí, en tarjetas de gama media y baja con CUDA.
- Opciones de despliegue: runtime FastForks con loader que lea la metadata de plegado; el checkpoint original puede ejecutarse con el código de SEA-RAFT (Princeton Vision & Learning Lab) en PyTorch 2.14.1+cu130 con kernels CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/sea-raft-s-spring-fp16 | no disponible (18,87 MB FP16) | no aplica | fidelidad bit a bit vs. FP16 original | BSD-3-Clause | Hugging Face |
| MemorySlices/Tartan-C-T-TSKH-spring540x960-S | no disponible (35,60 MB) | no aplica | checkpoint original de referencia | BSD-3-Clause | Hugging Face |
| SEA-RAFT (Small, oficial) | no disponible | no aplica | referencia publicada por los autores | BSD-3-Clause | GitHub princeton-vl/SEA-RAFT |

No se dispone de datos comparativos de precisión (EPE, KITTI, Sintel) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones ni tool calling.
- Requiere un loader de FastForks que interprete la metadata de plegado; con loaders genéricos el checkpoint puede no cargar correctamente.
- Para precisión completa debe usarse el archivo original (`MemorySlices/Tartan-C-T-TSKH-spring540x960-S`).
- El plegado de BatchNorm y la retención selectiva en FP32 están calibrados para los prefijos listados; modificaciones manuales de esos prefijos pueden romper la equivalencia numérica.
- La validación bit a bit se realizó en una RTX 5060 Ti; no hay datos de otras GPU o arquitecturas.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero debe revisarse el aviso del editor original en el repositorio de SEA-RAFT.
- No se incluyen datos de entrenamiento ni información sobre sesgos del modelo base.
- El modelo está especializado en flujo óptico; no debe emplearse en tareas fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sea-raft-s-spring-fp16
- Modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-S
- Checkpoint original (safetensors): https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-S/resolve/31b9b4b711bd2d0d0d38cb99d93ba144beb2dc92/model.safetensors
- README del modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-S/blob/31b9b4b711bd2d0d0d38cb99d93ba144beb2dc92/README.md
- Aviso de licencia del editor: https://raw.githubusercontent.com/princeton-vl/SEA-RAFT/9137517ba24e628442aec097d3afe71d03503b75/LICENSE
- Repositorio FastForks (commit fijado): https://github.com/kleinicke/fastforks/tree/e7538f3379311b7e96cddcad3e310a16eee72d00/tools
- Repositorio FastForks: https://github.com/kleinicke/fastforks
