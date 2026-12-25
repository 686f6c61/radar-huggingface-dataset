# loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom

## Resumen

Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una ficha `model.json`) generado por el usuario loom-fun a partir del checkpoint GGUF no modificado `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf` de unsloth/Muse-Glimmer-1.5-30B-GGUF. No es un modelo nuevo ni un fine-tuning: es un empaquetado optimizado para ejecutar ese GGUF de 30.000 millones de parametros en GPUs integradas AMD Ryzen AI Max+ 395 ("Strix Halo") mediante el runtime Loom.

Su relevancia radica en el rendimiento medido: con decodificacion especulativa DFlash y el preset `chat` (524.288 tokens de contexto por peticion, 4 peticiones concurrentes), Loom alcanza 44,0 tok/s de decodificacion en prompt corto y 578-616 tok/s de prefill, con margenes de entre +20 % y +93 % frente a llama.cpp ROCm (build b1414) sobre el mismo GGUF y el mismo hardware. Existe un preset `chat-64k` para maquinas de 32 GB que ocupa 21,8 GiB de memoria de GPU frente a los 54,4 GiB del preset por defecto, a cambio de un prefill un 4 % mas lento y el mismo decode.

El repo ocupa 0,0 GB en el momento de la consulta (los pesos se descargan con `loom-fetch`), acumula 843 descargas y 2 likes, y se publico bajo licencia MIT el 21 de diciembre de 2026, con actualizacion el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo base; solo indica que empaqueta un GGUF de 30B) |
| Parametros totales | 30 mil millones (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens por peticion en el preset `chat`; 65.536 tokens en el preset `chat-64k`; ambas con 4 peticiones concurrentes |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el borrador de decodificacion especulativa DFlash usa Q4_K_M (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de Unsloth empaquetado en formato Loom (`.loom` + `model.json`); compatible con descarga en una sola pasada via `loom-fetch` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B, los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del paquete Loom no cubre esos detalles y el autor no los reproduce; habria que consultar la ficha original del modelo base para obtenerlos.

La innovacion tecnica del paquete es el empaquetado y la configuracion de ejecucion: programas `.loom` que fijan el preset de contexto y concurrencia, y la integracion de decodificacion especulativa DFlash con profundidad de borrador 7 y una tasa de aceptacion medida del 40 % en un hilo y del 48 % en cuatro hilos concurrentes. En los cuatro hilos, el propio paquete decide de forma dinamica si aplicar drafting. Para el preset `chat-64k` en maquinas de 32 GB se requiere ajustar el limite de memoria de GPU del kernel (`ttm.pages_limit`) a unos 24 GiB y fijar la memoria de GPU del BIOS al minimo.

## Capacidades

- Generacion de texto conversacional servida por API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento controlable mediante el parametro `reasoning_effort` (en los ejemplos de la model card, `"low"`).
- Procesamiento de prompts largos: prefill medido con documentos de 1k a 32k tokens, y ventana de contexto de hasta 524.288 tokens por peticion en el preset `chat`.
- Concurrencia: 4 peticiones simultaneas en ambos presets (`chat` y `chat-64k`) con drafting activo.
- Decodificacion especulativa integrada con DFlash, con aceptacion del 40-48 % de tokens.
- Capacidades adicionales como tool calling, agentes, vision, audio o multilingüismo no estan documentadas en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos en local: con 524.288 tokens de contexto por peticion se puede cargar un libro tecnico o un repositorio de codigo completo y hacer preguntas sobre el. Es adecuado por la relacion entre contexto y memoria (54,4 GiB en el preset `chat`) en un Strix Halo con 128 GB de RAM unificada.
- Resumen y extraccion de informacion de documentacion de 8k-32k tokens: el prefill de 578-616 tok/s reduce el tiempo de espera inicial; un documento de 32k tokens entra en aproximadamente 54 segundos en el benchmark publicado.
- Asistente local de programacion en maquina de desarrollo AMD: el servidor expone una API OpenAI, por lo que se conecta a extensiones como Continue o Continue.dev sin cambios de cliente. El modelo de 30B cuantizado a Q4_K_XL ocupa 21,8 GiB con `chat-64k`, que cabe en un Strix Halo de 32 GB.
- Chat multiusuario en un nodo domestico o de oficina: 4 peticiones concurrentes con 87,1 tok/s agregados de decode permiten atender a varios usuarios simultaneamente sin servidor dedicado.
- Investigaci6n de decodificacion especulativa en hardware AMD: el paquete es un caso reproducible con datos de aceptacion de borrador (40 % en un hilo, 48 % en cuatro) y comparativa directa frente a llama.cpp ROCm, util para experimentos sobre drafting en GPUs integradas.
- Inferencia con presupuesto de memoria reducido: el preset `chat-64k` deja la huella en 21,8 GiB frente a 54,4 GiB, lo que permite ejecutar el modelo en un Strix Halo de 32 GB sin renunciar al decode a velocidad completa (solo 4 % menos de prefill).
- Despliegue en contenedor: la imagen `ghcr.io/peonist-ai/halogen-flash-server:0.23.12` sirve el paquete en el puerto 8731 con acceso directo a `/dev/kfd` y `/dev/dri`, util para entornos con Podman y aislamiento por contenedor.

## Benchmarks y rendimiento

Los benchmarks publicados comparan Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1414`) sobre el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo a 85 W, los mismos prompts, con mediana de 3 sesiones y sin barrido de tuning en ninguno de los dos motores.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 44,0 | +44 % | 76 % |
| Decode, contexto 2k | 41,6 | +20 % | 67 % |
| Decode, contexto 32k | 42,2 | +46 % | 75 % |
| Prefill, documento 1k | 578,1 | +49 % | 67 % |
| Prefill, documento 2k | 600,3 | +52 % | 70 % |
| Prefill, documento 8k | 615,7 | +53 % | 74 % |
| Prefill, documento 16k | 613,8 | +54 % | 75 % |
| Prefill, documento 32k | 591,8 | +54 % | 74 % |
| 4 streams, decode agregado | 87,1 | +93 % | 58 % |
| Drafting, tokens aceptados | 40 % (1 hilo) / 48 % (4 hilos) | n/a | n/a |

Notas de metodologia: la aceptacion del 40 % corresponde al caso de un hilo; en cuatro streams la tasa es del 48 %. La fila de decode a 2k de llama.cpp usa solo 2 de los 4 prompts estandar, porque en los otros dos el modelo copiaba el documento (Loom 60,5 tok/s, llama.cpp 78,0 tok/s). La variacion entre ejecuciones del mismo runner esta estimada en +-3 %, por lo que diferencias menores son empate. No hay benchmarks de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- Memoria de GPU: 54,4 GiB con `--pool_backing=fixed` en el preset `chat` (contexto 524.288, 4 hilos, drafting activo); 21,8 GiB en el preset `chat-64k` (contexto 65.536, 4 hilos, drafting activo).
- Plataforma objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con 128 GB de RAM unificada para el preset `chat`; para el preset `chat-64k` en una maquina de 32 GB hay que reservar unos 22 GiB a la GPU, fijar la memoria de GPU del BIOS al minimo y aumentar `ttm.pages_limit` a unos 24 GiB (segun la model card, medido en 128 GB, no probado aun en 32 GB).
- GPU discretas (A100, H100, RTX 4090) no aparecen en la informacion disponible; el paquete apunta explicitamente a GPUs AMD mediante `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con pipx), Lemonade (`lemonade pull loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom`), Gufo (puerto 8080), Halogen (`ghcr.io/peonist-ai/halogen-flash-server:0.23.12`, puerto 8731). La comparativa se hace contra llama.cpp ROCm b1414 con `-ngl 99 --spec-type draft-dflash --spec-draft-n-max 15 -c 65536 -np 1`.
- Latencia y throughput: 44,0 tok/s de decode en prompt corto; 41,6-42,2 tok/s en contextos de 2k y 32k; 578-616 tok/s de prefill entre 1k y 32k; 87,1 tok/s agregados con 4 streams. El preset `chat-64k` mantiene la velocidad de decode y empeora el prefill en torno a un 4 %.

## Comparativa con modelos similares

| Motor / paquete | Checkpoint | Contexto | Memoria | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Loom (este paquete) | mismo GGUF, sin modificar | 524.288 (chat) / 65.536 (chat-64k) | 54,4 GiB / 21,8 GiB | base de la comparativa | MIT | Hugging Face + roda en Strix Halo |
| llama.cpp ROCm b1414 | mismo GGUF | 65.536 (`-c 65536`) | no disponible | 44 % menos decode en prompt corto, 46 % menos en 32k, 54 % menos prefill a 32k; 2x menos en 4 streams | MIT (herramienta) | ampliamente disponible en Linux y ROCm |
| Muse-Glimmer-1.5-30B-GGUF original (unsloth) | UD-Q4_K_XL + borrador Q4_K_M | no disponible en la informacion | no disponible | no aplica (es el checkpoint fuente, no un motor) | MIT | Hugging Face |

No se ha probado este paquete frente a otros modelos de 30B de la misma categoria (por ejemplo, Llama, Qwen u otros) en la informacion disponible, por lo que la comparativa se limita al motor de ejecucion sobre el mismo checkpoint.

## Limitaciones y advertencias

- El paquete esta atado a hardware y runtime concretos: las mediciones son sobre AMD Ryzen AI Max+ 395 (Strix Halo) con `amdgpu://` y hrx-loom 0.3.0; los numeros no son extrapolables a GPUs NVIDIA ni a otros modelos AMD sin validacion.
- El preset `chat` exige 54,4 GiB de memoria de GPU, lo que en la practica requiere una maquina de 128 GB de RAM unificada.
- El preset `chat-64k` en maquinas de 32 GB no aparece probado en la model card; para hacerlo viable hay que ajustar el BIOS y `ttm.pages_limit`, lo que puede fallar segun la placa.
- El borrador DFlash (Q4_K_M) es un artefacto separado; si falta o no se carga, no hay decodificacion especulativa y se pierde parte del rendimiento.
- En el benchmark de decode a 2k de contexto, llama.cpp solo pudo ejecutar 2 de los 4 prompts estandar porque en los otros dos el modelo copiaba el documento; la ventaja publicada en esa fila (+20 %) se calcula sobre el subconjunto valido.
- Riesgo de alucinacion, sesgos conocidos, comportamiento multilingue y calidad del razonamiento no estan documentados en la informacion disponible.
- El parametro `reasoning_effort` no aparece explicado con valores validos ni comportamiento por defecto mas alla del ejemplo `"low"`; el nombre `meta-models/Muse-Glimmer-1.5-30B` que aparece en la peticion de ejemplo de la model card no coincide con el ID del repo y puede confundir en integraciones.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el cumplimiento de licencias de terceros en el checkpoint subyacente (si las hay) debe verificarse en unsloth/Muse-Glimmer-1.5-30B-GGUF.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom
- Checkpoint base en Hugging Face: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Gufo (documentacion Loom): https://github.com/gufo-org/gufo/blob/main/docs/models/loom.md
- Halogen (documentacion Loom): https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/loom.md
