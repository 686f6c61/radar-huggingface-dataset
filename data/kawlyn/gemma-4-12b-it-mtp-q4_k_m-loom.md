# Kawlyn/gemma-4-12b-it-mtp-q4_k_m-loom

## Resumen

Gemma 4 12B-it MTP Q4_K_M Loom es un paquete de codigo fuente (`.loom`) para el runtime AMD Loom (`hrx-loom 0.3.0`) que empaqueta el checkpoint GGUF cuantizado `Q4_K_M` de `unsloth/gemma-4-12b-it-GGUF` junto con su drafter MTP `gemma4-assistant` en `Q8_0`, todo ello afinado para la GPU AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB de VRAM). Lo publica el usuario Kawlyn y su proposito es ofrecer una via de despliegue optimizada de un modelo instructivo de 12.000 millones de parametros sobre hardware AMD de consumo con decodificacion especulativa activada.

El paquete no duplica los pesos: fija en `model.json` y `model.json.lock` el origen exacto del repositorio `unsloth/gemma-4-12b-it-GGUF` (revision `fc034cfff751157913579611efad8462ac1be606`), los tamanos y los hashes SHA-256. La aportacion diferencial es la integracion de MTP (`draft_depth: 3`) y la reclamacion de mas de 3,5 GB de VRAM de scratch mediante `SPEC_PROPOSE_SPANS=4`, lo que permite encajar una ventana de contexto de 12.288 tokens con 4 filas de lotes dentro de un presupuesto de 15 GB de memoria.

Es relevante ahora porque el ecosistema de inferencia local en graficas AMD RDNA4 (RX 9070 XT) carece de recetas afinadas que combinen decodificacion especulativa y ventanas de contexto amplias, y este paquete publica mediciones reproducibles frente a `llama.cpp` ROCm `b12973` en el mismo hardware y con los mismos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativa (Gemma 4 12B instruct) con cabezal MTP para decodificacion especulativa; runtime hrx-loom 0.3.0 |
| Parametros totales | 12B (modelo base Gemma 4 12B-it); checkpoint Q4_K_M de 7.121.861.440 B y drafter MTP de 465.109.248 B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 12.288 tokens segun el preset `chat-16gb` (`context_capacity: 12288`, `prefill_capacity: 1024`, `max_tokens: 4096`) |
| Tipos de cuantizacion | Q4_K_M para los pesos principales; Q8_0 para el drafter MTP (`mtp-gemma-4-12b-it.gguf`) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | MIT para los archivos `.loom` del paquete; los pesos permanecen bajo los terminos upstream de Gemma |
| Formato de pesos | GGUF (Q4_K_M + Q8_0 para el MTP); el paquete se distribuye como `.loom` + `model.json`/`model.json.lock` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 12B-it en su variante instructiva, del que este paquete no modifica los pesos ni documenta el detalle del entrenamiento: la model card no indica numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento. Lo que si se describe es la arquitectura de ejecucion: el checkpoint principal `gemma-4-12b-it-Q4_K_M.gguf` se combina con un drafter de tipo MTP (`gemma-4-12b-it` asistente, cuantizado en Q8_0) que propone tokens candidatos que el modelo principal verifica en paralelo, con una profundidad de borrador (`draft_depth`) de 3.

La innovacion tecnica del paquete es la construccion con `SPEC_PROPOSE_SPANS=4`, que reduce el espacio de scratch en `llm_as_propose` en mas de 3,5 GB de VRAM y hace viable el preset `chat-16gb` (contexto 12.288, `rows: 4`) con `--memory_bytes=15000000000`. Se han fijado por hash los tres artefactos upstream (pesos principales, drafter y `tokenizer.json`) y se han publicado flags de servicio concretos, como `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib` y `completion_spin_ns=4294967295`.

## Capacidades

