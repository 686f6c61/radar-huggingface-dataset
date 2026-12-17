# loom-draft/OBLITERATUS-Qwen4-35B-A3B-OBLITERATED-loom

## Resumen

OBLITERATUS-Qwen4-35B-A3B-OBLITERATED-loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por la herramienta loom-port a partir del checkpoint GGUF `Qwen4-35B-A3B-OBLITERATED-Q4_K_M.gguf` del modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED. No es un modelo entrenado desde cero, sino una adaptacion de ejecucion: traduce el grafo y los pesos del GGUF original a programas Loom ejecutables sobre GPUs AMD mediante el runtime ROCm/hrx-system.

El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con arquitectura MoE (35B-A3B indica 3.000 millones de parametros activos por token), cuantizado en Q4_K_M y orientado a ejecucion en hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). La relevancia de este paquete es que permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) a traves de loom-serve o Lemonade, sin depender de llama.cpp.

El paquete se publica como borrador (draft runtime): los programas se generaron contra una revision concreta de hrx-system y no son servibles por las versiones publicadas de hrx-loom 0.3.0 ni por Lemonade sin recompilar loom-serve desde el mismo commit de loom-port. No hay mediciones de rendimiento ni evidencias de correctitud registradas todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4; detalles de capas no disponibles) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, notacion A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `weights.loom` + `tokenizer.json` + `llm_config.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | Loom (hrx-loom / loom-serve), API OpenAI-style |
| Hardware objetivo | AMD Strix Halo (gfx1151), dispositivo `amdgpu://` |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. El checkpoint utilizado es la variante "OBLITERATED" publicada por OBLITERATUS, cuantizada en Q4_K_M. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; tampoco sobre innovaciones tecnicas del modelo base.

El paquete Loom en si no modifica los pesos: loom-port genera programas `.loom` a partir del GGUF y de `llm_config.json`, que el runtime hrx-loom ejecuta sobre `amdgpu://` con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La generacion se hizo sin LLM en el bucle, solo con la herramienta loom-port en el commit `c78994a957`, compilada contra ROCm/hrx-system `4804a0259e`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta en el preset actual.
- Concurrencia limitada a una peticion simultanea.
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Capacidades multilingues: no disponibles; no se declaran idiomas soportados.

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el paquete permite servir un modelo MoE de 35B cuantizado en Q4_K_M en un Ryzen AI Max+ 395 con API OpenAI-style, util para prototipos de chat privado en local con hasta 40.960 tokens de contexto.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir o extraer informacion de informes extensos en una sola peticion, siempre que la respuesta quepa en los 4.096 tokens de salida.
- Sustitucion de llama.cpp en pipelines existentes: al exponer `/v1/chat/completions`, cualquier cliente compatible con OpenAI puede apuntar a `127.0.0.1:8080` sin cambios de codigo, lo que facilita evaluar el runtime Loom frente a llama.cpp.
- Evaluacion de runtime y kernels AMD: los gates de correctitud (kernel_tests, golden, compare, kl, sampling, logits) estan disenados para comparar Loom contra llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de la pila ROCm/hrx-system.
- Despliegue con Lemonade: el paquete se puede traer con `lemonade pull` una vez que el runtime publicado incluya la revision necesaria, integrandolo en el flujo de gestion de modelos de Lemonade.
- Prototipado de agentes multi-turno: aunque el gate `agent` no tiene mediciones registradas, el paquete incluye soporte de historial de conversacion y renderizado de prompt, base para experimentar con bucles de tool calling cuando se valide su comportamiento.
- Experimentacion con cuantizacion Q4_K_M en MoE: permite medir calidad y latencia de un MoE 35B-A3B en 4 bits sobre GPU integrada AMD, un escenario poco cubierto por las herramientas habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured" y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco hay comparativa numerica frente a llama.cpp en esta publicacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un MoE de 35B en Q4_K_M ocupa del orden de 20 GB de pesos, pero la model card no publica la cifra exacta ni el consumo del pool de memoria de Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), dispositivo `amdgpu://`.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para el backend AMD Loom y no se menciona soporte CUDA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit de loom-port `c78994a957`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete desde Hugging Face.
- Requisito critico: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit indicado.
- Latencia y throughput: no disponibles; no se han registrado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| OBLITERATUS-Qwen4-35B-A3B-OBLITERATED-loom | 35B totales / 3B activos (MoE) | 40.960 tokens (preset Loom) | MIT | Loom (`.loom`, `model.json`) | Borrador, sin mediciones |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (GGUF Q4_K_M) | 35B totales / 3B activos (MoE) | no disponible en la informacion | MIT (segun este paquete) | GGUF, ejecutable con llama.cpp | Checkpoint de origen |
| Qwen4-35B-A3B (modelo base Qwen) | 35B totales / 3B activos (MoE) | no disponible en la informacion | no disponible en la informacion | safetensors / GGUF | No verificado en la informacion |

La comparativa se limita al linaje directo del paquete; no hay datos de benchmarks ni de contexto del modelo base Qwen4-35B-A3B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision concreta de hrx-system y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar loom-serve desde el commit de loom-port `c78994a957`.
- Sin evidencias de correctitud: todos los gates de la model card aparecen como "not yet re-measured"; no hay garantia documentada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no se han publicado latencias ni throughput en Strix Halo.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con trafico paralelo.
- Salida maxima de 4.096 tokens por respuesta, insuficiente para tareas que requieran respuestas muy largas.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga; no se puede usar como modelo multimodal en este paquete.
- Tool calling, razonamiento y muestreo sin determinar: no se recomienda asumir soporte de agentes o function calling en produccion sin validacion previa.
- Idiomas soportados no disponibles; no se declara cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica del modelo OBLITERATED ni del Qwen4 base en la documentacion proporcionada; aplican los riesgos habituales de un LLM cuantizado en 4 bits.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base Qwen4 no se detalla en la informacion; conviene verificar la licencia del checkpoint de origen antes de uso comercial.
- Dependencia de hardware AMD: el paquete esta generado para `amdgpu://` (Strix Halo); no se documenta soporte para otras GPU.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/OBLITERATUS-Qwen4-35B-A3B-OBLITERATED-loom
- Modelo base en Hugging Face: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
