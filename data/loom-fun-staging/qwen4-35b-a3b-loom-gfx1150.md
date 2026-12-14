# loom-fun-staging/Qwen4-35B-A3B-Loom-gfx1150

## Resumen

Qwen4-35B-A3B-Loom-gfx1150 es un paquete de despliegue para el runtime Loom (del ecosistema HRX/ROCm) que empaqueta el checkpoint GGUF Qwen4-35B-A3B en cuantizacion Q4_K_M, orientado especificamente a la GPU integrada AMD Radeon 890M (arquitectura gfx1150). Lo publica el perfil loom-fun-staging, derivado del modelo base loom-fun/Qwen4-35B-A3B-GGUF, y no es un modelo entrenado desde cero sino una adaptacion de inferencia: programas `.loom` generados con el flujo loom-skills y una tarjeta `model.json` que fija las condiciones de servicio.

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos (de ahi el sufijo A3B), con una ventana de contexto nativa de 1.048.576 tokens. Su relevancia practica esta en que demuestra la ejecucion de un MoE de 35B en una GPU integrada con memoria compartida via GTT, usando decodificacion especulativa MTP de profundidad 3 y un presupuesto de memoria de 28,5 GB. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 32.768 tokens por peticion en Radeon 890M por limite de memoria |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `weights.loom`); incluye `tokenizer.json` y `llm_config.json` |

## Arquitectura y entrenamiento

El checkpoint base es un transformer Mixture-of-Experts con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO: esos datos no aparecen en la informacion proporcionada.

La innovacion tecnica de este paquete concreto no esta en el entrenamiento sino en la capa de inferencia: Loom genera kernels especificos para gfx1150 y habilita decodificacion especulativa mediante MTP (Multi-Token Prediction) con profundidad 3, activada por defecto. El runtime expone un presupuesto de memoria (`--memory_bytes=28500000000`), slabs separados para estado y pesos (`--state_slab_bytes=8mib`, `--weight_slab_bytes=64mib`) y un pool de memoria elastico que crece bajo demanda. Tambien soporta modo de razonamiento con niveles `low`, `high` y `xhigh` (por defecto `high`).

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto y desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort` (low, high, xhigh).
- Tool calling y function calling con esquema OpenAI (`tools` y `tool_calls`).
- Decodificacion especulativa MTP con profundidad 3, activa por defecto.
- API compatible con OpenAI en el endpoint `/v1/chat/completions`.
- Concurrencia de 4 peticiones simultaneas y hasta 64 peticiones pendientes.
- Salida maxima de 32.768 tokens (preset `max_tokens`).
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la tiene.
- Audio no aplicable.

## Casos de uso

- Asistente de codigo en local sobre portatil con GPU integrada: el modelo cabe en 28,5 GB de memoria GTT en una Radeon 890M, permitiendo autocompletado y refactorizacion sin depender de la nube.
- Agentes con tool calling en bucle multi-turno: el soporte de `tools`/`tool_calls` con esquema OpenAI permite integrar el modelo en frameworks de agentes que encadenan llamadas a APIs externas.
- Procesamiento de documentos largos: la ventana nativa de 1M tokens (limitada a 32k por peticion en 890M) permite resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Razonamiento con esfuerzo configurable: los niveles `low`/`high`/`xhigh` permiten ajustar el coste de inferencia segun la tarea, usando `low` para clasificacion rapida y `xhigh` para problemas matematicos o de planificacion.
- Servicio de chat concurrente de baja escala: con 4 peticiones simultaneas y 64 pendientes, es adecuado para equipos pequenos o demos internas con API compatible con OpenAI.
- Evaluacion de inferencia en hardware AMD: el paquete sirve como referencia reproducible para medir rendimiento de MoE cuantizado en gfx1150 frente a llama.cpp.
- Prototipado de pipelines de CI/CD con verificacion de codigo: el modelo puede invocarse localmente para revisiones automatizadas sin salida a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el rendimiento en Radeon 890M "no esta medido todavia" y que las gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not measured".

## Requisitos de hardware

- VRAM/memoria estimada: 28,5 GB de presupuesto de servicio (`--memory_bytes=28500000000`) en Radeon 890M, usando memoria de sistema via GTT.
- GTT requerido: al menos 27 GiB, lo que exige una maquina con 32 GB de RAM; se configura con `sudo amd-ttm --set 27` y reinicio.
- GPU objetivo: AMD Radeon 890M (gfx1150), GPU integrada en APUs Ryzen AI.
- No cabe en GPU consumer dedicada de gama media con 8-12 GB en esta cuantizacion Q4_K_M; el checkpoint Q4_K_M de un MoE de 35B ronda los 20 GB de pesos.
- Despliegue: runtime Loom (`hrx-loom[hf]==0.3.0`, instalado con `pipx`), servido con `loom-serve`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: no disponibles (no medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Loom-gfx1150 | 35B totales / 3B activos | 1.048.576 nativo; 32.768 en 890M | MIT | Paquete Loom para gfx1150 |
| Qwen4-35B-A3B-GGUF (base) | 35B / 3B activos | 1.048.576 | MIT | GGUF generico, multiplataforma |
| Qwen3.5-4B Q4_K_M (mencionado en busqueda) | 4B | no disponible | no disponible | GGUF, optimizado para Ryzen AI 375 |

El paquete Loom se diferencia del GGUF base en que incluye kernels generados para gfx1150 y configuracion de memoria especifica; el GGUF base es portable a otras plataformas pero no aprovecha las optimizaciones de Loom. Frente a modelos densos de 4B como el mencionado en la busqueda web, el MoE de 35B/3B ofrece mucha mayor capacidad con un coste por token comparable, a cambio de un requisito de memoria mucho mayor.

## Limitaciones y advertencias

- Entrada de imagen no soportada en Loom, pese a que el modelo upstream si la tiene.
- Contexto efectivo limitado a 32.768 tokens por peticion en Radeon 890M por restricciones de memoria, muy por debajo de los 1.048.576 nativos.
- Todas las gates de correccion figuran como no medidas: no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- El rendimiento en la GPU objetivo no esta medido.
- Requiere configurar GTT a 27 GiB, lo que implica modificacion del sistema y reinicio; en maquinas con menos de 32 GB de RAM no es viable.
- El paquete esta atado a la arquitectura gfx1150 y al runtime Loom; no es portable a otras GPU sin regenerar los programas.
- El modo thinking esta activado por defecto y consume tokens adicionales; en produccion conviene desactivarlo o usar `reasoning_effort: low` cuando no se necesite.
- Licencia MIT: permite uso comercial, pero no se especifican restricciones adicionales del modelo base Qwen4-35B-A3B en la informacion disponible.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card sobre evaluaciones de sesgo o tasas de alucinacion.
- Idioma: no se especifican los idiomas soportados; no se puede asumir un rendimiento multilingue concreto.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun-staging/Qwen4-35B-A3B-Loom-gfx1150
- Modelo base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio HRX/ROCm: https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Referencia externa (Reddit, Qwen4-35B-A3B en GTX 1080): https://www.reddit.com/r/LowEndLocalAI/comments/1yfsh71/qwen435ba3b_udiq4_xs_on_gtx_1080_8_gb_i74770k_32/