- Generacion de texto en modo chat y completion con plantilla de chat (se admite `chat_template_kwargs` con `enable_thinking: false` para desactivar el razonamiento encadenado).
- Modo de pensamiento (etiquetas think) integrado en el modelo instructivo, segun la propia documentacion del paquete sobre el parametro `enable_thinking`.
- Tool calling / function calling: la validacion end-to-end con Lemonade Server incluye una llamada a la herramienta `get_weather`.
- Conversaciones multi-turno: validadas dentro del resumen de pruebas de Lemonade Server.
- Ventana de contexto efectiva de 12.288 tokens, con una prueba de admision verificada sobre un prompt de 12.109 tokens que devolvio HTTP 200 y un caso fuera de limite que devolvio HTTP 400.
- Decodificacion especulativa con MTP (profundidades 2, 3 y 4) con equivalencia byte a byte respecto a la decodificacion sin especulacion (`depth=0`) en tres textos de prueba (1.374, 933 y 1.116 caracteres).
- Servicio de streaming SSE en el endpoint `/v1/chat/completions` via Lemonade Server.
- Capacidades de vision, audio o multilingues especificas: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de chat local en Linux sobre RX 9070 XT: utilizando el preset `chat-16gb` y el servidor `loom-serve` con 8 workers, se sirve un chat multi-turno con 12.288 tokens de contexto y TTFT de 29,9 ms medido en la prueba de frase corta, adecuado para uso interactivo sin depender de la nube.
- Generacion de codigo asistida con baja latencia: en la medicion de decodificacion sobre tareas de codigo el paquete alcanza 178,3 tok/s frente a 134,9 tok/s de `llama.cpp` ROCm, por lo que es adecuado para autocompletado y generacion de funciones en editores o pipelines de integracion continua.
- Procesamiento de documentos largos con prefill rapido: con 3.721,2 tok/s de prefill a 1k, 3.831,2 tok/s a 2k y 3.527,5 tok/s a 8k, se pueden analizar documentos extensos en una sola pasada dentro de la ventana de 12.288 tokens.
- Integracion en Lemonade Server como backend de un asistente de escritorio: basta `lemonade pull Kawlyn/gemma-4-12b-it-mtp-q4_k_m-loom`, con streaming SSE y llamadas a herramientas (`get_weather`) ya validadas end-to-end.
- Agentes con uso de herramientas y varios pasos: el soporte de function calling y el concienzudo control de contexto permiten encadenar llamadas de herramienta y razonamiento multi-turno sin salir del hardware local.
- Razonamiento con cadena de pensamiento controlable: para tareas que requieren reflexion (analisis, planificacion) se deja activado `enable_thinking`; cuando la latencia es critica se desactiva tal como se recomienda en la model card.
- Reproduccion de comparativas en GPU AMD: dado que el paquete publica hash, flags de servicio y una tabla completa de benchmarks frente a `llama.cpp`, sirve como referencia reproducible para equipos que evaluan runtimes de inferencia sobre RDNA4.

## Benchmarks y rendimiento

Resultados medidos en la RX 9070 XT (`gfx1201`, 16 GB) con los mismos pesos, `temperature: 0` y `enable_thinking: false`:

| Metrica | Loom MTP (depth=3) | Loom (depth=0) | llama.cpp ROCm (n_max=4) | Loom vs llama.cpp |
|---|---:|---:|---:|---:|
| TTFT corto (ms) | 29,9 | 29,5 | 139,7 | 4,67x menor (-78,6%) |
| Decodificacion ensayo (tok/s) | 122,3 | 66,8 | 81,6 | +49,9% |
| Decodificacion codigo (tok/s) | 178,3 | 66,8 | 134,9 | +32,2% |
| Decodificacion con ctx 2k (tok/s) | 108,2 | 62,3 | 81,4 | +32,9% |
| Decodificacion con ctx 8k (tok/s) | 69,2 | 61,2 | 62,1 | +11,4% |
| Prefill 1k (tok/s) | 3.721,2 | 3.721,5 | 1.518,8 | 2,45x mas rapido |
| Prefill 2k (tok/s) | 3.831,2 | 3.828,1 | 1.602,6 | 2,39x mas rapido |
| Prefill 8k (tok/s) | 3.527,5 | 3.519,0 | 1.950,9 | 1,81x mas rapido |

