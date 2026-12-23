# MindDex/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es un modelo de lenguaje de 0,8 mil millones de parámetros desarrollado por Alibaba (Qwen) y convertido por MindDex al formato LiteRT-LM (`.litertlm`) para inferencia on-device con el runtime LiteRT-LM de Google. El paquete contiene únicamente el decodificador de texto del checkpoint original, que es multimodal: se han descartado la torre de visión y las cabezas MTP, siguiendo el contrato de carga text-only de `Qwen3_5ForCausalLM`.

La relevancia de esta conversión radica en que es, según el autor, la primera versión de Qwen3.5 en formato LiteRT y el primer modelo híbrido basado en gated-delta-net servido por el runtime LiteRT-LM publicado. Además, desde la actualización del 13 de agosto de 2026, el grafo delega completamente en la GPU del dispositivo, con una decodificación aproximadamente 2,8 veces más rápida que en CPU.

La arquitectura es híbrida: bloques de GatedDeltaNet (atención lineal con regla delta con compuerta) intercalados con bloques de atención completa con compuerta. El modelo está pensado para despliegue en móviles y equipos de escritorio con aceleración GPU, con un tamaño de repositorio de 6,2 GB que incluye múltiples variantes cuantizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: GatedDeltaNet (atención lineal con regla delta con compuerta) + atención completa con compuerta |
| Parámetros totales | 0,8B (modelo base Qwen/Qwen3.5-0.8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens de presupuesto KV en las 6 capas de atención; las 18 capas lineales usan estado recurrente de tamaño constante |
| Tipos de cuantización | int8 dinámico (wi8/afp32), mixed 4/8-bit con Hadamard H=1024, int8 con composites GPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), pesos externos en algunas variantes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura híbrida de Qwen3.5: 18 capas de atención lineal GatedDeltaNet intercaladas con 6 capas de atención completa con compuerta. Las capas lineales mantienen un estado recurrente y de convolución de tamaño constante por capa en lugar de una caché KV creciente, por lo que el consumo de memoria permanece prácticamente plano respecto a la longitud de contexto; solo las 6 capas de atención completa conservan caché KV, con un presupuesto de 4096 tokens en este paquete.

La conversión a LiteRT-LM reexpresa el kernel de chunk de la regla delta con compuerta en una forma sin padding y de rango ≤ 4, que el delegado GPU ejecuta correctamente. El grafo delega por completo en la GPU y requiere activaciones en fp32, lo que el bundle declara explícitamente. Durante la reescritura se detectó un error de cálculo del delegado GPU en una forma de operación concreta, reportado upstream como LiteRT#9272; el kernel actual evita esa forma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en el decodificador (la torre de visión del checkpoint original no está incluida en este paquete de texto).
- Razonamiento y generación de código y matemáticas, heredados del modelo base Qwen3.5-0.8B.
- Ejecución on-device con delegación completa en GPU en LiteRT-LM (macOS, iPhone 17 Pro con Metal, Galaxy S26 con Snapdragon).
- Soporte de etiquetas think del modelo base (el paquete declara `<|im_end|>` y `<|endoftext|>` como tokens de parada).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de texto en móvil sin conexión: el modelo cabe en un dispositivo de gama alta y mantiene memoria casi constante con la longitud de contexto gracias a las 18 capas de atención lineal, lo que permite conversaciones multi-turno en iPhone 17 Pro o Galaxy S26 con decodificación de 35 a 46 tok/s.
- Autocompletado y generación de texto en aplicaciones Android: integrable mediante el runtime LiteRT-LM (`com.google.ai.edge.litert:litert`) con delegación GPU completa, sin depender de servicios en la nube.
- Procesamiento de documentos en el dispositivo: con 4096 tokens de presupuesto KV en las capas de atención y estado recurrente constante, es adecuado para resumir y extraer información de documentos cortos en local.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, evita el envío de datos a servidores externos, útil en entornos sanitarios o corporativos.
- Prototipado de pipelines híbridos GatedDeltaNet: sirve como referencia para desarrolladores que quieran evaluar arquitecturas de atención lineal en GPU móvil con LiteRT-LM.
- Inferencia en Mac con Apple Silicon: en Mac Studio M4 Max alcanza 126,2 tok/s de decodificación y 1891 tok/s de prefill, adecuado para pruebas locales y desarrollo de aplicaciones de escritorio.
- Evaluación de cuantización mixta 4/8-bit: la variante `mixed48_h1024` permite medir el compromiso entre tamaño y calidad en dispositivos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se han publicado mediciones de rendimiento en dispositivo:

