# Kilt4832/Vesper-26B-A4B-Nocturne-i1-Q4_K_M_hb16-loom

## Resumen

Vesper-26B-A4B-Nocturne (Q4_K_M) para AMD Loom es un paquete de despliegue publicado por Kilt4832 que empaqueta el checkpoint GGUF sin modificar `Vesper-26B-A4B-Nocturne.i1-Q4_K_M_hb16.gguf`, obra original de ReadyArt, en el formato `.loom` y con una tarjeta `model.json` para su ejecución sobre GPUs integradas de AMD. No se trata de un modelo nuevo entrenado por Kilt4832, sino de una distribución que traduce los pesos a los programas y al runtime de Loom (hrx-loom 0.3.0) para las APUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon 860M (gfx1152).

El modelo subyacente, Vesper-26B-A4B-Nocturne, es un modelo de arquitectura Mixture of Experts (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, según se deduce de la nomenclatura A4B. Está orientado a roleplay y contenido para adultos (etiquetas `nsfw` y `not-for-all-audiences`), con licencia MIT y una ventana de contexto servida de 8.192 tokens por petición en este preset.

La relevancia de este paquete es operativa: permite ejecutar un MoE de 26B en cuantización Q4_K_M sobre hardware AMD integrado mediante un runtime alternativo a llama.cpp ROCm, con API compatible con OpenAI, tool calling y modo de razonamiento opcional. La documentación de rendimiento y corrección de esta versión concreta está mayoritariamente sin medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, según nomenclatura A4B; detalles internos no disponibles |
| Parametros totales | 26B (según nombre del modelo) |
| Parametros activos | ~4B (según nomenclatura A4B) |
| Longitud de contexto | 8.192 tokens por petición (preset servido) |
| Tipos de cuantizacion | Q4_K_M (único incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`) |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| Runtime | hrx-loom 0.3.0, `loom-serve` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon 860M (gfx1152) |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su condición de Mixture of Experts con 26B totales y ~4B activos. La etiqueta `gemma4` en la model card sugiere una base derivada de la familia Gemma 4, aunque no se confirma en el texto. No se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. El nombre "Nocturne" y las etiquetas de roleplay y contenido NSFW indican un ajuste fino orientado a conversación creativa y narrativa para adultos.

El paquete de Kilt4832 no modifica los pesos: traduce el GGUF `i1-Q4_K_M_hb16` a programas Loom mediante el flujo `loom-skills`, y añade un preset de ejecución con parámetros concretos (`completion_spin_ns=4294967295` para espera activa de completados de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado). El modo de razonamiento está desactivado por defecto y se activa con `chat_template_kwargs: {"enable_thinking": true}`.

## Capacidades

- Generación de texto conversacional y narrativo, orientado a roleplay y ficción para adultos.
- Modo de razonamiento o "thinking" opcional, desactivado por defecto y activable por petición.
- Tool calling estilo OpenAI (`tools` y `tool_calls`).
- Servidor con API compatible con OpenAI (`/v1/chat/completions`).
- Concurrencia de hasta 4 peticiones simultáneas.
- Soporte de contexto de hasta 8.192 tokens por petición y salida de hasta 4.096 tokens.
- Capacidades multimodales (imagen, audio): no determinadas según la model card.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Idiomas soportados: no disponible.

## Casos de uso

- Roleplay y narrativa interactiva para adultos: el ajuste "Nocturne" y las etiquetas NSFW/roleplay lo orientan a conversaciones de personaje con contexto multi-turno dentro de la ventana de 8.192 tokens.
- Despliegue local en APUs AMD: ejecutable en Ryzen AI Max+ 395 "Strix Halo" y Radeon 860M mediante `loom-serve`, útil para entornos sin GPU dedicada.
- Integración en Lemonade: `lemonade pull Kilt4832/Vesper-26B-A4B-Nocturne-i1-Q4_K_M_hb16-loom` permite incorporarlo a un stack local con API OpenAI.
- Pruebas de agentes con tool calling: la API expone `tools` y `tool_calls`, adecuada para prototipos de asistentes que invocan funciones.
- Generación creativa asistida: escritura de ficción, diálogos y guiones con control de modo razonamiento por petición.
- Evaluación comparativa de runtimes: sirve para medir Loom frente a llama.cpp ROCm/Vulkan en el mismo GGUF sobre hardware AMD integrado.
- Servicio ligero multiusuario: con 4 peticiones concurrentes, adecuado para uso personal o pequeños grupos, no para alta carga.

## Benchmarks y rendimiento

La model card incluye tablas de rendimiento para Radeon 860M (gfx1152) y Strix Halo (gfx1151), pero todos los valores están sin medir para este paquete concreto:

| Métrica (Radeon 860M) | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| decode tok/s, prompt corto | — | — | — |
| decode tok/s, contexto 2k | — | — | — |
| decode tok/s, contexto 32k | — | — | — |
| prefill tok/s, documento 1k | — | — | — |
| prefill tok/s, documento 32k | — | — | — |
| 4 streams, decode agregado | — | — | — |
| decodificación especulativa | n/a | n/a | n/a |

En Strix Halo (gfx1151) los resultados "aún no se han vuelto a medir". En Radeon 860M la puerta de corrección `kernel_tests` figura como "sin evidencia" y `golden`/`compare` como no medidos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: no se indica cifra exacta; un MoE de 26B en Q4_K_M ronda los 15-16 GB de pesos, pero debe confirmarse. El preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon 860M (gfx1152). No se documenta soporte para NVIDIA ni otras GPUs.
- GPU de consumo: el hardware objetivo son APUs integradas AMD con memoria unificada; no se menciona compatibilidad con RTX 4090 u otras GPU dedicadas.
- Despliegue: `loom-serve` (hrx-loom 0.3.0) vía `pipx`, o Lemonade. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Roofline de referencia: 128 GB/s de ancho de banda y 12 TFLOP/s para Radeon 860M (LPDDR5X-8000).
- Latencia y throughput: no medidos para este paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Vesper-26B-A4B-Nocturne (este paquete) | 26B | ~4B | 8.192 | MIT | Loom/GGUF | Solo AMD integrado (gfx1151/gfx1152) |
| ReadyArt/Vesper-26B-A4B-Nocturne-GGUF | 26B | ~4B | no disponible | MIT | GGUF | Checkpoint original; ejecutable en llama.cpp |
| Modelos MoE de ~26B con ~4B activos | ~26B | ~4B | variable | variable | variable | No se dispone de comparativa medida |

No se dispone de datos de rendimiento comparativo medidos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: etiquetas `nsfw` y `not-for-all-audiences`; no apto para despliegues públicos sin filtrado.
- Rendimiento y corrección sin medir: las tablas de la model card están vacías y las puertas `kernel_tests`, `golden` y `compare` figuran como "sin evidencia" en Radeon 860M.
- Contexto limitado a 8.192 tokens por petición en este preset, muy por debajo de lo habitual en modelos actuales.
- Solo hardware AMD integrado: sin soporte documentado para NVIDIA, Apple Silicon ni GPU dedicadas.
- Runtime inmaduro: hrx-loom 0.3.0 y flujo `loom-skills`; menor madurez que llama.cpp o vLLM.
- Idiomas no documentados; riesgo de comportamiento inconsistente fuera del inglés.
- Riesgo de alucinación no evaluado; sin benchmarks de calidad publicados.
- Capacidades multimodales no determinadas.
- Licencia MIT permite uso comercial, pero el contenido NSFW puede incumplir políticas de plataformas de despliegue.
- Repositorio de 0.0 GB y 0 descargas: empaquetado reciente, sin validación comunitaria.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/Kilt4832/Vesper-26B-A4B-Nocturne-i1-Q4_K_M_hb16-loom
- Modelo base GGUF: https://huggingface.co/ReadyArt/Vesper-26B-A4B-Nocturne-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
