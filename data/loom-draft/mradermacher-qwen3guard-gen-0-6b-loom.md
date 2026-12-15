# loom-draft/mradermacher-Qwen3Guard-Gen-0.6B-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue para la plataforma AMD Loom (ecosistema hrx-system/loom-serve) que empaqueta el checkpoint GGUF `Qwen3Guard-Gen-0.6B.Q4_K_M.gguf` de mradermacher, a su vez derivado del modelo Qwen3Guard-Gen-0.6B de Qwen. El paquete incluye programas `.loom` generados automáticamente con la herramienta loom-port (sin intervención de un LLM en el bucle) y una tarjeta `model.json` con los metadatos de despliegue.

El interés práctico reside en que permite ejecutar el modelo de moderación/guardrail Qwen3Guard-Gen-0.6B sobre GPUs AMD (en concreto Strix Halo, gfx1151) mediante el runtime loom-serve con API compatible con OpenAI. Es un artefacto de infraestructura más que un modelo nuevo: los pesos son idénticos al GGUF original en cuantización Q4_K_M.

Advertencia importante: la propia model card indica que se trata de un "draft runtime". Los programas se generaron contra una revisión concreta de ROCm/hrx-system y no pueden servirse todavía con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin recompilar loom-serve desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3Guard-Gen-0.6B; el paquete solo describe el runtime Loom) |
| Parametros totales | 0,6B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas Loom (`program/*.loom`, `weights.loom`) más `tokenizer.json` y `llm_config.json` |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Qwen3Guard-Gen-0.6B en la documentación proporcionada. El paquete Loom no reentrena ni modifica los pesos: toma el GGUF `Qwen3Guard-Gen-0.6B.Q4_K_M.gguf` del repositorio mradermacher/Qwen3Guard-Gen-0.6B-GGUF (commit `2a59799`) y genera, mediante loom-port (commit `40c6eb6cf9`), programas `.loom` que implementan la inferencia sobre el runtime hrx-system (revisión `4804a0259e`).

La innovación técnica del paquete es de despliegue, no de modelado: compilación de kernels para AMD gfx1151 (Strix Halo), servidor con endpoint `/v1/chat/completions` estilo OpenAI, y opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La model card incluye un conjunto de "gates" de corrección (kernel_tests, golden, compare, kl, consistency, sampling, logits, decision) frente a llama.cpp, pero todos aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generación de texto y moderación/guardrail (el modelo base es Qwen3Guard-Gen, orientado a clasificación de seguridad de contenidos).
- API compatible con OpenAI: `/v1/chat/completions`.
- Contexto de 32.768 tokens por petición.
- Concurrencia: 1 petición concurrente.
- Salida máxima: 4.096 tokens (preset `max_tokens`).
- Tool calling: no aplicable según la tabla de características.
- Razonamiento/thinking: no determinado.
- Decodificación especulativa: no aplicable.
- Entrada de imagen y audio: no aplicable.
- Muestreo (temperature, top_k, seed): no determinado.

## Casos de uso

- Moderación de contenido en pipelines de producción: usar el endpoint `/v1/chat/completions` para evaluar mensajes de usuario y clasificar riesgos de seguridad antes de que lleguen a un LLM principal, aprovechando el tamaño de 0,6B para baja latencia.
- Filtrado previo en sistemas de chat: desplegar el guardrail como primer salto en una arquitectura de dos etapas (guard + modelo generativo) con 32k tokens de contexto para revisar conversaciones largas.
- Evaluación de prompts en entornos AMD: validar el comportamiento del modelo sobre GPUs Strix Halo (gfx1151) en lugar de NVIDIA, útil para equipos con hardware AMD Ryzen AI Max+ 395.
- Prototipado de clasificadores de seguridad: integrar el modelo en scripts de análisis offline de datasets para etiquetar contenido potencialmente dañino.
- Servicio local en estación de trabajo: ejecutar el modelo con `loom-serve` en una máquina con GPU AMD integrada para pruebas de moderación sin depender de la nube.
- Benchmarking de runtimes: comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF usando los gates de corrección (golden, compare, kl) una vez re-medidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured" y que todos los gates de corrección aparecen sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del checkpoint (0,6B en Q4_K_M) el peso ronda unos cientos de MB, pero no se confirma en la documentación.
- GPU objetivo: AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). No se mencionan otras GPU.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete está generado para el runtime AMD Loom.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `40c6eb6cf9` de loom-port con Bazel) o Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3Guard-Gen-0.6B-loom`), aunque la tarjeta advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Configuración de ejecución recomendada: `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| loom-draft/mradermacher-Qwen3Guard-Gen-0.6B-loom | 0,6B | 32.768 | MIT | Paquete Loom para AMD (draft runtime) | Pesos Q4_K_M sin modificar; gates sin re-medir |
| mradermacher/Qwen3Guard-Gen-0.6B-GGUF | 0,6B | no disponible | MIT (según este repo) | GGUF estándar | Checkpoint fuente; ejecutable con llama.cpp |
| Qwen3Guard-Gen-0.6B (original) | 0,6B | no disponible | no disponible | Pesos originales de Qwen | Modelo base del que deriva el GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade sin recompilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: todos los gates (kernel_tests, golden, compare, kl, consistency, sampling, logits, decision) están sin re-medir en Strix Halo.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling, visión, audio, decodificación especulativa y reasoning effort marcados como no aplicables.
- Idiomas soportados no disponibles.
- El modelo base es un guardrail de moderación; no está pensado como generador generalista y su uso fuera de esa función no está documentado aquí.
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base Qwen3Guard antes de uso comercial.
- Tamaño del repositorio declarado como 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que el dato está sin actualizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3Guard-Gen-0.6B-loom
- Checkpoint fuente: https://huggingface.co/mradermacher/Qwen3Guard-Gen-0.6B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