| Dispositivo | Backend | Decodificación | Prefill | TTFT |
|---|---|---|---|---|
| Galaxy S26 (LiteRT-LM 0.16.0) | GPU | 35,1 tok/s | 551 tok/s | 400 ms |
| iPhone 17 Pro (LiteRT-LM 0.16.0) | GPU | 45,7 tok/s | 588 tok/s | 1,68 s |
| Mac Studio M4 Max (LiteRT-LM 0.16.0) | GPU | 126,2 tok/s | 1891 tok/s | 154 ms |

Las mediciones se realizaron sobre el archivo VL antes de su recuantización del 12 de octubre de 2026 (sha256 `e3360b65…`). En macOS e iPhone 17 Pro (Metal), la decodificación en GPU es aproximadamente 2,8 veces más rápida que en CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 6,2 GB e incluye múltiples variantes. La variante recomendada `mixed48_h1024` usa pesos mixtos 4/8-bit con Hadamard H=1024 y pesos externos.
- GPU recomendadas: GPU integrada de Galaxy S26 (Snapdragon), GPU de iPhone 17 Pro (Metal) y GPU de Mac Studio M4 Max; el grafo delega completamente en GPU.
- Cabe en consumer GPU y dispositivos móviles de gama alta; requiere activaciones fp32 para ejecución en GPU, con el coste de memoria correspondiente.
- Opciones de despliegue: LiteRT-LM ≥ 0.20.0 para `mixed48_h1024` y `dynamic_wi8_afp32`; LiteRT-LM 0.19.x para `int8` y `int8_gpu_composite_v0190`; LiteRT-LM 0.20.0 a 0.21.0 para `int8_fast_prefill_gpu_composite_v0200`; LiteRT-LM 0.21.0 para `int8_gpu_composite_v0200` (con el paquete Python `litert-lm-api`).
- Latencia y throughput: ver tabla de benchmarks (35 a 126 tok/s de decodificación según dispositivo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (MindDex, LiteRT-LM) | 0,8B | 4096 tokens KV en 6 capas de atención; estado constante en 18 capas lineales | Apache 2.0 | `.litertlm` | Hugging Face |
| Qwen/Qwen3.5-0.8B (original) | 0,8B | No disponible | Apache 2.0 | Safetensors (no confirmado) | Hugging Face |
| Otros modelos de 0,8B on-device | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Este paquete es solo el decodificador de texto: la torre de visión y las cabezas MTP del checkpoint original están descartadas, por lo que no procesa imágenes.
- La ejecución en GPU requiere activaciones fp32, con un coste de memoria que el autor señala explícitamente en sus notas.
- Existe un error conocido del delegado GPU de LiteRT en una forma de operación (reportado como LiteRT#9272); el kernel actual evita esa forma, pero conviene verificar en versiones futuras del runtime.
- La ruta GPU en Android de `Qwen3.5-0.8B_int8.litertlm` y `Qwen3.5-0.8B-VL_int8.litertlm` tiene problemas de runtime conocidos documentados por el autor.
- La variante `mixed48_h1024` requiere LiteRT-LM ≥ 0.20.0; LiteRT-LM 0.19.2 falla con error en ambos backends.
- El presupuesto KV de 4096 tokens en las capas de atención limita el contexto efectivo en tareas que requieran atención global sobre secuencias largas.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; al ser un modelo de 0,8B, la fiabilidad en tareas complejas es limitada.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MindDex/Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue LiteRT#9272: https://github.com/google-ai-edge/LiteRT/issues/9272
- Ficha edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-0.8b-vl-int8/CARD.md
- Benchmark de runtimes en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
