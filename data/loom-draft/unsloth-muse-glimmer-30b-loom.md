# loom-draft/unsloth-Muse-Glimmer-30B-loom

## Resumen

`loom-draft/unsloth-Muse-Glimmer-30B-loom` es un paquete de despliegue para AMD Loom, no un modelo entrenado desde cero. Contiene los programas `.loom` generados por la herramienta `loom-port` (commit `40c6eb6cf9`) a partir del checkpoint GGUF sin modificar `unsloth/Muse-Glimmer-30B-GGUF`, en concreto el fichero `Muse-Glimmer-30B-UD-Q4_K_XL.gguf`, junto con una tarjeta `model.json` que describe el paquete.

El objetivo es servir el modelo Muse-Glimmer-30B sobre GPUs AMD mediante el runtime `hrx-loom` / `loom-serve`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador: la model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

La relevancia es acotada: se trata de un artefacto experimental de portabilidad para el ecosistema ROCm/AMD (orientado a Strix Halo, gfx1151), con 0 descargas y 0 likes en el momento de la consulta, y sin mediciones de rendimiento ni de correctitud registradas todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint base `unsloth/Muse-Glimmer-30B-GGUF`) |
| Parametros totales | no disponible (el nombre del checkpoint indica 30B, sin confirmacion en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Backend | AMD Loom (`hrx-loom` / `loom-serve`), ROCm |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `40c6eb6cf9`; `hrx-system` `4804a0259e` |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base Muse-Glimmer-30B (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF/DPO o innovaciones como decodificacion especulativa). El paquete `loom` no entrena ni modifica el modelo: toma el GGUF `Muse-Glimmer-30B-UD-Q4_K_XL.gguf` del repositorio `unsloth/Muse-Glimmer-30B-GGUF` (revision `faa5b02`) y genera, mediante `loom-port` sin LLM en el bucle, programas `.loom` especificos para el runtime de AMD.

Los ficheros del paquete son `model.json` y `model.json.lock` (tarjeta y ficheros fuente fijados con sha256 verificado por `loom-fetch`), `program/*.loom` y `weights.loom` (programas generados), `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medicion. La tarjeta indica que la decodificacion especulativa, el razonamiento y el esfuerzo de razonamiento no son aplicables en este paquete, y que la entrada de imagen no esta soportada por Loom aunque el modelo original si la tenga.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens segun el preset `max_tokens`.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en AMD Strix Halo: ejecutar el modelo en un Ryzen AI Max+ 395 (gfx1151) con `loom-serve` y el pool de memoria fijo (`--pool_backing=fixed`) para evitar crecimiento elastico de memoria durante el servicio.
- Sustitucion de llama.cpp en entornos ROCm: el paquete incluye puertas de correctitud (`golden`, `compare`, `kl`) disenadas para comparar la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, util para validar un backend alternativo antes de migrar.
- Servicio de chat compatible con OpenAI: exponer `/v1/chat/completions` en `127.0.0.1:8080` para integrarlo con clientes que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Procesamiento de documentos largos de hasta 40.960 tokens: analisis, resumen o extraccion sobre documentos de decenas de miles de tokens en una sola peticion, dentro del limite de 4.096 tokens de salida.
- Evaluacion de portabilidad de pesos GGUF a Loom: usar el paquete como caso de prueba para medir si `loom-port` reproduce fielmente la distribucion de siguiente token del checkpoint original (`kl`, `logits`, `sampling`).
- Pruebas de integracion con Lemonade: el flujo `lemonade pull loom-draft/unsloth-Muse-Glimmer-30B-loom` permite incorporar el paquete a un servidor local, aunque la tarjeta advierte de que la version publicada de Lemonade todavia no puede servirlo.
- Escenarios de un solo usuario: dado el limite de 1 peticion concurrente, es adecuado para uso interactivo personal o prototipado, no para servicio multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint se distribuye en cuantizacion UD-Q4_K_XL sobre un modelo de 30B (segun el nombre), lo que en la practica implica del orden de 17-19 GB de pesos, pero la informacion proporcionada no incluye esa cifra.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: no confirmada; el paquete esta generado para el runtime AMD Loom sobre ROCm y no se mencionan otras GPU.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/unsloth-Muse-Glimmer-30B-loom`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` activa espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros paquetes de despliegue o con el propio checkpoint servido mediante llama.cpp. La unica referencia cualitativa es que las puertas de correctitud estan disenadas para comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF, pero no se han registrado mediciones.

| Modelo / paquete | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `loom-draft/unsloth-Muse-Glimmer-30B-loom` | no disponible (nombre: 30B) | 40.960 tokens | MIT | Borrador, 0 descargas |
| `unsloth/Muse-Glimmer-30B-GGUF` (base) | no disponible (nombre: 30B) | no disponible | no disponible | Checkpoint fuente, revision `faa5b02` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Paquete en estado de borrador: la model card indica que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin evidencia de correctitud: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas.
- Sin mediciones de rendimiento en Strix Halo.
- Concurrencia de 1 peticion: no apto para cargas multiusuario sin cambios en el runtime.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la tenga.
- Tool calling y muestreo con estado "no determinado": no hay garantia documentada de que funcionen correctamente.
- Razonamiento, esfuerzo de razonamiento y decodificacion especulativa no aplicables en este paquete.
- Tamano del repositorio de 0,0 GB en la informacion de Hugging Face, lo que sugiere que los pesos podrian no estar incluidos o no haberse medido correctamente; conviene verificarlo antes de usarlo.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base `unsloth/Muse-Glimmer-30B-GGUF` no aparece en la informacion proporcionada; comprobar los terminos del modelo base antes de uso comercial.
- Sin informacion sobre sesgos, alucinacion, idiomas soportados ni calidad de generacion del modelo base.
- Riesgo de confusion de nombre: las busquedas web sobre "Loom" devuelven principalmente la herramienta de grabacion de video de Atlassian y la marca de ropa francesa, no el runtime AMD Loom; los enlaces relevantes son los del ecosistema `loom-fun` y `ROCm/hrx-system`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Muse-Glimmer-30B-loom
- Checkpoint base: https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF
- Runtime AMD Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
