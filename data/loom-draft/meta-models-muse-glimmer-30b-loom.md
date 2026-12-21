# loom-draft/meta-models-Muse-Glimmer-30B-loom

## Resumen

Muse-Glimmer-30B-loom es un paquete de despliegue para el runtime Loom (AMD ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `meta-models/Muse-Glimmer-30B-GGUF`, en su variante `Muse-Glimmer-30B-KQuant-Dynamic-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), que traduce el grafo del modelo a programas `.loom` y un `model.json`. No es un modelo entrenado desde cero ni un fine-tune: es una distribucion de inferencia para hardware AMD, orientada a Strix Halo (gfx1151).

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con un contexto de 40.960 tokens por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida definido en el preset. Su relevancia es de nicho: permite ejecutar un modelo de 30.000 millones de parametros cuantizado en Q4_K_XL sobre GPUs integradas AMD Ryzen AI Max+ 395, un escenario donde las alternativas habituales (llama.cpp con backend ROCm, vLLM) tienen distinto grado de soporte.

La ficha debe leerse con cautela: el propio autor marca el runtime como "draft", advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas, y todas las puertas de correccion y las mediciones de rendimiento figuran como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de 30B; el paquete solo describe el runtime Loom) |
| Parametros totales | 30B (segun el nombre del checkpoint `Muse-Glimmer-30B`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (KQuant Dynamic) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint) + programas `.loom` y `weights.loom` generados por `loom-port` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tamano del repo | 0,1 GB |
| Modelo base | `meta-models/Muse-Glimmer-30B-GGUF` (revision `b44f107`) |
| Versiones | card schema `loom-card/3`; generador de tarjeta `7742274`; `loom-port` `85a695125d`; `hrx-system` `cffb8e5e85` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna del checkpoint base (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF/DPO) en la documentacion disponible. La tarjeta solo describe el proceso de empaquetado: `loom-port` toma el GGUF `Muse-Glimmer-30B-KQuant-Dynamic-Q4_K_XL.gguf` y genera programas `.loom` junto con `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` (con hashes sha256 verificados por `loom-fetch`) e `info.json` con las mediciones y evidencias.

La innovacion tecnica del paquete es el propio runtime: ejecucion nativa en AMD ROCm mediante `loom-serve`, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La tarjeta declara explicitamente que el modelo no tiene modo de razonamiento ni decodificacion especulativa ("not applicable") y que la entrada de imagen no esta soportada por Loom aunque el modelo upstream si la tenga.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta.
- Tool calling: estado "not determined" en la tarjeta; hay una puerta de correccion `agent` para bucles multi-turno de tool calling, pero sin medicion registrada.
- Razonamiento / thinking: no aplicable segun el autor.
- Entrada de imagen: no soportada en Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Sampling: estado "not determined" (existe una puerta `sampling` que cubre temperature, top_k, seed, min_p y penalizaciones, sin ejecucion registrada).
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en AMD Strix Halo: ejecutar un modelo de 30B cuantizado en Q4_K_XL sobre un Ryzen AI Max+ 395 con memoria unificada, usando `loom-serve` o Lemonade (`lemonade pull loom-draft/meta-models-Muse-Glimmer-30B-loom`). Es el caso principal del paquete.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo sin salir del equipo.
- Servicio de chat interno con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI por `http://127.0.0.1:8080` en entornos sin acceso a la nube.
- Evaluacion de runtimes alternativos: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `logits`, `decision`) que comparan la salida de Loom contra llama.cpp sobre el mismo GGUF, util para equipos que evaluan backends ROCm.
- Prototipado de asistentes conversacionales en un solo hilo: con 1 peticion concurrente y 4.096 tokens de salida, encaja en demos y pruebas de concepto de un solo usuario.
- Integracion en pipelines de generacion de codigo o texto por lotes: ejecucion secuencial de peticiones con contexto largo, siempre que se acepte el limite de concurrencia 1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Para un modelo de 30B en Q4_K_XL, el peso ronda los 16-18 GB, pero el autor no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; el paquete esta construido contra ROCm/hrx-system.
- Compatibilidad con GPU consumer NVIDIA: no documentada; el runtime `loom-serve` usa `--device=amdgpu://`, por lo que el soporte es AMD.
- Despliegue: `loom-serve` (instalacion con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull`). La tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-loom (este paquete) | 30B | 40.960 tokens | MIT | GGUF + `.loom` | Runtime Loom/ROCm, 1 peticion concurrente, runtime en estado draft |
| meta-models/Muse-Glimmer-30B-GGUF | 30B | no disponible | MIT | GGUF | Checkpoint base sin empaquetar; ejecutable con llama.cpp |
| llama.cpp (backend ROCm) sobre el mismo GGUF | 30B | segun configuracion | MIT (herramienta) | GGUF | Referencia de correccion usada por las puertas del paquete; soporta vision en el modelo upstream |

No hay datos de rendimiento comparativo publicados para este paquete, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Runtime en estado "draft": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) estan sin re-medir; no hay garantia publicada de que la salida coincida con llama.cpp.
- Tool calling y sampling sin determinar: la tarjeta marca ambos como "not determined", lo que impide asumir soporte fiable en produccion.
- Sin entrada de imagen: aunque el modelo upstream la soporta, Loom no la implementa.
- Concurrencia limitada a 1 peticion: no apto para servir a multiples usuarios simultaneos.
- Salida maxima de 4.096 tokens: insuficiente para tareas que requieran respuestas muy largas.
- Contexto de 40.960 tokens: menor que el de algunos modelos de 30B actuales, aunque suficiente para documentos de decenas de paginas.
- Sesgos y alucinaciones: no hay informacion sobre sesgos del checkpoint base ni evaluaciones de fidelidad.
- Idiomas: no disponible; no se puede confirmar el soporte multilingue.
- Licencia MIT: permite uso comercial, pero el paquete depende de `hrx-loom` y `loom-port` (repositorios separados) cuyas licencias no se detallan en la tarjeta.
- Dependencia de hardware AMD: el despliegue esta orientado a `amdgpu://` y Strix Halo; no hay ruta documentada para NVIDIA.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/meta-models-Muse-Glimmer-30B-loom
- Checkpoint base: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
