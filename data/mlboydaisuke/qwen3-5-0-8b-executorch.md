# mlboydaisuke/Qwen3.5-0.8B-ExecuTorch

## Resumen

Qwen3.5-0.8B-ExecuTorch es una conversión a formato ExecuTorch (`.pte`) del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario mlboydaisuke. El objetivo no es entrenar un modelo nuevo, sino empaquetar un modelo de 0,8 mil millones de parámetros para ejecución en dispositivo (on-device), en CPU, mediante el backend XNNPACK de ExecuTorch. Se ofrecen dos variantes: una con pesos en 8 bits y otra con pesos lineales en 4 bits (8da4w) y tabla de embeddings en 8 bits.

El artefacto principal, `qwen3_5_0_8b_xnnpack_8da4w_e8.pte`, ocupa 646,9 MB frente a los 1413 MB de una exportación con embeddings en fp32, y está pensado para inferencia token a token con forma estática (seq_len=1). El otro artefacto, `qwen3_5_0_8b_xnnpack_8da8w_e8_dynamic_shape.pte`, ocupa 1.013.544.320 bytes y admite forma dinámica, con un contexto máximo de 2048 tokens.

Su relevancia es práctica: demuestra que un modelo de la familia Qwen3.5 de menos de mil millones de parámetros puede ejecutarse en un iPhone con decodificación de decenas de tokens por segundo (38,06 tok/s en Mac arm64; 10,5 tok/s en iPhone 17 Pro en una compilación anterior), lo que lo hace útil para aplicaciones móviles y de borde sin conexión a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de la familia Qwen3.5 (modelo base Qwen/Qwen3.5-0.8B); el export incluye una capa híbrida con atención y capas recurrentes, según la configuración `qwen3_5` de ExecuTorch |
| Parametros totales | 0,8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 2048 tokens (prompt + respuesta combinados) |
| Tipos de cuantizacion | 8da8w (pesos 8 bits, activaciones 8 bits, 1 escala por canal de salida) y 8da4w (lineales 4 bits, activaciones 8 bits) con embeddings cuantizados a 8 bits (1 escala por fila); 18 convoluciones pequeñas quedan en fp32 |
| Idiomas soportados | no disponible (la model card muestra pruebas en inglés y japonés, pero no declara lista oficial de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (formato PTE, backend XNNPACK); el modelo base está en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-0.8B es un transformer híbrido de 0,8 mil millones de parámetros. La conversión a ExecuTorch se realizó a partir de la revisión `2fc06364715b967f1860aea9cf38778875588b17` del modelo original, con Python 3.12, executorch 1.6.0, torch 2.15.0, torchao 0.18.0 y safetensors 0.8.0. El proceso incluye `convert_weights.py` y `export_llm` con la configuración `qwen3_5_xnnpack_fp32.yaml` y `0_8b_config.json`, seguido de cuantización dinámica XNNPACK (`xnnpack_dynamic`) y cuantización de embeddings a 8 bits con esquema `"8,0"`.

En la variante de 8 bits, las 187 matrices de pesos (incluida la cabeza de salida) se almacenan en 8 bits con una escala por canal de salida, y las activaciones se cuantizan a 8 bits en tiempo de ejecución; la tabla de tokens también está en 8 bits con una escala por fila. En la variante de 4 bits, las capas lineales usan 8da4w con embeddings en 8 bits y forma estática (seq_len=1). En ambos casos se eliminan del export el codificador de visión del modelo original y la capa adicional de predicción multi-token (`mtp`). La variante de 4 bits requiere activar `use_sdpa_with_kv_cache: True` para duplicar el rendimiento de decodificación (8,20 tok/s apagado frente a 16,64 tok/s encendido, medido en el modelo de 2B en una ejecución).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo conversacional (plantilla ChatML, bos 248045, eos [248046, 248044]).
- Razonamiento y respuesta a preguntas factuales sencillas (por ejemplo, "capital de Francia" devuelve "Paris").
- Capacidad multilingüe limitada: se han verificado respuestas correctas en inglés y japonés.
- Modo "thinking" desactivado en el script de ejemplo; el modo con etiquetas think activado no ha sido probado.
- Sin soporte de visión: el codificador de visión del modelo base se elimina en la conversión.
- Sin soporte de tool calling ni de agentes verificado en la información disponible.
- Sin predicción multi-token (`mtp`): la capa correspondiente se elimina en el export.
- Inferencia en CPU x86-64 mediante Python con ExecuTorch 1.6.0 (variante de 8 bits) y en Mac arm64 (variante de 4 bits).

## Casos de uso

- Asistente de preguntas y respuestas en aplicaciones móviles sin conexión: el modelo cabe en un `.pte` de 646,9 MB y se ejecuta en CPU de iPhone a 10,5 tok/s (compilación anterior), lo que permite responder consultas cortas en local sin enviar datos a la nube.
- Autocompletado y generación de texto en editores de notas o correo en dispositivos de borde: con 2048 tokens de contexto combinado y decodificación token a token, puede completar frases o párrafos breves en tiempo real en Mac arm64 (38,06 tok/s).
- Clasificación y extracción de información en pipelines locales: respuestas de una palabra o etiquetas (como el ejemplo "Paris") son adecuadas para tareas de extracción estructurada de baja latencia en CPU.
- Prototipado de aplicaciones ExecuTorch: los dos artefactos sirven como referencia para validar el flujo `export_llm` + XNNPACK antes de portar modelos mayores a dispositivos.
- Evaluación de cuantización 8da4w frente a 8da8w: permite comparar tamaño (646,9 MB frente a 1.013.544.320 bytes) y velocidad en el mismo modelo base para decidir el compromiso en producción.
- Demostraciones multilingües en dispositivo: la verificación en japonés e inglés permite usar el modelo en asistentes bilingües sencillos en mercados concretos.
- Inferencia en entornos con recursos limitados (Raspberry Pi, mini-PC x86): al no requerir GPU, puede desplegarse en CPU con Python y ExecuTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad de inferencia:

| Entorno | Variante | Metrica | Valor |
|---|---|---|---|
| Mac arm64 (2026-08-21) | 8da4w_e8 | Decodificacion | 38,06 tok/s |
| iPhone 17 Pro (ETBench, XNNPACK CPU, compilacion anterior) | 8da4w_e8 | Decodificacion | 10,5 tok/s |
| iPhone 17 Pro (misma) | 8da4w_e8 | TTFT | 0,58 s |
| iPhone 17 Pro (misma) | 8da4w_e8 | Carga del modelo | 0,7 s |
| iPhone 17 Pro (misma, dispositivo caliente) | 8da4w_e8 | Decodificacion | ~7 tok/s |
| Modelo 2B (una ejecucion) | — | Decodificacion con SDPA+KV cache off / on | 8,20 / 16,64 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: no requiere GPU; el artefacto de 4 bits ocupa 646,9 MB en disco y el de 8 bits 1.013.544.320 bytes. La RAM necesaria para ejecución no está cuantificada en la información disponible.
- GPU recomendadas: no aplica; el backend es XNNPACK sobre CPU.
- Cabe en GPU consumer: no aplica. Cabe en dispositivos móviles (iPhone 17 Pro verificado en compilación anterior) y en CPU x86-64 Linux y Mac arm64.
- Opciones de despliegue: ExecuTorch 1.6.0 con Python en x86-64 Linux (variante de 8 bits, probada en Ubuntu 24.04 con Python 3.12); ExecuTorch 1.4.0 `export_llm` con XNNPACK `extended_ops` para la variante de 4 bits. No se ha probado en teléfono con app, en CPU Arm, en macOS con la variante de 8 bits ni con el programa `llama_main`.
- Latencia y throughput: 38,06 tok/s en Mac arm64; 10,5 tok/s en iPhone 17 Pro (compilación anterior); TTFT 0,58 s y carga 0,7 s en iPhone. En dispositivo caliente, ~7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ExecuTorch (este) | 0,8B | 2048 | `.pte` (ExecuTorch/XNNPACK) | Apache-2.0 | Hugging Face, 25 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Exportacion fp32 con embeddings sin cuantizar (mencionada en la model card) | 0,8B | 2048 | `.pte` | Apache-2.0 | Referencia interna, 1413 MB |
| Modelo 2B de la misma familia (mencionado en pruebas de SDPA) | 2B | no disponible | `.pte` | Apache-2.0 | No disponible como artefacto en esta ficha |

Los datos de rendimiento comparativo entre estas variantes se limitan a las cifras de velocidad recogidas en la sección de benchmarks; no hay comparativas de calidad (MMLU, etc.) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo base de Qwen, es razonable esperar sesgos heredados, pero no se documentan.
- Riesgo de alucinación: no cuantificado; el modelo es pequeño (0,8B) y las pruebas mostradas son preguntas factuales simples.
- Limitaciones de contexto: 2048 tokens combinados de prompt y respuesta; el prompt más largo probado fue de 1047 tokens y la respuesta más larga de 64. El script de ejemplo corta a 128 tokens salvo que se aumente `max_new_tokens`.
- Limitaciones de idioma: no se declara lista oficial de idiomas; solo se verifican inglés y japonés.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución; los artefactos son obras derivadas (convertidas y cuantizadas) del modelo base.
- Caveats de producción: la variante de 8 bits solo se ha probado en Python sobre x86-64 Linux, no en teléfono, app, CPU Arm, macOS ni con `llama_main`. La variante de 4 bits tiene forma estática (seq_len=1), por lo que el prefill es secuencial y no representativo de un prefill real. El runner de texto de ExecuTorch no aplica plantilla de chat; el script de ejemplo la construye manualmente con thinking desactivado. El marcador `<|im_end|>` se imprime junto con la respuesta. En stderr aparecen mensajes sobre una expresión regular que no compila, que no son un error. La medición de iPhone 17 Pro corresponde a una compilación anterior y no al archivo actual. El modelo no incluye visión ni predicción multi-token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.5-0.8B-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia: https://huggingface.co/mlboydaisuke/Qwen3.5-0.8B-ExecuTorch/blob/main/LICENSE
- Repositorio de ExecuTorch: https://github.com/pytorch/executorch
- Script de ejemplo: https://huggingface.co/mlboydaisuke/Qwen3.5-0.8B-ExecuTorch/blob/main/run_qwen3_5.py
