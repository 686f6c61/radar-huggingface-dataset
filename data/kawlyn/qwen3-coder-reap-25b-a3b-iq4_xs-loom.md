# Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom

## Resumen
Qwen3-Coder-REAP-25B-A3B (IQ4_XS) para AMD Loom es un paquete de código fuente (`hrx-loom 0.3.0`, ficheros `.loom` y `model.json`) publicado por Kawlyn que empaqueta, sin duplicar los pesos, el checkpoint GGUF `cerebras_Qwen3-Coder-REAP-25B-A3B-IQ4_XS.gguf` de `bartowski/cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF`. Esta pensado y verificado para la GPU AMD Radeon RX 9070 XT (`gfx1201`, 16 GB de VRAM) con los kernels nativos de AMD Loom, y se distribuye a traves de Lemonade Server o de `loom-fetch`/`loom-serve`.

El modelo subyacente es un MoE de Qwen3-Coder reducido mediante REAP (poda de expertos) hasta 25B parametros totales con 3 activos (`a3b`), especializado en generacion de texto y codigo. La aportacion del paquete no es el modelo en si, sino la integracion de inferencia especifica para RDNA4 (`gfx1201`), con kernels `iq4_xs` para MoE que en las pruebas del autor superan a `llama.cpp` ROCm `b12973` en decodificacion de ensayo (+80,1 %) y codigo (+56,9 %) y en carga en frio (5,2x mas rapida).

Es relevante porque demuestra que un MoE de 25B en cuantizacion `IQ4_XS` (13,44 GB de pesos) cabe y funciona con un preset de contexto de 8192 tokens en una GPU de consumo de 16 GB de AMD, un entorno habitualmente peor soportado que NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda de expertos REAP (pila derivada de Qwen3-Coder); kernels nativos `iq4_xs` para MoE en Loom |
| Parametros totales | 25B |
| Parametros activos | 3B (denominacion `A3B`) |
| Longitud de contexto | 8192 tokens en el preset `chat-16gb` (`context_capacity: 8192`, `prefill_capacity: 512`, `max_tokens: 4096`) |
| Tipos de cuantizacion | IQ4_XS (fichero de 13.440.072.288 B); el paquete solo empaqueta esta cuantizacion |
| Idiomas soportados | no disponible (no declarados en la informacion; el autor indica que no se necesita conmutador de modo thinking) |
| Licencia | MIT para los ficheros `.loom`; los pesos se mantienen bajo los terminos Apache-2.0 de Qwen/Cerebras |
| Formato de pesos | GGUF (`cerebras_Qwen3-Coder-REAP-25B-A3B-IQ4_XS.gguf`), no duplicado en el repo; ficheros `.loom` + `model.json` + `tokenizer.json` |

## Arquitectura y entrenamiento
El modelo es una variante MoE de la familia Qwen3-Coder reducida mediante REAP (poda selectiva de expertos), que conserva 25B parametros totales y activa unos 3B por token. El paquete de Kawlyn no reentrena nada: fija el checkpoint de `bartowski/cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF` en el commit `c279f99e1b6bd4b4afd300c07d4cb0614c67452b` y bloquea tamanos y hashes SHA-256 en `model.json` y `model.json.lock` (pesos: `835a551f...439eec8`; `tokenizer.json`: `a15cda23...c02a26`).

