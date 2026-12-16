# BaireDon/Qwen4-35B-A3B-QB2-GGUF

## Resumen

Qwen4-35B-A3B-QB2-GGUF es una cuantización de tercera parte del modelo Qwen4-35B-A3B, desarrollada por el usuario BaireDon y publicada en Hugging Face bajo licencia Apache 2.0. El modelo base, Qwen4-35B-A3B, es un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica su nombre. La cuantización QB2 está diseñada específicamente para ejecutarse en una única GPU de 16-24 GB de VRAM complementada con memoria RAM del sistema, lo que permite desplegar un modelo de 35B en hardware de consumo.

El paquete incluye dos builds GGUF (QB2-NVFP4 y QB2-Mixed) y un pack Basalt de archivo único, con soporte para decodificación especulativa mediante MTP (Multi-Token Prediction) y DFlash 2. El autor proporciona benchmarks detallados que muestran velocidades de decodificación de hasta 333 tokens por segundo en una RTX 3090 con MTP activado, y de 401,77 tokens por segundo con la optimización RiT-MTP. La relevancia de esta ficha radica en que documenta una alternativa práctica para ejecutar modelos MoE de gran tamaño en GPUs de consumo, con métricas de calidad (KLD, top-1) frente a otras cuantizaciones como GSQ IQ3_XXS y UD-Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer |
| Parametros totales | 55.518.089.600 (según metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | QB2-NVFP4, QB2-Mixed, Basalt-Ampere (QB2-R8), MTP, DFlash 2 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, Basalt (archivo único) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La cuantización QB2 desarrollada por BaireDon introduce formatos específicos: NVFP4 (formato de punto flotante de 4 bits optimizado para GPUs Ampere y posteriores) y Mixed (mezcla de precisión). El paquete incluye soporte para MTP (Multi-Token Prediction), una técnica de decodificación especulativa que permite predecir varios tokens por paso de decodificación, y DFlash 2 como drafter alternativo.

Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada. La cuantización se ha validado con benchmarks de calidad frente al modelo BF16 original, midiendo KLD (divergencia de Kullback-Leibler) y acuerdo top-1, top-5 y top-10. El autor también ha publicado una optimización denominada RiT-MTP que mejora el rendimiento de MTP en RTX 3090, alcanzando 401,77 tokens por segundo frente a 333,22 tokens por segundo con MTP estándar, un incremento del 20,6%.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) habilitado en los benchmarks.
- Generación de código y matemáticas, evaluado en tareas de coding y math con respuestas greedy.
- Procesamiento de imagen y texto (pipeline image-text-to-text), según los metadatos del Hub.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking sugiere capacidades de razonamiento extendido.
- Capacidades multilingües: no disponibles; los benchmarks mencionan conversaciones coreano-ruso en el conjunto de calibración.
- Decodificación especulativa mediante MTP y DFlash 2, que acelera la generación.
- Salida estructurada (structured output), evaluada en los benchmarks con 7.230 tokens generados.

## Casos de uso

- Despliegue local en GPU de consumo: el modelo está optimizado para ejecutarse en una única GPU de 16-24 GB (como RTX 3090, RTX 4090 o RTX 5060 Ti) con apoyo de RAM del sistema, lo que permite usar un modelo MoE de 35B en equipos de escritorio sin infraestructura de servidor.
- Generación de código asistida en local: con modo thinking y decodificación especulativa MTP, el modelo puede generar código en entornos de desarrollo integrados (IDE) locales, manteniendo velocidades de 141-166 tokens por segundo en GPUs de gama media como la RTX 5060 Ti.
- Razonamiento matemático y resolución de problemas: los benchmarks incluyen 90 respuestas greedy en matemáticas, coding y razonamiento con 512-2.048 tokens de salida, lo que demuestra su uso en tareas de razonamiento complejo con thinking habilitado.
- Procesamiento de imagen y texto: el pipeline image-text-to-text permite tareas de visión por computador combinadas con lenguaje, como descripción de imágenes o respuesta a preguntas visuales, aunque no se detallan capacidades específicas.
- Experimentación con cuantizaciones de bajo bit: investigadores pueden comparar el rendimiento de QB2-NVFP4 y QB2-Mixed frente a GSQ IQ3_XXS y UD-Q4_K_M usando las métricas de KLD y top-1 publicadas, lo que facilita la selección de cuantización según el equilibrio calidad/velocidad.
- Servicio de chat conversacional con contexto largo: el modelo soporta prefill de 16K y 64K tokens (5.538 y 4.740 tokens por segundo respectivamente en RTX 3090 con QB2 y MTP), adecuado para conversaciones multi-turno con documentos extensos.
- Evaluación de decodificación especulativa: el paquete incluye MTP y DFlash 2 como drafters, permitiendo a desarrolladores medir el impacto de técnicas de aceleración en sus propios entornos.

## Benchmarks y rendimiento

Rendimiento en RTX 3090 (24 GB, INT8 KV, un slot, seed 1512):

| Pack | Drafter | Decode (tok/s) | 16K prefill (tok/s) | 64K prefill (tok/s) |
|---|---|---:|---:|---:|
| QB2 | MTP | 333,22 | 5.538 | 4.740 |
| Official NVFP4 | MTP | 285,63 | 3.631 | 4.050 |
| QB2 | DFlash 2 | 309,81 | 5.602 | 4.791 |
| Official NVFP4 | DFlash 2 | 292,56 | 3.761 | 4.179 |

Rendimiento en RTX 5060 Ti 16 GB (PolyStrata qwen4-up, 90 respuestas greedy, thinking habilitado, 512-2.048 tokens de salida):

