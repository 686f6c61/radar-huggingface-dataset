# loom-draft/tencent-Hy-MT2-1.8B-loom

## Resumen

`loom-draft/tencent-Hy-MT2-1.8B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `tencent/Hy-MT2-1.8B-GGUF` (concretamente `Hy-MT2-1.8B-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y lo genera la herramienta `loom-port`, sin intervencion de un LLM en el proceso, contra el stack `ROCm/hrx-system`.

El modelo subyacente es Hy-MT2-1.8B de Tencent, un modelo de 1.8 mil millones de parametros cuantizado en Q4_K_M orientado a traduccion automatica (MT, machine translation). Este paquete no cambia los pesos: su valor anadido es ofrecer un runtime nativo para GPUs AMD (en concreto Strix Halo, gfx1151) con API compatible con OpenAI.

Es relevante porque representa un intento de portar inferencia de modelos GGUF al ecosistema Loom/ROCm fuera de llama.cpp, con verificacion de correctitud frente a la referencia de llama.cpp. No obstante, se trata de un runtime en estado de borrador (*draft*): las mediciones de rendimiento y las puertas de correctitud en Strix Halo aun no se han vuelto a medir, y la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Tencent Hy-MT2; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 1.8B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`.loom`, `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Hy-MT2-1.8B ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo unico confirmado es que se trata de un checkpoint GGUF de 1.8B parametros cuantizado en Q4_K_M, y que el paquete Loom se genera a partir de ese GGUF sin modificar los pesos.

El componente diferencial de este repositorio es el runtime: `loom-port` (commit `c78994a957`) traduce el grafo del modelo a programas `.loom` ejecutables sobre `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios. El paquete incluye `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medicion. La tarjeta declara soporte de contexto de 40.960 tokens por peticion y salida maxima de 4.096 tokens, con una sola peticion concurrente.

## Capacidades

- Generacion de texto y traduccion automatica (el modelo base Hy-MT2 esta orientado a MT).
- Contexto largo: hasta 40.960 tokens por peticion.
- API compatible con OpenAI (`/v1/chat/completions`) servida por `loom-serve`.
- Tool calling: no aplicable segun la tarjeta.
- Razonamiento / modo thinking: no aplicable segun la tarjeta.
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado indeterminado ("not determined").
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Traduccion automatica por lotes en local: el modelo base Hy-MT2 esta orientado a MT y el paquete expone una API OpenAI; se puede desplegar en una GPU AMD Strix Halo para traducir documentos de hasta 40.960 tokens de contexto sin depender de servicios en la nube.
- Traduccion de documentacion tecnica larga: el contexto de 40.960 tokens permite procesar capitulos o ficheros completos en una sola peticion, manteniendo coherencia terminologica dentro del documento.
- Servicio de traduccion autoalojado para equipos con hardware AMD: al ejecutarse sobre `hrx-loom`/`loom-serve` con backend ROCm, encaja en estaciones con Ryzen AI Max+ 395 (gfx1151) donde no hay GPU NVIDIA.
- Integracion en pipelines de datos multilingues: la API compatible con OpenAI permite sustituir llamadas a APIs externas por un endpoint local `http://127.0.0.1:8080/v1/chat/completions` en scripts de preprocesado o generacion de datasets.
- Evaluacion y benchmarking de runtimes alternativos: el paquete incluye puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) pensadas para comparar Loom frente a llama.cpp sobre el mismo GGUF, util para ingenieros que evaluan backends de inferencia.
- Prototipado de traduccion interactiva en local: con Lemonade (`lemonade pull loom-draft/tencent-Hy-MT2-1.8B-loom`) se puede levantar un endpoint de chat para pruebas de traduccion en escritorio, siempre que se use un `loom-serve` compilado desde el commit indicado.
- Pruebas de inferencia con contexto muy largo (hasta 40k tokens) en hardware de consumo AMD: util para validar el comportamiento del runtime con documentos extensos antes de llevarlo a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" (*not yet re-measured*), y todas las puertas de correctitud figuran sin evidencia registrada. Tampoco hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un checkpoint de 1.8B en Q4_K_M ocupa del orden de 1-1,5 GB de pesos, pero la tarjeta no publica cifras de memoria del runtime Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend `amdgpu://`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que es especifico de Loom/ROCm.
- Cabe en GPU de consumo: si, en el caso de Strix Halo (GPU integrada de AMD); no hay datos para otras GPU de consumo.
- Opciones de despliegue:
  - `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), aunque la tarjeta advierte que la version 0.3.0 publicada no puede servir estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
  - Lemonade (`lemonade pull loom-draft/tencent-Hy-MT2-1.8B-loom`), igualmente pendiente de una release de `hrx-loom` que incluya esa revision.
  - llama.cpp: solo como referencia de comparacion, no como runtime de este paquete.
- Ajustes recomendados en la tarjeta: `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/tencent-Hy-MT2-1.8B-loom` | 1.8B | 40.960 tokens | Loom / ROCm (Strix Halo) | MIT | Draft, sin mediciones |
| `tencent/Hy-MT2-1.8B-GGUF` | 1.8B | no disponible | llama.cpp (GGUF) | no disponible | Checkpoint base |
| Otros modelos de traduccion de ~1.8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el checkpoint base `tencent/Hy-MT2-1.8B-GGUF`, del que este paquete hereda pesos y cuantizacion Q4_K_M; la diferencia es el runtime (Loom/ROCm frente a llama.cpp). No se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `c78994a957` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correctitud: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput para este paquete.
- Concurrencia limitada a 1 peticion simultanea.
- Salida maxima limitada a 4.096 tokens por preset.
- Tool calling, modo thinking, decodificacion especulativa, vision y audio no aplicables.
- Muestreo sin determinar: el comportamiento de temperature, top_k, seed y penalizaciones no esta verificado.
- Idiomas soportados no disponibles; aunque el modelo base esta orientado a traduccion, no se detalla la cobertura linguistica.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta; aplican las limitaciones generales de un modelo de 1.8B orientado a MT.
- Licencia MIT declarada en la tarjeta, pero la licencia del checkpoint base `tencent/Hy-MT2-1.8B-GGUF` no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Dependencia de hardware concreto: el paquete esta pensado para AMD Strix Halo (gfx1151); no hay soporte documentado para otras GPU.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/tencent-Hy-MT2-1.8B-loom
- Checkpoint base: https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF
- Loom / ROCm hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
