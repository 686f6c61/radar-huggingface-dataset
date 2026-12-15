# loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom

## Resumen

`dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir de un checkpoint GGUF cuantizado Q4_K_M del modelo base `dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un artefacto de portabilidad que traduce los pesos GGUF ya existentes a un formato ejecutable sobre la pila ROCm/hrx-system, orientado a GPUs AMD integradas tipo Strix Halo (gfx1151).

El interés práctico del paquete reside en la infraestructura, no en el modelo en sí: permite servir un modelo de 27B cuantizado a Q4_K_M mediante una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve` o Lemonade, con 40.960 tokens de contexto por petición y un máximo de 4.096 tokens de salida. La versión publicada es un runtime en borrador: la model card advierte explícitamente de que las release públicas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo y que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.

El paquete tiene 0 descargas y 0 likes en el momento de la consulta, el repositorio ocupa 0,0 GB y no se han vuelto a medir los benchmarks de rendimiento ni las puertas de corrección en Strix Halo. La licencia declarada es MIT, pero la etiqueta `not-for-all-audiences` y el sufijo NSFW del modelo base indican contenido para adultos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen3.8-27B, familia Qwen; detalles de atencion y capas no publicados en esta ficha) |
| Parametros totales | 27B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom distribuye programas `.loom` y `weights.loom` generados desde ese GGUF |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF Q4_K_M; incluye `tokenizer.json`, `llm_config.json`, `model.json` y `model.json.lock` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: solo se sabe que pertenece a la familia Qwen3.8 con 27.000 millones de parametros y que el checkpoint de origen es un GGUF cuantizado en Q4_K_M. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento en el modelo `dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4`.

Lo que si esta documentado es el proceso de generacion del paquete Loom: `loom-port` (commit `40c6eb6cf9`) compila los pesos y la configuracion del GGUF a programas `.loom` ejecutables sobre ROCm/hrx-system (commit `4804a0259e`), sin ningun LLM en el bucle de generacion. El paquete incluye el tokenizador, la configuracion (`llm_config.json`) y un fichero `info.json` con las mediciones y evidencias de versiones. La model card indica que la decodificacion especulativa no aplica a este paquete y que la entrada de imagen no esta soportada por Loom, aunque el modelo upstream si la tenga.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Maximo de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Entrada de imagen: no soportada por Loom, pese a que el modelo upstream la tiene.
- Entrada/salida de audio: no aplica.
- Decodificacion especulativa: no aplica.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete esta disenado para ejecutarse sobre Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, ofreciendo un endpoint compatible con OpenAI que se puede consumir desde cualquier cliente HTTP sin adaptar el codigo.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom` permite desplegar el modelo desde el gestor de modelos de Lemonade, util para entornos de escritorio con GPU AMD.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos largos de hasta 40.960 tokens: analisis, resumen o extraccion de informacion sobre textos extensos en una sola peticion, con un limite de 4.096 tokens de respuesta.
- Prototipado de asistentes conversacionales de tematica adulta (NSFW): el modelo base esta etiquetado como NSFW y `not-for-all-audiences`, por lo que el caso natural es el de chatbots o narrativa interactiva para adultos en entornos controlados.
- Banco de pruebas de portabilidad de pesos GGUF: util para desarrolladores que quieran validar el pipeline `loom-port` -> `loom-fetch` -> `loom-serve` con un checkpoint de 27B cuantizado a Q4_K_M.
- Despliegue en un unico equipo sin GPU dedicada de datacenter: al apoyarse en memoria unificada de Strix Halo, el paquete evita la necesidad de una GPU con VRAM dedicada para un modelo de 27B en Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion figuran como "not yet re-measured", sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de 27B en Q4_K_M ocupa del orden de 16-17 GB de pesos, pero la ficha no publica la cifra exacta ni el overhead del runtime Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card; el paquete esta construido contra ROCm/hrx-system.
- Compatibilidad con GPU consumer: no se documenta soporte para GPUs NVIDIA ni para GPUs AMD discretas; el unico dispositivo referenciado es `amdgpu://` en Strix Halo.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`) o Lemonade. La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavia; hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom | 27B | 40.960 tokens | Loom (`.loom`), runtime hrx-loom / Lemonade | MIT | Publicado en HF; 0 descargas; runtime en borrador |
| dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4 (modelo base) | 27B | No disponible | GGUF Q4_K_M | No disponible en esta ficha | Publicado en HF; es el origen del paquete |
| llama.cpp sobre el mismo GGUF | 27B | Depende de configuracion | GGUF | No aplica (runtime) | Referencia usada por las puertas de correccion de Loom |

No se dispone de datos de rendimiento comparativo entre Loom y llama.cpp para este paquete, ya que las mediciones en Strix Halo no se han vuelto a realizar.

## Limitaciones y advertencias

- Runtime en borrador: la model card advierte de que las release publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo estan marcados como "not determined".
- Sin soporte de vision: aunque el modelo upstream acepta imagenes, Loom no soporta entrada de imagen en este paquete.
- Contenido para adultos: el modelo base lleva el sufijo NSFW y la etiqueta `not-for-all-audiences`; no es apto para audiencias generales y requiere politicas de moderacion si se expone a usuarios.
- Licencia MIT: permite uso comercial segun los terminos de MIT, pero conviene revisar la licencia del modelo base y las condiciones de la pila ROCm/hrx-system antes de produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con trafico concurrente.
- Maximo de 4.096 tokens de salida por respuesta, inferior a la ventana de contexto de 40.960 tokens.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo o tasas de alucinacion para este modelo.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin verificacion.
- Repositorio con 0 descargas y 0 likes: no hay senales de adopcion ni de mantenimiento por parte de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom
- Modelo base: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
