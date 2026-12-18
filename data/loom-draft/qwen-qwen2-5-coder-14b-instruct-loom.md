# loom-draft/Qwen-Qwen2.5-Coder-14B-Instruct-loom

## Resumen

Qwen-Qwen2.5-Coder-14B-Instruct-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `qwen2.5-coder-14b-instruct-q4_k_m.gguf` de Qwen, publicado por el usuario `loom-draft`. No es un modelo nuevo ni un fine-tuning: es una portabilidad del Qwen2.5-Coder-14B-Instruct original (14.000 millones de parametros, cuantizacion Q4_K_M) al runtime Loom de ROCm/hrx-system, orientado a GPUs AMD, en concreto al Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El valor del paquete es de infraestructura, no de modelado: permite servir el modelo con `loom-serve` o mediante Lemonade con una API compatible con OpenAI (`/v1/chat/completions`), sin recalificar pesos ni reentrenar. La generacion se hizo con `loom-port` (generador automatico, sin LLM en el bucle) sobre el commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e`.

Es relevante ahora porque abre la posibilidad de ejecutar un modelo de codigo de 14B en hardware AMD integrado con memoria unificada, aunque el propio autor advierte de que es un runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-14B-Instruct, checkpoint GGUF original) |
| Parametros totales | 14.000 millones (14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Version de tarjeta | `loom-card/3` |
| Commit del checkpoint | `Qwen/Qwen2.5-Coder-14B-Instruct-GGUF` @ `d0a692e` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de 14.000 millones de parametros de la familia Qwen2.5-Coder de Alibaba Qwen, afinado para instrucciones y tareas de codigo. El paquete Loom no modifica los pesos: toma el GGUF `qwen2.5-coder-14b-instruct-q4_k_m.gguf` y genera, mediante `loom-port`, un conjunto de programas `.loom` que implementan la inferencia sobre el runtime hrx-system de ROCm. Los ficheros incluidos son `model.json` y `model.json.lock` (tarjeta y fuentes fijadas con verificacion sha256 por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la informacion proporcionada solo cubre el empaquetado Loom. La innovacion tecnica del paquete es la generacion automatica de kernels y programas de inferencia para AMD gfx1151 sin intervencion de un LLM, junto con opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa ni modo de razonamiento: la tarjeta marca ambas casillas como "not applicable".

## Capacidades

- Generacion de texto y de codigo en el modelo base Qwen2.5-Coder-14B-Instruct (capacidades de codigo y matematicas propias del checkpoint original).
- Servidor HTTP con API compatible con OpenAI en `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por respuesta.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling / function calling: estado "not determined" en la tarjeta del paquete; no hay evidencia registrada.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Razonamiento / thinking mode: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen o audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre hardware AMD: el paquete permite servir Qwen2.5-Coder-14B-Instruct en un Ryzen AI Max+ 395 con memoria unificada mediante `loom-serve`, usando la API OpenAI para integrarlo en un IDE o un cliente de chat sin depender de la nube.
- Autocompletado y generacion de funciones en un editor: con 40.960 tokens de contexto, el modelo puede recibir varios ficheros del repositorio como contexto y generar funciones o parches coherentes con el codigo existente.
- Explicacion y refactorizacion de codigo: el modelo base esta orientado a codigo; con el endpoint `/v1/chat/completions` se pueden enviar fragmentos largos y pedir explicaciones, traducciones entre lenguajes o refactorizaciones.
- Prototipado de agentes de codigo en un entorno controlado: aunque el tool calling figura como "not determined", el endpoint es compatible con OpenAI y puede probarse en bucles multi-turno; conviene validar antes el renderizado de prompts y las llamadas a herramientas, ya que las puertas `agent` y `agent_think_off` no tienen mediciones registradas.
- Evaluacion de runtimes alternativos a llama.cpp en AMD: el paquete incluye `REPORT.md` y `info.json` con el esquema de medicion, y las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) permiten comparar la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF.
- Despliegue domestico o en estacion de trabajo con Lemonade: `lemonade pull loom-draft/Qwen-Qwen2.5-Coder-14B-Instruct-loom` descarga el paquete, aunque el autor advierte de que las versiones publicadas de Lemonade todavia no pueden servirlo.
- Generacion de documentacion tecnica y comentarios: con la ventana de 40.960 tokens se pueden procesar modulos completos y producir docstrings o documentacion de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia para este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint es Q4_K_M de 14B y el paquete esta orientado a memoria unificada de APU AMD.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- Otras GPU AMD con ROCm: no confirmadas en la informacion proporcionada.
- GPU NVIDIA: no soportadas por este paquete (el runtime es ROCm/hrx-system).
- Cabe en GPU de consumo: no hay datos; el diseno apunta a APUs con memoria unificada, no a GPU discretas de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y compilacion manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Aviso de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado hasta que una release de hrx-loom incluya esa revision.
- Latencia y throughput estimados: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-Coder-14B-Instruct-loom | 14B | 40.960 tokens | Loom (`.loom`, `weights.loom`) | MIT | Paquete de despliegue para AMD Strix Halo; runtime en borrador |
| Qwen/Qwen2.5-Coder-14B-Instruct-GGUF | 14B | no disponible en la informacion | GGUF (Q4_K_M y otras) | MIT | Checkpoint base sin modificar; sirve con llama.cpp y runtimes GGUF |
| llama.cpp (referencia de comparacion) | no aplica | no disponible | GGUF | MIT | Runtime de referencia usado por las puertas de correccion del paquete Loom |

La comparativa se limita al checkpoint base y al runtime de referencia porque la informacion proporcionada no incluye otros modelos de la misma categoria. El paquete Loom no anade parametros ni cambia el contexto respecto al checkpoint Qwen original; la diferencia esta en el formato de ejecucion y en el soporte de hardware.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e` con backports de runtime; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos.
- Sin evidencia de correccion: todas las puertas (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, `agent`, etc.) figuran como "not yet re-measured" en Strix Halo; no hay pruebas registradas de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp para este paquete.
- Tool calling y muestreo sin determinar: la tarjeta marca ambas casillas como "not determined"; no se debe asumir su funcionamiento en produccion sin validacion previa.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con varios usuarios.
- Salida maxima de 4.096 tokens por respuesta, inferior al contexto de 40.960 tokens.
- Sin modo de razonamiento, sin decodificacion especulativa y sin entrada multimodal.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos del modelo base: no hay datos especificos en la informacion proporcionada; son los propios de Qwen2.5-Coder-14B-Instruct.
- Licencia MIT: permite uso comercial, pero el aviso de runtime en borrador y la ausencia de mediciones desaconsejan su uso en produccion sin validacion.
- Dependencia de hardware AMD gfx1151: no hay confirmacion de funcionamiento en otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-14B-Instruct-loom
- Checkpoint base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
