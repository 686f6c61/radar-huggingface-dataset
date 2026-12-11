# arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit

## Resumen

Hy-Memory-30B-A3B-LibreChat-MLX-4bit es una exportación cuantizada a 4 bits para Apple Silicon (formato MLX) de un modelo especializado de 30.064.719.872 parámetros totales con arquitectura MoE (30B-A3B, del linaje Hunyuan). Lo desarrolla arvedo (cdemy GmbH) como parte del proyecto independiente LibreMemo, derivado del checkpoint NVFP4 `arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4` y, en última instancia, del modelo base `tencent/Hy-Memory-30B-A3B` con licencia Apache-2.0.

No es un asistente conversacional generalista: está afinado específicamente para dos tareas de LibreChat, la actualización de memoria de conversación (operaciones `set_memory` y `delete_memory`) y la generación de títulos de conversación en 28 idiomas. Su función principal es actuar como modelo profesor para destilar trazas de entrenamiento hacia un estudiante mucho más pequeño (`LibreMemo_1.8B_E312.7M-642.0M`), de modo que la inferencia en producción no requiera ejecutar un MoE de 30B solo para gestionar memoria y títulos.

El checkpoint publicado corresponde a la iteración `v2-clean-b4` (`b4-dpo`), exportada a 4.502 bpw (16,93 GB / 15,77 GiB) desde el checkpoint dequantizado `ckpt_dpo_best.pt`. Es relevante ahora porque permite a contribuidores con Mac generar trazas sintéticas de entrenamiento en hardware de consumo, sin depender de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `hy_v3`), transformer con mezcla de expertos |
| Parametros totales | 30.064.719.872 |
| Parametros activos | 3B (según denominación A3B; cifra exacta no disponible) |
| Longitud de contexto | 131.072 tokens (tier `longctx_first`, ≥48 GB de RAM unificada); 32.768 tokens (tier `standard`, 24–32 GB) |
| Tipos de cuantizacion | 4-bit MLX (4.502 bpw); existe variante NVFP4 (vLLM) y GGUF Q4_K_M (llama.cpp) |
| Idiomas soportados | 28: en, de, zh, fr, es, it, pt, nl, pl, ja, ko, ar, ru, uk, tr, vi, hi, id, sv, cs, el, hu, ro, da, fi, no, bg, sk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx`; GGUF y NVFP4 en repos hermanos |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de 30B parámetros totales y aproximadamente 3B activos por token, identificado con la arquitectura `hy_v3` en MLX. Deriva del modelo `tencent/Hy-Memory-30B-A3B` (Apache-2.0) y ha sido afinado por arvedo en varias iteraciones (`b2`, `b3-sft`, `b4-sft` y finalmente `b4-dpo`, la publicada), con una etapa de DPO tras el SFT. El entrenamiento se apoya en el dataset auditado `arvedo/librememo-v2-teacher-training-data` y en el pipeline de datos sintéticos `arvedo/librememo-v2-synth-factory`.

La innovación principal no está en la arquitectura del profesor, sino en su papel en el pipeline de destilación: el modelo genera trazas de alta calidad que alimentan a un estudiante de tipo Looped Per-Layer Embeddings (Looped PLE), `DDPLQwen4ExpForCausalLM`, con tokenizer propio. El estudiante descarga unos 1,47B parámetros de embeddings a RAM o NVMe y mantiene solo unos 343,9M de pesos activos en VRAM, reutilizando un núcleo compartido de 12 capas entre 1 y 3 veces por token. El profesor incluye además un mecanismo de "reasoning effort" y emite etiquetas think, por lo que la model card recomienda no fijar `max_tokens` para permitir que el razonamiento y las llamadas a herramientas terminen de forma natural.

## Capacidades

- Actualización de memoria de conversación mediante operaciones estructuradas `set_memory` y `delete_memory`, con claves válidas configurables (`user_preferences`, `conversation_context`, `personal_information`, `learned_facts`).
- Generación de títulos de conversación en 28 idiomas, incluidos casos de entrada corta.
- Llamada a herramientas (tool calling) en formato estructurado, evaluada en el gate 6b.
- Control de "reasoning effort" (gate 6c), con capacidad de ajustar el nivel de razonamiento.
- Disciplina de operación cero (zero-op): decidir cuándo no debe realizarse ninguna operación de memoria (gate 6a).
- Manejo de prompts largos (gate 6e) gracias a la ventana de contexto extendida.
- Capacidades multilingües no inglesas (gate 6f) en los 28 idiomas declarados.
- Generación de trazas de entrenamiento para el pipeline de destilación LibreMemo.
- No es un asistente general: no se le atribuyen capacidades de visión, audio ni chat abierto.

## Casos de uso

- Gestión automática de memoria en LibreChat: el modelo recibe el historial y decide qué hechos persistir o borrar mediante `set_memory` y `delete_memory`, manteniendo un límite de 2.000 tokens de memoria personalizada.
- Titulación automática de conversaciones: integrado como `titleModel` con `titleMethod: structured`, genera títulos concisos en cualquiera de los 28 idiomas soportados, incluidos prompts muy cortos.
- Generación de trazas sintéticas para destilación: contribuidores con Mac ejecutan `scripts/mac_m4_contribute.sh` para producir datos que alimentan el estudiante LibreMemo 1.8B, reduciendo el coste frente a usar GPUs de centro de datos.
- Personalización de asistentes con memoria de usuario: las claves de memoria permiten almacenar preferencias, información personal y hechos aprendidos para que el agente los recupere en turnos posteriores.
- Filtrado de operaciones innecesarias en pipelines de agentes: la disciplina zero-op evita escrituras de memoria redundantes o incorrectas, lo que reduce el ruido en sistemas con muchos turnos.
- Evaluación y ajuste de políticas de memoria: al ser un profesor con gates medibles, sirve para validar reglas de memoria antes de desplegar el estudiante ligero en producción.
- Prototipado local en Apple Silicon: con 48 GB o más de RAM unificada se puede servir vía `mlx_lm.server` con contexto de 131.072 tokens para pruebas de integración con LibreChat.

## Benchmarks y rendimiento

Resultados publicados sobre 500 muestras no vistas del gate 6 del checkpoint padre NVFP4 (el checkpoint MLX no tiene aún benchmark de paridad dedicado):

| Gate | v2-clean-b2 | v2-clean-b3 (b3-sft) | v2-clean-b4 (b4-sft) | v2-clean-b4 (b4-dpo, publicado) |
|---|---|---|---|---|
| 6a Zero-Op Discipline | 93,06% (134/144) | 88,89% (128/144) | 75,00% | 87,50% (126/144) |
| 6b Tool Calls | 63,12% (101/160) | 68,12% (109/160) | 63,75% | 65,62% (105/160) |
| 6c Reasoning Effort | 99,40% (497/500) | 99,80% (499/500) | 100,00% | 100,00% (500/500) |
| 6d 28-Lang Titles | 93,88% (184/196) | 97,96% (192/196) | 97,96% | 97,96% (192/196) |
| 6e Long Prompt (Q4) | 69,05% (87/126) | 73,02% (92/126) | 61,11% | 69,05% (87/126) |
| 6f Multilingual (Non-EN) | 83,66% (389/465) | 85,81% (399/465) | 80,00% | 84,52% (393/465) |
| 6m Short-Input Titles | — | — | 87,50% (7/8) | 100,00% (8/8) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: el checkpoint MLX ocupa 16,93 GB (15,77 GiB) en disco; en Apple Silicon se carga en memoria unificada.
- Equipos recomendados: Mac con M1/M2/M3/M4 Max o Ultra y 48 GB o más de RAM unificada para contexto de 131.072 tokens (tier `longctx_first`); M1/M2/M3/M4 Pro con 24–32 GB para contexto de 32.768 tokens (tier `standard`).
- No cabe en GPUs de consumo con poca VRAM (por ejemplo, RTX 4090 de 24 GB) en formato MLX; para esas GPUs existe la variante GGUF Q4_K_M vía llama.cpp o la NVFP4 vía vLLM.
- Despliegue: `mlx_lm.server` (requiere soporte de la arquitectura `hy_v3` en mlx-lm) o `BACKEND=llamacpp` con el GGUF Q4_K_M sobre Apple Metal. Integración con LibreChat mediante endpoint compatible con OpenAI (`baseURL: http://127.0.0.1:8080/v1`).
- Latencia y throughput: no disponibles. El benchmark de paridad Apple Metal frente a NVFP4 está pendiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia |
|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-MLX-4bit | 30B totales, ~3B activos | 131.072 / 32.768 según RAM | MLX 4-bit (Apple Silicon) | Apache-2.0 |
| Hy-Memory-30B-A3B-LibreChat-NVFP4 | 30B totales, ~3B activos | no disponible | NVFP4 (vLLM) | Apache-2.0 |
| Hy-Memory-30B-A3B-LibreChat-GGUF | 30B totales, ~3B activos | no disponible | GGUF Q4_K_M (llama.cpp) | Apache-2.0 |
| LibreMemo_1.8B_E312.7M-642.0M (estudiante) | ~1,8B totales, ~343,9M activos | no disponible | Looped PLE, tokenizer propio | no disponible |

