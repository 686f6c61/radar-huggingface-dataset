# Kawlyn/ring-mini-2.0-q4_k_m-loom

## Resumen

Ring-mini-2.0 es un modelo de razonamiento de tipo mezcla de expertos (MoE) desarrollado por Ant Group bajo la organizacion `inclusionAI`. Combina 16.000 millones de parametros totales con solo 1.400 millones activos por token, lo que permite ejecutar un modelo de razonamiento en hardware de consumo. Su arquitectura `bailingmoe2` emplea 256 expertos con enrutamiento sigmoide y bias en grupos de 8 (top-4), un experto compartido y una capa densa inicial.

La ficha corresponde a un bundle concreto: `Kawlyn/ring-mini-2.0-q4_k_m-loom`, un paquete nativo de HRX Loom (v0.3.0) para Lemonade Server orientado a GPUs AMD RDNA3 (gfx1103) y RDNA4 (gfx1201). No almacena pesos GGUF propios: `model.json.lock` fija el GGUF cuantizado Q4_K_M de `inclusionAI/Ring-mini-2.0-GGUF` (9,23 GiB) en un commit concreto. El interes inmediato es la ejecucion de un MoE de razonamiento con 32K de contexto en tarjetas graficas AMD consumer, con velocidades de decodificacion medidas de casi 300 tok/s en una RX 9070 XT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`bailingmoe2`), 256 expertos, enrutamiento sigmoide+bias top-4 en grupos de 8, 1 experto compartido, 1 capa densa inicial, RoPE parcial 64/128 |
| Parametros totales | 16B |
| Parametros activos | 1.4B |
| Longitud de contexto | 32K (`chat-16gb`, rows=4); 8K (`chat-8gb`, rows=1) |
| Tipos de cuantizacion | Q4_K_M (perfil unico del bundle) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | HRX Loom v0.3.0 (sin pesos GGUF propios en el repo; apunta a `inclusionAI/Ring-mini-2.0-GGUF`, `Ring-mini-2.0-Q4_K_M.gguf`, 9.23 GiB, commit `e058bacd93ac6566889f6cc810f35cdbc2500e3a`) |

## Arquitectura y entrenamiento

El modelo base es `inclusionAI/Ring-mini-2.0`, un MoE de razonamiento de la familia `bailingmoe2` con 16B de parametros totales y 1.4B activos. La capa MoE reparte 256 expertos en grupos de 8 y selecciona los 4 mejores por token mediante enrutamiento sigmoide con bias, sumando un experto compartido y una capa densa inicial. El modelo usa RoPE parcial con dimension de 64 sobre 128.

El bundle de Kawlyn no entrena ni modifica pesos: es un paquete de inferencia HRX Loom v0.3.0 que fija el GGUF Q4_K_M de terceros y aporta kernels especificos para `gfx12-generic` (RDNA4) y `gfx11-generic` (RDNA3), ademas de dos perfiles de ejecucion (`chat-16gb` con 32K de contexto y rows=4; `chat-8gb` con 8K y rows=1). Los detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto con modo de razonamiento explicito ("Thinking"), indicado en el titulo del bundle.
- Razonamiento multi-paso, segun las etiquetas `reasoning` y `moe`.
- Ejecucion como MoE con solo 1.4B de parametros activos por token, lo que favorece el throughput.
- Soporte de contexto de 32K en el perfil `chat-16gb` (perfil `chat-8gb` limitado a 8K).
- Generacion de codigo (se reportan tasas de decodificacion especificas para tareas de ensayo y de codigo).
- Integracion con Lemonade Server (`lemonade pull`) y kernels optimizados para AMD RDNA3/RDNA4.
- Tool calling, function calling, soporte de agentes, vision, audio y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento en estacion de trabajo AMD: con una RX 9070 XT y el perfil `chat-16gb`, el modelo cabria con pico de VRAM de 12,18 GiB y 32K de contexto, generando a ~285 tok/s, adecuado para asistentes locales interactivos.
- Generacion de codigo local: la tasa de decodificacion en tareas de codigo alcanza 292,3 tok/s en la prueba publicada, lo que permite completar funciones y responder en bucles rapidos sobre un IDE local.
- Ejecucion en equipos con poca VRAM (`chat-8gb`, 8K de contexto): util para revision de documentos cortos y clasificacion con razonamiento en GPUs de 8 GB.
- Portatiles o APUs AMD con Radeon 780M: la prueba de Vulkan1 en iGPU reporta 44-44,7 tok/s de decodificacion y 1.173 tok/s de prefill a 1K, viable para agentes locales ligeros y resumenes.
- Procesamiento por lotes de prompts largos: el prefill de 14.320 tok/s a 1K y 16.976 tok/s a 8K en la RX 9070 XT permite tragar documentos extensos antes de responder.
- Integracion en Lemonade Server: `lemonade pull Kawlyn/ring-mini-2.0-q4_k_m-loom` permite desplegar el modelo en un servidor local con backend AMD y comparar perfiles de contexto al vuelo.
- Evaluacion de eficiencia energetica: el perfil Vulkan de la prueba reporta 2,804 tok/s/W a 89,1 W en la RX 9070 XT, relevante para despliegues en equipos con presupuesto termico ajustado.

