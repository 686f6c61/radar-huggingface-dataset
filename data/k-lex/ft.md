# k-lex/ft

## Resumen

k-lex/ft es un repositorio de artefactos para Pocketline, una aplicación móvil que ejecuta modelos de lenguaje en el propio dispositivo (on-device). No contiene pesos de entrenamiento ni checkpoints propios: aloja ficheros LiteRT-LM (`.litertlm`) y adaptadores LoRA (`.lora.tflite`) que la app descarga y verifica por tamaño y SHA-256 antes de usarlos. Los artefactos se construyen sobre dos modelos base: Qwen3-0.6B y Gemma 4 E2B, ambos con licencia Apache-2.0.

El repositorio cubre dos funciones concretas de la app: el análisis de notificaciones bancarias (parseo de importes, comercios y fechas) y un chat asesor con contrato de salida definido (`advisor-v3`, `advisor-v6`). Los adaptadores LoRA, de rango 32 y aplicados únicamente a las proyecciones de atención (q, k, v, o), se entrenaron en experimentos internos (exp-017, exp-031, exp-033) y se distribuyen junto a un manifiesto que documenta modelo base, contrato y métricas de calidad.

La relevancia de este repositorio es práctica: ejemplifica un patrón de despliegue on-device con cuantización int8/q4, caché KV configurable (1024 o 2048 tokens) y adaptadores LoRA intercambiables por tarea, con mediciones reales de latencia en iPhone y Pixel 8 Pro. El motor utilizado es Google LiteRT-LM (v0.20.1 para los ficheros Qwen3, v0.21.0 para Gemma 4 E2B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-0.6B y Gemma 4 E2B) con adaptadores LoRA rango 32 en atención (q, k, v, o) |
| Parametros totales | No disponible en el repositorio; el modelo base Qwen3-0.6B tiene 0,6 mil millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en el fichero base Qwen3; 2048 tokens de caché KV (entrada hasta 1792, salida hasta 256) en la variante `kv2048` |
| Tipos de cuantizacion | int8 (Qwen3, fichero `wi8`); q4_0 QAT de Google (Gemma 4 E2B) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) y adaptadores LoRA en `.tflite`; manifiestos `.manifest.json` |

Tamaños de fichero declarados en la model card:

| Fichero | Bytes |
|---|---|
| `llm/qwen3-0.6b-slots-r32-wi8.litertlm` | 636.315.456 |
| `llm/qwen3-0.6b-slots-r32-wi8-kv2048.litertlm` | 636.315.456 |
| `llm/adapters/push-2026-12-08.lora.tflite` | 36.765.696 |
| `llm/adapters/advisor-v3-2026-12-10.lora.tflite` | 36.765.696 |
| `llm/gemma4-e2b-qat-q4-slots-r32.litertlm` | 2.691.916.432 |
| `llm/adapters/push-gemma4-2026-12-21.lora.tflite` | 42.926.080 |
| `llm/adapters/advisor-v6-gemma4-2026-12-20.lora.tflite` | 42.926.080 |

## Arquitectura y entrenamiento

Los artefactos son conversiones, no reentrenamientos del modelo base: los pesos de Qwen3-0.6B y Gemma 4 E2B son de sus autores originales y solo los adaptadores LoRA son propios. Cada adaptador se aplica exclusivamente a las matrices de atención (q, k, v, o) con rango 32, lo que mantiene el tamaño del adaptador en torno a 37-43 MB frente a los 636 MB del base Qwen3 o los 2,69 GB del base Gemma 4 E2B en q4_0.

El motor de ejecución es LiteRT-LM de Google, con dos versiones documentadas: v0.20.1 para los ficheros Qwen3 y v0.21.0 para Gemma 4 E2B. La plantilla de chat usada con Gemma 4 E2B es `<|turn>system\n{system}<turn|>\n<|turn>user\n{user}<turn|>\n<|turn>model\n`, sin token BOS. La variante `kv2048` amplía la caché KV a 2048 tokens para el chat asesor, mientras que el adaptador de notificaciones bancarias mantiene el base de 1024 tokens.

