# loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-loom

## Resumen

`loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-loom` es un paquete de ejecucion en formato Loom (`.loom` + `model.json`) generado a partir del checkpoint GGUF `mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo: es un artefacto de despliegue que traduce el GGUF original a programas Loom ejecutables sobre GPUs AMD mediante el runtime `hrx-loom` de ROCm/hrx-system, orientado especificamente al chip AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete lo publica la cuenta `loom-draft` y se genera con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle de generacion. Su relevancia es de infraestructura mas que de modelado: permite servir el GGUF con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD integrado, con un contexto de 40.960 tokens por peticion y una concurrencia de una sola peticion.

El estado del artefacto es de borrador: el propio autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y las mediciones de rendimiento y las puertas de correccion aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base; el paquete Loom solo contiene programas generados y configuracion) |
| Parametros totales | no disponible (el nombre del checkpoint sugiere 9B, sin confirmacion en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen transformado a programas Loom (`program/*.loom`, `weights.loom`) mas `tokenizer.json`, `llm_config.json` e `info.json` |

Otros parametros operativos declarados en la model card:

| Parametro | Valor |
|---|---|
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |
| Decodificacion especulativa | no aplicable |
| Esfuerzo de razonamiento | no aplicable |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | no aplicable |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Muestreo | no determinado |
| Esquema de tarjeta | `loom-card/3` |
| Generador de tarjeta | `7742274` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

La ficha no documenta arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El paquete es un artefacto de portabilidad: `loom-port` lee el GGUF y emite programas `.loom` junto con `llm_config.json`, `tokenizer.json` y `weights.loom`, de modo que el runtime `hrx-loom` ejecuta los kernels generados sobre ROCm. No hay pesos nuevos ni reentrenamiento; el checkpoint de origen es `mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF` en Q4_K_M.

La unica innovacion tecnica destacable es de tipo sistemas: la generacion automatica de kernels y programas para GPU AMD sin bucle de LLM, con opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete se construyo contra ROCm/hrx-system `4804a0259e` con backports de runtime de `loom-port`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con una unica peticion concurrente.
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por peticion segun el preset `max_tokens`.
- Tool calling: no determinado en la model card.
- Razonamiento o modo thinking: no determinado.
- Razonamiento multi-paso y agentes: no determinado; las puertas `agent` y `agent_think_off` existen pero no tienen ejecucion registrada.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio esta vacio.
- Vision: el modelo upstream tiene entrada de imagen, pero Loom no la soporta segun la tabla de caracteristicas.
- Audio: no aplicable.
- Muestreo: no determinado; la puerta `sampling` (temperature, top_k, seed, min_p y penalizaciones) no tiene ejecucion registrada.

## Casos de uso

- Servicio de chat local sobre Strix Halo: desplegar un endpoint compatible con OpenAI en un Ryzen AI Max+ 395 usando `loom-serve` y consumirlo con `curl` o cualquier cliente OpenAI, aprovechando que todo el modelo cabe en la memoria unificada del chip sin GPU dedicada.
- Procesado de documentos largos: con 40.960 tokens de contexto se pueden resumir, extraer datos o responder preguntas sobre informes, contratos o transcripciones que no caben en ventanas de 8k o 16k, en un unico paso y sin troceado.
- Prototipado de aplicaciones de IA en hardware AMD: permite validar prompts, plantillas de chat y flujos de inferencia sobre ROCm antes de mover la carga a un servidor con GPUs de datacenter, gracias a la API estandarizada.
- Evaluacion comparativa de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `logits`) estan disenadas para contrastar Loom frente a llama.cpp sobre el mismo GGUF, de modo que el paquete sirve como banco de pruebas de fidelidad numerica en gfx1151.
- Integracion en Lemonade: el paquete se publica para `lemonade pull`, por lo que encaja en flujos de gestion local de modelos en escritorio con una sola orden de descarga e instalacion.
- Experimentacion con modelos sin censura: el checkpoint de origen es una variante "uncensored" orientada a investigacion sobre comportamiento de rechazo y alineacion, y este paquete facilita ejecutarla en hardware AMD domestico.
- Inferencia con espera activa de GPU: en escenarios de baja latencia por peticion, `completion_spin_ns=4294967295` reduce la latencia de finalizacion a costa de CPU, util para pruebas interactivas con una sola peticion en vuelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete "are not yet re-measured" en Strix Halo (gfx1151), y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria: no disponible como cifra medida. El checkpoint de origen es Q4_K_M y el nombre sugiere 9B de parametros, por lo que el peso del fichero estaria en el orden de varios GB, pero la ficha no publica el tamano real ni el consumo en ejecucion (el repositorio declara 0,0 GB).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. No hay datos de otros aceleradores.
- GPU consumer: el paquete esta pensado para un SoC AMD con GPU integrada; no se documenta compatibilidad con NVIDIA ni con RTX 4090.
- Despliegue: `loom-serve` de `hrx-loom` 0.3.0 (o compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), descarga con `loom-fetch huggingface:...:chat`, y Lemonade (`lemonade pull`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Opciones de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han re-medido.
- Concurrencia: 1 peticion simultanea, lo que limita el throughput agregado en produccion.

## Comparativa con modelos similares

No hay datos de benchmarks ni de rendimiento del paquete, por lo que la comparativa se limita a aspectos de disponibilidad y formato:

| Modelo / artefacto | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Este paquete (`loom-draft/...-loom`) | no disponible (nombre sugiere 9B) | 40.960 tokens | Loom (`.loom` + `model.json`) | MIT | Borrador; gates sin re-medir; 0 descargas |
| `mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF` | no disponible (nombre sugiere 9B) | no disponible en la ficha | GGUF (Q4_K_M) | MIT | Checkpoint de origen, publicado |
| llama.cpp como referencia | no aplica | no disponible | GGUF | MIT | Usado por Loom como referencia de correccion |

No se dispone de datos para comparar con alternativas de la misma categoria en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Estado de borrador: el autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured"; una puerta sin ejecucion registrada no aporta evidencia.
- Sin mediciones de rendimiento: no hay cifras de latencia, throughput ni comparativa con llama.cpp para este paquete en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined", lo que impide garantizar flujos de agentes o llamadas a funciones en produccion.
- Vision no soportada: el modelo upstream acepta imagenes, pero Loom no las soporta en este paquete.
- Concurrencia limitada a una peticion y salida maxima de 4.096 tokens, insuficiente para cargas de alta concurrencia o generaciones muy largas.
- Idiomas no declarados: el campo de idiomas del repositorio esta vacio, por lo que no hay garantia de cobertura multilingue.
- Modelo de origen "uncensored": el checkpoint base esta orientado a eliminar rechazos, lo que incrementa el riesgo de contenido inapropiado o de alucinacion sin filtros; no se documentan sesgos conocidos.
- Licencia MIT declarada en el repositorio, pero sin informacion sobre las condiciones del checkpoint base ni sobre restricciones adicionales de uso comercial.
- Repositorio sin traccion: 0 descargas, 0 likes y 0,0 GB declarados, lo que sugiere que los ficheros pueden no estar completos o no haberse publicado aun.
- Dependencia de hardware concreto: el paquete esta generado y medido para gfx1151; no hay garantia de funcionamiento en otras GPUs AMD o NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
