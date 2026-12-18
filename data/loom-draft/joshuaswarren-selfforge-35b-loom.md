# loom-draft/joshuaswarren-SelfForge-35B-loom

## Resumen

SelfForge-35B-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `joshuaswarren/SelfForge-35B` (`SelfForge-35B-gen4-Q4_K_M.gguf`). No es un modelo nuevo: es un port del modelo base al runtime Loom de AMD (ROCm/hrx-system), pensado para ejecutarse sobre hardware AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente, SelfForge-35B, es un modelo de ~35.000 millones de parametros en cuantizacion Q4_K_M. La tarjeta del paquete declara un contexto de 40.960 tokens por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida definido en el preset. Su relevancia es acotada pero concreta: demuestra el flujo de portado automatico de GGUF a Loom y ofrece una via de ejecucion local en GPUs integradas AMD con memoria unificada.

Se trata de un borrador ("draft runtime"): los programas se generaron contra una revision concreta de ROCm/hrx-system y no son servibles con hrx-loom 0.3.0 ni con Lemonade en su version publicada, por lo que requieren compilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SelfForge-35B; el paquete solo aporta programas Loom generados) |
| Parametros totales | ~35B (segun el nombre del modelo base; no confirmado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base SelfForge-35B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, RLHF/DPO). Lo unico documentado es el proceso de portado: `loom-port` (commit `2f95d7bbcc`) genera los programas `.loom` a partir del GGUF `SelfForge-35B-gen4-Q4_K_M.gguf` del repositorio `joshuaswarren/SelfForge-35B` (revision `c3f9d3f`), sin intervencion de un LLM en el bucle. El paquete incluye `tokenizer.json`, `llm_config.json` (configuracion desde la que se generaron los programas), `model.json` con hashes sha256 de los ficheros fuente y `REPORT.md` con la metodologia de medicion.

La innovacion tecnica del paquete es el propio runtime: Loom ejecuta kernels generados especificamente para el modelo sobre ROCm/hrx-system, con opciones como espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). No se documenta decodificacion especulativa (marcada como "no aplicable") ni otras tecnicas de aceleracion.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingue: no disponible.

## Casos de uso

- Ejecucion local en Strix Halo: el paquete esta orientado a equipos con AMD Ryzen AI Max+ 395 (gfx1151) y memoria unificada, donde un modelo de ~35B en Q4_K_M puede residir en RAM/VRAM compartida. Es el escenario principal del port.
- Servidor de chat compatible con OpenAI en local: `loom-serve` expone `/v1/chat/completions`, de modo que clientes y frameworks que hablan el protocolo OpenAI pueden apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Procesamiento de documentos largos: el contexto de 40.960 tokens permite pasar articulos, contratos o ficheros de codigo extensos en una sola peticion, con salidas de hasta 4.096 tokens.
- Evaluacion de la cadena de portado GGUF a Loom: util para desarrolladores que quieran validar `loom-port` y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, etc.) sobre un modelo de 35B antes de portar otros checkpoints.
- Integracion via Lemonade: el flujo `lemonade pull loom-draft/joshuaswarren-SelfForge-35B-loom` esta documentado, aunque la tarjeta advierte de que la version publicada de Lemonade aun no puede servir estos programas.
- Experimentacion con cuantizacion Q4_K_M en hardware AMD: permite medir el equilibrio entre calidad y memoria de un modelo de 35B cuantizado a 4 bits en GPUs integradas, una vez recompilado `loom-serve` con la revision requerida.
- Base para pipelines de inferencia de un solo usuario: con concurrencia 1 y 4.096 tokens de salida, encaja en asistentes personales o herramientas de escritorio mas que en servicios multi-tenant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada. Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la informacion proporcionada. Un modelo de ~35B en Q4_K_M suele requerir del orden de 20-22 GB de memoria, pero este dato no esta confirmado en la tarjeta.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Otras GPU: no documentadas. El runtime es ROCm/hrx-system, por lo que el soporte se orienta a AMD.
- Cabe en GPU consumer: no confirmado; el unico hardware mencionado es Strix Halo.
- Despliegue: `loom-serve` (compilado desde el commit `2f95d7bbcc` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade como cliente (con la advertencia de que la version publicada aun no sirve estos programas). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes de repetir.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos, y las puertas de correccion frente a llama.cpp no tienen resultados registrados. Como referencia estructural, el unico punto de comparacion citado es el propio checkpoint GGUF `joshuaswarren/SelfForge-35B` ejecutado con llama.cpp, pero sin cifras publicadas en esta tarjeta.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra ROCm/hrx-system `4804a0259e` con backports de `loom-port`; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: ninguna puerta de `loom-benchmark` tiene ejecucion registrada; no hay pruebas de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no se puede estimar latencia ni throughput.
- Concurrencia limitada a 1 peticion: no apto para cargas multi-usuario sin escalado externo.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream la tiene.
- Tool calling, razonamiento y muestreo sin determinar: no se debe asumir su funcionamiento en produccion.
- Idiomas soportados no disponibles: no hay garantia documentada de cobertura multilingue.
- Licencia MIT: permisiva para uso comercial, pero el paquete depende de componentes del ecosistema Loom/ROCm cuyas condiciones propias deben revisarse.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un port sin evaluacion de calidad publicada, deben asumirse los del modelo base.
- Repositorio con 0 descargas y 0 likes y tamano de repo 0.0 GB: el paquete es muy reciente y no hay senales de uso ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/joshuaswarren-SelfForge-35B-loom
- Modelo base: https://huggingface.co/joshuaswarren/SelfForge-35B
- Repositorio loom-port (commit del runtime): https://github.com/loom-fun/loom-port/tree/2f95d7bbcc8e5c508c38e3cda603508d387caba8
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
