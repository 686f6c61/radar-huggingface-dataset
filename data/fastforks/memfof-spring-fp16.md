# fastforks/memfof-spring-fp16

## Resumen

memfof-spring-fp16 es una conversion a float16 de los pesos del modelo MEMFOF (Memory-Efficient Multi-Frame Optical Flow), un estimador de flujo optico de alta resolucion desarrollado por el MSU Graphics & Media Lab (Bargatin, Chistov, Yakovenko y Vatolin) y presentado en ICCV 2025. No es un modelo de lenguaje: es un modelo de vision por computador especializado en estimar el movimiento denso entre fotogramas consecutivos de video, tarea fundamental para interpolacion de frames, estabilizacion, segmentacion por movimiento y compresion de video.

Esta version concreta no aporta entrenamiento nuevo. El repositorio fastforks ha convertido el `model.safetensors` original en float32 (303,2 MB) a float16 (188,6 MB), manteniendo en float32 los tensores que la conversion degradaria (294 tensores de los encoders `cnet` y `fnet`, estadisticas de normalizacion, embeddings y tensores 0-d/1-d). El resultado es un fichero que reproduce exactamente la salida del original: error medio de flujo de 0,000684 px en modo portable y 0,00097 px en modo kernels, identico al float32 de referencia.

La relevancia es practica: reduce el peso del checkpoint un 37,8 % conservando la precision numerica verificada, lo que facilita su despliegue en GPUs con VRAM ajustada. La licencia BSD-3-Clause permite uso comercial. El modelo base esta entrenado sobre TartanAir, FlyingThings3D y los conjuntos Sintel/KITTI/HD1K/Spring (TSKH).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MEMFOF (estimador de flujo optico multi-frame con memoria eficiente); detalles internos de capas no disponibles |
| Parametros totales | no disponible (checkpoint de 188,6 MB en float16; el original float32 pesa 303,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 (con 294 tensores de `cnet`/`fnet` y otros tensores criticos retenidos en float32) |
| Idiomas soportados | no aplica |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`MEMFOF-Tartan-T-TSKH-spring-fp16.safetensors`) |

## Arquitectura y entrenamiento

MEMFOF es un estimador de flujo optico multi-frame disenado para alta resolucion con coste de memoria reducido, segun el paper "MEMFOF: High-Resolution Training for Memory-Efficient Multi-Frame Optical Flow Estimation" (ICCV 2025). El checkpoint incluye dos encoders identificados como `cnet` y `fnet`, ademas de estadisticas de normalizacion, embeddings y tensores de sesgo/escala. La informacion disponible no detalla el numero de capas, el mecanismo de agregacion temporal ni el presupuesto de memoria del modelo.

El entrenamiento combina TartanAir, FlyingThings3D y los conjuntos Sintel, KITTI, HD1K y Spring (agrupados como TSKH), con fine-tunes especificos nombrados en la model card. La variante "spring" del nombre indica el ajuste sobre el dataset Spring. No se documentan en la informacion proporcionada el numero de tokens o pares de imagenes de entrenamiento, el uso de RLHF/DPO (no aplica a vision) ni innovaciones de decodificacion.

La conversion a float16 es determinista: cada valor float16 es el redondeo del float32 original, con nombres de clave, formas y tensores enteros intactos. Se realizo con `tools/convert_fp16.py` de fastforks (commit `f1afffdf1`) mediante `--keep cnet. --keep fnet.`. Los encoders se mantuvieron en float32 porque, con copias float16, la salida en modo kernels incumplia el limite de tolerancia (error medio 0,00101 px frente al limite de 0,00099 px).

## Capacidades

- Estimacion de flujo optico denso entre fotogramas de video, incluyendo resoluciones altas.
- Procesamiento multi-frame: aprovecha varios fotogramas para mejorar la coherencia temporal del flujo.
- Dos modos de ejecucion en fastforks: `portable` y `kernels`, con verificacion de equivalencia frente al original float32.
- Interoperabilidad: al ser un safetensors plano con los nombres de clave originales, `load_state_dict` castea los tensores float16 al dtype del modelo del autor.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento: es exclusivamente un modelo de vision.

## Casos de uso

