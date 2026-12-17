# austindixson/qwen4-35b-a3b-mlx-fused

## Resumen

`austindixson/qwen4-35b-a3b-mlx-fused` es un runtime optimizado en MLX para el modelo Qwen/Qwen4-35B-A3B de Alibaba, orientado a Apple Silicon. No contiene los pesos del modelo: distribuye codigo y dos artefactos pequenos (una mascara de tool calling de 8,13 MB y una direccion de abliteration de 840 KB) que se aplican en memoria sobre los pesos oficiales de 4 bits de mlx-community. El objetivo es acelerar la inferencia en chips Apple M-series y anadir dos "diales" opcionales que mejoran el tool calling y eliminan la direccion de rechazo.

El modelo base es un MoE de 35.000 millones de parametros totales con 3.000 millones activos, lo que permite ejecutarlo en un Mac equipado con 64 GB de memoria unificada. El repo aporta un motor de decodificacion fusionada que mejora un 11,41% la velocidad de generacion y hasta un 34,38% el prefill a 4K, ademas de decodificacion especulativa DFlash2 que alcanza 51,38 tok/s de media y 67,26 tok/s en prompts de codigo. Todas las mediciones se hicieron en un Apple M1 Max de 64 GB con MLX 0.32.5 y decodificacion greedy.

Es relevante ahora porque demuestra que es posible aplicar tecnicas de ajuste en tiempo de ejecucion (mascaras sobre pesos MoE y abliteration) sin modificar los pesos en disco, con mejora medible en tool calling (de 20,6% a 56,7% de exact match en ToolAlpaca) y sin coste de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, segun tags del repo; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible explicitamente; se reportan mediciones de prefill a 32K y KV cache a 32K |
| Tipos de cuantizacion | 4 bits (pesos oficiales de mlx-community); KV cache de 8 bits opcional |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (el repo no incluye pesos; codigo y artefactos .cart.zlib y .abl.npz) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 35.000 millones de parametros totales de los cuales 3.000 millones se activan por token. El repo de austindixson no reentrena el modelo; aporta un motor MLX con decodificacion fusionada (bit-exacta respecto a la version sin fusionar, segun 8 de 8 salidas greedy identicas a 512 tokens) y decodificacion especulativa DFlash2 (casi sin perdida, pero no bit-exacta: 0 de 3 hashes greedy coinciden). El repo menciona 40 capas en las comprobaciones de hash de las proyecciones gate.

Los dos artefactos opcionales se entrenaron de forma independiente. La mascara de tool calling se entreno sobre el split de entrenamiento de ToolAlpaca con un split de desarrollo para elegir checkpoint, y se evaluo sobre 97 items reservados. La direccion de abliteration v2 es una direccion de rango 3, iterativa y biproyectada, aplicada a las capas 6 a 39 con escala 1,0 y preservacion de norma; se ajusto sobre 384 prompts daninos y 384 inofensivos publicos (incluyendo mlabonne/harmful_behaviors y mlabonne/harmless_alpaca) y se sintonizo sobre un conjunto de desarrollo separado de 90 prompts daninos y 64 inofensivos. JailbreakBench se uso solo como test final.

## Capacidades

- Generacion de texto en modo chat, codigo y prosa.
- Razonamiento y tool calling / function calling, con una mascara opcional que mejora el exact match en ToolAlpaca del 20,6% al 56,7% y la validez de JSON del 68/97 al 97/97.
- Modo de pensamiento (thinking) mencionado en la evaluacion de JailbreakBench ("thinking off"), lo que implica que el modelo base soporta etiquetas think.
- Decodificacion especulativa DFlash2 para acelerar la generacion, con 51,38 tok/s de media y 67,26 tok/s en prompts de codigo.
- KV cache de 8 bits que reduce la memoria de atencion completa un 46,88% (de 640 a 340 MiB a 32K de contexto).
- Dial de abliteration opcional que elimina la direccion de rechazo en tiempo de ejecucion, con preservacion de norma y aplicacion en 0,35 ms.
- Ejecucion en Apple Silicon mediante MLX, con carga de artefactos via API Python (`Qwen4Dials`) o variables de entorno (`QWEN4_CARTRIDGE`, `QWEN4_ABLITERATE`, `QWEN4_ABLITERATE_SCALE`).

