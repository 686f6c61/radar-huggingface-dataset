# loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje entrenado, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen3.8-9B-Distill-uncensored-heretic.Q4_K_M.gguf`, publicado originalmente por mradermacher. El paquete lo genera la herramienta `loom-port` a partir del GGUF sin modificar, y está orientado a ejecutar el modelo sobre GPUs AMD mediante el runtime `hrx-loom` / `loom-serve`, con soporte para la APU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El interés del paquete es de infraestructura más que de modelado: permite servir un Qwen3.8-9B cuantizado en Q4_K_M con una API compatible con OpenAI (`/v1/chat/completions`), una ventana de contexto de 40 960 tokens por petición y un máximo de 4 096 tokens de salida, todo sobre el stack ROCm de AMD. Es un borrador ("draft runtime") generado con el commit `40c6eb6cf9` de loom-port contra `ROCm/hrx-system` `4804a0259e`, y la propia tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

La relevancia actual es limitada y experimental: el repositorio tiene 0 descargas y 0 likes, tamaño de 0.0 GB (no contiene los pesos, que se descargan aparte vía `loom-fetch`), y las mediciones de rendimiento y las puertas de corrección sobre Strix Halo figuran como "not yet re-measured". Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo subyacente; se infiere familia Qwen3, transformer, a partir del nombre del checkpoint) |
| Parametros totales | 9B (según el nombre del checkpoint; no verificado en la información disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40 960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente) y programas `.loom` + `weights.loom` (formato del runtime Loom) |
| Salida maxima | 4 096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo upstream sí la tiene) |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado ("reasoning effort": no aplicable) |
| Decodificación especulativa | no aplicable |
| Entrada/salida de audio | no aplicable |
| Muestreo | no determinado |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura ni el proceso de entrenamiento del modelo subyacente. El paquete es una portabilidad mecánica: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` y `weights.loom` a partir del GGUF `Qwen3.8-9B-Distill-uncensored-heretic.Q4_K_M.gguf` de mradermacher, sin bucle de LLM en el proceso ("the generator alone, no LLM in the loop"). No hay datos sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo original.

Lo específico de este paquete es el runtime: se compila contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de loom-port, y se sirve con `loom-serve`. La tarjeta recomienda dos opciones de ejecución: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las mediciones de rendimiento) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico). El nombre del checkpoint indica que es una destilación de Qwen3.8-9B con ajuste "uncensored-heretic", pero no se aporta detalle del procedimiento.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40 960 tokens por petición, con salida máxima de 4 096 tokens.
- Tool calling: no determinado en las pruebas del paquete.
- Razonamiento / modo thinking: no determinado; "reasoning effort" marcado como no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Multilingüismo: no disponible.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: ejecutar un modelo de 9B en Q4_K_M sobre un Ryzen AI Max+ 395 (gfx1151) usando `loom-serve` y el backend ROCm, sin GPU discreta. Es el escenario para el que el paquete está etiquetado (`strix-halo`).
- Integración con Lemonade: desplegar el modelo con `lemonade pull loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-loom` una vez que la versión publicada de Lemonade soporte el runtime; útil para equipos que ya gestionan modelos locales desde ese servidor.
- Sustitución de llama.cpp en pipelines existentes: la tarjeta define puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; sirve para validar que el port produce tokens y probabilidades equivalentes antes de migrar.
- Chat de contexto largo: con 40 960 tokens por petición, admite conversaciones multi-turno o documentos extensos (la suite de pruebas usa documentos de 1k a 32k tokens), aunque limitado a una petición concurrente.
- Evaluación de portabilidad de kernels: los programas `.loom` generados permiten probar kernels de atención y matmul en gfx1151 frente a implementaciones de referencia (`kernel_tests`), útil para desarrolladores del stack ROCm.
- Servicio de chat de un solo usuario en estación de trabajo: API local en `127.0.0.1:8080` para herramientas personales o scripts que consuman el endpoint de chat, dado el límite de concurrencia 1.
- Reproducción de mediciones: el archivo `REPORT.md` documenta setup, comandos y valores de cada ejecución, lo que permite reproducir y auditar los resultados del paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La tarjeta incluye una sección "Performance vs llama.cpp" para Strix Halo (gfx1151), pero indica explícitamente que "the results for this package are not yet re-measured". Todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "— not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un checkpoint de 9B en Q4_K_M ocupa del orden de 5-6 GB de pesos, pero la información proporcionada no da cifras de memoria del runtime ni del pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), APU con memoria unificada; es la única plataforma etiquetada en el paquete.
- GPU NVIDIA: no disponible; el runtime es ROCm/hrx-system, no se menciona soporte CUDA.
- GPU de consumo: no disponible; no hay datos sobre RTX 4090 u otras.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han vuelto a realizar.
- Ajustes de ejecución recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de este paquete ni de alternativas comparables, y no se publican mediciones frente a llama.cpp ni frente a otros runtimes. La única comparación mencionada es metodológica (puertas de corrección contra la referencia de llama.cpp sobre el mismo GGUF), sin valores numéricos.

| Aspecto | Este paquete (Loom) | Checkpoint fuente (mradermacher GGUF) | llama.cpp (referencia citada) |
|---|---|---|---|
| Formato | `.loom` + `weights.loom` | GGUF Q4_K_M | GGUF Q4_K_M |
| Runtime | hrx-loom / loom-serve (ROCm) | no disponible | llama.cpp |
| Contexto | 40 960 tokens | no disponible | no disponible |
| Rendimiento medido | no re-medido | no disponible | referencia usada en las puertas |
| Licencia | MIT | no disponible en la información dada | no aplica |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `40c6eb6cf9` contra `ROCm/hrx-system` `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía. Hay que compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de corrección: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecución registrada en Strix Halo; la tarjeta indica que "a gate without a recorded run shows no evidence".
- Sin mediciones de rendimiento: la comparativa frente a llama.cpp no se ha vuelto a medir.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined"; no deben asumirse en producción.
- Sin visión: Loom no soporta entrada de imagen aunque el modelo upstream sí la tiene.
- Concurrencia limitada a 1 petición: no apto para servicios multiusuario sin escalado horizontal.
- Salida máxima de 4 096 tokens: puede truncar respuestas largas o razonamientos extensos.
- Modelo "uncensored-heretic": el nombre del checkpoint sugiere ajuste para reducir rechazos; no hay documentación en la información disponible sobre sesgos, alineación ni seguridad, y el riesgo de alucinación no está evaluado.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Tamaño del repositorio 0.0 GB: los pesos no están incluidos; se obtienen con `loom-fetch` desde el repositorio fuente, con verificación sha256 de `model.json.lock`.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint original no se detalla en la información proporcionada; conviene verificarla antes de uso comercial.
- Sin descargas ni likes (0/0) y creado/actualizado el 2026-12-15: paquete recién publicado y sin validación de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-loom
- Checkpoint fuente (GGUF): https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/

Nota: las búsquedas web devolvieron únicamente resultados sobre Loom (la herramienta de grabación de vídeo de Atlassian) y la marca de ropa Loom, sin relación con este paquete; no se han encontrado enlaces adicionales relevantes.
