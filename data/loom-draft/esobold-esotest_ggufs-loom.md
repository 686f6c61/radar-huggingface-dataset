# loom-draft/Esobold-EsoTest_GGUFs-loom

## Resumen

Esobold-EsoTest_GGUFs-loom es un paquete de despliegue para la plataforma AMD Loom, generado a partir del checkpoint GGUF sin modificar `Esobold/EsoTest_GGUFs` (concretamente el fichero `Gpb.Q4_K_M.gguf`) mediante la herramienta `loom-port`. No se trata de un modelo nuevo ni de un fine-tuning: es una conversión del checkpoint original a programas `.loom` y una tarjeta `model.json` que permiten ejecutarlo sobre GPUs AMD con el runtime `hrx-loom`, orientado a hardware Strix Halo (gfx1151, Ryzen AI Max+ 395).

El paquete esta publicado por el usuario `loom-draft` con licencia MIT y se distribuye como un borrador de runtime: los programas se generaron con un commit concreto de `loom-port` (`c78994a957`) contra `ROCm/hrx-system` (`4804a0259e`), y la version publicada de `hrx-loom` 0.3.0 junto con Lemonade todavia no puede servirlos sin compilar `loom-serve` desde ese mismo commit. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia es fundamentalmente de infraestructura: muestra el estado temprano del ecosistema Loom para ejecutar GGUF en GPUs AMD integradas de gran capacidad de memoria, con una API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y una unica peticion concurrente. Los datos del modelo subyacente (arquitectura, parametros, idiomas) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (fichero `Gpb.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `weights.loom` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo subyacente (`Esobold/EsoTest_GGUFs`): ni tipo de transformer, ni numero de capas, ni dimensiones, ni datos de entrenamiento, ni si hubo RLHF o DPO. Todo lo que describe esta ficha corresponde al envoltorio de ejecucion, no al modelo en si.

El envoltorio Loom consiste en programas `.loom` generados automaticamente por `loom-port` (sin LLM en el bucle) a partir del GGUF, acompanados de `tokenizer.json`, `llm_config.json`, `model.json` con fichero de bloqueo `model.json.lock` (verificacion sha256 en `loom-fetch`), `info.json` con mediciones y evidencia de gates, y `REPORT.md` con el detalle de las mediciones. El runtime expone una API estilo OpenAI y soporta opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se documentan innovaciones como decodificacion especulativa: la tabla de caracteristicas la marca como "no aplicable".

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y limite de salida de 4.096 tokens (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el esfuerzo de razonamiento se marca como "no aplicable".
- Entrada de imagen: estado "no determinado".
- Entrada y salida de audio: estado "no determinado".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de la pila Loom en Strix Halo: el paquete sirve para probar el runtime `hrx-loom` sobre un Ryzen AI Max+ 395 (gfx1151), compilando `loom-serve` desde el commit indicado y lanzando peticiones de chat contra el endpoint local. Es el caso de uso principal dado el caracter de borrador del paquete.
- Integracion con Lemonade: una vez que una version de `hrx-loom` incluya la revision necesaria, el flujo `lemonade pull loom-draft/Esobold-EsoTest_GGUFs-loom` permite desplegar el modelo como servidor local sin gestionar manualmente los ficheros `.loom`.
- Pruebas de regresion de kernels y correctitud: los gates (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) permiten comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF, util para validar nuevas versiones del runtime.
- Prototipado de asistentes conversacionales locales: con 40.960 tokens de contexto y una API compatible con OpenAI, se puede conectar un cliente estandar (por ejemplo, un script con `curl` o un SDK de OpenAI apuntando a `127.0.0.1:8080`) para experimentar con chat multi-turno en hardware AMD integrado.
- Benchmarking de rendimiento frente a llama.cpp: el paquete incluye el marco de medicion en `REPORT.md`, pensado para comparar throughput y latencia en Strix Halo, aunque las cifras de esta publicacion aun no se han vuelto a medir.
- Validacion de cuantizacion Q4_K_M en GPU AMD: permite comprobar el comportamiento de un GGUF cuantizado a 4 bits en el backend Loom, incluyendo la fidelidad de las probabilidades de siguiente token frente a una ejecucion f32 de referencia (gate `kl`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete "no se han vuelto a medir" en Strix Halo (gfx1151), y todos los gates de correctitud aparecen como "not yet re-measured". Tampoco hay datos de latencia ni throughput.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete esta etiquetado con `strix-halo` y el runtime usa `--device=amdgpu://`.
- VRAM estimada: no disponible (no se indican parametros del modelo ni tamano del GGUF).
- GPU recomendadas: no disponible; el unico hardware mencionado es Strix Halo.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade (`lemonade pull`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos del modelo subyacente ni de alternativas comparables; el paquete es un artefacto de despliegue especifico de Loom y no hay cifras que permitan compararlo con otros modelos.

## Limitaciones y advertencias

- Es un borrador de runtime: los programas se generaron contra un commit concreto de `loom-port` y `hrx-system`, y `hrx-loom` 0.3.0 publicado junto con Lemonade no puede servirlos; es necesario compilar `loom-serve` desde ese commit.
- Correctitud sin verificar: todos los gates de la tabla de correctitud aparecen como "not yet re-measured", por lo que no hay evidencia registrada de que la salida coincida con la de llama.cpp.
- Rendimiento sin medir: no hay mediciones de rendimiento para este paquete en Strix Halo.
- Concurrencia de 1 peticion: no es adecuado para cargas con multiples usuarios simultaneos.
- Limite de salida de 4.096 tokens por peticion.
- Capacidades inciertas: tool calling, razonamiento, vision, audio y muestreo figuran como "no determinado".
- Idiomas soportados: no disponibles.
- Licencia MIT: permite uso comercial, pero el modelo base `Esobold/EsoTest_GGUFs` es un checkpoint de origen no documentado en esta ficha; conviene verificar su procedencia y condiciones antes de usarlo en produccion.
- El paquete no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- Dependencia de hardware concreto: el flujo documentado apunta a AMD Strix Halo; no hay informacion sobre otros backends.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Esobold-EsoTest_GGUFs-loom
- Modelo base: https://huggingface.co/Esobold/EsoTest_GGUFs
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