| Model | Min | Average | Max | MTP off (average) | KLD ↓ | Top-1 ↑ |
|---|---|---|---|---|---|---|
| QB2-NVFP4 | 151 | 166 | 187 | 97 | 0,080 | 87,0% |
| QB2-Mixed | 148 | 162 | 179 | 96 | 0,073 | 87,4% |
| GSQ IQ3_XXS (ISTA-DASLab) | 153 | 164 | 185 | 114 | 0,203 | 79,8% |
| UD-Q4_K_M (Unsloth) | 125 | 141 | 163 | 86 | 0,062 | 88,3% |

Calidad frente a Qwen BF16 (texto de uso real, 32 × 1.024 tokens):

| Model | KLD | top-1 | top-5 | top-10 |
|---|---|---|---|---|
| UD-Q4_K_M (Unsloth) | 0,062 | 88,3% | 87,5% | 87,9% |
| QB2-Mixed | 0,073 | 87,4% | 86,0% | 86,5% |
| QB2-NVFP4 | 0,080 | 87,0% | 85,3% | 85,8% |
| Basalt NVFP4 | 0,082 | 86,7% | 85,4% | 85,8% |
| GSQ IQ3_S (ISTA-DASLab) | 0,159 | 81,9% | 80,4% | 80,8% |
| GSQ IQ3_XXS (ISTA-DASLab) | 0,203 | 79,8% | 78,0% | 78,6% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete está diseñado para una única GPU de 16-24 GB de VRAM más RAM del sistema. El tamaño del repositorio es de 290,4 GB, aunque los archivos individuales de cuantización son mucho menores (el pack Basalt-Ampere es de archivo único).
- GPUs recomendadas: RTX 3090 (24 GB), RTX 4090 (24 GB), RTX 5060 Ti (16 GB). El autor menciona explícitamente el uso en RTX 3090 y RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en GPUs de 16-24 GB (RTX 3090, RTX 4090, RTX 5060 Ti). Requiere memoria RAM del sistema adicional.
- Opciones de despliegue: Basalt-Ampere (con PR #3), Basalt (stock), y los formatos GGUF son compatibles con motores como llama.cpp, aunque no se detallan explícitamente en la información. El paquete incluye un archivo Basalt de archivo único para despliegue simplificado.
- Latencia y throughput: en RTX 3090 con QB2 y MTP, 333,22 tokens/s en decodificación, 5.538 tokens/s en prefill de 16K y 4.740 tokens/s en prefill de 64K. Con RiT-MTP, 401,77 tokens/s. En RTX 5060 Ti, 166 tokens/s promedio con QB2-NVFP4 y MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tok/s) | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QB2-NVFP4 (este) | 55,5B totales / ~3B activos | No disponible | 166 (RTX 5060 Ti) | 0,080 | Apache 2.0 | Hugging Face |
| QB2-Mixed (este) | 55,5B totales / ~3B activos | No disponible | 162 (RTX 5060 Ti) | 0,073 | Apache 2.0 | Hugging Face |
| GSQ IQ3_XXS (ISTA-DASLab) | 35B totales / ~3B activos | No disponible | 164 (RTX 5060 Ti) | 0,203 | No disponible | Hugging Face |
| UD-Q4_K_M (Unsloth) | 35B totales / ~3B activos | No disponible | 141 (RTX 5060 Ti) | 0,062 | No disponible | Hugging Face |

La comparativa se basa en los benchmarks publicados por el autor en la model card. QB2-NVFP4 ofrece un equilibrio entre velocidad (166 tok/s) y calidad (KLD 0,080), superando a GSQ IQ3_XXS en calidad (KLD 61% menor) con velocidad similar. UD-Q4_K_M tiene la mejor calidad (KLD 0,062) pero menor velocidad (141 tok/s).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; el modelo base Qwen4-35B-A3B no tiene datos de sesgo o alucinación en la información disponible.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; los idiomas soportados no están disponibles. Los benchmarks mencionan conversaciones coreano-ruso en calibración, pero no se confirma soporte multilingüe completo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución, siempre que se incluya la licencia y el aviso de copyright. El modelo base Qwen4-35B-A3B también es Apache 2.0 según los metadatos.
- Caveats para producción: el paquete requiere Basalt-Ampere con PR #3 para funcionar correctamente en RTX 3090; el autor recomienda esta configuración. El rendimiento de MTP en la versión pública "aprende mientras chateas y empieza desde cero", lo que puede afectar la consistencia en producción. Los benchmarks son de una sola ejecución por configuración (seed 1512), lo que limita la generalización estadística. El tamaño del repositorio (290,4 GB) implica una descarga considerable. La cuantización QB2 es de tercera parte y no está oficialmente soportada por Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Ampere: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/resolve/main/Basalt/Qwen4-35B-A3B-QB2-Ampere.basalt
- QB2-NVFP4: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/QB2-NVFP4
- QB2-Mixed: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/QB2-Mixed
- MTP: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/MTP
- Unbound packs: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt
- RiT-MTP: https://github.com/yunjingyu/RiT-MTP
- Guía de compilación RiT-MTP: https://github.com/yunjingyu/RiT-MTP/blob/main/BUILD.md
- Benchmark RiT-MTP: https://github.com/yunjingyu/RiT-MTP/blob/main/benchmarks/B.png
- Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- PR #3 Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere/pull/3
- Post de benchmark en Reddit: https://www.reddit.com/r/LocalLLaMA/comments/1ylc9nr/my_quant_sucked_on_stock_basalt_with_half_the/
- PolyStrata qwen4-up: https://github.com/yunjingyu/PolyStrata/tree/qwen4-up
- GSQ IQ3_XXS (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- UD-Q4_K_M (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Bench de velocidad: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/blob/main/bench/polystrata/benchmark-greedy-5060-90answers.jsonl
- Bench de calidad: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/bench/quality
