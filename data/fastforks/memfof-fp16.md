# fastforks/memfof-fp16

## Resumen

memfof-fp16 es una conversión a float16 de los pesos del modelo MEMFOF (Memory-Efficient Multi-Frame Optical Flow), un estimador de flujo óptico de alta resolución desarrollado por el MSU Graphics & Media Lab y presentado en ICCV 2025. No es un modelo de lenguaje ni un transformer generativo: es una red neuronal especializada en estimación de flujo óptico denso entre fotogramas de vídeo, tarea fundamental en interpolación de frames, estabilización, análisis de movimiento y compresión de vídeo.

El repositorio lo publica el proyecto fastforks, que convierte pesos de modelos de visión a float16 sin reentrenamiento, con el objetivo de reducir el espacio en disco y el ancho de banda de memoria en inferencia. El modelo base es egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH, entrenado sobre los conjuntos TartanAir y TSKH (Sintel, KITTI, HD1K, Spring). La conversión reduce el fichero de 303,2 MB a 188,6 MB.

La relevancia de esta ficha es acotada: se trata de un artefacto de pesos derivado, no de un modelo nuevo. Su interés práctico está en que demuestra una conversión selectiva (solo 20 de 339 tensores en float16) que preserva la precisión numérica del original, con verificación explícita contra la salida de referencia del modelo en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para estimación de flujo óptico multi-fotograma (MEMFOF), con encoders `cnet` y `fnet`; detalles internos no disponibles en la información proporcionada |
| Parametros totales | no disponible (el fichero pesa 188,6 MB en float16 mixto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 mixto (20 de 339 tensores en float16; el resto permanece en float32) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`MEMFOF-Tartan-T-TSKH-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base MEMFOF se describe en el artículo "MEMFOF: High-Resolution Training for Memory-Efficient Multi-Frame Optical Flow Estimation" (ICCV 2025), de Bargatin, Chistov, Yakovenko y Vatolin. La información disponible no detalla la arquitectura interna más allá de la existencia de dos encoders denominados `cnet` y `fnet`, y de que el modelo opera sobre múltiples fotogramas para estimar flujo óptico. No se dispone del número de parámetros, la composición exacta del dataset ni el proceso de entrenamiento (pérdidas, iteraciones, aumentos de datos).

El modelo base se entrenó con TartanAir, FlyingThings3D y los conjuntos agrupados como TSKH (Sintel, KITTI, HD1K, Spring), más fine-tunes específicos. La conversión de fastforks no reentrena: cada valor float16 es el redondeo del float32 original. Se mantienen en float32 los tensores de normalización y embeddings, 25 tensores 0-d/1-d (sesgos, afines de normalización, escalas), los 294 tensores de los encoders `cnet`/`fnet` (porque en modo kernels la versión float16 superaba el umbral de error: 0,00101 frente a 0,00099) y cualquier matriz que float16 alteraría de forma apreciable. Los nombres de claves, formas y tensores enteros no cambian. La conversión es determinista.

## Capacidades

- Estimación de flujo óptico denso entre fotogramas de vídeo, orientada a alta resolución.
- Procesamiento multi-fotograma (usa varios frames, no solo un par).
- Diseño memory-efficient para secuencias de alta resolución.
- Integración con la librería fastforks mediante `fastforks.flow.load("memfof", weights=...)`.
- Compatible con el flujo de carga estándar de PyTorch: `load_state_dict` castea los tensores float16 al dtype del modelo original.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Interpolación de frames en postproducción: el flujo óptico estimado entre fotogramas permite sintetizar frames intermedios para aumentar la tasa de refresco o crear cámara lenta fluida; el modelo está entrenado para alta resolución, lo que encaja con material 4K.
- Estabilización de vídeo: el campo de flujo entre frames consecutivos alimenta el cálculo de trayectorias de cámara y la compensación de movimiento en pipelines de estabilización.
- Análisis de movimiento en visión por computador: extracción de vectores de movimiento para tareas downstream como seguimiento de objetos, detección de acciones o segmentación guiada por movimiento.
- Compresión de vídeo: el flujo óptico se usa como predictor de movimiento en codificadores híbridos; un estimador preciso y de bajo coste de memoria reduce el coste computacional de la estimación de movimiento.
- Restauración y eliminación de ruido temporal: alineación de fotogramas adyacentes mediante flujo para promediar ruido sin introducir ghosting, útil en vídeo de baja luminosidad.
- Investigación en óptica de flujo: servir como referencia o baseline reproducible en float16 para comparar métodos en benchmarks como Sintel, KITTI o Spring, con la ventaja de un fichero un 38 % más pequeño.
- Despliegue en GPUs con memoria limitada: la reducción de tamaño y el diseño memory-efficient facilitan ejecutar el modelo en tarjetas consumer para prototipado.

## Benchmarks y rendimiento

La model card no publica métricas de benchmarks de flujo óptico (EPE en Sintel, KITTI, etc.). Sí incluye una verificación numérica de la conversión frente al modelo original en float32, con el error medio y máximo del flujo (px) contra la salida de referencia almacenada:

| Modo | Este fichero (media / máx) | Original float32 (media / máx) | Umbral | Resultado |
|---|---|---|---|---|
| portable | 0,000563 / 0,00271 | 0,000563 / 0,00271 | 0,00099 / 0,0068 | PASS |
| kernels | 0,000852 / 0,00321 | 0,000852 / 0,00321 | 0,00099 / 0,0068 | PASS |

La comparación "este fichero vs original" es idéntica en ambos modos. La verificación se ejecutó en una RTX 5060 Ti con torch 2.14.1+cu130 el 2026-12-07.

No se han publicado resultados de benchmarks estándar de flujo óptico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 188,6 MB, por lo que el modelo es ligero en comparación con modelos generativos. El pico de memoria depende de la resolución de entrada y del número de fotogramas, no especificados.
- GPU recomendadas: la verificación se realizó en una RTX 5060 Ti, lo que indica que cabe en GPUs consumer de gama media-alta.
- Cabe en GPU consumer: sí, según la verificación publicada.
- Opciones de despliegue: librería fastforks (`fastforks.flow.load`) o PyTorch estándar con `load_state_dict`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos | Licencia | Contexto / entrada | Notas |
|---|---|---|---|---|---|
| fastforks/memfof-fp16 | Flujo óptico (conversión float16) | 188,6 MB | BSD-3-Clause | Multi-fotograma, alta resolución | Conversión sin reentrenamiento del base |
| egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH | Flujo óptico (original) | 303,2 MB (float32) | BSD-3-Clause | Multi-fotograma, alta resolución | Modelo de referencia; misma precisión verificada |
| Otros estimadores de flujo óptico (RAFT, etc.) | Flujo óptico | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comunes que permitan una comparación cuantitativa con RAFT u otros estimadores.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo nuevo: no aporta capacidades adicionales sobre el modelo base.
- fastforks no usa este repositorio por defecto; la model card de `memfof` sigue apuntando al fichero float32 original. Hay que pasar las pesas explícitamente y la librería emite un aviso de "user-supplied weights".
- La conversión es mixta: solo 20 de 339 tensores están en float16. No debe interpretarse como un modelo completamente float16.
- El modo kernels con copias float16 de los encoders superaba el umbral de error (0,00101 frente a 0,00099), por lo que esos tensores se mantienen en float32; alterar esa decisión degrada la precisión.
- Sin fastforks, el fichero es un safetensors plano con las claves del autor; la carga requiere castear los tensores float16 al dtype esperado.
- Licencia BSD-3-Clause: permite uso comercial con atribución; el copyright permanece con los autores (Princeton Vision & Learning Lab y MSU Graphics & Media Lab). La conversión es de los mantenedores de fastforks.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque no es un modelo de lenguaje.
- No se publican métricas de calidad de flujo en benchmarks estándar, solo la verificación de equivalencia numérica frente al original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa adopción y validación por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/memfof-fp16
- Modelo base: https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH
- Revisión concreta del base: https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH/tree/6c6c9aa3ad64f93aee8efbc2f7a6e4535814ee96
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Código del modelo MEMFOF: https://github.com/msu-video-group/memfof
- Licencia upstream: https://github.com/msu-video-group/memfof/blob/dev/LICENSE
