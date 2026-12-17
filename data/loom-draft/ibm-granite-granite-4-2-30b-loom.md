# loom-draft/ibm-granite-granite-4.2-30b-loom

## Resumen

`loom-draft/ibm-granite-granite-4.2-30b-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF sin modificar `ibm-granite/granite-4.2-30b-GGUF` en su variante Q4_K_M. No se trata de un modelo entrenado por el autor del repositorio (`loom-draft`), sino de una conversion del checkpoint publicado por IBM Granite a programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` (sin intervencion de un LLM en el proceso). El modelo subyacente es un Granite 4.2 de 30 000 millones de parametros en formato GGUF cuantizado a 4 bits (Q4_K_M).

La relevancia de este paquete es de infraestructura mas que de modelado: permite ejecutar el modelo Granite 4.2 30B sobre GPUs AMD mediante el stack ROCm/hrx-system y el runtime `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete esta marcado explicitamente como "draft runtime": los programas se generaron contra una revision concreta de `hrx-system` con backports de `loom-port`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos sin compilar `loom-serve` desde el mismo commit.

El repositorio tiene licencia MIT, no registra descargas ni likes en el momento de la consulta, y su tamano de repo aparece como 0.0 GB (los pesos se referencian desde el checkpoint base, no se duplican). No se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni benchmarks del modelo Granite 4.2 30B en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: IBM Granite 4.2 30B, checkpoint GGUF) |
| Parametros totales | 30 000 millones (segun el nombre del checkpoint `granite-4.2-30b`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40 960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `weights.loom` (formato del runtime Loom) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo Granite 4.2 30B en la documentacion proporcionada: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismos de atencion empleados. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento).

Lo que si documenta la model card es la capa de despliegue: el paquete se genera con `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (commit `4804a0259e`) con backports del runtime de `loom-port`. Los artefactos incluyen `model.json` y `model.json.lock` (con hashes sha256 de los ficheros fuente verificados por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El checkpoint fuente es `granite-4.2-30b-Q4_K_M.gguf` de `ibm-granite/granite-4.2-30b-GGUF` en la revision `b952869`.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40 960 tokens por peticion.
- Salida maxima de 4 096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion concurrente.
- Tool calling: estado "not determined" en la model card del paquete.
- Razonamiento / thinking mode: estado "not determined".
- Reasoning effort: estado "not determined".
- Muestreo (temperature, top_k, seed): estado "not determined".
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local sobre GPU AMD: el paquete expone un endpoint `/v1/chat/completions` compatible con OpenAI en `127.0.0.1:8080`, lo que permite integrarlo con clientes y SDKs existentes sin adaptar el codigo de aplicacion.
- Procesamiento de documentos largos: con 40 960 tokens de contexto por peticion, el modelo puede recibir documentos extensos (informes, contratos, codigo) en una sola llamada, util para resumen, extraccion de datos o preguntas y respuestas sobre el contenido.
- Despliegue en estaciones de trabajo con Ryzen AI Max+ 395 (Strix Halo): el paquete esta orientado explicitamente a `gfx1151`, por lo que encaja en equipos con esa APU y memoria unificada, sin necesidad de GPU discreta.
- Evaluacion comparativa de runtimes: las gates de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, etc.) permiten comparar el comportamiento de Loom frente a llama.cpp sobre el mismo GGUF, util para equipos que validan backends alternativos.
- Integracion en Lemonade: el paquete se puede descargar con `lemonade pull loom-draft/ibm-granite-granite-4.2-30b-loom`, pensado para flujos de inferencia local gestionados por Lemonade (aunque la model card advierte que la version publicada de Lemonade todavia no puede servir estos programas).
- Prototipado de agentes con API OpenAI: al exponer un endpoint estandar, se puede conectar a frameworks de agentes y orquestadores que esperan la API de OpenAI, siempre que se valide antes el soporte de tool calling, que figura como "not determined".
- Generacion de codigo asistida en local: el modelo base Granite 4.2 30B es de proposito general y el paquete permite ejecutarlo en local; no obstante, no hay datos en la informacion proporcionada que confirmen su rendimiento en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que las mediciones de rendimiento frente a llama.cpp para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay cifras de latencia, throughput ni calidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es de 30 000 millones de parametros en Q4_K_M (GGUF), por lo que el peso de los pesos ronda el orden de 16-18 GB, aunque la model card no publica la cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card. No se documentan otras GPU.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado al stack ROCm/hrx-system y a `amdgpu://` como dispositivo.
- Opciones de despliegue:
  - `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
  - `loom-fetch` para descargar el paquete desde Hugging Face (`loom-fetch huggingface:loom-draft/ibm-granite-granite-4.2-30b-loom:chat --output=granite-4.2-30b`).
  - Lemonade (`lemonade pull loom-draft/ibm-granite-granite-4.2-30b-loom`), con la advertencia de que la version publicada no puede servir estos programas todavia.
  - Compilacion manual de `loom-serve` desde el commit `c78994a9570a94d0da032681a66503a79bf138f7` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (las mediciones no se han vuelto a realizar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/ibm-granite-granite-4.2-30b-loom` | 30B | 40 960 tokens | GGUF Q4_K_M + programas `.loom` | MIT | Paquete de despliegue para AMD Loom; runtime draft, gates sin re-medir |
| `ibm-granite/granite-4.2-30b-GGUF` | 30B | no disponible en la informacion | GGUF | no disponible en la informacion | Checkpoint base sin modificar; ejecutable con llama.cpp y otros runtimes GGUF |
| Otros modelos de 30B en GGUF | no disponible | no disponible | GGUF | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales ni de resultados de benchmarks que permitan una comparativa de rendimiento.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revision concreta de `hrx-system` con backports de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde el commit indicado.
- Gates de correccion sin evidencia: todas las gates aparecen como "not yet re-measured", por lo que no hay evidencia registrada de correccion frente a llama.cpp en esta plataforma.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo figuran como "not determined"; no deben asumirse en produccion sin validacion previa.
- Concurrencia limitada a 1 peticion concurrente.
- Salida maxima de 4 096 tokens por peticion.
- Sin soporte de vision ni de audio (marcados como "not applicable").
- Sin decodificacion especulativa.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible (no hay evaluaciones publicadas en la informacion proporcionada).
- Idiomas soportados: no disponible.
- Restricciones de licencia: el paquete declara MIT, pero la licencia del checkpoint base `ibm-granite/granite-4.2-30b-GGUF` no se detalla en la informacion proporcionada; conviene verificar la licencia del modelo base antes de uso comercial.
- Dependencia de hardware concreto: el paquete esta orientado a AMD Strix Halo (gfx1151) y al stack ROCm/hrx-system; no se documenta compatibilidad con otras GPU.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay senales de uso o mantenimiento comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ibm-granite-granite-4.2-30b-loom
- Checkpoint base: https://huggingface.co/ibm-granite/granite-4.2-30b-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
