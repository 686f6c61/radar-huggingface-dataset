# loom-draft/BoldingBuilds-Qwen4-35B-A3B-Abliterated-loom

## Resumen

`loom-draft/BoldingBuilds-Qwen4-35B-A3B-Abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `Qwen4-35B-A3B-Abliterated-Q4_K_M.gguf` del usuario BoldingBuilds. No es un modelo nuevo ni un fine-tuning: es una reempaquetado del GGUF original para el runtime Loom sobre ROCm/hrx-system, orientado a GPUs AMD (en concreto Strix Halo, gfx1151).

El modelo subyacente pertenece a la familia Qwen4-35B-A3B, una arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, cuantizada en Q4_K_M. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o mediante Lemonade, con una ventana de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

Su relevancia es acotada pero especifica: permite ejecutar un MoE de 35B en hardware AMD integrado (Strix Halo) sin depender de CUDA ni de llama.cpp, aunque se trata de un runtime en estado de borrador, con una sola peticion concurrente y sin mediciones de rendimiento publicadas todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun la nomenclatura Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas Loom (`.loom`, `weights.loom`) |

## Arquitectura y entrenamiento

El checkpoint base es un MoE de la familia Qwen4 con 35B de parametros totales y unos 3B activos, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El paquete Loom no modifica los pesos: genera kernels y programas especificos para el runtime `hrx-system` de ROCm a partir del GGUF Q4_K_M original, con el objetivo de ejecutar la inferencia en GPUs AMD gfx1151 (Strix Halo).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO. El sufijo "Abliterated" del checkpoint original sugiere una modificacion de pesos orientada a eliminar rechazos o comportamientos de seguridad, pero no hay documentacion que lo confirme. Tampoco se documentan innovaciones tecnicas propias del paquete Loom mas alla del propio runtime: no hay decodificacion especulativa (marcada como "not applicable"), atencion lineal ni tecnicas equivalentes.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta (limite del preset `max_tokens`).
- Tool calling: no determinado en la documentacion del paquete.
- Razonamiento y modo "thinking": no determinado; el paquete incluye una puerta de correccion `agent_think_off` para el bucle de tool calling con razonamiento desactivado, pero sin resultados registrados.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada y salida de audio: no aplicable.
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en una GPU integrada Ryzen AI Max+ 395, util para prototipos y demos sin GPU dedicada.
- Procesamiento de documentos largos: los 40.960 tokens de contexto permiten resumir o extraer informacion de informes, contratos o codigo fuente de decenas de miles de tokens en una sola peticion.
- Generacion de codigo asistida en local: un MoE de 35B con 3B activos ofrece calidad de modelo grande con coste de inferencia de modelo pequeno, adecuado para autocompletado y generacion de funciones en entornos sin conexion.
- Experimentacion con runtimes alternativos: sirve para evaluar el runtime Loom frente a llama.cpp en hardware AMD, comparando fidelidad de logits, tokens greedy y comportamiento de muestreo mediante las puertas de correccion incluidas.
- Integracion en Lemonade: se instala con `lemonade pull` y se consume como cualquier otro modelo del servidor local, lo que facilita incorporarlo a herramientas de chat o agentes existentes.
- Chat de proposito general con contexto medio: para preguntas y respuestas, redaccion y analisis de texto en un unico flujo secuencial, dado que solo admite una peticion concurrente.
- Evaluacion de cuantizacion Q4_K_M: util para medir la perdida de calidad de la cuantizacion de 4 bits en un MoE de 35B frente a la version en f32 del mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del modelo indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin resultados registrados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 35B ocupa aproximadamente 20-22 GB en disco, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete esta generado especificamente para `amdgpu`.
- GPU consumer NVIDIA: no soportado por este paquete, que depende de ROCm/hrx-system.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade; requiere compilar `loom-serve` desde el commit `c78994a957` de loom-port porque las versiones publicadas de hrx-loom 0.3.0 no sirven estos programas.
- Opciones de despliegue adicionales: el GGUF original puede ejecutarse con llama.cpp, pero este paquete concreto solo funciona con Loom.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BoldingBuilds/Qwen4-35B-A3B-Abliterated-GGUF | 35B totales / 3B activos | no disponible | MIT | GGUF para llama.cpp y otros runtimes |
| loom-draft/BoldingBuilds-Qwen4-35B-A3B-Abliterated-loom | 35B totales / 3B activos | 40.960 tokens | MIT | Paquete Loom para AMD Strix Halo |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | no disponible | Pesos originales y cuantizaciones |

La comparativa se limita al mismo checkpoint en dos formatos: el GGUF original, ejecutable con llama.cpp en multiples plataformas, y este paquete Loom, restringido a AMD gfx1151 pero con API compatible con OpenAI integrada. No hay datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: ninguna de las puertas de correccion (fidelidad de logits, tokens greedy, tool calling, muestreo, vision) tiene resultados registrados en Strix Halo.
- Concurrencia limitada a una peticion simultanea, lo que impide servir varios usuarios a la vez.
- Sin soporte de imagen en Loom, aunque el modelo original si lo tenga.
- Tool calling y modo de razonamiento sin determinar; no se recomienda su uso en produccion para agentes hasta que se publiquen resultados.
- El sufijo "Abliterated" indica una modificacion de pesos del checkpoint original que puede afectar al comportamiento en materia de seguridad; no hay documentacion al respecto.
- Licencia MIT en el paquete, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de un uso comercial.
- Idiomas soportados no disponibles.
- Riesgo de alucinacion no evaluado en la documentacion proporcionada.
- Sesgos conocidos no documentados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/BoldingBuilds-Qwen4-35B-A3B-Abliterated-loom
- Checkpoint GGUF base: https://huggingface.co/BoldingBuilds/Qwen4-35B-A3B-Abliterated-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
