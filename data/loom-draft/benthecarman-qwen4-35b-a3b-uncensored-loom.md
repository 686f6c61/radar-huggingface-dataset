# loom-draft/benthecarman-Qwen4-35B-A3B-uncensored-loom

## Resumen

`loom-draft/benthecarman-Qwen4-35B-A3B-uncensored-loom` es un paquete de ejecucion Loom (ficheros `.loom` y una tarjeta `model.json`) generado para el checkpoint GGUF `Qwen4-35B-A3B-uncensored-Q4_K_M.gguf`, publicado por el usuario `benthecarman`. No es un modelo entrenado desde cero, sino una portabilidad del checkpoint GGUF original a un runtime alternativo de AMD (Loom, sobre ROCm/hrx-system) pensado para hardware Strix Halo (gfx1151, Ryzen AI Max+ 395).

El modelo subyacente pertenece a la familia Qwen4 en su variante 35B-A3B, es decir, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La etiqueta "uncensored" indica que el checkpoint de origen ha sido modificado para retirar o relajar las capas de rechazo del modelo base. El paquete Loom anade un servidor compatible con la API OpenAI (`/v1/chat/completions`), con una ventana de contexto limitada a 40.960 tokens por peticion y una sola peticion concurrente.

Su relevancia es acotada pero tecnica: demuestra la ejecucion de un modelo MoE de 35B en GPU integrada AMD mediante un runtime especifico (Loom), con generacion de kernels sin intervencion de un LLM en el bucle. El paquete se publica como borrador (`loom-draft`) y sus puertas de correccion no estan re-medidas, por lo que no debe considerarse listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, variante A3B); no se detalla en la informacion disponible |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | ~3B (segun el sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `weights.loom` (paquete Loom) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de la familia Qwen4, con 35B parametros totales y ~3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. El checkpoint de origen esta cuantizado en Q4_K_M, un esquema de cuantizacion de 4 bits con mezcla de tipos que mantiene ciertas capas en mayor precision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas del modelo base. El paquete Loom en si no modifica los pesos: genera kernels y programas `.loom` a partir del GGUF mediante la herramienta `loom-port` (commit `c78994a957`), construida contra ROCm/hrx-system `4804a0259e`. La generacion se realiza sin un LLM en el bucle. El runtime usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Tool calling: estado no determinado ("not determined") en la tarjeta del paquete.
- Razonamiento / modo thinking: estado no determinado.
- Esfuerzo de razonamiento (reasoning effort): estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Concurrencia: 1 peticion concurrente.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de runtimes alternativos en GPU integrada AMD: el paquete permite comparar el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF Q4_K_M en Strix Halo (gfx1151), con las puertas de correccion (`golden`, `compare`, `kl`) como criterio de fidelidad numerica.
- Prototipado de asistentes conversacionales en local: la API compatible con OpenAI permite integrar el modelo en clientes existentes sin cambios de codigo, con 40.960 tokens de contexto para conversaciones largas.
- Pruebas de generacion de codigo en entornos sin GPU dedicada: un MoE de ~3B activos en Q4_K_M puede ejecutarse en memoria unificada de un Ryzen AI Max+ 395, adecuado para validar prompts y flujos antes de escalar a hardware mayor.
- Experimentacion con modelos "uncensored": util para investigacion sobre comportamiento de rechazo y seguridad en LLM, comparando respuestas del checkpoint modificado frente al modelo base.
- Generacion de texto por lotes de baja concurrencia: con 1 peticion concurrente y 4.096 tokens de salida, encaja en tareas secuenciales de resumen o extraccion sobre documentos de hasta 40k tokens.
- Banco de pruebas de portabilidad de kernels: los ficheros `program/*.loom` y `weights.loom` sirven para validar la generacion automatica de kernels de `loom-port` sobre nuevos checkpoints GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento para Strix Halo "no se han re-medido todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B ocupa aproximadamente 20-22 GB, aunque la cifra no se confirma en la informacion proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU consumer: el paquete esta orientado a Strix Halo; no se indica compatibilidad con RTX 4090, A100 ni H100.
- Despliegue: `loom-serve` (hrx-loom 0.3.0) o Lemonade (`lemonade pull loom-draft/benthecarman-Qwen4-35B-A3B-uncensored-loom`). La tarjeta advierte de que la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (no re-medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-loom (este) | 35B totales / ~3B activos | 40.960 tokens | MIT | Paquete Loom en HF (borrador) |
| benthecarman/Qwen4-35B-A3B-uncensored-GGUF | 35B / ~3B activos | no disponible | MIT | GGUF en HF |
| Qwen4-35B-A3B (modelo base) | 35B / ~3B activos | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete en estado de borrador (`loom-draft`): las puertas de correccion no estan re-medidas, por lo que no hay evidencia registrada de fidelidad frente a llama.cpp.
- Runtime no publicado: hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir cargas de trabajo paralelas.
- Contexto limitado a 40.960 tokens por peticion, inferior al de otros modelos de la misma familia si el modelo base soporta ventanas mayores.
- Tool calling, razonamiento y muestreo con estado "no determinado": no hay garantia de comportamiento correcto en flujos de agentes.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream la soporta.
- Modelo "uncensored": el checkpoint de origen ha relajado las capas de rechazo, con mayor riesgo de generar contenido inapropiado o no alineado; requiere filtros adicionales en produccion.
- Riesgo de alucinacion no evaluado en este paquete (sin mediciones de benchmarks).
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Licencia MIT declarada en la tarjeta, pero conviene verificar la licencia del checkpoint de origen y del modelo base Qwen4 antes de uso comercial.
- Sin descargas ni likes registrados: no hay evidencia de uso en produccion ni de comunidad de validacion.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/benthecarman-Qwen4-35B-A3B-uncensored-loom
- Checkpoint GGUF de origen: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