- Interpolacion de frames en postproduccion: el flujo optico denso permite sintetizar fotogramas intermedios y aumentar la tasa de refresco de material grabado a 24/30 fps hacia 60 fps, con el checkpoint float16 reduciendo la VRAM necesaria.
- Estabilizacion de video: el campo de flujo entre fotogramas consecutivos alimenta el calculo de trayectorias de camara y la compensacion de movimiento; el modelo multi-frame mejora la consistencia temporal frente a estimadores de dos frames.
- Segmentacion por movimiento: el flujo generado sirve como entrada para separar objetos en movimiento del fondo en pipelines de vigilancia o analisis deportivo.
- Compresion de video: la estimacion de movimiento de alta calidad se usa en codificadores para generar vectores de movimiento y residuos mas precisos.
- Efectos visuales y retiming: la interpolacion basada en flujo permite slow-motion y cambios de velocidad sin artefactos de duplicacion de frames.
- Despliegue en GPUs de gama media: con 188,6 MB en float16 el checkpoint cabe holgadamente en tarjetas consumer; el modo `portable` evita dependencias de kernels especificos y facilita la integracion en entornos heterogeneos.
- Investigacion en vision: punto de partida reproducible para comparar variantes de cuantizacion, ya que el repositorio incluye script de conversion determinista y verificacion con tolerancias documentadas.

## Benchmarks y rendimiento

La model card no publica metricas de benchmarks estandar de flujo optico (Sintel, KITTI, Spring) en la informacion disponible. Lo que si se documenta es la verificacion de equivalencia de la conversion, ejecutada en una RTX 5060 Ti con torch 2.14.1+cu130 el 2026-12-07:

| Modo | Este fichero (media / max, px) | Original float32 (media / max, px) | Limite de tolerancia (media / max, px) | Resultado |
|---|---|---|---|---|
| portable | 0,000684 / 0,0046 | 0,000684 / 0,0046 | 0,00099 / 0,0068 | PASS |
| kernels | 0,00097 / 0,00589 | 0,00097 / 0,00589 | 0,00099 / 0,0068 | PASS |

No se han publicado resultados de benchmarks de calidad de flujo (EPE en Sintel, F1-all en KITTI) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 188,6 MB en float16 y 303,2 MB en float32, por lo que los pesos caben en cualquier GPU con al menos 1 GB de VRAM, quedando el consumo dominado por las activaciones a la resolucion de entrada.
- GPU recomendadas: cualquier GPU CUDA moderna; la verificacion oficial se realizo en una RTX 5060 Ti.
- Cabe en GPU consumer: si, practicamente en todas las NVIDIA recientes; tambien en GPUs integradas si el backend soporta float16.
- Opciones de despliegue: `fastforks.flow.load("memfof-spring", weights=path)` con el fichero descargado via `huggingface_hub`; alternativamente, carga directa del safetensors con `load_state_dict` sobre el modelo del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de otros estimadores de flujo optico (RAFT, FlowFormer, SEA-RAFT, MemFlow) que permitan una comparacion con cifras verificables. Comparativa disponible solo frente al checkpoint original del que deriva:

| Modelo | Precision | Tamano | Licencia | Relacion |
|---|---|---|---|---|
| fastforks/memfof-spring-fp16 | float16 mixto | 188,6 MB | BSD-3-Clause | Este modelo |
| egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH-spring | float32 | 303,2 MB | BSD-3-Clause | Modelo base (sin cambios de entrenamiento) |

Comparativa con RAFT, FlowFormer u otros estimadores: no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier uso en ese sentido es un error de categoria.
- La cuantizacion float16 es mixta: 294 tensores de `cnet`/`fnet` permanecen en float32. Un usuario que asuma un fichero integramente float16 puede encontrarse con mayor uso de memoria del esperado.
- El modo `kernels` con copias float16 de los encoders incumplia el limite de tolerancia (0,00101 px frente a 0,00099 px); por eso esos tensores se retuvieron en float32. Modificar el fichero puede degradar la precision por debajo del umbral verificado.
- fastforks no usa este repositorio por defecto: la model card de `memfof-spring` sigue apuntando al fichero float32 original, y la carga de estos pesos emite un aviso de "user-supplied weights".
- Riesgo de sesgo y alucinacion en el sentido de los LLM: no aplica; en su lugar, el modelo puede fallar en regiones ocluidas, texturas repetitivas o movimientos muy grandes, como cualquier estimador de flujo optico.
- Licencia BSD-3-Clause: permite uso comercial, pero exige conservar el aviso de copyright (Princeton Vision & Learning Lab, 2024; MSU Graphics & Media Lab, 2025). Los derechos de autor permanecen con los autores originales.
- Los datos de entrenamiento (TartanAir, FlyingThings3D, TSKH) son sinteticos o de dominios acotados; el rendimiento en dominios muy distintos (medico, satelital, microscopia) no esta documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/memfof-spring-fp16
- Modelo base: https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH-spring/tree/bd8e677a6bafce8872494bc880abc0a38b515657
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificacion: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Codigo oficial MEMFOF: https://github.com/msu-video-group/memfof/blob/dev/LICENSE
- Paper: MEMFOF: High-Resolution Training for Memory-Efficient Multi-Frame Optical Flow Estimation (ICCV 2025), Bargatin, Chistov, Yakovenko, Vatolin (MSU Graphics & Media Lab); enlace directo no disponible en la informacion proporcionada.
