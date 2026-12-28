# Kawlyn/devstral-small-2-24b-q3_k_m-loom

## Resumen

Kawlyn/devstral-small-2-24b-q3_k_m-loom es un paquete de codigo fuente (formato propietario `.loom`, biblioteca `hrx-loom 0.3.0`) que encapsula el checkpoint cuantizado `Devstral-Small-2-24B-Instruct-2512-Q3_K_M.gguf`, derivado de la familia Devstral Small 2 de Mistral. Lo publica el usuario independiente Kawlyn, no Mistral, con un objetivo muy concreto: hacer que un modelo de 24.000 millones de parametros instruido para programacion pueda ejecutarse en una GPU de consumo AMD Radeon RX 9070 XT (arquitectura RDNA4, `gfx1201`, 16 GB de VRAM).

El repositorio no duplica los pesos: contiene programas `.loom` y tarjetas `model.json` / `model.json.lock` que fijan origen, tamano y SHA-256 del checkpoint upstream, que se descarga automaticamente con `lemonade pull` o `loom-fetch`. El preset `chat-16gb` admite una ventana de 14.336 tokens con 4 filas de batch y un prefill de 1.024, encajando por debajo de un presupuesto de 15 GB de memoria de dispositivo.

Su relevancia es practica: valida ejecucion local de un modelo de programacion de 24B en hardware RDNA4 con inferencia de 29-33 tokens/s y una carga en frio 7,6 veces mas rapida que `llama.cpp` ROCm (4,08 s frente a 30,94 s), a costa de un prefill mucho mas lento y una decodificacion entre un 20 % y un 23 % inferior a `llama.cpp` en los mismos casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (etiqueta `mistral3` en el paquete; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 24B nominales (el archivo Q3_K_M pesa 11.474.619.552 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 14.336 tokens en el preset `chat-16gb` |
| Tipos de cuantizacion | GGUF `Q3_K_M` (3 bits, formato k-quant) |
| Idiomas soportados | no disponible (la model card no lista idiomas; el modelo base proviene de una familia Mistral) |
| Licencia | MIT para los archivos del paquete del repo; los pesos quedan sujetos a los terminos upstream de Mistral / Apache-2.0 |
| Formato de pesos | GGUF (`Devstral-Small-2-24B-Instruct-2512-Q3_K_M.gguf`), empaquetado en `.loom` con `model.json` y `model.json.lock` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se indican tokens de preentrenamiento, composicion del dataset ni uso de RLHF, DPO o tecnicas de postentrenamiento. Lo que si se documenta es la capa de ejecucion: `hrx-loom 0.3.0` interpreta los archivos `.loom` y sirve el modelo GGUF sin modificarlo, con paridad greedy exacta frente a `llama.cpp` ROCm `b12973` en el caso `p9k` (9.525 tokens, 279/279 caracteres exactos, superando los 8.192 tokens de `attn_temp_scale`) y un prefijo exacto de 565 caracteres en el caso `essay`.

La innovacion tecnica del paquete esta en el runtime: la cuantizacion `q3_k` usa los matvec de respaldo no-RDNA4 incluidos en Loom v0.3.0, lo que explica el mejor arranque y el peor throughput frente a `llama.cpp`. Se validan 74 de 74 pruebas de kernel GPU (45 kernels cubiertos), y se comprueba la admision de contexto completo (`ctx=14336`, `rows=4`, `prefill=1024`) dentro de `--memory_bytes=15000000000`, con HTTP 400 y recuperacion sanity (`'Paris'`) cuando se supera el limite.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno (validado en Lemonade Server E2E con respuesta `Teal.`).
- Programacion: el modelo base es Devstral, familia orientada a tareas de codigo (etiqueta `coding` en el repo).
- Tool calling / function calling: validado con la llamada `get_weather` en 0,74 s.
- Streaming por SSE: 32,2 tokens/s en el flujo validado.
- Razonamiento multi-paso: no se documenta un modo thinking; la model card indica explicitamente "no thinking mode toggle needed".
- Capacidades multilingues: no documentadas ni en el repo ni en la model card.
- Modos de ejecucion: preset `chat-16gb` con `context_capacity=14336`, `prefill_capacity=1024` y `max_tokens=4096`.
- No se menciona soporte de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de programacion local en una RX 9070 XT: el preset `chat-16gb` mantiene 14.336 tokens de contexto, suficientes para ficheros completos y varios mensajes de historial sin salir de los 16 GB de VRAM.
- Servidor de chat domestico con Lemonade Server: `lemonade pull` descarga el paquete y el `lemonade serve` expone un endpoint con streaming SSE a ~32 tokens/s, adecuado para interfaces tipo Chatbox.
- Automatizacion de llamadas a herramientas: la latencia de tool calling verificada (0,74 s para `get_weather`) permite usarlo en flujos de funcion corta tipo asistente de calendario o consultas locales.
- Revisar y completar codigo en entornos sin acceso a nube: un modelo de 24B con 3 bits entra en 11,5 GB de pesos y deja margen para KV-cache y slabs de estado en 15 GB de memoria presupuestada.
- Evaluacion de runtimes Amd/RDNA4: el paquete incluye comparativas de TTFT, decode y prefill frente a `llama.cpp` ROCm, util para decidir entre backends en un pipeline de pruebas.
- Despliegue en equipos hibriles iGPU + dGPU: la configuracion permite fijar la GPU con `HAL_AMD_GPU_ASSIGNMENT=linux_device:226:128`, util en estaciones de trabajo con dos dispositivos AMD.
- Prototipado de agentes de varios pasos: contexto de 14.336 tokens y tool calling permiten loops de agente cortos, aunque el prefill de 967 tokens/s limita prompts muy largos.

## Benchmarks y rendimiento

Los unicos datos disponibles son las comparativas del autor frente a `llama.cpp` ROCm `b12973` en RX 9070 XT (`gfx1201-16gb`). No hay resultados de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom decode (tok/s) | llama.cpp decode (tok/s) | Loom prefill (tok/s) | llama.cpp prefill (tok/s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 135,3 | 56,8 | 33,2 | 40,5 | 110,9 | 9.984,6 |
| `essay` | 253,9 | 58,4 | 32,5 | 41,6 | 86,6 | 9.829,4 |
| `code` | 257,0 | 62,7 | 32,8 | 41,7 | 112,8 | 9.266,3 |
| `1k_pp` | 1.081,4 | 693,9 | 32,3 | 41,1 | 938,6 | 2.258,2 |
| `2k_dec` | 2.148,0 | 1.500,9 | 31,4 | 40,4 | 943,2 | 1.717,7 |
| `8k_pp` | 9.100,2 | 5.395,7 | 28,9 | 37,8 | 880,8 | 1.587,7 |
| `8k_dec` | 8.301,9 | 5.196,6 | 29,5 | 37,9 | 967,0 | 1.651,1 |

Metadatos de rendimiento: carga en frio de 4,08 s (Loom) frente a 30,94 s (`llama.cpp`), es decir 7,6 veces mas rapida; decodificacion 32,8 frente a 41,7 tok/s en `code`; prefill 967 frente a 1.651 tok/s en `8k_dec`; streaming SSE validado a 32,2 tok/s; tool call a 0,74 s.

## Requisitos de hardware

- VRAM: los pesos Q3_K_M ocupan 11.474.619.552 bytes (~10,7 GiB); el preset fija `--memory_bytes=15000000000` (15 GB), con `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`.
- GPU objetivo verificada: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB). No hay validacion documentada en otras GPU.
- Consumer GPU: si, en RX 9070 XT; no se aportan datos para GPU NVIDIA ni para modelos AMD inferiores.
- Despliegue: Lemonade Server (`lemonade pull Kawlyn/devstral-small-2-24b-q3_k_m-loom`), `loom-fetch` + `loom-serve` con `hrx-loom[hf]==0.3.0`, `--workers=8`, `--listen=127.0.0.1:8080`. Compatible tambien con el ecosistema GGUF de `llama.cpp`, que el autor usa como referencia en ROCm `b12973`.
- Latencia: TTFT entre 135 ms (`short`) y 9.100 ms (`8k_pp`); throughput de 28,9 a 33,2 tok/s en decodificacion y de 86,6 a 967 tok/s en prefill segun caso.
- Seleccion de dispositivo en sistemas hibridos: hay que verificar que nodo `/dev/dri/renderD*` corresponde a la RX 9070 XT antes de fijar `HAL_AMD_GPU_ASSIGNMENT`; se puede omitir si es la unica GPU AMD.

## Comparativa con modelos similares

No hay datos de benchmarks de calidad (MMLU, HumanEval, etc.) en la informacion proporcionada para comparar contra modelos de la misma categoria. La unica comparativa documentada es de runtime:

| Aspecto | Loom 0.3.0 (este paquete) | llama.cpp ROCm b12973 |
|---|---|---|
| Carga en frio | 4,08 s | 30,94 s |
| Decode (`code`) | 32,8 tok/s | 41,7 tok/s |
| Prefill (`8k_dec`) | 967,0 tok/s | 1.651,1 tok/s |
| Prefill corto (`short`) | 110,9 tok/s | 9.984,6 tok/s |
| Paridad greedy | Exacta en `p9k` (279/279 chars) | Referencia |

Alternativas de modelo comparable (mismo tamano o misma tarea): no disponible en la informacion suministrada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: requiere conexion a `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` en el commit `6e458b8add42681bfd023de5eab93637694aaf82`; si ese repositorio cambia o desaparece, el paquete deja de ser reproducible sin el lock.
- La licencia MIT cubre solo los archivos `.loom` del paquete; los pesos mantienen los terminos upstream de Mistral / Apache-2.0, que deben revisarse antes de uso comercial.
- Rendimiento inferior a `llama.cpp` en decodificacion (32,8 frente a 41,7 tok/s) y en prefill (hasta dos ordenes de magnitud en prompts cortos: 110,9 frente a 9.984,6 tok/s); el propio autor lo atribuye al uso de matvec de respaldo no-RDNA4 para `q3_k`.
- Validado unicamente en RX 9070 XT (`gfx1201`, 16 GB); no hay garantia de funcionamiento en otras GPU ni en CPU.
- La cuantizacion `Q3_K_M` introduce perdida de calidad frente a pesos de mayor precision; no se publican evaluaciones de calidad que cuantifiquen esa perdida.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- Sin modo thinking: no se ofrece control de razonamiento extendido.
- Riesgo de alusionacion inherente a un modelo de 24B cuantizado a 3 bits, agravado por la falta de benchmarks de calidad publicados en el repo.
- Contexto maximo efectivo de 14.336 tokens solo bajo el preset `chat-16gb` y con el presupuesto de memoria indicado; superarlo provoca rechazo HTTP 400.
- El proyecto tiene 26 descargas y 0 likes en el momento de la consulta, con runtime `hrx-loom 0.3.0` de terceros: madurez y soporte limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/devstral-small-2-24b-q3_k_m-loom
- Checkpoint base (GGUF): https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF
- Dashboard interactivo de benchmarks RX 9070 XT: https://kawlyn.github.io/rx9070xt-loom-models/
- Comparativa multi-GPU / iGPU: https://kawlyn.github.io/rx9070xt-loom-models/multi-gpu.html
- Repositorio GitHub con scripts y metodologia: https://github.com/kawlyn/rx9070xt-loom-models
