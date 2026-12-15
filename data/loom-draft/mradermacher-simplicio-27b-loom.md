# loom-draft/mradermacher-Simplicio-27B-loom

## Resumen

`loom-draft/mradermacher-Simplicio-27B-loom` es un paquete de despliegue en formato Loom (ficheros `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `mradermacher/Simplicio-27B-GGUF`, en su variante cuantizada Q4_K_M. No es un modelo entrenado desde cero, sino un empaquetado de inferencia producido con la herramienta `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system `4804a0259e`, sin intervención de un LLM en el bucle de generación.

Su relevancia es acotada pero específica: permite ejecutar el modelo Simplicio-27B sobre GPUs AMD mediante el runtime Loom, con una API compatible con OpenAI (`/v1/chat/completions`), en lugar de depender de llama.cpp o vLLM. El paquete está marcado explícitamente como "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

El modelo base es un transformer de 27.000 millones de parámetros en formato GGUF, con licencia MIT. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo subyacente es muy limitada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 27B (según nombre del checkpoint; no confirmado en la información) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Simplicio-27B.Q4_K_M.gguf`) empaquetado en ficheros `.loom` / `weights.loom` |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Versión de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `40c6eb6cf9` |
| Runtime base | ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

El paquete no incluye información sobre la arquitectura interna del modelo Simplicio-27B: no se detallan tipo de atención, número de capas, dimensiones ocultas, ni si emplea técnicas como atención lineal o decodificación especulativa. La tarjeta indica explícitamente que la decodificación especulativa "no aplica" en este paquete.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo único verificable es el proceso de empaquetado: `loom-port` genera programas `.loom` a partir del GGUF Q4_K_M de `mradermacher/Simplicio-27B-GGUF` (revisión `c2c9b6e`), produciendo kernels y un runtime que exponen el modelo vía `loom-serve`. La generación se realizó sin un LLM en el bucle, según la propia tarjeta.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por petición.
- Salida máxima de 4.096 tokens por respuesta (límite del preset).
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / thinking: estado "no determinado"; no se confirma soporte de etiquetas think.
- Razonamiento con esfuerzo configurable: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no aplica.
- Muestreo (temperatura, top_k, seed, etc.): no determinado.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente conversacional local sobre GPU AMD: el paquete expone una API OpenAI-style que permite integrar el modelo en aplicaciones existentes sin reescribir clientes, aprovechando el contexto de 40.960 tokens para conversaciones multi-turno largas.
- Procesamiento de documentos extensos en un solo paso: con 40.960 tokens de contexto se pueden analizar contratos, informes o artículos completos sin troceado agresivo, siempre que la tarea encaje en el límite de 4.096 tokens de salida.
- Despliegue en hardware Strix Halo (gfx1151): el paquete está etiquetado para AMD Ryzen AI Max+ 395, lo que lo hace adecuado para estaciones de trabajo con memoria unificada donde no hay GPU NVIDIA disponible.
- Prototipado de pipelines RAG: la API compatible con OpenAI permite sustituir un endpoint remoto por uno local en fase de desarrollo, reduciendo coste y latencia de red.
- Evaluación comparativa frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`) pensadas para comparar la fidelidad de Loom frente a la referencia de llama.cpp sobre el mismo GGUF.
- Investigación sobre runtimes alternativos de inferencia: útil para desarrolladores que quieran medir rendimiento y corrección de Loom en GPUs AMD frente a otras pilas (llama.cpp, vLLM) usando un modelo de 27B cuantizado a Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica que las mediciones de rendimiento para Strix Halo "no se han vuelto a medir todavía", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Un modelo de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, pero la tarjeta no confirma cifras.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer NVIDIA: no documentada en esta tarjeta; el runtime Loom está orientado a ROCm/AMD.
- Opciones de despliegue:
  - `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port`), con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
  - Lemonade (`lemonade pull loom-draft/mradermacher-Simplicio-27B-loom`), aunque la tarjeta advierte que las versiones publicadas todavía no pueden servir el paquete.
- Latencia y throughput: no disponibles; las mediciones para Strix Halo están pendientes.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de 27B o de la misma categoría. La única referencia técnica es llama.cpp, usado como línea base de corrección en las puertas del paquete, pero sin cifras publicadas.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin mediciones de rendimiento ni de corrección: todas las puertas figuran como "not yet re-measured", por lo que no hay evidencia publicada de fidelidad frente a llama.cpp en Strix Halo.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en producción con múltiples usuarios.
- Límite de salida de 4.096 tokens por respuesta (preset `max_tokens`).
- Sin soporte de entrada de imagen en Loom, pese a que el modelo upstream sí la soporta.
- Tool calling, razonamiento y muestreo: estado "no determinado"; no se debe asumir su funcionamiento en producción sin validación previa.
- Idiomas soportados no documentados.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al ser un modelo de 27B cuantizado a Q4_K_M, cabe esperar degradación respecto a precisión completa, pero no hay datos que lo cuantifiquen.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base `mradermacher/Simplicio-27B-GGUF` y del modelo original de Wesley Simplicio, ya que la tarjeta solo declara MIT para el paquete.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-15): paquete recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Simplicio-27B-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Simplicio-27B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
