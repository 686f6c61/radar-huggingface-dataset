# loom-draft/unsloth-DeepSeek-R1-0528-Qwen3-8B-loom

## Resumen

`loom-draft/unsloth-DeepSeek-R1-0528-Qwen3-8B-loom` es un paquete de ejecucion para AMD Loom (formato `.loom`) generado a partir del checkpoint GGUF `DeepSeek-R1-0528-Qwen3-8B-UD-Q4_K_XL.gguf` de Unsloth, que a su vez es una cuantizacion del modelo DeepSeek-R1-0528-Qwen3-8B (destilacion de DeepSeek-R1-0528 sobre la base Qwen3-8B). El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: programas Loom generados automaticamente que ejecutan el GGUF original sin modificarlo sobre GPUs AMD mediante el stack ROCm/hrx-system. Su relevancia es acotada pero concreta: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD, incluido el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El estado del paquete es de borrador: la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo y que las mediciones de rendimiento y las puertas de correccion sobre Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: DeepSeek-R1-0528-Qwen3-8B) |
| Parametros totales | no disponible (denominacion 8B en el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Tool calling | no determinado |
| Sampling | no determinado |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen / audio | no aplicable |
| Modo de razonamiento | no aplicable segun la tabla de features del paquete |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente. El paquete Loom no entrena ni modifica el modelo: genera programas (`.loom`) a partir del GGUF `DeepSeek-R1-0528-Qwen3-8B-UD-Q4_K_XL.gguf` del repositorio `unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF` (revision `eb48357`), verificando los ficheros de origen por sha256 con `loom-fetch`.

El artefacto generado incluye `model.json` y `model.json.lock` (tarjeta y ficheros de origen fijados), `program/*.loom` y `weights.loom` (programas generados), `tokenizer.json`, `llm_config.json`, `info.json` (mediciones, evidencia de puertas y versiones) y `REPORT.md` (metodologia de medicion). La generacion se hizo con `loom-port` en el commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e` con backports de runtime propios de loom-port. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por peticion segun el preset `max_tokens`.
- Tool calling: no determinado en la model card del paquete.
- Sampling (temperature, top_k, semilla, penalizaciones): no determinado.
- Razonamiento o modo thinking: marcado como "no aplicable" en la tabla de features del paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen y de audio: no aplicable.
- Capacidades multilingues: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio de chat local en hardware AMD: el paquete expone un endpoint `/v1/chat/completions` que se puede consumir con `curl` o cualquier cliente compatible con OpenAI, lo que permite montar un asistente conversacional en una maquina con GPU AMD sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre documentos extensos en un unico paso, siempre que la salida quepa en los 4.096 tokens configurados.
- Evaluacion de la pila Loom y del runtime ROCm/hrx-system: el paquete incluye `REPORT.md` e `info.json` con la metodologia de medicion y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `agent`, `sampling`, `logits`, `decision`), por lo que sirve como banco de pruebas para validar la generacion automatica de kernels de loom-port frente a la referencia de llama.cpp.
- Integracion en Lemonade: la model card documenta `lemonade pull loom-draft/unsloth-DeepSeek-R1-0528-Qwen3-8B-loom` como via de despliegue, pensada para entornos de escritorio con GPU AMD donde Lemonade actua como servidor local de modelos.
- Prototipado de aplicaciones con API OpenAI en un solo equipo: al mantener el esquema de peticiones de OpenAI, se puede desarrollar y probar codigo de cliente contra este endpoint local y cambiar despues a un proveedor remoto sin reescribir la capa de integracion.
- Experimentacion con cuantizacion Q4_K_XL: el paquete fija el GGUF `UD-Q4_K_XL` de Unsloth, lo que permite comparar calidad y uso de memoria de esa cuantizacion concreta frente a otras variantes del mismo modelo en el mismo hardware.
- Despliegue en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete esta etiquetado para `strix-halo` y `gguf`, y el comando de arranque usa `--device=amdgpu://` con `--pool_backing=fixed`, orientado a reservar de antemano el pool de memoria en una APU con memoria unificada.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K u otros). Tampoco incluye mediciones de rendimiento del paquete: la seccion "Performance vs llama.cpp" para Strix Halo (gfx1151) indica explicitamente que los resultados de este paquete aun no se han vuelto a medir.

Todas las puertas de correccion aparecen como "not yet re-measured" en Strix Halo: `kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits` y `decision`. La model card senala que una puerta sin ejecucion registrada no aporta evidencia.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El peso es un GGUF cuantizado en Q4_K_XL de un modelo de la familia 8B, pero la model card no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun las etiquetas `strix-halo` y `amdgpu://` del comando de arranque.
- Compatibilidad con GPU NVIDIA o consumer GPU de otras marcas: no disponible; el paquete esta generado contra ROCm/hrx-system y el dispositivo indicado es `amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete desde Hugging Face y Lemonade mediante `lemonade pull`. La model card advierte de que hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas todavia; hasta que una release de hrx-loom incluya la revision necesaria, hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` activa la espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en la GPU) y es el ajuste usado en las mediciones de rendimiento de la tarjeta; `--pool_backing=fixed` reserva el pool de memoria del preset de antemano en lugar de crecer de forma elastica.
- Latencia y throughput estimados: no disponibles; las mediciones para Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete que permitan una comparativa cuantitativa. La unica referencia que menciona la model card es llama.cpp, frente al cual se definen las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`), pero sin resultados registrados para este paquete.

| Aspecto | Este paquete (Loom) | GGUF de origen (Unsloth) | llama.cpp (referencia) |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF `UD-Q4_K_XL` | GGUF `UD-Q4_K_XL` |
| Hardware objetivo | AMD (amdgpu, Strix Halo) | Multiplataforma | Multiplataforma |
| API | `/v1/chat/completions` estilo OpenAI | Segun runtime | `llama-server` |
| Contexto | 40.960 tokens por peticion | No disponible en esta ficha | No disponible en esta ficha |
| Concurrencia | 1 peticion | No disponible | No disponible |
| Licencia | MIT | No disponible en esta ficha | No aplica |
| Estado de validacion | Borrador, puertas sin medir | Publicado | Referencia de correccion |

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un commit concreto de loom-port (`c78994a957`) y requieren compilar `loom-serve` desde ese mismo commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos.
- Sin evidencia de correccion: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `agent`, `sampling`, `logits`, `decision`) tiene ejecucion registrada en Strix Halo, por lo que no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput para este paquete en Strix Halo.
- Concurrencia limitada a una sola peticion, lo que descarta escenarios de servidor con carga simultanea.
- Limite de 4.096 tokens de salida por peticion segun el preset, inferior al contexto de entrada de 40.960 tokens.
- Tool calling y sampling figuran como "no determinado": no se debe asumir su funcionamiento en produccion sin verificarlo.
- Modo de razonamiento marcado como "no aplicable" en la tabla de features del paquete, aunque el modelo base de origen es de la familia DeepSeek-R1; conviene comprobar el comportamiento real antes de depender de cadenas de razonamiento.
- Sin datos de idiomas soportados ni de sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo de 8B cuantizado en Q4, la cuantizacion puede introducir degradacion adicional en tareas sensibles a precision.
- Licencia MIT declarada en el paquete; no se detallan en la informacion proporcionada las condiciones de la licencia del modelo base ni del checkpoint GGUF de origen, que conviene revisar por separado antes de uso comercial.
- El identificador de modelo que espera la API (`deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`) no coincide con el ID del repositorio del paquete, lo que puede generar confusion en clientes que validen el nombre del modelo.

## Enlaces

- Repositorio del paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-0528-Qwen3-8B-loom
- Checkpoint GGUF de origen: https://huggingface.co/unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF
- Repositorio ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
