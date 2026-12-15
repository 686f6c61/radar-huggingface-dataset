# loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom

## Resumen

`loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF cuantizado `LFM2.5-24B-A2B-Uncensored-AD-Q4_K_M.gguf`, publicado por el usuario `loom-draft`. No es un modelo entrenado desde cero: es una conversión de un GGUF ya existente (`AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF`, revisión `b0f357b`) a un formato ejecutable por `loom-serve` sobre GPUs AMD, generada con la herramienta `loom-port` (commit `40c6eb6cf9`) sin intervención de un LLM en el proceso.

El modelo subyacente pertenece a la familia LFM2.5 de Liquid AI, en su variante 24B-A2B (24.000 millones de parámetros totales y aproximadamente 2.000 millones activos, según la nomenclatura MoE del nombre), y la versión "Uncensored" indica un ajuste que elimina las capas de rechazo del modelo original. El paquete está orientado específicamente a hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y expone una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia es limitada y experimental: el propio autor lo marca como "draft runtime", no ha re-medido las métricas de rendimiento ni las puertas de corrección, el repositorio pesa 0,0 GB (sin pesos publicados en el propio repo) y no tiene descargas ni likes. Es útil únicamente como artefacto de prueba para quien esté desarrollando o evaluando el ecosistema Loom sobre hardware Strix Halo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5; el nombre sugiere MoE con 24B totales y ~2B activos) |
| Parámetros totales | 24B (según nomenclatura del nombre del modelo) |
| Parámetros activos | ~2B (según nomenclatura "A2B" del nombre del modelo) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantización | Q4_K_M (`LFM2.5-24B-A2B-Uncensored-AD-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. El paquete Loom es una conversión de formato: `loom-port` genera programas `.loom` y un fichero `weights.loom` a partir del GGUF `LFM2.5-24B-A2B-Uncensored-AD-Q4_K_M.gguf` de `AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF` (revisión `b0f357b`). No se documentan tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica relevante no está en el modelo sino en el runtime: el paquete se compila contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de `loom-port`, y requiere `loom-serve` construido desde el mismo commit de `loom-port` (`40c6eb6cf9625d77c28349cc395771493739cc54`) mediante `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición.
- Salida máxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado" en la tarjeta.
- Esfuerzo de razonamiento: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, etc.): estado "no determinado".
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación del runtime Loom sobre Strix Halo: el paquete sirve para probar `loom-serve` y `loom-fetch` en una AMD Ryzen AI Max+ 395 (gfx1151) con un modelo MoE de 24B en Q4_K_M, verificando que la API OpenAI responde correctamente antes de adoptar el runtime en producción.
- Integración con Lemonade: mediante `lemonade pull loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom` se puede incorporar el modelo a un servidor local gestionado por Lemonade, siempre que se resuelva la limitación de versión del runtime.
- Pruebas de conformidad de kernels: los programas `.loom` generados permiten ejecutar las puertas de corrección de `loom-benchmark` (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) contra la referencia de llama.cpp sobre el mismo GGUF.
- Desarrollo de pipelines de chat local con contexto largo: con 40.960 tokens de ventana y 4.096 de salida, el modelo puede emplearse en tareas de resumen o análisis de documentos largos en un único equipo con GPU AMD, aunque la concurrencia de 1 petición limita el uso multiusuario.
- Experimentación con modelos "uncensored": al tratarse de una variante sin capas de rechazo, es adecuado para investigación sobre comportamiento de modelos sin alineamiento de seguridad, con las cautelas legales y éticas correspondientes.
- Benchmarking de cuantización Q4_K_M: el paquete permite comparar la calidad de la cuantización Q4_K_M frente al modelo en precisión completa usando las puertas `kl` y `golden` una vez re-medidas.
- Base para portar otros GGUF a Loom: el flujo `loom-port` + `loom-fetch` documentado en la tarjeta sirve como plantilla reproducible para convertir otros checkpoints de la familia LFM2.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados de rendimiento para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 24B, lo que típicamente requiere del orden de 14-16 GB de memoria, pero la tarjeta no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: orientado a APU AMD Strix Halo; no se documenta soporte para NVIDIA ni para otras GPU consumer.
- Despliegue: `loom-serve` (construido desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port`) o Lemonade mediante `lemonade pull`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de ejecución documentadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico).
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom` | 24B totales / ~2B activos | 40.960 tokens | MIT | Loom (`.loom`, `weights.loom`) | Repo de 0,0 GB, 0 descargas, runtime en borrador |
| `AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF` | 24B totales / ~2B activos | no disponible | MIT (según modelo base) | GGUF | Checkpoint fuente del paquete Loom |
| `LiquidAI/LFM2.5-24B-A2B` (referencia del nombre en la petición de ejemplo) | 24B totales / ~2B activos | no disponible | no disponible | no disponible | Modelo original de Liquid AI, presumiblemente con capas de seguridad |

La comparativa se limita a estas referencias porque la información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de los modelos alternativos.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, `agent`, etc.) figuran como no re-medidas.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en Strix Halo.
- Repositorio vacío: el tamaño del repo es 0,0 GB, por lo que los pesos y programas no están incluidos en el propio repositorio y deben obtenerse vía `loom-fetch`.
- Concurrencia limitada a 1 petición simultánea, lo que impide servir a varios usuarios a la vez.
- Salida máxima de 4.096 tokens, insuficiente para tareas que requieran respuestas muy largas.
- Tool calling, modo thinking y muestreo figuran como "no determinado": no hay garantía de que funcionen correctamente.
- Modelo "Uncensored": la ausencia de capas de rechazo implica mayor riesgo de generar contenido dañino, sesgado o ilegal; requiere filtros y políticas de uso adicionales en producción.
- Licencia MIT: permite uso comercial, pero el modelo base y el ajuste "Uncensored" pueden estar sujetos a condiciones adicionales no reflejadas en la tarjeta.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano.
- Riesgo de alucinación: no evaluado; no hay benchmarks que lo cuantifiquen.
- Dependencia de hardware concreto: orientado a AMD Strix Halo; no hay soporte documentado para otras GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/AtomicChat-LFM2.5-24B-A2B-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