Los tres primeros son el mismo modelo en distintos formatos de cuantización; el estudiante es el destino del pipeline de destilación y no un competidor directo. No se dispone de comparativas con modelos de propósito general de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente general: la model card indica explícitamente que solo gestiona memoria y títulos de LibreChat; usarlo como chat abierto dará resultados pobres.
- El benchmark de paridad Apple Metal frente a NVFP4 está pendiente, por lo que el rendimiento real del checkpoint MLX no está validado con las mismas 500 muestras.
- El gate 6b (tool calls) se sitúa en 65,62%, y el gate 6e (prompt largo) en 69,05%: hay margen de error apreciable en llamadas a herramientas y prompts extensos.
- El gate 6a (zero-op) bajó del 93,06% en b2 al 87,50% en b4-dpo: puede producir operaciones de memoria innecesarias en algunos casos.
- Riesgo de alucinación en la generación de títulos y en la extracción de hechos de memoria, especialmente con entradas ambiguas o muy cortas.
- El soporte de `hy_v3` en mlx-lm puede no estar disponible en todas las versiones; sin él hay que recurrir al backend llama.cpp con el GGUF.
- Requiere hardware Apple Silicon con RAM unificada suficiente; no es desplegable en GPUs convencionales en este formato.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto LibreMemo es independiente y no está afiliado ni respaldado por Tencent, Alibaba ni el equipo Qwen.
- El modelo base y el proyecto dependen de un pipeline de datos sintéticos y de un estudiante aún en fase de preentrenamiento (objetivo de 10B y 30B tokens), por lo que el ecosistema puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit
- Variante NVFP4 (vLLM): https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4
- Variante GGUF (llama.cpp): https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF
- Dataset de entrenamiento limpio: https://huggingface.co/datasets/arvedo/librememo-v2-training-data
- Dataset de profesor auditado: https://huggingface.co/datasets/arvedo/librememo-v2-teacher-training-data
- Dataset de trazas sintéticas: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- Tokenizer del estudiante: https://huggingface.co/arvedo/librememo-v2-tokenizer
- Repositorio GitHub del proyecto: https://github.com/Arvedo/librememo
- Script de contribución para Mac: https://github.com/Arvedo/librememo/blob/main/scripts/mac_m4_contribute.sh
- Modelo base original: https://huggingface.co/tencent/Hy-Memory-30B-A3B
- cdemy GmbH: https://cdemy.de/
