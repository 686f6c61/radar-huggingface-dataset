# loom-draft/mradermacher-Qwen3-VL-8B-Instruct-Heretic-loom

## Resumen

`loom-draft/mradermacher-Qwen3-VL-8B-Instruct-Heretic-loom` es un paquete Loom (ficheros `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF Q4_K_M de `mradermacher/Qwen3-VL-8B-Instruct-Heretic-GGUF`, una variante "Heretic" del modelo Qwen3-VL-8B-Instruct de 8.000 millones de parametros. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `85a695125d`) a partir del GGUF sin modificar, sin bucle de LLM en el proceso.

Su proposito no es ofrecer pesos nuevos, sino un runtime de inferencia especifico para GPU AMD (gfx1151, "Strix Halo") basado en ROCm/hrx-system, con una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque explora la ejecucion de modelos Qwen3-VL sobre hardware AMD integrado con un stack propio distinto de llama.cpp, aunque en el momento de la publicacion se trata de un runtime en borrador: la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.

El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB en el momento de la consulta. No hay informacion sobre benchmarks ni mediciones de rendimiento re-medidas para Strix Halo en la tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL); en este paquete solo se expone la parte de texto mediante Loom |
| Parametros totales | 8.000 millones (8B, segun el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`weights.loom`, `program/*.loom`, `model.json`, `tokenizer.json`, `llm_config.json`) generado desde GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-8B-Instruct, un transformer multimodal de 8.000 millones de parametros de la familia Qwen3-VL, en su variante Instruct. Sobre el se aplica el ajuste "Heretic" de `mradermacher`, cuyo proceso concreto de entrenamiento o modificacion no se detalla en la informacion disponible. El checkpoint se distribuye en GGUF con cuantizacion Q4_K_M.

El paquete Loom no modifica los pesos: `loom-port` genera programas `.loom` a partir del GGUF y del `llm_config.json` para ejecutarlos en GPU AMD mediante ROCm/hrx-system. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas del checkpoint original mas alla de lo que implica el nombre Qwen3-VL (soporte de vision en el modelo de origen, no expuesto por Loom).

## Capacidades

- Generacion de texto en chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta.
- Razonamiento / thinking: no aplicable segun la tarjeta.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo de origen (Qwen3-VL) si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de inferencia en GPU AMD Strix Halo: el paquete permite servir un modelo Qwen3-VL de 8B en hardware AMD integrado (gfx1151) con `loom-serve` o Lemonade, util para evaluar el stack Loom frente a llama.cpp en ese hardware.
- Experimentacion con runtimes alternativos: sirve para comparar la fidelidad numerica de Loom (gates `kl`, `golden`, `compare`) con la referencia de llama.cpp sobre el mismo GGUF, aunque las mediciones aun no estan re-hechas.
- Chat de texto en local con contexto medio: con 40.960 tokens por peticion y 4.096 de salida, admite conversaciones multi-turno o analisis de documentos de hasta ~32k tokens en entornos de un solo usuario.
- Evaluacion de cuantizacion Q4_K_M en produccion ligera: permite medir el equilibrio entre calidad y memoria de un GGUF Q4_K_M de 8B en un equipo de escritorio con GPU AMD.
- Base para pipelines de generacion de texto con API OpenAI-like: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede conectar a clientes existentes que esperen ese formato.
- Investigacion sobre ajustes "Heretic": util para estudiar el comportamiento de la variante Heretic de mradermacher respecto al Qwen3-VL-8B-Instruct original en tareas de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un GGUF Q4_K_M de 8B, el peso de los pesos ronda los 5 GB, pero la tarjeta no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- Compatibilidad con GPU consumer NVIDIA: no disponible (el paquete es especifico de Loom sobre AMD).
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port) o Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3-VL-8B-Instruct-Heretic-loom`).
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han re-hecho.
- Nota de ejecucion: la tarjeta recomienda `completion_spin_ns=4294967295` para espera activa de finalizacion en GPU y `--pool_backing=fixed` para reservar el pool de memoria de antemano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/mradermacher-Qwen3-VL-8B-Instruct-Heretic-loom | 8B | 40.960 tokens | Paquete Loom (desde GGUF Q4_K_M) | MIT | Runtime AMD Strix Halo, sin vision expuesta |
| mradermacher/Qwen3-VL-8B-Instruct-Heretic-GGUF | 8B | no disponible | GGUF | MIT (segun el paquete) | Checkpoint de origen, ejecutable con llama.cpp |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | safetensors / GGUF | no disponible en esta ficha | Modelo original con vision; referencia de la variante Heretic |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `85a695125d`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todos los gates de correccion estan pendientes de re-medir en Strix Halo; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Sin vision: aunque el modelo de origen Qwen3-VL soporta entrada de imagen, Loom no la implementa en este paquete (`image input: not supported by Loom`).
- Tool calling y muestreo sin determinar: el estado de tool calling y de los parametros de muestreo es "not determined".
- Concurrencia limitada a 1 peticion simultanea, poco adecuado para servidores multiusuario.
- Repositorio sin traccion: 0 descargas, 0 likes y 0.0 GB de tamano en el momento de la consulta.
- Licencia MIT declarada en la tarjeta; no se detallan restricciones adicionales del checkpoint de origen ni del ajuste Heretic.
- Riesgo de alucinacion y sesgos: no disponible; no se han documentado evaluaciones al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3-VL-8B-Instruct-Heretic-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3-VL-8B-Instruct-Heretic-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Resultados de busqueda web: los enlaces encontrados corresponden a Loom (loom.com, loom.fr), la herramienta de grabacion de video, y no al proyecto de inferencia Loom; no son relevantes para este modelo.