Los adaptadores se entrenaron en experimentos numerados: exp-017 (paso 1046) para `advisor-v3` sobre Qwen3-0.6B; exp-031 (paso 1742) para `advisor-v6` sobre Gemma 4 E2B; y exp-033 (paso 1383) para el adaptador de notificaciones sobre Gemma 4 E2B. No se documentan datos de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Análisis de notificaciones bancarias: extracción estructurada de importes, comercios y fechas según el contrato de la app.
- Chat asesor con contrato de salida `advisor-v3` / `advisor-v6`: importes tal como se dicen, mes del plan nombrado y campo `last_call`.
- Ejecución on-device en teléfono mediante LiteRT-LM, sin dependencia de servidor.
- Intercambio de adaptadores LoRA por tarea sobre un mismo modelo base (dos roles: notificaciones y asesor).
- Caché KV configurable (1024 o 2048 tokens) para ajustar contexto y memoria.
- Verificación de integridad por tamaño y SHA-256 antes de cargar cada fichero.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Análisis de notificaciones bancarias en el móvil: el adaptador `push-gemma4-2026-12-21.lora.tflite` parsea notificaciones entrantes y extrae importe, comercio y fecha; con 2668/2864 aciertos exactos en el conjunto de test, es adecuado para un flujo de registro automático de gastos sin salir del dispositivo.
- Chat asesor financiero integrado en la app: el adaptador `advisor-v6-gemma4-2026-12-20.lora.tflite` responde con el contrato `advisor-v6` (importes tal como se dicen, mes del plan, `last_call`), con 395/418 aciertos en dev y latencia p50 de 1,80 s en iPhone (17,9 tok/s) y 3,43 s en Pixel 8 Pro (9,0 tok/s).
- Despliegue en dispositivos de gama media con presupuesto de memoria ajustado: la variante Qwen3-0.6B en int8 ocupa 636 MB y permite mantener dos roles con adaptadores de 37 MB cada uno, útil cuando no cabe el base Gemma 4 E2B de 2,69 GB.
- Versionado de comportamiento por contrato: el manifiesto `.manifest.json` de cada adaptador permite fijar base, experimento y calidad, lo que facilita auditar qué versión del asesor está activa en cada build de la app.
- Evaluación de calidad en escritorio antes de publicar: el repositorio documenta mediciones en Mac con MLX greedy (217/312 en el test agrupado de `advisor-v3`, 141/179 en dev) y LiteRT CPU (156/179 respuestas dev idénticas a MLX), un flujo replicable para validar adaptadores antes de subirlos al teléfono.
- Integración en pipelines de CI de la app: la verificación por SHA-256 y tamaño de cada fichero permite detectar artefactos corruptos o sustituidos antes de empaquetar una release.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Notificaciones, exact match en test | 2668/2864 | Adaptador Gemma 4 E2B (exp-033) |
| Notificaciones, exact match en test | 2499/2864 | Adaptador Qwen3-0.6B (referencia) |
| Asesor `advisor-v6`, dev | 395/418 | Adaptador Gemma 4 E2B (exp-031) |
| Asesor `advisor-v3`, test agrupado | 217/312 | MLX greedy, en Mac |
| Asesor `advisor-v3`, dev | 141/179 | MLX greedy, en Mac |
| `advisor-v3`, paridad LiteRT CPU vs MLX | 156/179 idénticas | LiteRT CPU en Mac |
| Latencia asesor en iPhone | p50 1,80 s; 17,9 tok/s | Medición en teléfono |
| Latencia asesor en Pixel 8 Pro | p50 3,43 s; 9,0 tok/s | Medición en teléfono |

No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; las métricas publicadas son específicas de las dos tareas de la app.

## Requisitos de hardware

