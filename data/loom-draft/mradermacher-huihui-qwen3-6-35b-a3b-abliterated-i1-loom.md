# loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-i1-loom

## Resumen

Este repositorio no contiene un modelo entrenado por el autor, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Huihui-Qwen3.6-35B-A3B-abliterated.i1-Q4_K_M.gguf`, alojado en `mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-i1-GGUF`. El paquete lo publica la cuenta `loom-draft` y se ha producido con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervención de un LLM en el proceso de generación.

El modelo subyacente es un Qwen3.6 de 35B parámetros totales y 3B activos (denominación A3B, típica de arquitectura MoE), en una variante "abliterated" (eliminación de rechazos mediante modificación de direcciones de activación) y cuantizado en Q4_K_M. El paquete Loom está orientado a ejecutar ese GGUF sobre GPU AMD con backend ROCm/hrx-system, específicamente en plataformas Strix Halo (gfx1151, Ryzen AI Max+ 395).

Su relevancia es acotada y experimental: es un runtime en estado de borrador (`loom-draft`) que no puede servirse con la versión publicada de `hrx-loom` 0.3.0 ni con Lemonade, y cuyas mediciones de rendimiento y gates de corrección aún no se han vuelto a medir. El repo ocupa 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de la denominación A3B; no detallada en la información disponible) |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y programas `.loom` / `weights.loom` (formato propio de Loom) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.6 en configuración MoE de 35B parámetros totales con 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de uno de 35B. La variante "abliterated" de Huihui-ai aplica una modificación de las direcciones de activación para suprimir comportamientos de rechazo; se desconoce el detalle exacto del procedimiento, los datos de entrenamiento, el número de tokens y si hubo fases de RLHF o DPO, ya que la información proporcionada no los incluye.

El paquete Loom en sí no modifica los pesos: traduce el GGUF Q4_K_M a programas `.loom` y `weights.loom` mediante `loom-port`, generando kernels y una configuración (`llm_config.json`) para el runtime hrx-system sobre ROCm. No se documentan innovaciones como decodificación especulativa (marcada como "not applicable") ni modos de razonamiento con esfuerzo configurable (también "not applicable").

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Concurrencia limitada a 1 petición simultánea.
- Salida máxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Ventana de contexto de 40.960 tokens por petición.
- Tool calling: estado "not determined" en la tabla de características del paquete.
- Razonamiento / modo thinking: estado "not determined"; el modelo base Qwen3.6 podría soportarlo, pero el paquete Loom no lo confirma.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "not determined".
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en equipos con AMD Strix Halo: el paquete está pensado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) con `loom-serve` y el backend ROCm/hrx-system, aprovechando la memoria unificada de la plataforma para cargar un GGUF Q4_K_M de 35B.
- Evaluación de runtimes alternativos a llama.cpp: permite comparar el rendimiento y la corrección de Loom frente a llama.cpp sobre el mismo GGUF, aunque las mediciones todavía no se han realizado.
- Pruebas de integración con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, frameworks de agentes) sin cambios de código, siempre que se acepte la limitación de una sola petición concurrente.
- Experimentación con modelos "abliterated": útil para investigar el comportamiento de modelos sin rechazos en entornos controlados, con la advertencia de que la licencia MIT no exime de responsabilidad sobre el contenido generado.
- Prototipado de asistentes conversacionales con contexto largo: los 40.960 tokens por petición permiten procesar documentos extensos o historiales multi-turno largos en una sola llamada.
- Investigación sobre cuantización Q4_K_M en MoE: el paquete permite medir la degradación de calidad de un MoE de 35B/3B activos cuantizado a 4 bits frente a la versión f32 de referencia (gate `kl`), aunque los resultados aún no están registrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento en Strix Halo "not yet re-measured" y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecución registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 35B parámetros suele requerir del orden de 20-22 GB de memoria, pero la información proporcionada no lo confirma.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado del paquete.
- Compatibilidad con GPU consumer: no confirmada; el paquete está orientado a ROCm/hrx-system y no se menciona soporte para NVIDIA ni para GPUs consumer discretas.
- Opciones de despliegue: `loom-serve` (con `loom-fetch` para descargar el paquete) o Lemonade (`lemonade pull loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-i1-loom`). La versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.
- Configuración de ejecución recomendada: `completion_spin_ns=4294967295` (espera activa de completaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-i1-loom` | 35B totales / 3B activos | 40.960 tokens (preset Loom) | `.loom` + `model.json` | MIT | Borrador, sin mediciones |
| `mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-i1-GGUF` | 35B totales / 3B activos | no disponible | GGUF | MIT (según este repo) | Publicado, ejecutable con llama.cpp |
| Qwen3.6-35B-A3B (upstream, sin abliterar) | 35B totales / 3B activos | no disponible | safetensors / GGUF | no disponible | Modelo base de referencia |

La comparativa se limita al linaje directo del modelo; no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de `loom-port` commit `40c6eb6cf9` y no son compatibles con `hrx-loom` 0.3.0 ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: ninguno de los gates de corrección tiene ejecución registrada, por lo que no hay garantía de que la salida coincida con la de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Concurrencia limitada a 1 petición simultánea, lo que impide servir cargas de trabajo con múltiples usuarios.
- Límite de 4.096 tokens de salida por respuesta, inferior al contexto total de 40.960 tokens.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la tiene.
- Tool calling y modo thinking sin determinar: no se puede asumir que funcionen en producción.
- Modelo "abliterated": la supresión de rechazos implica mayor probabilidad de generar contenido sensible o inapropiado; requiere filtrado y supervisión adicionales en producción.
- Riesgo de alucinación no cuantificado: al no haber benchmarks publicados, no hay datos sobre precisión en tareas de razonamiento, código o matemáticas.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Licencia MIT: permite uso comercial, pero no exime de responsabilidad sobre el contenido generado ni sobre el cumplimiento normativo aplicable.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en comunidad ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-i1-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
