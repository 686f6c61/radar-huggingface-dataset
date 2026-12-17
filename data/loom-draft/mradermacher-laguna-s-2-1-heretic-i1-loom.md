# loom-draft/mradermacher-Laguna-S-2.1-Heretic-i1-loom

## Resumen

Laguna-S-2.1-Heretic-i1-loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por loom-port a partir del checkpoint GGUF cuantizado `Laguna-S-2.1-Heretic.i1-IQ2_S.gguf` de mradermacher, que a su vez deriva del modelo base Laguna-S-2.1-Heretic. No es un modelo nuevo ni un fine-tune: es una reempaquetado de un GGUF existente para el runtime Loom, orientado a GPUs AMD (en concreto Strix Halo, gfx1151) mediante ROCm/hrx-system.

El paquete expone una API compatible con `/v1/chat/completions` de OpenAI a traves de `loom-serve` y se distribuye con licencia MIT. Su relevancia es acotada: se trata de un borrador de runtime (`loom-port` commit `c78994a957`) que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir, por lo que requiere compilar `loom-serve` desde el mismo commit. El repositorio tiene 0 GB declarados y 0 descargas en el momento de la consulta.

La informacion disponible sobre el modelo subyacente (arquitectura, parametros, contexto de entrenamiento, dataset) no esta publicada en la model card; los unicos datos operativos son los del runtime Loom: 40.960 tokens de contexto por peticion, 1 peticion concurrente y 4.096 tokens maximos de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laguna-S-2.1-Heretic; no se detalla en la card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | IQ2_S (GGUF de origen, `Laguna-S-2.1-Heretic.i1-IQ2_S.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Runtime | Loom (hrx-loom) sobre ROCm/hrx-system, GPU AMD (Strix Halo / gfx1151) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Laguna-S-2.1-Heretic en la documentacion proporcionada: no se indica si es un transformer denso, un MoE o un modelo hibrido, ni el numero de parametros, capas o cabezas de atencion. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de empaquetado: loom-port (commit `c78994a957`, construido contra ROCm/hrx-system `4804a0259e` con backports de runtime) genera los programas `.loom` y `weights.loom` a partir del GGUF sin modificarlo, y produce un `model.json` con los metadatos y hashes SHA-256 de los ficheros fuente. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de las mediciones. No se menciona ninguna innovacion tecnica del modelo subyacente (decodificacion especulativa, atencion lineal, etc.); de hecho, la tabla de caracteristicas del runtime marca la decodificacion especulativa como "no aplicable".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "no determinado" en la card; existe una gate de correccion (`agent`) para bucles multi-turno con llamadas a herramientas, pero no se ha re-medido.
- Razonamiento / modo thinking: estado "no determinado"; el "reasoning effort" figura como no aplicable.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): estado "no determinado".
- Capacidades multimodales: imagen, audio y vision figuran como no aplicables en esta configuracion.
- Multilingue: no disponible; no se declaran idiomas soportados.
- Concurrencia: 1 peticion simultanea, con una gate de consistencia definida pero sin medicion registrada.

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el paquete permite servir un chat compatible con OpenAI en un Ryzen AI Max+ 395 usando `loom-serve` sobre ROCm, sin depender de CUDA ni de GPUs NVIDIA. Es adecuado para prototipos en hardware AMD integrado.
- Evaluacion de runtime Loom frente a llama.cpp: las gates `golden`, `compare`, `kl` y `sampling` estan disenadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de paridad numerica.
- Procesamiento de documentos largos de hasta 40k tokens: el limite de contexto del preset permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola peticion, siempre que la latencia de una unica peticion concurrente sea aceptable.
- Desarrollo de agentes con llamadas a herramientas: aunque el soporte de tool calling no esta determinado, la gate `agent` y `agent_think_off` permiten validar bucles multi-turno con historial reutilizado y renderizado exacto de prompts antes de llevarlos a produccion.
- Integracion en pipelines de CI/CD como servidor de inferencia de bajo coste: al exponer un endpoint HTTP compatible con OpenAI, puede sustituir a un servidor remoto en pruebas automatizadas de prompts y regresiones de salida, con la ventaja de ejecutarse en local y con licencia MIT.
- Investigacion sobre cuantizacion IQ2_S: el checkpoint de origen es una cuantizacion de 2 bits, por lo que el paquete es util para medir la degradacion de calidad frente a cuantizaciones superiores y para validar que las gates `kl` y `compare` detectan divergencias en ese regimen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento para Strix Halo (gfx1151) "no se han re-medido todavia", y todas las gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin evidencia registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es una cuantizacion IQ2_S, que reduce el peso por parametro a aproximadamente 2 bits mas escalas, pero no se publica el numero de parametros del modelo base, por lo que no puede calcularse el consumo de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; es la plataforma para la que se genero el paquete.
- GPU recomendadas: no disponible; el runtime Loom de este paquete esta construido contra ROCm/hrx-system y el dispositivo se selecciona con `--device=amdgpu://`.
- Compatibilidad con GPU de consumo: no confirmada para NVIDIA ni para GPUs AMD discretas; el paquete esta orientado a gfx1151.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la card advierte que las versiones publicadas no sirven estos programas y recomienda compilar `loom-serve` desde el commit `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/mradermacher-Laguna-S-2.1-Heretic-i1-loom`).
- Flags relevantes: `--pool_backing=fixed` reserva el pool de memoria por adelantado y `completion_spin_ns=4294967295` activa la espera activa de finalizaciones de GPU, configuracion con la que se midieron los datos de rendimiento de la card.
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de parametros, contexto ni rendimiento del modelo base ni de alternativas, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el paquete es directamente comparable con el GGUF original `mradermacher/Laguna-S-2.1-Heretic-i1-GGUF` (mismo checkpoint, formato GGUF para llama.cpp) y con el runtime llama.cpp como implementacion de referencia frente a la que se definen las gates de Loom.