La innovacion tecnica esta en la capa de ejecucion: el autor parcheo `gen_moe.py` para soportar `E=103` expertos (numero no multiplo de 8 generado por REAP) y valido 69/69 pruebas de kernels GPU con 44/44 kernels cubiertos. El preset `chat-16gb` usa `rows: 1`, `prefill_capacity: 512` y flags de servicio `--memory_bytes=15000000000`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`. No hay datos disponibles sobre volumen de tokens, composicion del dataset ni si hubo fases de RLHF o DPO en el entrenamiento original.

## Capacidades
- Generacion de texto y codigo, con enfasis en tareas de programacion (el tag del repositorio es `coding`).
- Razonamiento multi-paso y conversacion multi-turno: en la validacion con Lemonade Server E2E se comprobo un chat de multiples turnos (respuesta `Teal`).
- Tool calling / function calling: la prueba E2E con `get_weather` se resolvio en 0,33 s.
- Servicio en streaming SSE: verificado con 111,4 ms de latencia y 117,2 tok/s de salida en la prueba de Lemonade.
- Contexto completo de 8192 tokens con `prefill=512` y `rows=1` admitido dentro del limite de memoria de 15.000.000.000 B, con rechazo HTTP 400 y recuperacion posterior cuando se supera el limite.
- Sin conmutador de modo thinking: el autor indica explicitamente que no se necesita toggle de pensamiento (no se documentan el uso de etiquetas think).
- Capacidades multimodales (vision/audio): no disponibles.

## Casos de uso
- Autocompletado y generacion de codigo en local sobre una RX 9070 XT: el modelo decodifica a 153,6 tok/s en la prueba `code` del autor, lo que permite generar bloques de codigo de varias decenas de tokens en fracciones de segundo sin salir de la estacion de trabajo.
- Integracion en flujos de CI/CD con `llama.cpp` u otro runtime GGUF: al ser un GGUF estandar `IQ4_XS`, puede usarse como paso de revision o generacion de parches en pipelines que no dispongan de GPU NVIDIA.
- Asistente de programacion con tool calling: la latencia de 0,33 s verificada en la llamada `get_weather` de Lemonade indica que es viable para agentes que encadenan consultas a APIs y edicion de ficheros.
- Chat multi-turno con contexto de 8k: adecuado para sesiones de depuracion en las que se pegan logs o ficheros fuente de varios miles de tokens (`2k_dec` con prefijo exacto de 546 caracteres validado, 130,1 tok/s).
- Servicio HTTP local para un equipo de desarrollo: `loom-serve` expone la API en `127.0.0.1:8080` con 8 workers y carga en frio de 2,03 s, lo que reduce el tiempo de arranque frente a `llama.cpp` ROCm (10,53 s).
- Evaluacion de rendimiento de RDNA4: el repo incluye scripts y metodologia para reproducir comparativas Loom frente a `llama.cpp` ROCm, util para quien dimensiona hardware AMD en inferencia local.
- Inferencia en GPU de consumo de 16 GB: frente a modelos adversos en VRAM, el MoE con 3B activos permite ejecutar decodificacion a 130–155 tok/s dentro de 15 GB de asignacion de memoria explicita.

## Benchmarks y rendimiento
Datos del autor frente a `llama.cpp` ROCm `b12973` en RX 9070 XT:

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 62,8 | 73,3 | 155,4 | 48,2 | 318,7 | 273,0 |
| `essay` | 64,6 | 46,8 | 155,4 | 86,3 | 417,8 | 577,3 |
| `code` | 39,8 | 47,0 | 153,6 | 97,9 | 829,3 | 702,2 |
| `1k_pp` | 188,2 | 205,7 | 142,7 | 93,0 | 5419,1 | 4957,7 |
| `2k_dec` | 367,2 | 431,5 | 130,1 | 93,4 | 5531,6 | 4706,8 |

- Tiempo de carga: 2,03 s (Loom) frente a 10,53 s (`llama.cpp` ROCm `b12973`), es decir, 5,2x mas rapido en frio.
- Mejoras de decodificacion con kernels nativos `iq4_xs` MoE: +80,1 % en `essay`, +56,9 % en `code` y +39,3 % en `2k_dec`.
- Pruebas de correccion: `short` exacto 5/5; `2k_dec` con prefijo exacto de 546 caracteres; recuperacion `Paris` tras rechazo por exceso de memoria.
- Validacion de kernels: 69/69 pruebas superadas, 44/44 kernels cubiertos.
- No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM: los pesos `IQ4_XS` ocupan 13.440.072.288 B (aproximadamente 12,5 GiB); el preset `chat-16gb` asigna `--memory_bytes=15000000000` (15 GB) y reserva slabs de 4 MiB (estado) y 64 MiB (pesos).
- GPU verificada: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB de VRAM), con variable `HAL_AMD_GPU_ASSIGNMENT=linux_device:226:128` en sistemas con iGPU y dGPU combinadas.
- GPU recomendadas: no hay datos para A100, H100, RTX 4090 ni otras; el paquete solo documenta la ruta AMD Loom en `gfx1201`.
- GPU de consumo: si cabe en una GPU de 16 GB, concretamente la citada RX 9070 XT.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom`) y Loom autonomo (`pip install "hrx-loom[hf]==0.3.0"`, `loom-fetch` + `loom-serve`); como GGUF estandar tambien es usable en runtimes compatibles con GGUF, aunque solo Loom esta validado y medido en esta ficha.
- Latencia y throughput medidos: TTFT entre 39,8 y 367,2 ms segun caso; decodificacion entre 130,1 y 155,4 tok/s; prefill entre 318,7 y 5531,6 tok/s; carga en frio de 2,03 s.
- Prueba E2E con Lemonade Server: streaming SSE a 111,4 ms y 117,2 tok/s; tool call `get_weather` en 0,33 s.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom | 25B totales, 3B activos | 8192 en preset `chat-16gb` | MIT (.loom); Apache-2.0 (pesos) | Solo Loom en RX 9070 XT; Sin datos de benchmarks academicos |
| bartowski/cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF | 25B totales, 3B activos | no disponible | Apache-2.0 (según el autor del paquete) | GGUF generico, compatible con multiples runtimes; no disponible en los datos |
| llama.cpp ROCm `b12973` ejecutando el mismo GGUF | 25B totales, 3B activos | no disponible | Herramienta con licencia propia; pesos Apache-2.0 | Amplia; en las pruebas del autor rinde entre 39 % y 80 % menos en decodificacion |

