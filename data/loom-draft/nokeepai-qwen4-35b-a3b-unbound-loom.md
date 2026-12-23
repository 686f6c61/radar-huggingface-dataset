# loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom

## Resumen

`loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF cuantizado Q4_K_M de `nokeepai/Qwen4-35B-A3B-Unbound`. Lo publica el usuario `loom-draft` el 17 de diciembre de 2026 y se genera automaticamente con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso. Por el nombre del checkpoint base se trata de un modelo Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE), aunque la model card no detalla su arquitectura ni su entrenamiento.

El modelo no es un fine-tune propio ni una nueva arquitectura: es un artefacto de portabilidad que traduce el GGUF original a kernels y programas ejecutables sobre el runtime `hrx-loom`/`hrx-system` de ROCm, orientado a GPUs AMD Strix Halo. Su relevancia actual es acotada y marcadamente experimental: el propio autor lo etiqueta como "draft runtime", advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y de que las pruebas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) no tienen evidencia registrada.

La tarjeta sirve sobre todo como banco de pruebas de rendimiento frente a llama.cpp ROCm en Strix Halo: con 47,7 tok/s de decodificacion en prompt corto (un 9 % por encima del mejor llama.cpp) pero prefill de 257-262 tok/s, un 76-78 % por debajo. No aporta resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE, inferida por el nombre del checkpoint base (Qwen4-35B-A3B); no detallada en la model card |
| Parametros totales | 35B (segun la nomenclatura del checkpoint base; no confirmado en la model card) |
| Parametros activos | 3B (segun la nomenclatura del checkpoint base; no confirmado en la model card) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); llama.cpp comparado con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF sharded en dos ficheros: `...-Q4_K_M-00001-of-00002.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); paquete Loom (`.loom` + `model.json`) |
| Token de salida maximo | 4.096 (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |

## Arquitectura y entrenamiento

El checkpoint base se identifica como Qwen4-35B-A3B-Unbound, es decir, un transformer de mezcla de expertos con 35B de parametros totales y 3B activos, distribuido en GGUF con cuantizacion Q4_K_M. La model card de este repositorio no documenta numero de capas, dimension oculta, numero de expertos, datos de entrenamiento, tokens vistos, uso de RLHF/DPO ni ninguna innovacion tecnica del modelo original. Tampoco aclara que significa el sufijo "Unbound" ni quien es `nokeepai`.

La aportacion tecnica de este paquete es exclusivamente de despliegue: `loom-port` genera programas `.loom` y kernels ejecutables sobre `hrx-system` (ROCm) a partir del GGUF, y el preset fija un pool de memoria dedicado (`--pool_backing=fixed`) y espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto. Las mediciones se realizan con AMD DevLab Dispatch sobre Strix Halo a 85 W de limite de potencia.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion en el preset servido.
- Hasta 4.096 tokens de salida por respuesta (limite del preset, no del modelo).
- Peticiones no concurrentes: un solo flujo simultaneo (`np 1`).
- Tool calling: sin determinar en la model card.
- Razonamiento o modo thinking: sin determinar. La model card no menciona etiquetas think.
- Ambos con esfuerzo de razonamiento: sin determinar.
- Entrada de imagen: el modelo upstream la soporta, pero Loom no implementa esa modalidad.
- Audio: no aplicable.
- Idiomas: no disponibles en la informacion del repositorio.

## Casos de uso

- Pruebas de generacion en AMD Strix Halo: el paquete se instala con `lemonade pull` o `loom-fetch` y levanta un servidor `/v1/chat/completions`, lo que permite medir decodificacion (47,7 tok/s) y prefill (257-262 tok/s) con el mismo GGUF frente a llama.cpp ROCm.
- Base para optimizacion de kernels ROCm: al ser un artefacto generado por `loom-port`, sirve como referencia reproducible para desarrollar y depurar los kernels de atencion y MoE del runtime `hrx-system` en GPUs AMD asequibles.
- Evaluacion comparativa de engines: el mismo `.loom` y el mismo GGUF permiten aislar diferencias de engine (offload, gestion de pool, espera activa) sin confundir el efecto con el modelo.
- Asistente local con contexto largo en una maquina personal: con 40.960 tokens y 3B activos, cabe en un equipo Strix Halo y permite resumir documentos de decenas de miles de tokens sin llamadas a la nube, siempre que el rendimiento de prefill reducido no sea limitante.
- Generacion de codigo asistida en un puesto de desarrollo AMD: la ventana de 40k permite incluir varios ficheros y el objetivo de token por token es suficiente para autocompletado interactivo (decode 46,8 tok/s con 2k de contexto).
- Prototipado de backends alternativos a llama.cpp: util para quien necesite validar un LLM bajo cuantizacion Q4_K_M en rocm sin depender solo de `llama-server`.
- Banco de pruebas de regresion de runtime: antes de publicar una version de `hrx-loom`, el paquete permite repetir las mediciones con un jefe de instancia conocido.

## Benchmarks y rendimiento

No se han publicado resultados de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo publica mediciones de rendimiento del engine:

| Metrica | Loom | Margen vs mejor llama.cpp | % roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 47,7 | +9 % | no calculado |
| Decode tok/s, contexto 2k | 46,8 | +9 % | no calculado |
| Decode tok/s, contexto 32k | 46,5 | +15 % | no calculado |
| Prefill tok/s, documento 1k | 257,8 | -76 % | no calculado |
| Prefill tok/s, documento 2k | 259,5 | -76 % | no calculado |
| Prefill tok/s, documento 8k | 257,4 | -78 % | no calculado |
| Prefill tok/s, documento 16k | 262,6 | -76 % | no calculado |
| Prefill tok/s, documento 32k | 262,4 | -76 % | no calculado |
| 4 flujos, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa (tokens aceptados) | no aplicable | no aplicable | no aplicable |

Condiciones: Strix Halo a 85 W, llama.cpp ROCm `llamacpp-rocm/b1414` con `-ngl 99 -cram 0 -c 65536 -np 1`, mediana de 3 sesiones, Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajustes. Margenes dentro de +-3 % se consideran empate.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada), en runners AMD DevLab Dispatch; es el unico hardware validado en la model card.
- VRAM necesaria: no disponible de forma explicita; con 35B a Q4_K_M caben aproximadamente 20 GB de pesos, mas KV cache y pool fijado por el preset, por lo que se necesita un equipo con ~32-64 GB de memoria unificada.
- GPU NVIDIA (A100, H100, RTX 4090) y GPU AMD con HBM: no validadas; el backend es ROCm via `hrx-system` y no hay evidencia de soporte.
- Cabe en GPU consumer: no en GPUs de 24 GB de VRAM; si en un Strix Halo con 64 GB o mas de memoria compartida.
- Opciones de despliegue: Lemonade (`lemonade pull`), `loom-fetch` + `loom-serve` desde `hrx-loom` 0.3.0, y construccion manual de `loom-serve` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) desde el commit `85a695125d` de `loom-port`.
- Throughput esperado: decodificacion 46,5-47,7 tok/s (un hilo) y prefill 257-262 tok/s; no hay medicion de concurrencia de 4 flujos ni de latencia de extremo a extremo.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nokeepai-Qwen4-35B-A3B-Unbound-loom (Loom, Q4_K_M) | 35B totales / 3B activos (segun nombre) | 40.960 tok | Decode 47,7 tok/s; prefill 257-262 tok/s en Strix Halo | MIT | Hugging Face, requiere runtime draft |
| Qwen4-35B-A3B-Unbound-GGUF (base, llama.cpp) | 35B / 3B | 65.536 tok en la configuracion medida | Usado como referencia; margen -9 % en decode y +76-78 % en prefill | MIT | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo (Q4_K_M, etc.) | 35B / 3B | no disponible | no disponible | MIT | Hugging Face |

