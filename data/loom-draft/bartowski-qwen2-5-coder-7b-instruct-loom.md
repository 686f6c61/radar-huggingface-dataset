# loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen2.5-Coder-7B-Instruct-GGUF` en su cuantizacion `Q4_K_M`. El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer denso de 7.600 millones de parametros especializado en generacion de codigo, desarrollado por el equipo Qwen de Alibaba y redistribuido en GGUF por bartowski. El paquete lo publica el usuario `loom-draft` y esta pensado para ejecutarse sobre AMD Loom, el stack de inferencia de ROCm/hrx-system orientado a GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

La relevancia de esta publicacion no esta en el modelo en si, sino en el formato de empaquetado: Loom compila los programas de kernel a partir del GGUF mediante la herramienta `loom-port`, sin intervencion de un LLM en el bucle, y expone una API compatible con OpenAI. Es un paquete marcado explicitamente como "draft runtime": requiere una revision concreta de `loom-port` (`40c6eb6cf9`) y no funciona con la version publicada de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`.

El contexto declarado es de 32.768 tokens por peticion, con 1 peticion concurrente y un maximo de 4.096 tokens de salida segun el preset. No hay mediciones de rendimiento ni evidencia de gates de correctitud registradas todavia para Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder-7B-Instruct); empaquetado como programas Loom generados desde GGUF |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf`), empaquetado en `weights.loom` y programas `program/*.loom` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de la familia Qwen2.5-Coder. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esa informacion corresponde a la model card original de Qwen y no se ha incluido en la informacion proporcionada.

La innovacion tecnica de este paquete es el propio pipeline de Loom: `loom-port` (commit `40c6eb6cf9`) traduce el checkpoint GGUF a programas `.loom` y un `weights.loom`, compilados contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime propios. El paquete incluye `llm_config.json` con la configuracion desde la que se generaron los programas, `tokenizer.json`, `model.json` con ficheros fuente fijados por sha256, e `info.json` con las mediciones y versiones. El servidor expone `/v1/chat/completions` en estilo OpenAI. No se emplean decodificacion especulativa, modo de razonamiento ni entradas de imagen o audio: la propia tarjeta los marca como "not applicable".

## Capacidades

- Generacion de texto y codigo en el modelo base Qwen2.5-Coder-7B-Instruct.
- API HTTP compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 32.768 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; el gate `sampling` no tiene ejecucion registrada.
- Razonamiento o modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen y audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado y generacion de codigo en IDE local: el paquete sirve un endpoint compatible con OpenAI en `127.0.0.1:8080`, de modo que un plugin de editor puede apuntar a esa URL y obtener sugerencias de codigo sin salir de la maquina, aprovechando el modelo Qwen2.5-Coder-7B-Instruct cuantizado en Q4_K_M.
- Asistente de refactorizacion sobre ficheros completos: con 32.768 tokens de contexto por peticion se pueden enviar varios ficheros fuente junto con la instruccion de refactor, algo habitual en tareas de reescritura de modulos de tamano medio.
- Evaluacion de inferencia en GPUs AMD: el paquete esta construido especificamente para ROCm/hrx-system y Strix Halo (gfx1151), por lo que es util para medir latencia y correccion de Loom frente a llama.cpp en hardware AMD.
- Desarrollo de kernels y backends de inferencia: al incluir `program/*.loom`, `llm_config.json` e `info.json`, sirve como caso de prueba reproducible para quien trabaja en `loom-port` o en el runtime de hrx-system.
- Prototipado de agentes de codigo en local: aunque el tool calling figura como "not determined", el endpoint OpenAI permite conectar frameworks de agentes y validar el comportamiento antes de decidir si el paquete es apto para produccion.
- Banco de pruebas de correctitud: la tarjeta define gates (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) que permiten comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" de la tarjeta indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todos los gates de correctitud aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia del checkpoint Q4_K_M de un modelo de 7.600 millones de parametros, el peso en disco ronda los 4-5 GB, pero la tarjeta no publica cifra de VRAM ni de memoria unificada reservada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el runtime se selecciona con `--device=amdgpu://`.
- Compatibilidad con GPU consumer: no disponible. El paquete esta generado contra ROCm/hrx-system y no declara soporte para GPUs NVIDIA ni para otras arquitecturas AMD.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`), o Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom`). La tarjeta advierte de que hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia y hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion: `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecer de forma elastica; `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU, y es el ajuste usado en las mediciones de rendimiento de la tarjeta.
- Latencia y throughput: no disponibles; no hay mediciones registradas para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom | 7,6 B | 32.768 | Loom (`.loom` + `weights.loom`) | MIT | Paquete draft para AMD Loom; sin mediciones registradas |
| bartowski/Qwen2.5-Coder-7B-Instruct-GGUF | 7,6 B | no disponible en esta ficha | GGUF (Q4_K_M y otras) | MIT | Checkpoint de origen, ejecutable con llama.cpp y derivados |
| Qwen2.5-Coder-7B-Instruct (original) | 7,6 B | no disponible en esta ficha | safetensors | MIT | Modelo base de Alibaba; referencia para comparar cuantizaciones |

La comparativa se limita a variantes del mismo modelo: la informacion proporcionada no incluye datos de rendimiento ni de contexto de los modelos alternativos, por lo que no es posible establecer diferencias cuantitativas de calidad.

## Limitaciones y advertencias

- Estado draft: la tarjeta indica que los programas provienen de `loom-port` `40c6eb6cf9` con backports de runtime y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario recompilar `loom-serve` desde ese commit.
- Ausencia total de evidencia de correctitud: los gates `kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits` y `decision` figuran como "not yet re-measured" en Strix Halo. No hay evidencia registrada de que la salida coincida con la de llama.cpp.
- Tool calling y muestreo sin determinar: ambos aparecen como "not determined"; no se debe asumir que funcionen en produccion sin validarlos.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta despliegues con varios usuarios concurrentes.
- Rendimiento sin medir: no hay cifras de latencia ni de throughput frente a llama.cpp para este paquete.
- Hardware restringido: el paquete esta orientado a AMD Loom y Strix Halo (gfx1151); no declara soporte para otras GPUs ni para CPU.
- Sesgos y alucinaciones: no hay informacion especifica en la documentacion proporcionada; son los riesgos habituales de un modelo de lenguaje de 7,6 B cuantizado a Q4_K_M, donde la cuantizacion puede degradar ligeramente la precision numerica.
- Idiomas: no disponibles en la informacion proporcionada; no se puede confirmar el soporte multilingue del modelo base a partir de esta ficha.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes de runtime con sus propias condiciones (ROCm/hrx-system, hrx-loom) que conviene revisar antes de desplegar.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-GGUF
- Repositorio de loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a Loom (la marca de ropa francesa), entidades sin relacion con el runtime AMD Loom descrito en esta ficha, por lo que no se han incluido como enlaces relevantes.