No se dispone de datos de rendimiento de otros modelos comparables (por ejemplo, otras variantes Qwen3 de tamanos similares) en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al derivar de un modelo de codigo especializado, su calidad fuera de ese dominio no esta evaluada.
- Riesgo de alucinacion: no se han publicado benchmarks de fidelidad ni de exactitud en razonamiento general, por lo que la produccion exige evaluacion propia antes de desplegar.
- Contexto limitado a 8192 tokens en el preset usado; la prueba de limite por memoria devolvio HTTP 400 al superar 15.000.000.000 B, lo que indica que ampliar contexto o configuracion basadas en `rows > 1` puede no caber.
- Validacion de calidad funcional reducida: las pruebas del autor son latencia, tokens por segundo, un prefijo exacto de 546 caracteres y respuestas cortas (`Paris`, `Teal`); no equivalen a una evaluacion de calidad del modelo.
- Licencia: los ficheros `.loom` son MIT, pero los pesos se rigen por los terminos Apache-2.0 de Qwen/Cerebras; conviene verificar las condiciones vigentes del repositorio upstream antes de uso comercial.
- Idoneidad de hardware: el paquete asume kernels nativos de RDNA4 (`gfx1201`) en Loom 0.3.0; no hay datos de funcionamiento correcto en otras arquitecturas AMD o en NVIDIA.
- El parche a `gen_moe.py` para un numero de expertos no multiplo de 8 (`E=103`) es un detalle especifico de esta build; actualizar la version de Loom puede romper la compatibilidad.
- Los pesos no se alojan en el repositorio: la descarga depende de `lemonade pull` o `loom-fetch` y de los hashes fijados en `model.json.lock`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom
- Repositorio base (GGUF de bartowski): https://huggingface.co/bartowski/cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF
- Repositorio GitHub del autor: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo y benchmarks: https://lemoncream.paniclab.org/
- Libreria `hrx-loom` (pip): `pip install "hrx-loom[hf]==0.3.0` (no se proporciona URL directa en la informacion disponible)