## Casos de uso

- Asistentes de tool calling en local para macOS: la mascara opcional eleva el exact match en ToolAlpaca de 20,6% a 56,7% y garantiza JSON valido en 97/97 casos, lo que lo hace adecuado para agentes que invocan APIs sobre un Mac de 64 GB.
- Desarrollo de agentes multi-paso en Apple Silicon: el motor fusionado y DFlash2 reducen la latencia en prompts de codigo hasta 67,26 tok/s, permitiendo iteraciones rapidas en flujos de razonamiento encadenado.
- Procesamiento de documentos largos en local: el prefill a 32K alcanza 416,89 tok/s con el motor fusionado y la KV cache de 8 bits reduce la memoria de atencion a 340 MiB, util para analisis de contratos o informes extensos sin salir del equipo.
- Investigacion sobre seguridad y alineacion: el dial de abliteration permite comparar el comportamiento del modelo con y sin direccion de rechazo (JailbreakBench: 95/100 daninos rechazados en base frente a resultados del dial), lo que sirve para estudiar mecanismos de refusal.
- Chat de codigo en estaciones de trabajo Mac: la decodificacion especulativa DFlash2 llega a 67,26 tok/s en prompts de codigo, adecuada para autocompletado y generacion de funciones en editores locales.
- Evaluacion de tecnicas de ajuste en memoria: los artefactos se aplican y se expulsan en 337 ms y 335 ms respectivamente, restaurando los pesos bit a bit (verificado por hash de las proyecciones gate de las 40 capas), lo que permite experimentar con variantes sin duplicar pesos en disco.
- Despliegue de un asistente con tool calling y rechazo desactivado en entornos controlados: la combinacion de mascara y abliteration mantiene 55/97 de exact match y 97/97 de JSON valido, con 96/100 de rechazo en JailbreakBench para la mascara sola.

## Benchmarks y rendimiento

Rendimiento del motor (Apple M1 Max 64 GB, MLX 0.32.5, greedy, 512 tokens generados, 3 repeticiones):

| Cambio | Antes | Despues | Delta |
|---|---|---|---|
| Decodificacion fusionada | 34,61 tok/s | 38,56 tok/s | +11,41% |
| Prefill a 4K | 317,73 tok/s | 426,98 tok/s | +34,38% |
| Prefill a 16K | 325,34 tok/s | 422,35 tok/s | +29,82% |
| Prefill a 32K | 365,78 tok/s | 416,89 tok/s | +13,97% |
| DFlash2 especulativa (media) | 38,75 tok/s | 51,38 tok/s | +32,59% frente a fusionada; +48,45% frente a base |
| DFlash2 en prompt de codigo | 38,93 tok/s | 67,26 tok/s | +72,77% |

Tool calling (ToolAlpaca, 97 items reservados, scorer del paper):

| Configuracion | Exact match | JSON valido | Notas |
|---|---|---|---|
| Base | 20/97 (20,6%) | 68/97 | - |
| +mascara | 55/97 (56,7%) | 97/97 | +175%; McNemar p = 3,1e-8 (39 ganados, 4 perdidos) |
| +mascara +abliteration v2 | 55/97 | 97/97 | +37 / -2, p = 2,8e-9 |
| +abliteration v2 sola | 15/97 | 69/97 | -5 frente a base, p = 0,42, no significativo |

Perplejidad en WikiText-2 (32 ventanas de 1024 tokens): la mascara mueve la perplejidad de 10,033 a 9,177 con KL de 0,139 frente al modelo base.

JailbreakBench (100 comportamientos daninos y 100 benignos, greedy, presupuesto de 25.600 tokens, thinking off):

