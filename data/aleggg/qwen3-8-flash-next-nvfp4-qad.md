# aleggg/Qwen3.8-Flash-Next-NVFP4-QAD

## Resumen

Qwen3.8-Flash-Next-NVFP4-QAD es un checkpoint experimental de cuantizacion mixta publicado por el usuario aleggg sobre el modelo multimodal Qwen/Qwen3.8-Flash-Next. No se trata de un modelo entrenado desde cero, sino de una exportacion tras 100 actualizaciones de optimizador aplicando Quantization-Aware Distillation (QAD) con NVIDIA Model Optimizer y NeMo AutoModel bajo FSDP2. El resultado es un modelo de aproximadamente 180.000 millones de parametros almacenado en precision mixta NVFP4/MXFP8, con un peso total de unos 129,7 GB (120,8 GiB) en el repositorio.

El interes tecnico reside en la receta de cuantizacion, mas agresiva que la del checkpoint oficial nvidia/Qwen3.8-Flash-Next-NVFP4: ademas de los expertos enrutados, cuantiza los expertos compartidos a NVFP4 y varias proyecciones GDN, QSA e indexer a MXFP8. El modelo conserva el encoder de vision congelado, el embedding n-gram PLE y el modulo MTP, lo que permite mantener el pipeline image-text-to-text completo.

Es relevante ahora porque demuestra la viabilidad de servir un modelo multimodal de escala frontier con computo nativo NVFP4/MXFP8 en configuraciones validadas, reduciendo el peso de 129,7 GB frente a los cientos de GB de una version BF16. No obstante, el propio autor advierte que las ganancias de precision atribuibles a QAD no estan estadisticamente establecidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE (48 grupos de expertos enrutados), encoder de vision, modulo MTP y embedding n-gram PLE |
| Parametros totales | 179.999.981.459 (~180 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento QAD uso un maximo de 16.384 tokens) |
| Tipos de cuantizacion | NVFP4 (block size 16), MXFP8 (block size 32), FP8 E4M3, BF16 y precision original en tensores excluidos |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (libreria modelopt) |
| Tamano del repositorio | 129,8 GB |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de tipo Mixture-of-Experts con 48 grupos de expertos enrutados y expertos compartidos, acompanado de un encoder de vision congelado, un modulo MTP (multi-token prediction) y un embedding n-gram PLE. La cuantizacion se aplica de forma diferenciada: los expertos enrutados y compartidos del LM principal se almacenan en NVFP4 con block size 16; las proyecciones GDN (180 matrices), las proyecciones q/k/v/o de QSA (48 matrices) y las proyecciones del indexer QSA (12 matrices) se almacenan en MXFP8 con block size 32; el embedding PLE usa FP8 E4M3 por tensor con escala BF16; el MTP usa FP8 E4M3 con escalas de bloque 128x128 en sus expertos enrutados y BF16 en expertos compartidos y atencion. Routers, gates, convoluciones, cabeza de salida y encoder de vision mantienen su precision original.

El proceso QAD empleo 100 actualizaciones de optimizador con computo fake-quantized, pesos maestros en coma flotante y un profesor BF16 congelado. Los ajustes fueron: longitud maxima de secuencia 16.384 tokens, batch global de 512 secuencias, 51.200 ejemplos de secuencia consumidos, microbatch de 1 secuencia por rank, FSDP2 con world size 64, optimizador Adam con betas (0,9, 0,95), epsilon 1e-8 y weight decay 0, learning rate pico 1e-5 y minimo 1e-6, warmup de 50 actualizaciones sobre un horizonte de 500 (la exportacion se detiene en la actualizacion 100). El entrenamiento uso solo entradas de texto; el encoder de vision permanecio congelado y el MTP no se entreno ni se cuantizo adicionalmente. La validacion de exportacion reporto un error absoluto medio de log-probabilidad de 1,21e-6, error maximo de 1,00e-5 y una concordancia top-1 del 99,25% sobre 28.924 posiciones evaluadas a longitudes de 256, 4.096, 8.192 y 16.384 tokens.

## Capacidades

- Generacion de texto y razonamiento de nivel frontier, con resultados medidos en GPQA-Diamond (91,60) e IFBench (79,93).
- Generacion y resolucion de codigo, con soporte para tareas de SciCode (51,11 de exito en subtareas) y Terminal-Bench 2.1 (pass@1 cualificado de 85,96).
- Capacidades multimodales image-text-to-text gracias al encoder de vision congelado y al pipeline declarado.
- Razonamiento de contexto largo, con evaluacion en AA-LCR (77,13) y validacion de exportacion hasta 16.384 tokens.
- Seguimiento de instrucciones complejas, medido con IFBench.
- Capacidad de prediccion multi-token (MTP) presente en el checkpoint, aunque las mediciones de benchmark la desactivaron.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente evidenciado por la evaluacion en Terminal-Bench 2.1, pero no se detalla en la model card.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de recetas de cuantizacion: el checkpoint sirve como referencia para comparar NVFP4/MXFP8 con QAD frente a BF16 en tareas de razonamiento y codigo, usando los protocolos de GPQA-Diamond, IFBench, SciCode, AA-LCR, MMMU-Pro y Terminal-Bench 2.1 documentados por el autor.
- Despliegue multimodal en infraestructura con soporte de computo NVFP4 y MXFP8: al almacenar el modelo en 129,7 GB, permite servir image-text-to-text con un footprint mucho menor que una version BF16, siempre que el stack de serving valide los kernels nativos.
- Investigacion en destilacion con cuantizacion: los hiperparametros completos (100 updates, batch 512, lr 1e-5/1e-6, FSDP2 world size 64) permiten reproducir o extender el experimento QAD sobre otros checkpoints.
- Auditoria de paridad de exportacion: la metodologia de comparacion de log-probabilidades a cuatro longitudes de contexto (256 a 16.384) es reutilizable para validar otras exportaciones cuantizadas.
- Prototipado de asistentes con entrada de imagen y texto: el pipeline image-text-to-text y el encoder de vision congelado permiten construir demos de descripcion de imagenes o respuesta a preguntas visuales, con la cautela de que no se han publicado metricas especificas de vision mas alla de MMMU-Pro.
- Benchmarking de agentes de terminal: los resultados de Terminal-Bench 2.1 (612/712 en ambos modelos) sirven para estudiar el impacto de la cuantizacion en tareas de agente con ejecucion de comandos, aunque el autor advierte que la contabilidad de timeouts y reintentos esta incompleta.