- VRAM/RAM: el base Qwen3-0.6B int8 ocupa 636 MB en disco; el base Gemma 4 E2B q4_0 ocupa 2,69 GB. A ello se suman 37-43 MB por adaptador LoRA y la caché KV (1024 o 2048 tokens).
- GPU recomendadas: no se documentan; el despliegue objetivo es móvil con LiteRT-LM (iPhone y Pixel 8 Pro medidos).
- Consumer GPU: no se documenta soporte; el formato `.litertlm` está orientado a LiteRT-LM, no a CUDA.
- Opciones de despliegue: LiteRT-LM v0.20.1 (ficheros Qwen3) y v0.21.0 (Gemma 4 E2B); para evaluación en escritorio se menciona MLX greedy en Mac y LiteRT CPU.
- Latencia y throughput: asesor en iPhone p50 1,80 s y 17,9 tok/s; en Pixel 8 Pro p50 3,43 s y 9,0 tok/s. Las mediciones en teléfono del `advisor-v3` sobre Qwen3 no estaban hechas en el momento de la model card.

## Comparativa con modelos similares

| Aspecto | k-lex/ft (Qwen3-0.6B) | k-lex/ft (Gemma 4 E2B) | Qwen3-0.6B base | Gemma 4 E2B-it base |
|---|---|---|---|---|
| Parametros | 0,6 mil millones (base) | No disponible | 0,6 mil millones | No disponible |
| Contexto | 1024 / 2048 tokens KV | No disponible | No disponible en la información | No disponible en la información |
| Cuantizacion | int8 | q4_0 QAT | No disponible | No disponible |
| Adaptadores | LoRA r32 atención | LoRA r32 atención | No | No |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | Apache-2.0 (Gemma 4 license) |
| Formato | `.litertlm` + `.lora.tflite` | `.litertlm` + `.lora.tflite` | safetensors (no confirmado aquí) | safetensors (no confirmado aquí) |
| Calidad notificaciones | 2499/2864 | 2668/2864 | No aplica | No aplica |
| Calidad asesor | 217/312 (advisor-v3, test) | 395/418 (advisor-v6, dev) | No aplica | No aplica |

La comparativa relevante es entre las dos generaciones del propio repositorio: Gemma 4 E2B mejora el exact match de notificaciones (2668 frente a 2499 sobre 2864) a costa de un base 4,2 veces mayor (2,69 GB frente a 636 MB). No se dispone de comparación con otros modelos on-device de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de entrenamiento ni checkpoints; solo artefactos de inferencia y adaptadores. No sirve como fuente para reproducir el entrenamiento.
- Las métricas de calidad del `advisor-v3` se midieron en Mac con MLX greedy, no en teléfono; la model card indica explícitamente que las mediciones en teléfono no estaban hechas.
- Las métricas de `advisor-v3` (test 217/312) y `advisor-v6` (dev 395/418) no son directamente comparables: distinto conjunto y distinto contrato.
- La longitud de contexto está limitada a 1024 tokens en el base de notificaciones y a 2048 tokens de caché KV (1792 de entrada, 256 de salida) en la variante del asesor; no es apta para conversaciones largas.
- Los idiomas soportados no están documentados.
- El formato `.litertlm` y los adaptadores `.tflite` están ligados a LiteRT-LM; no hay evidencia de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El uso comercial está amparado por Apache-2.0 en el base Qwen3 y por la Gemma 4 license en el base Gemma 4 E2B; conviene revisar esta última por sus términos específicos.
- Los ficheros Qwen3 se mantienen para versiones antiguas de la app; la app migra ambos roles a Gemma 4 E2B, por lo que el soporte de los artefactos Qwen3 puede quedar obsoleto.
- Riesgo de alucinación en extracción estructurada: el contrato de salida reduce pero no elimina errores de parseo (2668/2864 exactos implica 196 fallos en test con Gemma 4 E2B).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/k-lex/ft
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
