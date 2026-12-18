# fastforks/sea-raft-m-spring-fp16

## Resumen

`fastforks/sea-raft-m-spring-fp16` es una conversión a FP16 del checkpoint SEA-RAFT (Wang et al., Princeton Vision & Learning Lab), un modelo de estimación de flujo óptico (optical flow) orientado a inferencia eficiente. El modelo original, `MemorySlices/Tartan-C-T-TSKH-spring540x960-M`, ha sido transformado por FastForks para reducir el tamaño de descarga de 78,78 MB a 40,43 MB mediante la fusión de 58 capas BatchNorm y la conversión de pesos a FP16, manteniendo determinados tensores en FP32.

La relevancia de esta ficha radica en que no se trata de un modelo de lenguaje, sino de un modelo de visión por computador especializado en correspondencia de píxeles entre fotogramas. La conversión no implica reentrenamiento: es una optimización de despliegue que preserva la salida bit a bit respecto al checkpoint original en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEA-RAFT (red de flujo óptico basada en RAFT con refinamiento iterativo) |
| Parametros totales | no disponible (tamaño de checkpoint: 40,43 MB en FP16; 78,78 MB el original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 con prefijos FP32 seleccionados (58 BatchNorm plegadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SEA-RAFT (Simple and Efficient Accurate RAFT), una red de estimación de flujo óptico que refina iterativamente un campo de flujo a partir de un extractor de características y un bloque de actualización. La conversión realizada por FastForks pliega 58 capas BatchNorm en las convoluciones adyacentes y mantiene en FP32 las vectores internos, la primera convolución de flujo, los filtros depthwise y las dos proyecciones combinadas por el runner de kernels.

No se ha realizado reentrenamiento ni se incluyen datos de entrenamiento en el repositorio. La validación en una RTX 5060 Ti muestra coincidencia bit a bit con la ejecución FP16 original en dos modos CUDA: `portable` (162 tensores, 1 llamada de referencia) y `kernels` (156 tensores, 2 llamadas de referencia). El SHA-256 esperado del archivo convertido es `d5705c801e0a8a3c683147c4f04ad661c324b2698a8fb0ab808fe6e91f258673`.

## Capacidades

- Estimación de flujo óptico denso entre pares de imágenes o fotogramas consecutivos de vídeo.
- Refinamiento iterativo del campo de flujo mediante el bloque de actualización de SEA-RAFT.
- Ejecución en FP16 con precisión mixta selectiva (prefijos FP32) para reducir el tamaño de descarga sin perder fidelidad numérica.
- Compatibilidad con dos modos de ejecución CUDA: `portable` y `kernels`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.
- Requiere el loader de FastForks que interpreta los metadatos de plegado de BatchNorm.

## Casos de uso

- Estimación de movimiento en vídeo: el modelo calcula el campo de flujo denso entre fotogramas consecutivos, adecuado para tareas de seguimiento y análisis de movimiento en pipelines de visión por computador.
- Estabilización de vídeo: el flujo óptico generado permite alinear fotogramas y compensar movimiento de cámara en postproducción.
- Interpolación de fotogramas: los vectores de flujo entre dos fotogramas sirven para sintetizar fotogramas intermedios en vídeo de alta tasa de refresco.
- Odometría visual y robótica: la estimación de flujo entre imágenes consecutivas alimenta módulos de navegación y localización en robots y vehículos.
- Segmentación guiada por movimiento: el flujo óptico se usa como señal auxiliar para separar objetos en movimiento del fondo en tareas de segmentación.
- Despliegue en GPU de consumo: al reducir el checkpoint a 40,43 MB en FP16, el modelo cabe holgadamente en GPUs consumer como la RTX 5060 Ti, donde fue validado, y puede integrarse en aplicaciones de escritorio o edge con CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de validación reportada es la coincidencia bit a bit con la ejecución FP16 original en RTX 5060 Ti:

| Modo | Tensores | Llamadas de referencia |
|---|---:|---:|
| portable | 162 | 1 |
| kernels | 156 | 2 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 40,43 MB en disco, por lo que la huella en VRAM es reducida y depende de la resolución de entrada (el checkpoint base referencia 540x960).
- GPU recomendadas: RTX 5060 Ti (validada por el autor); cualquier GPU CUDA compatible con FP16 debería ser suficiente.
- Cabe en GPU consumer: sí, validado en RTX 5060 Ti.
- Opciones de despliegue: loader de FastForks con soporte de metadatos de plegado; PyTorch 2.14.1+cu130 y kernels CUDA según la reproducción del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño checkpoint | Licencia | Notas |
|---|---|---|---|---|
| fastforks/sea-raft-m-spring-fp16 | Flujo óptico (SEA-RAFT, FP16 plegado) | 40,43 MB | BSD-3-Clause | Conversión sin reentrenamiento, prefijos FP32 |
| MemorySlices/Tartan-C-T-TSKH-spring540x960-M | Flujo óptico (SEA-RAFT, original) | 78,78 MB | BSD-3-Clause | Checkpoint base de referencia |
| Otros modelos SEA-RAFT de Princeton | Flujo óptico | no disponible | BSD-3-Clause | Variantes del mismo trabajo |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta instrucciones, tool calling ni razonamiento multi-paso.
- La conversión FP16 requiere un loader de FastForks que lea los metadatos de plegado; otros loaders pueden no interpretar correctamente el checkpoint.
- Para precisión completa debe usarse el archivo original de `MemorySlices/Tartan-C-T-TSKH-spring540x960-M`.
- La validación bit a bit se realizó únicamente en RTX 5060 Ti; el comportamiento en otras GPUs no está documentado.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la calidad del flujo óptico depende de la resolución de entrada y de las condiciones de la escena (oclusiones, movimiento no rígido, cambios de iluminación).
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; debe revisarse el aviso del editor original en el repositorio de Princeton.
- El repositorio tiene 0,0 GB reportados y 16 descargas en el momento de la consulta; el modelo es reciente (creado el 2026-12-17) y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sea-raft-m-spring-fp16
- Modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-M
- Checkpoint original (safetensors): https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-M/resolve/eb97ef34ba5d856c3fa2cdcd073150c057ac8b69/model.safetensors
- README del modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-spring540x960-M/blob/eb97ef34ba5d856c3fa2cdcd073150c057ac8b69/README.md
- Aviso del editor (SEA-RAFT, Princeton): https://raw.githubusercontent.com/princeton-vl/SEA-RAFT/9137517ba24e628442aec097d3afe71d03503b75/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Herramientas FastForks (commit fijado): https://github.com/kleinicke/fastforks/tree/e7538f3379311b7e96cddcad3e310a16eee72d00/tools