No hay datos suficientes en la informacion proporcionada para comparar con otros MoE de 35B/3B activos (por ejemplo, alternativas Qwen, DeepSeek o Mistral) ni con resultados de calidad.

## Limitaciones y advertencias

- Runtime experimental: los programas provienen de un commit concreto de `loom-port` (`85a695125d`, `hrx-system cffb8e5e85`); ni `hrx-loom` 0.3.0 publicado ni Lemonade pueden servirlos todavia, y hay que construir `loom-serve` a mano.
- Correccion no verificada: las pruebas `kernel_tests`, `golden`, `compare` y `kl` no tienen evidencia registrada. Puede producir salidas incorrectas o divergentes respecto al checkpoint original.
- Rendimiento de prefill muy bajo: 257-262 tok/s, un 76-78 % por debajo de llama.cpp, lo que penaliza prompts de documento (RAG, contexto largo) y convierte al modelo en candidato pobre para aplicaciones con prefijos extensos.
- Sin concurrencia: una unica peticion simultanea; sistematicamente inadecuado para servicios multiusuario sin un planificador externo.
- Capacidades conversacionales sin determinar: tool calling, sampling y esfuerzo de razonamiento no estan caracterizados.
- Sin modalidad de imagen: el modelo upstream acepta imagenes, pero Loom no las soporta; perderia capacidades de vision respecto al original.
- Idiomas y sesgos: no hay informacion sobre idiomas soportados, datos de entrenamiento ni evaluaciones de sesgo o alucinacion.
- Licencia MIT heredada del checkpoint base; no hay restricciones adicionales documentadas, aunque conviene revisar la licencia del repositorio base `nokeepai/Qwen4-35B-A3B-Unbound-GGUF`.
- Sofware de terceros: el despliegue depende de ROCm, Bazel y herramientas en evolucion rapida; los resultados de rendimiento solo son validos en Strix Halo a 85 W y no se extrapolan a otras GPUs.
- Repositorio con 319 descargas y 0 likes; sin evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom
- Checkpoint base GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Runtime HRX / Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit del generador usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Medicion de referencia (GitHub Actions): https://github.com/loom-fun/loom-port/actions/runs/50973799815
- Nota: la busqueda web solo ha devuelto paginas de Loom (loom.com, loom.fr) sin relacion con este modelo; no hay papers, blogs ni demos adicionales disponibles.
