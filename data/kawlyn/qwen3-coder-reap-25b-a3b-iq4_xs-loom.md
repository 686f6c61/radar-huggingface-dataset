# Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom

## Resumen

Qwen3-Coder-REAP-25B-A3B es una variante podada con REAP (Mixture-of-Experts pruning) del modelo de codigo Qwen3-Coder de 25B parametros con 3B activos por token, distribuida en formato GGUF por Cerebras y cuantizada por bartowski. Sobre ese checkpoint, el usuario Kawlyn publica en este repositorio un paquete de codigo fuente para AMD Loom (`hrx-loom 0.3.0`) con programas `.loom` y una ficha `model.json`, optimizado para la GPU de consumo AMD Radeon RX 9070 XT (`gfx1201`, arquitectura RDNA4, 16 GB de VRAM) con la cuantizacion `IQ4_XS`.

El repositorio no duplica los pesos: `model.json` y `model.json.lock` fijan el origen, el tamano y los hashes SHA-256 del GGUF upstream, que `lemonade pull` o `loom-fetch` descargan automaticamente. Es relevante porque demuestra inferencia de un MoE de 25B en una GPU AMD consumer con incrementos medidos frente a `llama.cpp` ROCm `b12973`: +80,1% en decodificacion de texto tipo ensayo, +56,9% en codigo, +39,3% en decodificacion de 2k tokens y una carga en frio 5,2 veces mas rapida (2,03 s frente a 10,53 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (REAP), con `E=103` expertos, sobre Qwen3-Coder |
| Parametros totales | 25B (segun el nombre del checkpoint `Qwen3-Coder-REAP-25B-A3B`) |
| Parametros activos | 3B (segun el nombre del checkpoint `A3B`) |
| Longitud de contexto | 8192 tokens en el preset `chat-16gb` de Loom (`context_capacity: 8192`, `prefill_capacity: 512`) |
| Tipos de cuantizacion | IQ4_XS (GGUF `cerebras_Qwen3-Coder-REAP-25B-A3B-IQ4_XS.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Paquete `.loom`: MIT; pesos upstream: Qwen y Cerebras Apache-2.0 |
| Formato de pesos | GGUF (13.440.072.288 B, SHA-256 `835a551f...`); paquete Loom `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts de 25B parametros con 3B activos, derivado de Qwen3-Coder mediante podado REAP de expertos, hasta 103 expertos (`E=103`, no multiplo de 8). La implementacion de Loom incluye un parche en `gen_moe.py` para soportar ese numero de expertos, requisito clave para ejecutar el checkpoint sin recompresion adicional.

El autor no documenta datos de entrenamiento originales: el repositorio solo describe el empaquetado para Loom y el pinning del checkpoint GGUF cuantizado. La innovacion tecnica destacable es el conjunto de kernels nativos `iq4_xs` para MoE en `gfx1201` (RDNA4): 69/69 pruebas de kernel superadas, con 44/44 kernels cubiertos. El preset usa `completion_spin_ns=4294967295`, `memory_bytes=15000000000`, `state_slab_bytes=4mib` y `weight_slab_bytes=64mib`, con `rows: 1`, `prefill_capacity: 512` y `max_tokens: 4096`.

## Capacidades

- Generacion de texto y codigo, orientada al checkpoint base Qwen3-Coder-REAP-25B-A3B.
- Tool calling / function calling: validado con la llamada `get_weather` en 0,33 s mediante Lemonade Server.
- Conversaciones multi-turno: prueba E2E con respuesta correcta al segundo turno (`Teal`).
- Streaming por Server-Sent Events: 111,4 ms de latencia y 117,2 tok/s en la prueba E2E.
- Prefill y decodificacion de contexto largo: `1k_pp` a 5419,1 tok/s de prefill y `2k_dec` a 130,1 tok/s de decodificacion.
- No requiere activar modo de pensamiento: la model card indica que no hace falta alternar thinking mode.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Asistente de codigo en una GPU AMD de consumo: el modelo ocupa aproximadamente 13,4 GB de pesos IQ4_XS y encaja en los 16 GB de una RX 9070 XT, con 153,6 tok/s de decodificacion en el caso `code`, util para autocompletado y edicion en un IDE local.
- Generacion de codigo por lotes: el prefill de `code` alcanza 829,3 tok/s, lo que permite procesar prompts largos dentro de un contexto de 8192 tokens en tareas de CI/CD o pruebas automaticas locales.
- Chat con function calling: la llamada `get_weather` validada en 0,33 s permite integrar el modelo en un asistente que consulte APIs externas.
- Atencion al cliente con contexto de 8192 tokens: permite conversaciones multi-turno con historial largo (prueba multi-turno validada en Lemonade Server).
- Empaquetado y despliegue con Lemonade o `loom-serve`: `lemonade pull Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom` descarga el paquete y el GGUF con verificacion SHA-256, sin duplicar pesos.
- Servidor HTTP local con SSE: `loom-serve` en 127.0.0.1:8080 con 8 workers y streaming SSE valido, apto para prototipos de aplicaciones.
- Validacion de hardware AMD: el repositorio sirve como referencia para reproducir los numeros de Loom frente a `llama.cpp` ROCm en `gfx1201`.

## Benchmarks y rendimiento

Comparativa publicada por el autor en RX 9070 XT (`gfx1201-16gb`), contra `llama.cpp` ROCm `b12973`:

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 62,8 | 73,3 | 155,4 | 48,2 | 318,7 | 273,0 |
| `essay` | 64,6 | 46,8 | 155,4 | 86,3 | 417,8 | 577,3 |
| `code` | 39,8 | 47,0 | 153,6 | 97,9 | 829,3 | 702,2 |
| `1k_pp` | 188,2 | 205,7 | 142,7 | 93,0 | 5419,1 | 4957,7 |
| `2k_dec` | 367,2 | 431,5 | 130,1 | 93,4 | 5531,6 | 4706,8 |

Otros resultados: carga en frio de 2,03 s frente a 10,53 s; +80,1% en decodificacion de ensayo, +56,9% en codigo, +39,3% en 2k, y 5,2x mas rapido en carga frente a `llama.cpp` ROCm. Pruebas de correccion: `short` exacto 5/5, `2k_dec` con prefijo exacto de 546 caracteres. Admision a contexto completo (`ctx=8192, rows=1, prefill=512`): PASS con `--memory_bytes=15000000000`, incluyendo HTTP 400 al superar limite y recuperacion con `Paris`.

## Requisitos de hardware

- VRAM: los pesos `IQ4_XS` ocupan 13.440.072.288 B (unos 12,5 GiB); el preset de Loom declara `memory_bytes=15000000000` (15 GB) para contexto completo de 8192 con prefill 512.
- GPU objetivo: AMD Radeon RX 9070 XT (RDNA4, `gfx1201`, 16 GB de VRAM). Es una GPU de consumo con la que el modelo cabe con margen de unos 2,5 GB.
- Sistemas hibridos iGPU/dGPU: debe identificarse el `/dev/dri/renderD*` correcto antes de fijar `HAL_AMD_GPU_ASSIGNMENT`; si solo hay una GPU AMD, se omite.
- Despliegue: `hrx-loom 0.3.0` (`loom-fetch` + `loom-serve` via `pip install "hrx-loom[hf]==0.3.0"`) y Lemonade Server (`lemonade pull`). Tambien se compara con `llama.cpp` ROCm `b12973`.
- Throughput medido: decodificacion de 130,1 a 155,4 tok/s; prefill de 318,7 a 5531,6 tok/s segun caso; TTFT de 39,8 a 367,2 ms. El case `essay` pierde frente a `llama.cpp` en TTFT (64,6 vs 46,8 ms) y prefill (417,8 vs 577,3 tok/s).
- Configuracion de servidor de referencia: `--listen=127.0.0.1:8080 --workers=8 --completion_spin_ns=4294967295`.
- No se documenta soporte para otras GPUs (NVIDIA u otras AMD).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RX 9070 XT | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-Coder-REAP-25B-A3B IQ4_XS (Loom, este repo) | 25B totales, 3B activos | 8192 en preset `chat-16gb` | dec 130,1-155,4 tok/s; carga 2,03 s | MIT (paquete); Apache-2.0 (pesos) | GGUF + `.loom` |
| Mismo checkpoint en `llama.cpp` ROCm `b12973` | 25B / 3B activos | no indicado | dec 48,2-97,9 tok/s; carga 10,53 s | Apache-2.0 (pesos) | GGUF |
| Upstream `bartowski/cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF` | 25B / 3B activos | no indicado | no disponible | Apache-2.0 | GGUF |
| Qwen3-Coder sin podar (familia) | no disponible en esta ficha | no disponible | no disponible | Apache-2.0 | no disponible |

Los dos primeros comparan el mismo checkpoint bajo dos runtimes; la diferencia es de implementacion, no de pesos.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: requiere descargarlos de `bartowski/cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF` @ `c279f99e...`; sin red o con un commit distinto, los hashes de `model.json.lock` invalidaran la carga.
- Licencia dual: los archivos `.loom` son MIT, pero los pesos upstream quedan sujetos a terminos Apache-2.0 de Qwen y Cerebras; conviene revisar obligaciones de atribucion en uso comercial.
- Contexto efectivo limitado a 8192 tokens en el preset `chat-16gb`; `prefill_capacity` de 512 y `max_tokens` de 4096.
- Solo validado en RX 9070 XT (`gfx1201`, 16 GB): no hay pruebas en otras GPUs AMD ni NVIDIA, y el paquete depende de kernels especificos de RDNA4.
- Rendimiento inferior a `llama.cpp` en `essay` para TTFT y prefill, segun los propios datos del autor.
- Es un checkpoint podado con REAP: el podado puede degradar calidad en tareas fuera del dominio de codigo; no se publican benchmarks de calidad (MMLU, HumanEval, GSM8K).
- Idiomas soportados no documentados; no asumir multilingues sin verificar.
- Riesgo de alucinacion no cuantificado: no hay evaluacion de veracidad en la informacion disponible.
- Uso de `HAL_AMD_GPU_ASSIGNMENT` mal configurado en sistemas con iGPU puede seleccionar la GPU equivocada.
- Repositorio con 51 descargas y 0 likes: comunidad reducida, poco feedback externo sobre estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/qwen3-coder-reap-25b-a3b-iq4_xs-loom
- Checkpoint base: https://huggingface.co/bartowski/cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF
- Benchmarks interactivos: https://lemoncream.paniclab.org/
- Repositorio GitHub con scripts y metodologia: https://github.com/kawlyn/rx9070xt-loom-models
