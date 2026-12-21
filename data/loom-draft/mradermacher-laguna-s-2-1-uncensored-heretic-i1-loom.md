# loom-draft/mradermacher-Laguna-S-2.1-Uncensored-Heretic-i1-loom

## Resumen

`loom-draft/mradermacher-Laguna-S-2.1-Uncensored-Heretic-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `Laguna-S-2.1-Uncensored-Heretic.i1-IQ2_S.gguf` del repositorio `mradermacher/Laguna-S-2.1-Uncensored-Heretic-i1-GGUF`. No es un modelo entrenado desde cero: es un artefacto de portabilidad que traduce un GGUF existente a un formato ejecutable sobre el stack ROCm/hrx-system, orientado a GPUs AMD y, en particular, al APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se genero con la herramienta `loom-port` (commit `85a695125d`) sin intervencion de un LLM en el proceso, y expone un servidor compatible con la API OpenAI (`/v1/chat/completions`) mediante `loom-serve`. Su relevancia es de infraestructura mas que de modelado: permite ejecutar un GGUF de terceros sobre hardware AMD con un runtime propio, aunque en el momento de publicacion se trata de un runtime en estado de borrador (*draft runtime*) que las versiones estables publicadas de hrx-loom (0.3.0) y Lemonade todavia no pueden servir.

El modelo subyacente es un fine-tune "uncensored" de la familia Laguna-S 2.1, cuantizado en IQ2_S. El repositorio ocupa 0,0 GB, tiene 42 descargas y 0 likes, y la informacion disponible sobre arquitectura, parametros y entrenamiento del modelo base es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no documenta la arquitectura del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | IQ2_S (GGUF de origen); el paquete Loom deriva de ese unico checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `85a695125d`, contra ROCm/hrx-system `cffb8e5e85` |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo subyacente (tipo de transformer, atencion, capas, dimensiones de embedding ni si emplea mezcla de expertos). El paquete Loom no incluye `llm_config.json` en la informacion proporcionada, por lo que no se pueden confirmar detalles estructurales. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el fine-tune "Uncensored-Heretic" del que deriva.

Lo que si esta documentado es la cadena de transformacion: un GGUF cuantizado en IQ2_S (`Laguna-S-2.1-Uncensored-Heretic.i1-IQ2_S.gguf`) se compila a programas `.loom` y a un fichero `weights.loom` mediante `loom-port`. El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con bloqueo de hashes sha256 verificados por `loom-fetch`, `info.json` con mediciones y evidencia de gates, y `REPORT.md` con la metodologia de medida. La tarjeta declara explicitamente que no se aplican decodificacion especulativa, razonamiento con esfuerzo configurable, ni entrada de imagen o audio.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta (limite del preset).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local sobre hardware AMD: el paquete expone un endpoint compatible con OpenAI que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente, ejecutandose sobre GPUs AMD via `loom-serve` con `--device=amdgpu://`.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo de extension considerable sin fragmentar en exceso.
- Despliegue en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete esta etiquetado explicitamente para `strix-halo` (gfx1151), por lo que es la via prevista para ejecutar el modelo en APUs AMD de gama alta con memoria unificada.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) disenados para comparar la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, lo que lo hace util en proyectos de validacion de motores de inferencia.
- Experimentacion con modelos "uncensored" en entornos controlados: al derivar de un fine-tune sin censura, encaja en flujos de investigacion sobre comportamiento de modelos alineados frente a no alineados, siempre que se respete la licencia MIT y las politicas de uso del entorno.
- Integracion en pipelines de desarrollo con Lemonade: la instalacion se reduce a `lemonade pull loom-draft/mradermacher-Laguna-S-2.1-Uncensored-Heretic-i1-loom`, lo que facilita incorporar el modelo a un entorno de desarrollo ya basado en Lemonade (con la salvedad del runtime en borrador).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavia", y que todos los gates de correccion aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint de origen esta cuantizado en IQ2_S, lo que reduce el peso en memoria, pero no se publica el numero de parametros ni el tamano final de `weights.loom`.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la etiqueta `strix-halo` y las instrucciones de `loom-serve --device=amdgpu://`.
- Compatibilidad con GPU consumer: no confirmada. El runtime es especifico de AMD (ROCm/hrx-system) y no se menciona soporte para NVIDIA ni para GPUs consumer AMD discretas.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull ...`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Nota critica de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de rendimiento documentados: `completion_spin_ns=4294967295` activa espera activa para completions de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecimiento elastico. Las mediciones de la tarjeta usan esa configuracion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria, y la ausencia de especificaciones del modelo subyacente (parametros, arquitectura) impide establecer una comparacion fundamentada. Como referencia estructural, el paquete compite en la misma funcion con otros backends de inferencia para GGUF sobre AMD (llama.cpp con ROCm, Lemonade con hrx-loom), pero no se dispone de cifras de rendimiento para ninguno de ellos en esta ficha.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; requieren compilar `loom-serve` desde el commit indicado.
- Evidencia de correccion ausente: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Concurrencia de 1 peticion: el servidor no escala para cargas con multiples usuarios simultaneos.
- Limite de salida de 4.096 tokens: insuficiente para tareas que requieran respuestas muy extensas en una sola generacion.
- Modelo "uncensored": el fine-tune del que deriva elimina filtros de seguridad; puede producir contenido sensible o inapropiado y requiere supervision y politicas de uso claras en cualquier despliegue.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas de fidelidad factual.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento correcto en castellano.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del checkpoint de origen y del modelo base de la familia Laguna-S 2.1, no documentadas en esta ficha.
- Cuantizacion IQ2_S: es una cuantizacion muy agresiva (2 bits), con perdida de calidad esperable frente a cuantizaciones mayores; no se han publicado mediciones de degradacion.
- Repositorio con 0,0 GB declarados y solo 42 descargas: senal de proyecto experimental y escasamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Laguna-S-2.1-Uncensored-Heretic-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Laguna-S-2.1-Uncensored-Heretic-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