## Benchmarks y rendimiento

Los datos disponibles son de throughput y carga de Lemonade Server 2026.51.5 con este bundle, no de calidad de tareas (no hay MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada).

| Metrica | RX 9070 XT · Loom v0.3.0 | RX 9070 XT · ROCm b12973 | RX 9070 XT · Vulkan0 | Radeon 780M iGPU · Vulkan1 |
|---|---:|---:|---:|---:|
| Carga en frio | 1,67 s | 5,83 s | 6,03 s | 8,94 s |
| Decodificacion (ensayo / codigo) | 285,6 / 292,3 tok/s | 197,3 / 229,4 tok/s | 258,9 / 261,2 tok/s | 44,0 / 44,7 tok/s |
| Prefill 1K / 8K | 14.320 / 16.976 tok/s | 9.922 / 10.277 tok/s | 7.051 / 8.477 tok/s | 1.173 tok/s (1K) |
| Eficiencia energetica | 1,218 tok/s/W (218,6 W) | 1,289 tok/s/W (163,4 W) | 2,804 tok/s/W (89,1 W) | no disponible (APU) |
| VRAM pico | 12,18 GiB | 12,50 GiB | 12,11 GiB | no disponible (GTT+UMA) |

## Requisitos de hardware

- VRAM estimada: ~12,1-12,5 GiB en los perfiles expuestos segun la prueba (Q4_K_M de 9,23 GiB de pesos mas cache KV). El perfil `chat-8gb` con 8K de contexto y rows=1 esta pensado para equipos de 8 GB.
- GPUs probadas: AMD RX 9070 XT (RDNA4, `gfx1201`) en los backends Loom, ROCm y Vulkan; iGPU Radeon 780M (RDNA3, `gfx1103`) via Vulkan1.
- Cabe en GPU consumer: si, en RX 9070 XT con el perfil `chat-16gb` (32K) y en iGPUs como Radeon 780M con el perfil `chat-8gb`. GPUs NVIDIA/A100/H100 no estan cubiertas por este bundle.
- Despliegue: Lemonade Server con HRX Loom v0.3.0 (`lemonade pull Kawlyn/ring-mini-2.0-q4_k_m-loom`). Otros backends (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este bundle.
- Latencia y throughput estimados: carga en 1,67 s; decodificacion 285,6-292,3 tok/s; prefill 14.320-16.976 tok/s en RX 9070 XT. El backend Vulkan0 de la prueba es mas eficiente energeticamente (2,804 tok/s/W).

## Comparativa con modelos similares

No hay comparativas directas con modelos similares en la informacion proporcionada. Lo unico comparable son los tres backends probados para el mismo modelo y GPU:

| Configuracion | Parametros | Contexto | Decodificacion (ensayo/codigo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom v0.3.0 (este bundle) | 16B totales / 1.4B activos | 32K (`chat-16gb`) | 285,6 / 292,3 tok/s | MIT | Hugging Face (Kawlyn) |
| ROCm b12973 (mismo modelo) | 16B / 1.4B | no disponible | 197,3 / 229,4 tok/s | MIT | Lemonade Server, ROCm |
| Vulkan0 (mismo modelo) | 16B / 1.4B | no disponible | 258,9 / 261,2 tok/s | MIT | Lemonade Server, Vulkan |

## Limitaciones y advertencias

- El bundle solo cubre GPUs AMD RDNA3/RDNA4 (`gfx11`, `gfx12`); no hay kernels ni pruebas para NVIDIA ni para aceleradores de centro de datos.
- No incluye los pesos: depende de que el GGUF `inclusionAI/Ring-mini-2.0-GGUF` este accesible en el commit fijado (`e058bacd93ac6566889f6cc810f35cdbc2500e3a`). Si el repo upstream cambia o se elimina, el bundle deja de resolverse.
- La cuantizacion es unica (Q4_K_M) y se espera una degradacion respecto al modelo en precision completa, aunque no se reportan evaluaciones de calidad.
- El bundle tiene 0 descargas y 0 likes, y fue creado en la misma fecha de consulta: es un artefacto sin validacion comunitaria.
- No hay datos sobre sesgos, idiomas, alucinacion ni evaluaciones de seguridad; la licencia MIT del bundle no sustituye a la licencia del modelo base.
- Las metricas de rendimiento son de un unico equipo y una unica version de Lemonade Server; no son extrapolables a otros sistemas.
- El perfil `chat-8gb` recorta el contexto a 8K, lo que limita tareas que requieran ventanas mayores.
- El resultado de busqueda web encontrado (una guia sobre rejuntado de azulejos) no guarda relacion con el modelo y no se ha utilizado.

## Enlaces

- [Hugging Face: Kawlyn/ring-mini-2.0-q4_k_m-loom](https://huggingface.co/Kawlyn/ring-mini-2.0-q4_k_m-loom)
- Modelo base en Hugging Face: `inclusionAI/Ring-mini-2.0` (URL no disponible en la informacion proporcionada)
- Repo GGUF referenciado: `inclusionAI/Ring-mini-2.0-GGUF`, archivo `Ring-mini-2.0-Q4_K_M.gguf` (URL no disponible en la informacion proporcionada)
- Paper, blog, repositorio y demo: no disponibles
