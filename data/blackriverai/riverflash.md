# BlackRiverAI/RiverFlash

## Resumen

RiverFlash es un motor de inferencia multimedia nativo escrito en C++20 sobre HIP/ROCm, desarrollado por BlackRiverAI y derivado del proyecto Tela de Sfumato AI. No es un modelo de pesos en si, sino un runtime que ejecuta generacion de video con audio sincronizado (texto a video, imagen a video, video a video con referencias) sobre la GPU integrada AMD Radeon 8060S (gfx1151, RDNA 3.5) del Ryzen AI Max+ 395, es decir, la plataforma Strix Halo con memoria unificada.

El proposito del proyecto es evitar por completo el stack PyTorch y el runtime de ComfyUI en ROCm, ofreciendo un binario nativo (`rf_cli`) que ejecuta el pipeline MiniMax-H3 con acondicionamiento Ref2VA multipreferencia, decodificacion DWD pi-H3 1.5 en 2 o 4 pasos, codificacion de texto con Qwen3.8 27B en W4A8, VAE LynnReal Light y un stack de atencion V8 con SLA, BlockSparse e INT8 SageAttention, ademas de reescalado de video RelayVSR x2/x4.

Es relevante porque demuestra inferencia nativa de generacion de video de difusion en hardware consumer AMD con memoria unificada, un nicho tradicionalmente cubierto solo por GPUs NVIDIA. El repositorio de Hugging Face no aloja pesos: contiene documentacion, configuraciones verificadas y manifiestos de tensores; los checkpoints se obtienen por separado bajo sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia C++20/HIP; pipeline de difusion DiT para video y audio (MiniMax-H3) con codificador Qwen3.8 27B |
| Parametros totales | No aplica al runtime; checkpoints externos (codificador Qwen3.8 27B, DiT MiniMax-H3 FL2VA/Ref2VA) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como ventana de texto; umbral tecnico de secuencia: 8192 filas para cambiar de kernel de atencion |
| Tipos de cuantizacion | INT8 (DiT, texto, VAE de video), W4A8 (codificador de texto), ConvRot, adaptador DWD INT8 |
| Idiomas soportados | No disponible |
| Licencia | Business Source License 1.1 (copyright 2026 ScrapeGraphAI Inc., d/b/a Sfumato AI) |
| Formato de pesos | No aloja pesos; referencias a checkpoints `.safetensors` externos |

## Arquitectura y entrenamiento

RiverFlash es un motor de ejecucion, no un modelo entrenado, por lo que no hay datos de entrenamiento propios ni proceso de RLHF/DPO documentado. Su arquitectura tecnica consiste en kernels HIP escritos a mano con rocWMMA 2.2.1 y hipBLAS, compilados con clang 23 y CMake 4.2. El pipeline de generacion combina un DiT de difusion (MiniMax-H3 en variantes FL2VA y Ref2VA) con un codificador de texto Qwen3.8 27B en W4A8, una VAE de video LynnReal Light en INT8 y un adaptador DWD pi-H3 1.5 que permite muestreo en 2 o 4 pasos con sampler pi-Flow (shift 12/3, CFG 1.0).

El stack de atencion V8 integra SLA, BlockSparse y un kernel INT8 SageAttention tomado de Comfy Kitchen; por debajo de `min_seq_len=8192` filas se usa el kernel denso `ck.int8_attention` y por encima entra el stack V8 nativo. Se incluye tambien atencion dispersa Spark, reescalado RelayVSR x2/x4 y un sink de token0 conarrollo Plato cargado desde el directorio de claves. El proyecto incorpora la malla de frames H3 de 5+17n y genera audio sincronizado de forma nativa, sin recurrir a CPU ni a PyTorch.

## Capacidades

- Generacion de video a partir de texto (T2VA), imagen inicial (I2VA), imagen final (L2VA) y primer y ultimo frame (FL2VA).
- Acondicionamiento multipreferencia Ref2VA con hasta cuatro imagenes de referencia independientes.
- Generacion de audio sincronizado con el video de forma nativa.
- Codificacion de texto con Qwen3.8 27B en cuantizacion W4A8 y claves Plato con sink de token0.
- Decodificacion acelerada DWD pi-H3 1.5 en 2 o 4 pasos.
- Reescalado de video RelayVSR x2 y x4 integrado en el mismo motor.
- Atencion dispersa (SLA, BlockSparse, Spark) para secuencias largas.
- Inferencia nativa en ROCm/HIP sobre gfx1151 sin PyTorch, sin ComfyUI y sin fallback a CPU.
- Integracion con Riverfield para lanzar apps de escritorio (`h3-ref2va-riverflash`, `h3-fl2va-riverflash`) y ejecutar SuperPrompt mediante MCP.
- Capacidad de generar prompts mediante SuperPrompt sin validadores semanticos ni reescritura de prompts.

## Casos de uso

