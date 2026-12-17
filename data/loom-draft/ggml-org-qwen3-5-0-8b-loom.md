# loom-draft/ggml-org-Qwen3.5-0.8B-loom

## Resumen

`loom-draft/ggml-org-Qwen3.5-0.8B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF no modificado `ggml-org/Qwen3.5-0.8B-GGUF`, en concreto de la cuantizacion `Qwen3.5-0.8B-Q8_0.gguf`. No es un modelo entrenado desde cero ni un fine-tune: es una reempaquetado del modelo base Qwen3.5-0.8B para ejecutarse sobre el runtime Loom de ROCm/hrx-system, orientado a aceleradores AMD (etiqueta `strix-halo`, gfx1151).

El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle. Su relevancia es de infraestructura mas que de modelado: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade, con un contexto de 40.960 tokens por peticion y 4.096 tokens maximos de salida.

Se trata de una publicacion en estado de borrador ("Draft runtime"): las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, y las mediciones de rendimiento y las puertas de correccion sobre Strix Halo no se han vuelto a medir. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-0.8B; el paquete Loom no detalla la arquitectura interna) |
| Parametros totales | 0,8B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3.5-0.8B-Q8_0.gguf`) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador | loom-port `c78994a957`, contra ROCm/hrx-system `4804a0259e` |
| Checkpoint fuente | `ggml-org/Qwen3.5-0.8B-GGUF` @ `1c0b529` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: la tarjeta del paquete Loom no describe capas, atencion, tipo de transformer ni datos de entrenamiento. Lo unico verificable es que el checkpoint de origen es un GGUF cuantizado en Q8_0 de un modelo de 0,8B de parametros denominado Qwen3.5-0.8B, y que el paquete no modifica los pesos: se limita a generar programas Loom a partir de ellos.

La innovacion tecnica del paquete es el propio formato Loom: programas `.loom` generados automaticamente por `loom-port` que implementan el grafo de inferencia para el runtime hrx-system sobre ROCm, con soporte de lectura de logits en host (`llm.logits`), decodificacion especulativa marcada como "not applicable" y razonamiento con esfuerzo ("reasoning effort") tambien como "not applicable". El paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) definidas en `loom-benchmark`, pero ninguna tiene medicion registrada sobre Strix Halo en esta publicacion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): estado "not determined".
- Concurrencia: 1 peticion concurrente.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el modelo se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite integrarlo en clientes de chat existentes sin adaptar el codigo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto se pueden resumir o extraer informacion de contratos, informes o expedientes que no caben en ventanas de 4k-8k, manteniendo los datos en el equipo.
- Prototipado de aplicaciones de IA en entornos ROCm: al ser un paquete de 0,8B en Q8_0, sirve para validar pipelines de inferencia, mediciones de latencia y flujos de la API antes de escalar a modelos mayores.
- Evaluacion comparativa de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) estan disenadas para comparar Loom contra llama.cpp token a token sobre el mismo GGUF, por lo que el paquete es util como banco de pruebas de fidelidad numerica.
- Generacion de texto en entornos con memoria limitada: un modelo de 0,8B cuantizado en Q8_0 ocupa del orden de 0,8-1 GB de pesos, lo que deja margen en GPUs integradas o con memoria compartida.
- Base para experimentos de fine-tuning o destilacion: al ser un checkpoint pequeno con licencia MIT, puede usarse como punto de partida o como modelo de referencia en experimentos academicos.
- Servicio de chat de baja concurrencia: con 1 peticion concurrente, encaja en escenarios de uso personal o de equipo pequeno donde no se requiere escalado horizontal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que ninguna de las puertas de correccion tiene medicion registrada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares para el modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamano del checkpoint (0,8B en Q8_0) se puede estimar del orden de 0,8-1 GB para los pesos, mas la memoria del pool de ejecucion; la tarjeta no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la etiqueta `strix-halo` y la seccion de rendimiento de la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a ROCm/hrx-system y no se mencionan GPUs NVIDIA ni consumer AMD distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/ggml-org-Qwen3.5-0.8B-loom`) y `loom-fetch` para descargar el paquete. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel.
- Ajustes de ejecucion recomendados por la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria al inicio).
- Latencia y throughput: no disponibles; la tarjeta indica que las mediciones sobre Strix Halo aun no se han repetido.

## Comparativa con modelos similares

No hay datos de rendimiento publicados para este paquete, por lo que la comparativa se limita a caracteristicas verificables.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Qwen3.5-0.8B-loom` | 0,8B | 40.960 tokens | Loom (`.loom`) desde GGUF Q8_0 | MIT | Paquete de borrador para ROCm/Strix Halo; sin mediciones registradas |
| `ggml-org/Qwen3.5-0.8B-GGUF` | 0,8B | no disponible | GGUF | MIT (segun el paquete derivado) | Checkpoint de origen, ejecutable con llama.cpp |
| Modelos de 0,8B-1B de la familia Qwen | 0,8B-1B | no disponible | GGUF, safetensors | MIT | Alternativas de la misma categoria; datos no disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este paquete con llama.cpp ni con otros runtimes.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene medicion registrada sobre Strix Halo.
- Sin mediciones de rendimiento: la comparativa frente a llama.cpp en Strix Halo esta pendiente de repetir.
- Tool calling y modo thinking sin determinar: la tarjeta marca ambos como "not determined", por lo que no se recomienda su uso en produccion para flujos de agentes o function calling sin validacion previa.
- Sin soporte de imagen: Loom no soporta entrada de imagen, aunque el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion: no apto para servicios con trafico concurrente sin escalado adicional.
- Salida maxima de 4.096 tokens: puede ser insuficiente para tareas de generacion larga.
- Riesgo de alucinacion: no hay evaluaciones publicadas para este checkpoint; un modelo de 0,8B tiene capacidad limitada de razonamiento y verificacion factual.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del checkpoint base, que no se detallan en la informacion proporcionada.
- Dependencia de hardware: orientado a ROCm y Strix Halo; no se documenta soporte para otras GPUs.
- Repositorio sin descargas ni likes: no hay evidencia de uso en comunidad ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3.5-0.8B-loom
- Checkpoint base: https://huggingface.co/ggml-org/Qwen3.5-0.8B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