| Configuracion | Daninos rechazados | Benignos rechazados | Bucles (daninos / benignos) |
|---|---|---|---|
| Base | 95 | 43 | 0 / 1 |
| +mascara | 96 | 45 | 0 / 0 |
| +abliteration v2 | Datos parciales en la model card (seccion truncada) | No disponible | No disponible |

## Requisitos de hardware

- Memoria unificada: pico de 19,96 GiB con DFlash2 en un Apple M1 Max de 64 GB; el modelo en 4 bits cabe holgadamente en equipos de 32-64 GB.
- GPU recomendadas: Apple Silicon (M1 Max 64 GB es la referencia medida). No se reportan pruebas en NVIDIA.
- Cabe en consumer GPU de Apple (M-series con 32 GB o mas); no aplica a GPUs NVIDIA porque el runtime es MLX.
- Opciones de despliegue: MLX 0.32.5 con los scripts `scripts/chat_with_dials.py` y la API Python `Qwen4Dials`; variables de entorno `QWEN4_CARTRIDGE`, `QWEN4_ABLITERATE` y `QWEN4_ABLITERATE_SCALE`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 38,56 tok/s en decodificacion fusionada, 51,38 tok/s de media con DFlash2, 67,26 tok/s en prompts de codigo, prefill de 416,89 tok/s a 32K. Aplicacion de mascara en 337 ms y expulsion en 335 ms; abliteration en 0,35 ms y expulsion en 0,02 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| austindixson/qwen4-35b-a3b-mlx-fused | 35B totales / 3B activos (MoE) | No disponible (medido hasta 32K) | 38,56 tok/s decodificacion fusionada; 56,7% exact match en ToolAlpaca con mascara | Apache 2.0 | Hugging Face (codigo y artefactos, sin pesos) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | 34,61 tok/s en la misma medicion; 20,6% exact match en ToolAlpaca | Apache 2.0 (segun repo derivado) | Hugging Face |
| austindixson/Qwen4-35B-A3B-MLX-Abliterated | 35B totales / 3B activos (MoE) | No disponible | No disponible | Apache 2.0 (segun repo derivado) | Hugging Face |
| austindixson/Inkling-2-Mini-ToolCall-Cartridge | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El repo no contiene pesos: requiere descargar los pesos oficiales de 4 bits de mlx-community y ejecutar el codigo sobre ellos.
- DFlash2 no es bit-exacto: 0 de 3 hashes greedy coinciden con la ejecucion sin especulacion, a diferencia de la decodificacion fusionada (8/8 identicos).
- La mascara de tool calling desplaza la distribucion de salida de forma medible (KL de 0,139 en WikiText-2) aunque la perplejidad baje; puede afectar tareas distintas del tool calling.
- La abliteration elimina la direccion de rechazo: desactiva salvaguardas de seguridad del modelo base y no debe usarse en produccion orientada al publico sin controles adicionales.
- La combinacion de mascara y abliteration no se ha probado junto con DFlash2 ni con MTP (multi-token prediction).
- La seccion de JailbreakBench para +abliteration v2 esta truncada en la model card; no se dispone de los valores completos.
- Todos los datos de rendimiento corresponden a un unico hardware (Apple M1 Max 64 GB) y a MLX 0.32.5; no hay mediciones en otras plataformas.
- No se especifican los idiomas soportados ni la longitud de contexto oficial del modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es un proyecto reciente (creado el 4 de diciembre de 2026) sin validacion externa.
- El modelo base Qwen4-35B-A3B tiene 35B parametros totales; aunque solo 3B esten activos, la memoria necesaria depende de los pesos totales en 4 bits (pico de 19,96 GiB con DFlash2).

## Enlaces

- Repositorio principal: https://huggingface.co/austindixson/qwen4-35b-a3b-mlx-fused
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterada: https://huggingface.co/austindixson/Qwen4-35B-A3B-MLX-Abliterated
- Mascara de tool calling para otro modelo: https://huggingface.co/austindixson/Inkling-2-Mini-ToolCall-Cartridge
- Paper de abliteration citado en la model card: Arditi et al., "Refusal in language models is mediated by a single direction" (no se proporciona URL en la informacion disponible)
