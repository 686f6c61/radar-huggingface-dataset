# loom-draft/Xylolabs-Qwen3.8-27B-loom

## Resumen

`loom-draft/Xylolabs-Qwen3.8-27B-loom` es un paquete de despliegue para el runtime Loom (ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3.8-27B-Q4_K_M.gguf` del modelo base `Xylolabs/Qwen3.8-27B-GGUF` en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo ni un fine-tune: es una portabilidad del GGUF original a un formato de ejecución específico para GPUs AMD, orientado en particular a la arquitectura Strix Halo (gfx1151).

El paquete se generó con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervención de un LLM en el bucle, contra ROCm/hrx-system `4804a0259e`. Se distribuye bajo licencia MIT y expone una API compatible con OpenAI (`/v1/chat/completions`) a través de `loom-serve`, con una ventana de contexto de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y una concurrencia de una petición simultánea.

Su relevancia es acotada pero práctica: permite ejecutar el GGUF Q4_K_M de un modelo de 27B en GPUs AMD mediante el stack Loom sin depender de llama.cpp, a cambio de asumir que se trata de un runtime en estado de borrador. El repositorio no contiene pesos (tamaño 0,0 GB); los pesos se descargan del checkpoint referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un runtime Loom sobre un GGUF; la arquitectura del modelo subyacente no se detalla) |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.8-27B-Q4_K_M.gguf`) empaquetado como programas `.loom` y `weights.loom` |

Otros datos del paquete: esquema de tarjeta `loom-card/3`; generador de tarjeta `7742274`; checkpoint origen `Xylolabs/Qwen3.8-27B-GGUF` en la revisión `eb1fb8a`; `max_tokens` del preset fijado en 4.096; concurrencia de 1 petición.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo subyacente (transformer, MoE, híbrido, etc.), ni el número de tokens de entrenamiento, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo que sí se detalla es la capa de ejecución: `loom-port` genera kernels y programas `.loom` a partir de la configuración (`llm_config.json`) y del checkpoint GGUF, y `loom-serve` los ejecuta sobre AMDGPU con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`).

El paquete incorpora un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom contra una referencia de llama.cpp sobre el mismo GGUF. En la tarjeta publicada todas aparecen como «not yet re-measured» en Strix Halo, es decir, sin evidencia registrada. La decodificación especulativa figura como no aplicable.

## Capacidades

- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Generación de texto conversacional con contexto de hasta 40.960 tokens por petición.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia de una única petición simultánea.
- Tool calling: estado «no determinado» en la tarjeta.
- Razonamiento / modo thinking: estado «no determinado».
- Esfuerzo de razonamiento (reasoning effort): estado «no determinado».
- Muestreo (temperature, top_k, seed, penalizaciones): estado «no determinado».
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la admite.
- Entrada o salida de audio: no aplicable.
- Decodificación especulativa: no aplicable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete permite servir un modelo de 27B cuantizado en Q4_K_M mediante `loom-serve` con una API compatible con OpenAI, útil para prototipos de chat en hardware de escritorio con memoria unificada.
- Evaluación de la pila Loom frente a llama.cpp: las puertas de corrección (`compare`, `kl`, `golden`, `sampling`) están diseñadas para medir la fidelidad de la implementación respecto a la referencia de llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de runtime.
- Procesamiento de documentos largos de hasta 40.960 tokens: la ventana por petición permite resumir o extraer información de contratos, informes o expedientes en una sola pasada, siempre que la salida quepa en 4.096 tokens.
- Integración en pipelines con clientes OpenAI: al exponer `/v1/chat/completions`, cualquier SDK compatible con OpenAI puede apuntar a `http://127.0.0.1:8080` sin cambios de código, lo que facilita pruebas de integración locales.
- Servicio de un solo usuario para tareas de desarrollo: con concurrencia de 1 petición, encaja en escenarios de asistencia interactiva individual (generación de borradores, reformulación, preguntas sobre documentación) donde no se requiere escalado horizontal.
- Reproducción de experimentos de portabilidad de modelos: el repositorio incluye `REPORT.md`, `info.json` y `model.json.lock` con hashes SHA-256 verificados por `loom-fetch`, lo que permite auditar exactamente qué checkpoint y qué versiones de herramientas produjeron el paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados de rendimiento en Strix Halo (gfx1151) «no se han vuelto a medir» y que todas las puertas de corrección carecen de ejecución registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 27B parámetros en Q4_K_M (aproximadamente 4,5 bits por peso), el peso del modelo ronda los 15-16 GB, a lo que hay que sumar la caché KV para hasta 40.960 tokens; la cifra exacta no se publica.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: el paquete está orientado a AMDGPU vía ROCm/hrx-system; no se indica soporte para NVIDIA ni para GPUs AMD de escritorio convencionales.
- Opciones de despliegue: `loom-serve` (instalación con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/Xylolabs-Qwen3.8-27B-loom`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Nota crítica de despliegue: la tarjeta advierte de que estos programas provienen de una revisión en borrador de `loom-port` y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos; hasta que exista una release con esa revisión, hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (sin mediciones publicadas).

## Comparativa con modelos similares

| Aspecto | Xylolabs-Qwen3.8-27B-loom | Xylolabs/Qwen3.8-27B-GGUF (origen) | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Naturaleza | Paquete de runtime Loom (programas `.loom`) | Checkpoint GGUF Q4_K_M | Runtime de referencia |
| Parámetros | 27B | 27B | 27B |
| Contexto | 40.960 tokens por petición | no disponible en esta ficha | no disponible en esta ficha |
| Licencia | MIT | no disponible en esta ficha | según implementación |
| Plataforma | AMDGPU (Strix Halo, gfx1151) | multiplataforma | multiplataforma |
| Estado | Borrador; gates sin medir | Publicado | Estable |
| Tool calling / thinking | No determinado | No disponible en esta ficha | No disponible en esta ficha |

No se dispone de datos suficientes para comparar con otros modelos de 27B de la misma categoría.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete; es necesario compilar `loom-serve` desde un commit concreto.
- Ausencia total de evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como «not yet re-measured» en Strix Halo.
- Rendimiento sin medir: no hay cifras de latencia ni de throughput frente a llama.cpp.
- Funcionalidades sin determinar: tool calling, modo thinking, reasoning effort y parámetros de muestreo no están verificados.
- Sin soporte de imagen: Loom no admite entrada de imagen aunque el modelo upstream sí la tenga.
- Concurrencia limitada a una petición simultánea, lo que descarta su uso como servidor multiusuario.
- Límite de 4.096 tokens de salida por respuesta, que puede truncar tareas de generación larga.
- El repositorio no contiene los pesos (0,0 GB); la descarga real depende de `loom-fetch` y del checkpoint en `Xylolabs/Qwen3.8-27B-GGUF`.
- Licencia MIT en el paquete, pero conviene verificar la licencia del modelo base antes de uso comercial en producción.
- Idiomas soportados no documentados; no hay garantía de cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Xylolabs-Qwen3.8-27B-loom
- Checkpoint base: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
