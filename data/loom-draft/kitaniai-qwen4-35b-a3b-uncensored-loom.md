# loom-draft/kitaniai-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/kitaniai-Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `kitaniai/Qwen4-35B-A3B-Uncensored-GGUF`, en su variante `Q4_K_M`. El autor del paquete es `loom-draft`, y el modelo base es un fine-tune sin censura de la familia Qwen4 con arquitectura MoE de 35B parametros totales y 3B activos (segun la nomenclatura A3B del identificador). El paquete se genero con la herramienta `loom-port` (commit `c78994a957`) y esta orientado a ejecucion en GPUs AMD, concretamente Strix Halo (gfx1151).

El problema que resuelve es la portabilidad del checkpoint GGUF a un runtime alternativo a llama.cpp sobre ROCm/hrx-system, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque demuestra la viabilidad de servir modelos MoE de ~35B en hardware APU de AMD con 40.960 tokens de contexto por peticion, aunque el propio autor advierte de que se trata de un runtime en borrador (draft) que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir.

La informacion disponible es muy limitada: la model card no documenta arquitectura detallada, datos de entrenamiento, benchmarks de calidad ni resultados de rendimiento medidos (todas las puertas de correctitud aparecen como "not yet re-measured"). Todo lo que sigue refleja unicamente lo que consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura A3B del identificador; no detallada en la model card) |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |

Otros datos de la tarjeta: concurrencia de 1 peticion simultanea, maximo de 4.096 tokens de salida (preset `max_tokens`), esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Lo unico deducible es que se trata de un modelo de mezcla de expertos (MoE) de 35B parametros totales con 3B activos, segun la nomenclatura `Qwen4-35B-A3B`, y que el checkpoint distribuido es un GGUF cuantizado en `Q4_K_M` de `kitaniai/Qwen4-35B-A3B-Uncensored-GGUF` (revision `4701ec8`). El sufijo "Uncensored" indica un fine-tune orientado a eliminar los filtros de rechazo del modelo original, pero no se documentan el dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica del paquete no reside en el modelo, sino en el runtime: `loom-port` genera programas `.loom` especificos para el checkpoint, con kernels propios que se validan contra implementaciones de referencia y contra llama.cpp mediante puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`). Ninguna de esas puertas tiene mediciones registradas todavia. El paquete usa `--pool_backing=fixed` para reservar de antemano el pool de memoria y `completion_spin_ns=4294967295` para espera activa de finalizacion en GPU.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado "not determined" en la tarjeta (no verificado).
- Razonamiento / modo thinking y esfuerzo de razonamiento: estado "not determined".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta segun la tarjeta.
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Capacidades multilingues: no documentadas.
- Concurrencia: 1 peticion simultanea; maximo 4.096 tokens de salida.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta disenado explicitamente para Ryzen AI Max+ 395 (gfx1151), permitiendo servir un MoE de 35B en cuantizacion Q4_K_M sin GPU discreta, con 40.960 tokens de contexto por peticion.
- Procesamiento de documentos largos: con casi 41k tokens de ventana se pueden resumir o analizar contratos, informes tecnicos o expedientes completos en una sola peticion, siempre que el caso no exija mas de 4.096 tokens de salida.
- Asistentes conversacionales sin filtros de rechazo: el fine-tune "Uncensored" esta pensado para escenarios donde las politicas de seguridad del modelo original bloquean respuestas legitimas (investigacion, redaccion creativa, analisis de seguridad), aunque requiere revision de contenido propia.
- Evaluacion de runtimes alternativos: util para investigadores que comparan Loom frente a llama.cpp sobre el mismo GGUF, usando las puertas de correctitud (`golden`, `compare`, `kl`) como criterio de equivalencia numerica.
- Integracion con clientes OpenAI: al exponer `/v1/chat/completions`, cualquier SDK compatible con OpenAI puede apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Entorno de desarrollo con Lemonade: el paquete se puede traer con `lemonade pull`, lo que facilita prototipado rapido en equipos con el stack de Lemonade instalado.
- Pruebas de razonamiento y agentes: la tarjeta contempla puertas `agent` y `agent_think_off` para validar bucles de tool calling multi-turno, aunque su estado actual es "not yet re-measured".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correctitud carecen de ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 35B parametros totales en Q4_K_M, el peso del checkpoint ronda el orden de 20 GB, pero la tarjeta no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU.
- GPU consumer: no se documenta compatibilidad con RTX 4090, A100, H100 ni otras; el runtime Loom esta orientado a ROCm/AMD.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade. La version publicada hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Memoria: `--pool_backing=fixed` reserva el pool completo al arrancar; `completion_spin_ns=4294967295` activa espera activa en CPU mientras hay trabajo en GPU.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/kitaniai-Qwen4-35B-A3B-Uncensored-loom | 35B totales / 3B activos | 40.960 tokens | Loom (AMD/ROCm) | MIT | Paquete draft, sin mediciones |
| kitaniai/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | llama.cpp (GGUF) | MIT (heredada) | Checkpoint de origen |
| Modelo Qwen4-35B-A3B original | 35B totales / 3B activos | no disponible | Multiples | no disponible | No referenciado en la informacion |

La comparativa se limita al checkpoint de origen y al modelo base de la familia; no hay datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven el paquete; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correctitud: las doce puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured"; no hay garantia publicada de equivalencia con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Capacidades sin verificar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo figuran como "not determined".
- Vision no soportada: el runtime Loom no admite entrada de imagen aunque el modelo upstream si la tenga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe cargas de servidor.
- Modelo "Uncensored": el fine-tune elimina filtros de rechazo, con el riesgo asociado de generar contenido inapropiado; se recomienda moderacion propia en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no documentados.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo recae en el usuario.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/kitaniai-Qwen4-35B-A3B-Uncensored-loom
- Checkpoint base: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored-GGUF
- Loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
