# litert-community/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B en formato LiteRT-LM es una conversión del checkpoint base Qwen/Qwen3.5-0.8B de Alibaba a `.litertlm`, el formato de inferencia on-device de Google LiteRT-LM (el runtime sucesor de TensorFlow Lite). El paquete está mantenido por `litert-community` y su objetivo es ejecutar un modelo híbrido de 0,8 mil millones de parámetros directamente en móviles, portátiles y equipos de escritorio con GPU integrada, sin servidores ni dependencias de nube.

La arquitectura subyacente es híbrida: bloques GatedDeltaNet (atención lineal con regla delta con compuerta) intercalados con bloques de atención completa con compuerta. En esta variante de 0,8B hay 18 capas de atención lineal y 6 de atención completa. Los bloques lineales mantienen un estado recurrente de tamaño constante en lugar de una caché KV creciente, de modo que el consumo de memoria permanece prácticamente plano respecto a la longitud de contexto; solo las 6 capas de atención conservan KV, con un presupuesto de 4096 tokens.

Su relevancia actual radica en que, según el autor, es el primer Qwen3.5 en formato LiteRT y el primer híbrido GatedDeltaNet servido por el runtime LiteRT-LM publicado; desde la actualización del 13 de agosto de 2026, también es el primero en ejecutar el escaneo de la regla delta sobre GPU móvil. El paquete es solo el decodificador de texto: se descartan la torre de visión y las cabezas MTP del checkpoint multimodal original, siguiendo el contrato de carga text-only `Qwen3_5ForCausalLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: GatedDeltaNet (atención lineal con regla delta con compuerta) + atención completa con compuerta; 18 capas lineales y 6 de atención |
| Parametros totales | 0,8 mil millones (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens de presupuesto KV en las 6 capas de atención; las capas lineales usan estado recurrente de tamaño constante |
| Tipos de cuantizacion | int8 (dinámico wi8/afp32), mixed 4/8-bit Hadamard H=1024, int8 con compuestos GPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), con pesos externos en algunas variantes |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida en la que los bloques GatedDeltaNet —atención lineal basada en la regla delta con compuerta— se intercalan con un número reducido de bloques de atención completa con compuerta. Las capas lineales mantienen, por capa, una convolución y un estado recurrente de tamaño constante, por lo que la memoria no crece con la longitud de contexto; las 6 capas de atención completa conservan una caché KV con un presupuesto de 4096 tokens. El checkpoint original de 0,8B es multimodal (incluye torre de visión y cabezas MTP), pero esta conversión conserva únicamente el decodificador de texto, tal como hace el contrato de carga text-only de `Qwen3_5ForCausalLM`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión a LiteRT-LM sí incorpora innovaciones técnicas destacables: la actualización del 13 de agosto de 2026 reexpresó el kernel de bloques de la regla delta en una forma sin relleno y con rango ≤ 4 para que el delegado GPU la ejecute correctamente, de modo que el grafo se delega por completo a la GPU (verificado en macOS y iPhone 17 Pro con Metal, donde la decodificación en GPU rinde unas 2,8 veces la de CPU). La ejecución en GPU requiere activaciones fp32, declaradas en el paquete. Durante la reescritura se detectó que el delegado GPU calculaba mal una forma de operador, reportado como LiteRT#9272; el kernel actual evita esa forma. La actualización del 7 de agosto de 2026 fue solo de metadatos: se declaró `<|im_end|>` como token de parada junto a `<|endoftext|>` para evitar que el marcador literal se filtrase en la salida.

## Capacidades

- Generación de texto en el dispositivo con el runtime LiteRT-LM (requiere versión ≥ 0.15; varias variantes exigen ≥ 0.20.0).
- Razonamiento y conversación multi-turno, con historial limpio tras la corrección de tokens de parada.
- Ejecución en CPU y GPU (Metal en Apple, delegado GPU en Android), con delegación completa del grafo a GPU en las variantes composite.
- Decodificación rápida en GPU: hasta 126,2 tok/s en Mac Studio M4 Max y 45,7 tok/s en iPhone 17 Pro.
- La variante `Qwen3.5-0.8B-VL_int8.litertlm` incluye soporte de texto e imagen (text + image), aunque el paquete principal es solo texto.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Asistente de texto en móvil sin conexión: el modelo cabe en un dispositivo Android o iOS y alcanza 35,1 tok/s de decodificación en Galaxy S26 y 45,7 tok/s en iPhone 17 Pro con LiteRT-LM 0.16.0, lo que permite respuestas interactivas sin enviar datos a la nube.
- Autocompletado y generación de texto en aplicaciones de escritorio: en Mac Studio M4 Max la decodificación llega a 126,2 tok/s con TTFT de 154 ms, adecuado para asistencia de escritura en tiempo real.
- Procesamiento de documentos largos dentro de un presupuesto de memoria fijo: las 18 capas de atención lineal mantienen estado recurrente constante, de modo que el consumo de memoria no crece con el contexto hasta el límite de 4096 tokens de las capas de atención.
- Clasificación y resumen de texto en el borde: el tamaño de 0,8B y la cuantización int8 permiten ejecutar tareas de resumen o etiquetado en portátiles y dispositivos con GPU integrada.
- Prototipado de aplicaciones edge con LiteRT-LM: el paquete incluye variantes para distintas versiones del runtime (0.19.x, 0.20.0, 0.21.0), lo que facilita elegir el archivo adecuado según el entorno de despliegue.
- Análisis de imágenes en el dispositivo con la variante VL: `Qwen3.5-0.8B-VL_int8.litertlm` soporta texto e imagen en CPU y GPU, útil para descripción o preguntas sobre imágenes sin salir del dispositivo.
- Evaluación de arquitecturas híbridas en GPU móvil: sirve como referencia para medir el rendimiento de GatedDeltaNet frente a transformers clásicos en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de rendimiento en dispositivo (edge-compat, sobre el archivo VL antes de su recuantización del 12 de octubre de 2026, con LiteRT-LM 0.16.0 y backend GPU):

| Plataforma | Decode (tok/s) | Prefill (tok/s) | TTFT | Fecha |
|---|---|---|---|---|
| Galaxy S26 (Android 16) | 35,1 | 551 | 400 ms | 2026-09-05 |
| iPhone 17 Pro (Metal) | 45,7 | 588 | 1,68 s | 2026-08-28 |
| Mac Studio M4 Max | 126,2 | 1891 | 154 ms | 2026-08-28 |

En el Galaxy S26 se delegaron los 25.703 operadores a GPU. La decodificación en GPU rinde aproximadamente 2,8 veces la de CPU en macOS e iPhone 17 Pro.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 17,7 GB por incluir múltiples variantes, pero cada archivo `.litertlm` individual es una cuantización int8 o mixed 4/8-bit de un modelo de 0,8B, por lo que el peso efectivo por archivo es del orden de cientos de megabytes.
- GPU recomendadas: GPU integrada de Apple (Metal, verificado en Mac Studio M4 Max e iPhone 17 Pro), GPU de Android (verificado en Galaxy S26 con Snapdragon), y CPU como alternativa.
- Cabe en GPU de consumo: sí; el modelo está diseñado para ejecutarse en móviles y equipos de escritorio con GPU integrada.
- Opciones de despliegue: LiteRT-LM ≥ 0.15 (recomendado ≥ 0.20.0 para las variantes mixed48 y dynamic_wi8); el paquete `litert-lm-api` de Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (35,1 a 126,2 tok/s de decodificación según plataforma; TTFT de 154 ms a 1,68 s).
- Requisito adicional: la ejecución en GPU exige activaciones fp32, con el coste de memoria correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (LiteRT-LM) | 0,8B | 4096 tokens KV (capas lineales constantes) | Apache 2.0 | `.litertlm` | On-device, híbrido GatedDeltaNet, CPU/GPU |
| Qwen/Qwen3.5-0.8B (original) | 0,8B | No disponible | Apache 2.0 | safetensors (no disponible) | Checkpoint multimodal completo (visión + MTP) |
| Otros modelos on-device de ~1B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- El paquete es solo el decodificador de texto; la torre de visión y las cabezas MTP del checkpoint original se descartan (salvo en la variante VL, que sí incluye imagen).
- No se documentan sesgos conocidos ni riesgo de alucinación en la información disponible.
- El contexto efectivo está limitado a 4096 tokens en las 6 capas de atención; las capas lineales no imponen un límite creciente de memoria, pero el presupuesto KV sí.
- Los idiomas soportados no están documentados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B.
- Requiere LiteRT-LM ≥ 0.15; las variantes mixed48 y dynamic_wi8 exigen ≥ 0.20.0 y LiteRT-LM 0.19.2 falla con ellas.
- La ejecución en GPU requiere activaciones fp32, con coste de memoria adicional.
- Se detectó un error en el delegado GPU de LiteRT (LiteRT#9272) que el kernel actual evita; existen problemas conocidos en la ruta GPU de Android para `Qwen3.5-0.8B_int8.litertlm` y `Qwen3.5-0.8B-VL_int8.litertlm`.
- Las mediciones de rendimiento corresponden al archivo VL antes de su recuantización del 12 de octubre de 2026, por lo que pueden no reflejar el estado actual.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Incidencia LiteRT#9272: https://github.com/google-ai-edge/LiteRT/issues/9272
- Tarjeta de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-0.8b-vl-int8/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