| Modelo / paquete | Formato | Runtime | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Laguna-S-2.1-Heretic-i1-loom (este) | `.loom` + `model.json` | Loom (ROCm, AMD) | 40.960 tokens | MIT | Borrador, gates sin medir |
| mradermacher/Laguna-S-2.1-Heretic-i1-GGUF | GGUF (IQ2_S) | llama.cpp y derivados | no disponible | MIT (segun la card) | Publicado |
| Modelo base Laguna-S-2.1-Heretic | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con loom-port `c78994a957` y no los pueden servir las versiones publicadas de hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Ausencia total de evidencia de correccion: ninguna de las gates (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.) tiene medicion registrada para Strix Halo, por lo que no hay garantia publicada de paridad con llama.cpp.
- Rendimiento sin medir: no hay datos de latencia ni throughput; la unica referencia es que la card indica que los resultados "no se han re-medido todavia".
- Capacidades inciertas: tool calling, razonamiento/thinking y muestreo figuran como "no determinado". No debe asumirse soporte de function calling en produccion sin validarlo.
- Concurrencia limitada a 1 peticion: no es adecuado para cargas con multiples usuarios simultaneos.
- Cuantizacion agresiva: el checkpoint de origen es IQ2_S (aproximadamente 2 bits), lo que previsiblemente degrada la calidad frente a cuantizaciones de 4 u 8 bits; no hay mediciones que cuantifiquen esa perdida.
- Sin datos de sesgos, alucinacion ni idiomas: la card no documenta sesgos conocidos, tasas de alucinacion ni cobertura linguistica, por lo que estos riesgos no pueden evaluarse.
- Licencia MIT: permite uso comercial y modificacion, pero se hereda del paquete de empaquetado; no se detallan condiciones adicionales del modelo base.
- Dependencia de hardware AMD: el despliegue esta orientado a ROCm y gfx1151; no se documenta soporte para otras GPUs.
- Repositorio sin contenido verificable en la consulta: 0 GB de tamano declarado y 0 descargas, lo que sugiere que los ficheros pueden no estar disponibles o la publicacion es reciente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Laguna-S-2.1-Heretic-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Laguna-S-2.1-Heretic-i1-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