Datos de validacion adicionales: 116/116 pruebas unitarias de kernels superadas en `gfx1201`; equivalencia especulativa exacta byte a byte entre `depth=2,3,4` y `depth=0`; salida de codigo (933 caracteres) identica a `llama.cpp` ROCm `b12973`; admision de prompt de 12.109 tokens con HTTP 200 y rechazo con HTTP 400 por encima del limite; y en Lemonade Server, streaming SSE con 48,6 ms de TTFT y 118,8 tok/s. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset `chat-16gb` esta dimensionado para un presupuesto de memoria de 15.000.000.000 B (14,0 GiB), dentro de los 16 GB de una RX 9070 XT. La construccion con `SPEC_PROPOSE_SPANS=4` reclama mas de 3,5 GB de VRAM de scratch.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, arquitectura RDNA4, 16 GB de VRAM). Es el unico hardware validado en la documentacion.
- Cabe en GPU de consumo: si, en la RX 9070 XT con el preset indicado; el modelo base sin drafter MTP ocupa 7,12 GB en Q4_K_M, mas 465 MB del drafter en Q8_0 y las reservas de estado/weight slab.
- Entorno: Linux con `/dev/dri/renderD*`; en sistemas hibridos iGPU + dGPU hay que fijar `HAL_AMD_GPU_ASSIGNMENT` (por ejemplo `linux_device:226:128`).
- Despliegue: `hrx-loom 0.3.0` (`pip install "hrx-loom[hf]==0.3.0"`), `loom-fetch` y `loom-serve` con 8 workers, o Lemonade Server mediante `lemonade pull`. No se menciona soporte de vLLM, Ollama ni TGI para este paquete `.loom`.
- Latencia y throughput medidos en RX 9070 XT: TTFT corto de 29,9 ms, decodificacion de 122,3 tok/s en ensayo, 178,3 tok/s en codigo, 108,2 tok/s con contexto 2k y 69,2 tok/s con contexto 8k; prefill de 3.721 a 3.831 tok/s hasta 2k y 3.527,5 tok/s a 8k.
- Parametros de servicio relevantes: `--device=amdgpu://?completion_spin_ns=4294967295 --memory_bytes=15000000000 --state_slab_bytes=4mib --weight_slab_bytes=64mib`.

## Comparativa con modelos similares

| Aspecto | Gemma 4 12B-it MTP Q4_K_M Loom | Gemma 4 12B-it GGUF (unsloth) | llama.cpp ROCm b12973 con los mismos pesos |
|---|---|---|---|
| Parametros | 12B (Q4_K_M) + drafter MTP Q8_0 | 12B (Q4_K_M y otras cuantizaciones) | 12B (Q4_K_M) |
| Contexto en la prueba | 12.288 tokens | no disponible | no disponible |
| Decodificacion codigo (RX 9070 XT) | 178,3 tok/s | no disponible | 134,9 tok/s |
| TTFT corto | 29,9 ms | no disponible | 139,7 ms |
| Prefill 8k | 3.527,5 tok/s | no disponible | 1.950,9 tok/s |
| Decodificacion especulativa MTP | si (depth=3, equivalencia exacta) | no disponible | si, con n_max=4 segun la tabla comparativa |
| Licencia | MIT para `.loom`; pesos bajo terminos Gemma | terminos Gemma (no detallados en la informacion) | segun el repositorio upstream |
| Disponibilidad | paquete `.loom` en Hugging Face (0 descargas, 0 likes) | repositorio upstream en Hugging Face | runtime general |

## Limitaciones y advertencias

- La informacion proporcionada no documenta sesgos conocidos del modelo base; al tratarse de un modelo instructivo de 12B, debe asumirse el riesgo habitual de alucinacion, especialmente en tareas de conocimiento factual y en modo de pensamiento desactivado.
- La lista de idiomas soportados no esta declarada: no hay garantia documentada de calidad fuera del ingles.
- La ventana efectiva en este despliegue es 12.288 tokens, no la hipotetica ventana maxima del modelo base; por encima del limite el servidor responde con HTTP 400 (comprobado con 12.109 token de prompt como caso valido y con rechazo posterior al limite).
- Restricciones de licencia: los archivos `.loom` son MIT, pero los pesos subyacentes siguen bajo los terminos upstream de Gemma, que deben verificarse antes de uso comercial.
- El paquete esta afinado exclusivamente para AMD RX 9070 XT (`gfx1201`, 16 GB); usarlo en otra GPU implica recompilar o al menos ajustar presets y no esta validado.
- El repositorio tiene 0 descargas y 0 likes y 0,0 GB de tamano porque no incrusta los pesos: requiere conectividad con Hugging Face para descargar los GGUF fijados por hash.
- La arquitectura MTP recomienda desactivar `enable_thinking` cuando no se necesita cadena de pensamiento; con el pensamiento activo el comportamiento y la latencia no estan cuantificados en la informacion disponible.
- En sistemas hibridos iGPU/dGPU es necesario identificar correctamente el minor de `/dev/dri/renderD*` de la RX 9070 XT; una asignacion erronea puede hacer fallar el arranque del servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/gemma-4-12b-it-mtp-q4_k_m-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/gemma-4-12b-it-GGUF (revision `fc034cfff751157913579611efad8462ac1be606`)
- Runtime hrx-loom: `pip install "hrx-loom[hf]==0.3.0"` (no se proporciona URL del proyecto en la informacion disponible)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
