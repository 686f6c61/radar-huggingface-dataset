# loom-draft/unsloth-gemma-4-E4B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-E4B-it-loom` es un paquete de despliegue para AMD Loom (el runtime de inferencia sobre ROCm/hrx-system) generado a partir del checkpoint GGUF `gemma-4-E4B-it-UD-Q4_K_XL.gguf` de Unsloth, que a su vez deriva de Gemma 4 E4B instruct de Google. No es un modelo nuevo ni un fine-tuning: el autor (loom-draft) ha empaquetado el GGUF sin modificar en programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El interes practico esta en el soporte de hardware: el paquete apunta a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), una APU con memoria unificada pensada para ejecutar modelos de varios miles de millones de parametros en local sin GPU discreta. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion, 4.096 tokens maximos de salida y una concurrencia de 1 peticion.

Es relevante ahora como ejemplo temprano del ecosistema Loom sobre ROCm, pero tambien por sus caveats: es un runtime en estado de borrador (requiere compilar `loom-serve` desde un commit concreto de loom-port), las puertas de correccion no estan re-medidas en Strix Halo y el propio paquete declara que la entrada de imagen y audio del modelo original no estan soportadas por Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Gemma 4 E4B; el paquete solo documenta el runtime Loom) |
| Parametros totales | no disponible (el sufijo E4B indica, segun la nomenclatura de Gemma, 4B efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de Unsloth, cuantizacion dinamica K-quant de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `weights.loom` y programas `.loom`; tokenizer en `tokenizer.json`) |

Otros datos del paquete: salida maxima de 4.096 tokens (preset `max_tokens`), concurrencia de 1 peticion, API OpenAI-style, `max_tokens` configurable por preset. Tamano del repositorio en Hugging Face: 0.0 GB reportados (las medidas de rendimiento no se han re-medido en Strix Halo).

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente corresponde a Gemma 4 E4B instruct de Google, pero este repositorio no documenta ni la arquitectura, ni el numero de tokens de entrenamiento, ni el proceso de alineamiento (RLHF/DPO) del modelo base: toda esa informacion queda en la model card de `google/gemma-4-E4B-it` y de `unsloth/gemma-4-E4B-it-GGUF`, fuera del alcance de esta ficha.

Lo que si documenta el paquete es la capa de ejecucion: `loom-port` (commit `c78994a957`) genera programas `.loom` y kernels a partir de la configuracion del GGUF (`llm_config.json`), compilados contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El paquete incluye `model.json` y `model.json.lock` con hashes sha256 de los ficheros fuente, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medida. No hay innovaciones de decodificacion especulativa: la tabla de caracteristicas marca la decodificacion especulativa como "no aplicable" y el "reasoning effort" tambien como no aplicable.

## Capacidades

- Generacion de texto conversacional a traves de `/v1/chat/completions` con formato compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por defecto (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el modelo upstream lo tiene, pero el paquete no confirma su funcionamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene (el pipeline declarado en Hugging Face es `image-text-to-text`).
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream si la tiene.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingue: no disponible en la informacion del paquete.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en un PC con Ryzen AI Max+ 395: el paquete expone una API OpenAI-compatible en `127.0.0.1:8080`, de modo que cualquier cliente que hable el protocolo de OpenAI puede conectarse sin cambios de codigo, aprovechando la memoria unificada de Strix Halo para mantener el modelo residente.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion se pueden pasar articulos, contratos o informes completos en una sola llamada, util en entornos con requisitos de privacidad donde no se quiere enviar el texto a la nube.
- Prototipado de aplicaciones sobre ROCm: sirve como banco de pruebas para desarrolladores que quieran validar el stack Loom/hrx-system frente a llama.cpp antes de comprometerse con el runtime, ya que el propio paquete documenta las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) que deben superarse.
- Evaluacion comparativa de runtimes en APU AMD: el paquete esta pensado para medirse contra llama.cpp sobre el mismo GGUF en gfx1151; es un caso de uso de ingenieria de rendimiento, no de producto final.
- Generacion de codigo y tareas de asistencia en un entorno de desarrollo local: al ser un modelo instruct de ~4B efectivos cuantizado a 4 bits, cabe en memoria unificada y puede atender consultas de autocompletado o explicacion de codigo con baja latencia percibida, siempre que se acepte la ausencia de garantias de tool calling.
- Despliegue mediante Lemonade: el flujo `lemonade pull loom-draft/unsloth-gemma-4-E4B-it-loom` permite integrar el modelo en el gestor de servidores locales de Lemonade, util para usuarios que ya gestionan varios modelos con esa herramienta.
- Investigacion sobre portabilidad de modelos a runtimes alternativos: el formato `.loom` y el generador `loom-port` son un caso de estudio de como se traduce un GGUF a un runtime propio sin reentrenar ni recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las medidas de rendimiento en Strix Halo (gfx1151) "no se han re-medido todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en el paquete. Al ser un GGUF UD-Q4_K_XL de un modelo de ~4B efectivos, el peso en disco deberia rondar los 2-3 GB, pero el repositorio no publica la cifra y reporta 0.0 GB de tamano total.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), APU con memoria unificada.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system y el dispositivo se selecciona con `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`) o Lemonade (`lemonade pull`). Requiere compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no sirven estos programas.
- Latencia y throughput: no disponibles (no re-medidos en Strix Halo).
- Nota de rendimiento: el ajuste `completion_spin_ns=4294967295` activa espera activa para las finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo; las medidas de la tarjeta usan ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| loom-draft/unsloth-gemma-4-E4B-it-loom | no disponible (~4B efectivos por nomenclatura) | 40.960 tokens | MIT | Paquete Loom para Strix Halo, runtime en borrador |
| unsloth/gemma-4-E4B-it-GGUF | no disponible (~4B efectivos) | no disponible en esta ficha | no disponible en esta ficha | GGUF estandar, ejecutable con llama.cpp |
| google/gemma-4-E4B-it | no disponible (~4B efectivos) | no disponible en esta ficha | no disponible en esta ficha | Modelo upstream con vision y audio |

La comparativa se limita a la relacion de dependencia: el paquete Loom es un envoltorio del GGUF de Unsloth, que a su vez es una cuantizacion del modelo de Google. No hay datos de rendimiento del paquete Loom frente a llama.cpp en Strix Halo porque las medidas estan pendientes. Cualquier otra alternativa de la misma categoria (por ejemplo, otros modelos de ~4B en GGUF) no esta documentada en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de la tabla de correctitud figuran como "not yet re-measured" en Strix Halo; una puerta sin ejecucion registrada no aporta evidencia.
- Sin medidas de rendimiento: no hay datos de latencia ni throughput en el hardware objetivo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no se debe asumir que funcionan en produccion.
- Sin vision ni audio: aunque el modelo upstream soporta imagen y audio, Loom no los soporta en este paquete; el pipeline declarado en Hugging Face (`image-text-to-text`) no refleja lo que el paquete puede hacer.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por defecto.
- Licencia MIT declarada por el autor del paquete, pero la licencia del modelo base (Gemma) no se detalla en esta informacion; conviene verificar los terminos de uso del modelo original antes de uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; son los propios del modelo base, no documentados aqui.
- Idiomas soportados: no disponibles.
- Repositorio con 47 descargas y 0 likes, creado y actualizado en diciembre de 2026: proyecto muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-E4B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