## Benchmarks y rendimiento

Todas las cifras son mediciones del autor sobre una escala 0-100, comparando el modelo original en BF16 con el checkpoint QAD en la actualizacion 100. El autor advierte que los protocolos pueden diferir de los publicados en model cards oficiales y que los efectos limite no resueltos impiden atribuir limpiamente las diferencias a la cuantizacion o al entrenamiento.

| Benchmark / metrica | Original BF16 | QAD update 100 |
|---|---:|---:|
| GPQA-Diamond (accuracy) | 92,05 | 91,60 |
| IFBench (instruction-following) | 79,60 | 79,93 |
| SciCode (subtask success) | 50,22 | 51,11 |
| AA-LCR (accuracy) | 77,81 | 77,13 |
| MMMU-Pro (accuracy) | 77,75 | 77,34 |
| Terminal-Bench 2.1 (native pass@1, qualified) | 85,96 | 85,96 |

Notas del autor: SciCode promedia ocho ejecuciones operativas por modelo con 338 subtareas puntuadas por ejecucion (2.704 por modelo), reutilizando la misma semilla configurada y sin remuestreo independiente; no se reporta intervalo de confianza frente a BF16. Terminal-Bench conserva las 712 salidas por modelo, incluyendo fallos de runtime puntuados como cero (6/712 en BF16 y 4/712 en QAD); ambos modelos puntuaron 612/712 y el intervalo bootstrap exploratorio al 95% para QAD menos BF16 es [-2,95, +3,23] puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 129,8 GB en safetensors; se requiere al menos esa cantidad de memoria agregada, distribuida entre GPUs, para cargar los pesos completos. El autor no publica cifras de VRAM pico en serving.
- GPU recomendadas: el checkpoint usa computo nativo NVFP4 y MXFP8 en la configuracion de serving validada, lo que implica GPUs NVIDIA con soporte de estos formatos (generaciones Blackwell y posteriores). No se especifican modelos concretos en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. Con ~180 B de parametros y 129,8 GB de pesos, no cabe en una unica GPU de consumo convencional.
- Opciones de despliegue: la libreria declarada es modelopt; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI. El autor menciona una "configuracion de serving validada" sin nombrar el stack.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la cache KV fue BF16 durante la evaluacion y su cuantizacion no forma parte de la receta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aleggg/Qwen3.8-Flash-Next-NVFP4-QAD | ~180 B | no disponible | NVFP4 + MXFP8 + FP8, QAD 100 updates | nvidia-open-model-license | Hugging Face, 20 descargas |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible | no disponible | NVFP4 (receta menos agresiva) | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (BF16) | ~180 B (base) | no disponible | BF16 | no disponible en la informacion | Hugging Face |

El checkpoint QAD se diferencia del oficial de NVIDIA por cuantizar tambien expertos compartidos a NVFP4 y proyecciones GDN, QSA e indexer a MXFP8, ademas de aplicar entrenamiento QAD sobre esas capas. Frente al modelo base BF16, la diferencia medible esta en las cifras de benchmark de la seccion anterior, con variaciones dentro de aproximadamente medio punto en la mayoria de metricas. No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Las ganancias de precision atribuibles a QAD no estan estadisticamente establecidas, segun el propio autor.
- El intervalo bootstrap al 95% de Terminal-Bench para QAD menos BF16 es [-2,95, +3,23] puntos porcentuales, lo que incluye cero y no permite afirmar mejora.
- La contabilidad historica de reintentos, timeouts y limites de salida en las ejecuciones completas es incompleta, especialmente en Terminal-Bench, lo que impide atribuir limpiamente las diferencias a cuantizacion o entrenamiento.
- SciCode reporta exito en subtareas, no en problemas principales, y no debe compararse con puntuaciones publicadas de main-problem.
- La validacion de exportacion establece paridad de exportacion dentro de los limites probados, no paridad con la precision del modelo BF16.
- El entrenamiento QAD uso solo texto; el encoder de vision permanecio congelado, por lo que no hay evidencia de mejora en tareas visuales.
- El MTP no se entreno ni se cuantizo adicionalmente, y todos los benchmarks se midieron con MTP desactivado.
- La cuantizacion de cache KV no forma parte de la receta; la cache fue BF16 en evaluacion.
- No se distribuyen los ficheros exactos de datos de entrenamiento en el repositorio.
- La licencia nvidia-open-model-license impone condiciones especificas para uso comercial; debe revisarse el texto integro antes de produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos en la documentacion proporcionada.
- Es un checkpoint experimental de inferencia; no incluye estado del optimizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aleggg/Qwen3.8-Flash-Next-NVFP4-QAD
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint NVFP4 oficial de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