- Generacion de clips cortos con dialogo y audio sincronizado en equipos con Ryzen AI Max+ 395: el motor ejecuta el pipeline completo en la GPU integrada con 112 GiB visibles de memoria unificada, evitando CUDA y PyTorch.
- Prototipado de video a partir de imagen inicial o de primer y ultimo frame: la app `h3-fl2va-riverflash` expone tres modos (T2VA, I2VA, L2VA, FL2VA) utiles para animar fotografias o previsualizar planos.
- Creacion de personajes consistentes con Ref2VA: hasta cuatro imagenes de referencia independientes permiten fijar identidad en varias generaciones sin reentrenamiento.
- Postproduccion con reescalado integrado: RelayVSR x2/x4 eleva la resolucion dentro del mismo binario, reduciendo la necesidad de herramientas externas.
- Despliegue de avances en movimiento sobre hardware local sin NVIDIA: reduce costes frente a alquiler de GPUs y permite iterar en un portatil o mini PC con Strix Halo.
- Integracion con flujos creativos basados en prompting asistido: SuperPrompt y MCP permiten compilar briefs y enviarlos al motor sin bucles obligatorios de reparacion.
- Evaluacion tecnica de stacks de atencion cuantizada: los smoke tests `rf_attn_smoke`, `rf_dwd_smoke`, `rf_spark_smoke` y otros permiten validar cada kernel de forma aislada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a `hip/RESULTS.md` en GitHub para logs y evidencias de calidad, que no forman parte del material proporcionado. Los parametros documentados incluyen resolucion `320x192`, 5 frames, 2 pasos, sampler pi-Flow con shift 12/3 y CFG 1.0 en el comando de paridad V8 verificado.

## Requisitos de hardware

- VRAM: no disponible como cifra cerrada; la configuracion validada usa 128 GB LPDDR5X unificada con 112 GiB visibles a HIP.
- GPU validada: AMD Radeon 8060S iGPU (gfx1151, RDNA 3.5, wave32, 20 CUs) en Ryzen AI Max+ 395.
- Otras GPUs AMD: no testadas segun la documentacion.
- GPU NVIDIA: el arbol CUDA de referencia esta en GitHub pero no forma parte del backend HIP de RiverFlash.
- Software: Ubuntu 26.04, ROCm core-10.0 / HIP 7.15, clang 23, rocWMMA 2.2.1, hipBLAS, CMake 4.2 o superior, Ninja y compilador C++20.
- No hay binarios precompilados; hay que compilar con `cmake -S hip -B hip/build`.
- Despliegue: binario nativo `hip/build/engine/rf_cli`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No cabe en GPUs consumer de 16-24 GB en el estado actual: el proyecto esta disenado para memoria unificada del tamano de Strix Halo.

## Comparativa con modelos similares

| Aspecto | RiverFlash | Tela (upstream Sfumato AI) | Pipeline ComfyUI con MiniMax-H3 |
|---|---|---|---|
| Naturaleza | Motor nativo C++/HIP | Motor de inferencia upstream | Runtime basado en PyTorch |
| Hardware objetivo | AMD gfx1151 (Strix Halo) | No especificado en la informacion | GPU NVIDIA/AMD con PyTorch |
| Dependencia PyTorch | No | No disponible | Si |
| Licencia | Business Source License 1.1 | Business Source License 1.1 | Licencia de ComfyUI |
| Pesos incluidos | No (solo manifiestos) | No disponible | No, se cargan aparte |
| Audio sincronizado | Nativo | Heredado de Tela | Depende del nodo |

## Limitaciones y advertencias

- Solo se ha validado la configuracion gfx1151 del Ryzen AI Max+ 395; otras GPUs AMD no estan testeadas.
- No hay binarios precompilados; el usuario debe compilar con ROCm 10, HIP 7, rocWMMA 2.2.1 y clang 23.
- El repositorio no aloja pesos; los checkpoints (MiniMax-H3, Qwen3.8 27B, VAE LynnReal, adaptadores DWD, claves Plato) tienen licencias upstream propias y pueden restringir el uso comercial.
- La licencia Business Source License 1.1 limita el uso en produccion comercial hasta la fecha de cambio de licencia correspondiente.
- No es una release oficial de Sfumato AI; es un proyecto independiente derivado de Tela.
- Riesgo de alucinacion y sesgos: no disponible en la documentacion proporcionada.
- Idiomas soportados: no disponibles.
- La eliminacion del fallback a CPU implica que no hay degradacion graciosa si la GPU o ROCm fallan.
- La atencion cambia de kernel segun el umbral de 8192 filas, por lo que el comportamiento de calidad puede variar con la longitud de secuencia.

## Enlaces

- Hugging Face: https://huggingface.co/BlackRiverAI/RiverFlash
- Repositorio GitHub: https://github.com/BlackRiver-AI/RiverFlash
- README del motor: https://github.com/BlackRiver-AI/RiverFlash/blob/main/hip/README.md
- Resultados tecnicos: https://github.com/BlackRiver-AI/RiverFlash/blob/main/hip/RESULTS.md
- Modelos compatibles: https://github.com/BlackRiver-AI/RiverFlash/blob/main/MODELS.md
- Proyecto upstream Tela: https://github.com/sfumato-ai/tela (commit 3fe81c80b3816c9b7093b0194d58de0f2c18cdc5)
- Integracion Riverfield: https://github.com/ai-joe-git/riverfield
