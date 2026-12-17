# loom-draft/Quat3rnion-Qwen4-35B-A3B-abliterated-loom

## Resumen

Quat3rnion-Qwen4-35B-A3B-abliterated-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF`, en su variante cuantizada `Q4_K_M`. El autor del paquete es `loom-draft`, que lo produce con la herramienta `loom-port` (generador automatico, sin LLM en el bucle) contra el runtime ROCm/hrx-system. El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE (35B-A3B, es decir, unos 3B de parametros activos por token) en una version "abliterated", es decir, con las direcciones de rechazo suprimidas mediante edicion de pesos.

La relevancia de este paquete es de infraestructura mas que de modelado: demuestra la compilacion del grafo de inferencia de un GGUF a programas nativos Loom para GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con un contexto de 40.960 tokens por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida.

Es importante senalar que se trata de un borrador de runtime: los programas se generaron con el commit `c78994a957` de `loom-port` y requieren compilar `loom-serve` desde ese mismo commit, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos. No hay mediciones de rendimiento ni evidencias de correctitud registradas para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del nombre 35B-A3B; no detallada en la informacion disponible) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | ~3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: el nombre indica un Qwen4 de 35B de parametros totales con 3B activos (MoE), pero no se detallan numero de capas, dimensiones, numero de expertos ni funcion de enrutamiento. Tampoco hay datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni de la tecnica de "abliteration" aplicada, mas alla de que el checkpoint de origen se etiqueta como `abliterated`.

Lo que si documenta la tarjeta es la arquitectura de despliegue: `loom-port` compila el grafo de inferencia del GGUF a programas `.loom` nativos, con `weights.loom` como contenedor de pesos, `tokenizer.json` y `llm_config.json` como configuracion derivada. El runtime es `hrx-loom` sobre ROCm, con opciones de espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). La decodificacion especulativa figura como "no aplicable" en este paquete.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos en una sola pasada.
- Salida limitada a 4.096 tokens por peticion segun el preset.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo de origen si la soporta.
- Entrada/salida de audio: no aplicable.
- Multilingue: no disponible (los idiomas del modelo base no se listan).
- Capacidad de agentes multi-turno con tool calling: existe una puerta de correctitud (`agent`) definida, pero sin ejecucion registrada para este paquete.

## Casos de uso

- Evaluacion de la pila Loom sobre Strix Halo: el paquete sirve para probar la compilacion de un GGUF MoE de 35B a programas nativos en gfx1151 y comparar su comportamiento frente a llama.cpp una vez se midan las puertas de correctitud.
- Prototipado de chat local en APU AMD: con 40.960 tokens de contexto y API OpenAI, se puede montar un endpoint local para pruebas de conversacion multi-turno en una maquina con Ryzen AI Max+ 395.
- Procesamiento de documentos largos en local: el contexto de 40k tokens permite resumir o extraer informacion de contratos, informes o articulos en una unica peticion, siempre que la salida quepa en 4.096 tokens.
- Pruebas de modelos "abliterated": util para investigadores que quieran evaluar el efecto de la supresion de rechazos en un MoE de 35B sin depender de infraestructura CUDA.
- Banco de pruebas de correctitud de runtime: las puertas `golden`, `compare`, `kl`, `sampling` y `logits` de loom-benchmark estan disenadas para validar la fidelidad numerica frente a llama.cpp; este paquete es un candidato para ejecutarlas.
- Integracion en pipelines de desarrollo con Lemonade: una vez que `hrx-loom` publique una version con el commit requerido, el paquete se puede instalar con `lemonade pull` y consumir desde aplicaciones cliente mediante HTTP.
- Comparacion de cuantizacion Q4_K_M en hardware AMD: permite medir el impacto de Q4_K_M en calidad y velocidad sobre un MoE de 35B en un APU con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria: no disponible como cifra medida. Un MoE de 35B en Q4_K_M ocupa del orden de 20 GB de pesos, pero la informacion proporcionada no confirma el consumo real en Strix Halo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo referenciado en la tarjeta.
- GPU consumer: no hay datos para RTX 4090, A100, H100 ni otras; el paquete esta orientado a ROCm/AMD.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con Bazel) o Lemonade una vez disponible la version de `hrx-loom` compatible. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295` para espera activa de finalizacion en GPU y `--pool_backing=fixed` para reservar el pool de memoria de antemano.
- Latencia y throughput: no disponibles; no hay mediciones registradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| Quat3rnion-Qwen4-35B-A3B-abliterated-loom | 35B totales, ~3B activos | 40.960 tokens | MIT | Loom (`.loom`) sobre ROCm | Borrador de runtime, sin mediciones |
| Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF | 35B totales, ~3B activos | no disponible | MIT (heredada) | GGUF | Checkpoint de origen |
| Qwen4-35B-A3B (no abliterated) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | No referenciado en la informacion |

La comparativa se limita al checkpoint de origen y a la variante no abliterated del mismo modelo; no hay datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Borrador de runtime: los programas requieren `loom-serve` compilado desde el commit `c78994a957` de `loom-port`; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencias de correctitud: ninguna puerta de loom-benchmark tiene ejecucion registrada para este paquete, por lo que no hay garantia de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no se han vuelto a medir los resultados en Strix Halo.
- Modelo "abliterated": la supresion de direcciones de rechazo puede aumentar la probabilidad de respuestas no filtradas o inapropiadas; requiere controles adicionales en produccion.
- Riesgo de alucinacion: no evaluado; no hay datos de benchmarks que permitan estimarlo.
- Concurrencia limitada a 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Limite de salida de 4.096 tokens: restringe tareas de generacion larga (codigo extenso, articulos completos) en una sola peticion.
- Sin soporte de imagen en Loom: aunque el modelo de origen es multimodal, este paquete no acepta imagenes.
- Tool calling y modo thinking sin determinar: no se recomienda su uso en flujos de agentes hasta que se registren las puertas `agent` y `agent_think_off`.
- Idiomas no disponibles: no se puede confirmar el soporte multilingue del modelo base.
- Licencia MIT: permisiva para uso comercial, pero heredada del checkpoint de origen; conviene verificar las condiciones del modelo base Qwen4.
- Cero descargas y cero likes en el momento de la consulta: paquete sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Quat3rnion-Qwen4-35B-A3B-abliterated-loom
- Checkpoint de origen: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF
- Repositorio loom-port (commit referenciado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
