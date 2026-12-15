# loom-draft/MaziyarPanahi-Qwen3-30B-A3B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-30B-A3B-loom` es un paquete de despliegue para AMD Loom (`.loom` programs y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3-30B-A3B.Q4_K_M.gguf` de MaziyarPanahi. No es un modelo entrenado por el autor del repositorio, sino una conversión de formato generada con la herramienta `loom-port` (sin LLM en el bucle) para ejecutar Qwen3-30B-A3B sobre el runtime Loom de ROCm/hrx-system.

El modelo subyacente, Qwen3-30B-A3B, es un transformer de tipo Mixture-of-Experts con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, distribuido en cuantización Q4_K_M. El paquete declara una ventana de contexto de 40.960 tokens por petición, una concurrencia de 1 petición simultánea y un límite de 4.096 tokens de salida definido en el preset.

Su relevancia es acotada pero específica: permite servir Qwen3-30B-A3B en hardware AMD (orientado a Strix Halo, gfx1151) mediante el stack Loom, con API compatible con OpenAI. Es un borrador de runtime: requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Qwen3-30B-A3B) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 40.960 tokens por petición (según el preset del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); el paquete distribuye programas `.loom` y `weights.loom` |
| Concurrencia | 1 petición simultánea |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Pipeline | no disponible |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Qwen3-30B-A3B.Q4_K_M.gguf` del repositorio `MaziyarPanahi/Qwen3-30B-A3B-GGUF` (commit `6443554`) y genera programas Loom con `loom-port` en el commit `40c6eb6cf9`, compilados contra ROCm/hrx-system `4804a0259e` con backports del propio `loom-port`. La arquitectura subyacente es la de Qwen3-30B-A3B: un transformer con capas MoE y unos 3B parámetros activos por token sobre 30B totales.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de alineamiento (RLHF/DPO) del modelo base en la información proporcionada. Tampoco se documentan innovaciones técnicas propias del paquete más allá del propio pipeline de generación de kernels Loom y las opciones de ejecución (`completion_spin_ns=4294967295` para espera activa de completions en GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado).

## Capacidades

- Generación de texto y razonamiento conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de tool calling: marcado como "not determined" en la tarjeta; existe una puerta de verificación (`agent`, `agent_think_off`) pero no hay evidencia registrada.
- Modo de razonamiento/thinking: marcado como "not determined"; `reasoning effort` no aplica en este paquete.
- Decodificación especulativa: no aplica en este paquete.
- Entrada de imagen y audio: no aplica en este paquete.
- Muestreo (temperature, top_k, seed, penalizaciones): marcado como "not determined"; la puerta `sampling` no tiene ejecución registrada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 petición simultánea.

## Casos de uso

- Servicio local de chat en estaciones de trabajo AMD Strix Halo: el paquete está orientado a gfx1151 y expone `/v1/chat/completions`, por lo que puede usarse como backend de un asistente interno con contexto de hasta 40.960 tokens.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o extraer información de documentos de decenas de miles de tokens sin salir del equipo, siempre que la salida quepa en 4.096 tokens.
- Evaluación de kernels Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) pensadas para validar la fidelidad numérica de los programas generados frente a la referencia de llama.cpp.
- Integración con Lemonade como cliente: la tarjeta documenta `lemonade pull loom-draft/MaziyarPanahi-Qwen3-30B-A3B-loom`, aunque advierte de que las versiones publicadas de Lemonade aún no pueden servir estos programas.
- Desarrollo y depuración de `loom-serve`: el paquete sirve como caso de prueba reproducible para compilar `loom-serve` desde el commit indicado y validar la ruta de ejecución en AMD.
- Prototipado de asistentes con razonamiento en un solo usuario: con concurrencia de 1, encaja en escenarios de escritorio o laboratorio donde no se requiere atender varias peticiones en paralelo.
- Benchmarking de cuantización Q4_K_M en hardware AMD: permite medir latencia y throughput del GGUF Q4_K_M en Strix Halo frente a otras rutas de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La tarjeta indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay evidencia registrada de ninguna de ellas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint es Q4_K_M de un modelo de 30B parámetros totales; no se publica un desglose de memoria del paquete Loom.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta. No se mencionan otras GPU.
- Compatibilidad con GPU de consumo: no disponible; el paquete está dirigido a hardware AMD con el runtime ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port`), `loom-fetch` para descargar el paquete, y Lemonade como cliente (con la advertencia de que las versiones publicadas aún no lo sirven). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.
- Opciones de ejecución relevantes: `completion_spin_ns=4294967295` (espera activa de completions en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Qwen3-30B-A3B-loom` | 30B totales / ~3B activos | 40.960 tokens | MIT | Paquete Loom para AMD (borrador de runtime) | Requiere `loom-serve` compilado desde commit concreto |
| `MaziyarPanahi/Qwen3-30B-A3B-GGUF` | 30B totales / ~3B activos | no disponible | MIT (según el paquete derivado) | GGUF estándar en Hugging Face | Checkpoint de origen, ejecutable con llama.cpp y derivados |
| Qwen3-30B-A3B (modelo original de Qwen) | 30B totales / ~3B activos | no disponible | no disponible | Pesos originales en Hugging Face | Modelo base sin conversión a Loom |

La comparativa se limita al mismo modelo en distintos formatos; no se dispone de datos de rendimiento que permitan comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `40c6eb6cf9` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas de verificación figuran como "not yet re-measured", por lo que no hay garantía registrada de fidelidad numérica frente a llama.cpp.
- Tool calling, razonamiento y muestreo están marcados como "not determined"; no deben asumirse en producción.
- Concurrencia de 1 petición simultánea: no apto para cargas con múltiples usuarios concurrentes.
- Límite de salida de 4.096 tokens por petición, lo que restringe respuestas largas.
- Dependencia de hardware AMD con ROCm/hrx-system; no se documenta soporte para NVIDIA ni CPU.
- Riesgo de alucinación y sesgos del modelo base: no se documentan en la información proporcionada.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- La licencia MIT se declara en el paquete derivado; no se detallan restricciones adicionales del checkpoint de origen en la información disponible.
- El tamaño del repositorio figura como 0,0 GB en los metadatos, lo que no refleja el tamaño real de los pesos; conviene verificar los archivos antes de desplegar.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-30B-A3B-loom
- Checkpoint base: https://huggingface.co/MaziyarPanahi/Qwen3-30B-A3B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
