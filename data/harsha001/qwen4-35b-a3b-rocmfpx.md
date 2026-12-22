# Harsha001/Qwen4-35B-A3B-ROCmFPX

## Resumen

Qwen4-35B-A3B-ROCmFPX es una cuantización GGUF del modelo Qwen4-35B-A3B-Uncensored, publicada por el usuario Harsha001 en Hugging Face. Se trata de un modelo MoE (Mixture of Experts) de 56.376.711.040 parámetros totales con aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B), derivado de la familia Qwen4 y con las capas de rechazo eliminadas (uncensored). El pipeline declarado es image-text-to-text, lo que indica soporte multimodal con torre de visión.

La particularidad de esta publicación es el formato de cuantización ROCmFPX, un esquema desarrollado por HV3002 orientado a GPUs AMD (ROCm, Vulkan, Strix Halo). El repositorio ofrece tres archivos principales (Q8, Q4 e IQ2_XXS_ROCMIQ) más la torre de visión en F16, con tamaños que van de 23,7 GB a 59,0 GB. El modelo incorpora un modo de razonamiento ("thinking") con etiquetas think y esfuerzo de razonamiento configurable, además de una tabla n-gram (`per_layer_token_embd`) que representa 20.500 millones de los 56.400 millones de pesos y que puede residir en GPU, RAM del sistema o SSD.

Es relevante ahora porque demuestra una vía práctica de ejecutar modelos MoE grandes con visión en hardware AMD de consumo y en máquinas de memoria unificada (Strix Halo, DGX Spark), algo históricamente limitado en el ecosistema ROCm frente a CUDA. La licencia Apache 2.0 facilita su uso comercial, aunque el estado de validación es preliminar: el autor indica que solo se ha comprobado en CPU y no en GPUs AMD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con torre de visión y modo de razonamiento |
| Parámetros totales | 56.376.711.040 (metadatos del Hub) |
| Parámetros activos | ~3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantización | Q8_0_ROCMFPX, Q4_0_ROCMFP4_Q8BASE, IQ2_XXS_ROCMIQ (Q6_K_ROCMFPX eliminado el 20 de diciembre) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf), con tabla n-gram `per_layer_token_embd` y `mmproj` F16 para visión |

## Arquitectura y entrenamiento

El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de Qwen4-35B-A3B. La arquitectura es un transformer con mezcla de expertos: de los 56.400 millones de pesos totales, 20.500 millones corresponden a una tabla n-gram (`per_layer_token_embd`) de filas de 128 valores, y el resto a expertos, atención y demás componentes. El pipeline image-text-to-text confirma la presencia de una torre de visión separada (`mmproj-Qwen4-35B-A3B-F16.gguf`, 0,90 GB).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor señala que los pesos "uncensored" se actualizaron el 5 de diciembre de 2026 y que los nombres de archivo no cambiaron. La cuantización ROCmFPX es una innovación técnica destacable: separa la tabla n-gram del resto del modelo para permitir que esta resida fuera de la VRAM (RAM del sistema o SSD), reduciendo el requisito de memoria en GPU. El autor reporta divergencia KL frente a BF16 de 0,028 (Q8), 0,068 (Q4) y 0,369 (IQ2_XXS), y perplexidad de 6,58, 6,61 y 7,30 respectivamente, frente a 6,60 del BF16, medido sobre 40 fragmentos de 512 tokens de WikiText-2.

## Capacidades

- Generación de texto conversacional con plantilla de chat (requiere `--jinja`).
- Razonamiento en modo "thinking" con etiquetas think y esfuerzo de razonamiento configurable (por defecto `high`).
- Comprensión de imágenes mediante la torre de visión (`--mmproj`).
- Generación de código (el autor verificó una función Python `merge_sorted(a, b)`).
- Razonamiento matemático y de sentido común (verificado con preguntas sobre ciudades de Alemania).
- Generación de comandos de shell (verificado con un one-liner de bash para contar líneas de archivos `.py`).
- Comportamiento "uncensored": responde a 8 solicitudes que modelos con ajuste de seguridad suelen rechazar (0/8 rechazos en todos los archivos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Asistente conversacional local en máquinas de memoria unificada: en un Strix Halo o DGX Spark de 128 GB se puede cargar el archivo Q8 completo y mantener conversaciones multi-turno con razonamiento activado, aprovechando el modo thinking para preguntas complejas.
- Análisis de imágenes en local: cargando `mmproj-Qwen4-35B-A3B-F16.gguf` con `--mmproj`, el modelo puede describir o responder preguntas sobre imágenes sin depender de servicios en la nube, útil para prototipos de accesibilidad o catalogación.
- Generación de código en entornos con GPU AMD: el archivo Q4 (37,0 GB, 21,6 GB en GPU) cabe en GPUs de 24-32 GB y puede servir como asistente de programación en estaciones de trabajo con RX 7900 o similares, usando ROCmFPX con `-DGGML_HIP=ON`.
- Automatización de tareas de shell y scripting: el modelo genera comandos bash y funciones Python correctas (verificado por el autor), por lo que puede integrarse en asistentes de terminal o pipelines de automatización.
- Evaluación de modelos sin censura para investigación: investigadores que estudian el comportamiento de modelos con ajuste de seguridad reducido pueden usar esta variante para comparar tasas de rechazo (0/8 reportado) frente a versiones alineadas.
- Despliegue en GPUs pequeñas (8-24 GB): con la tabla n-gram en RAM o SSD (`-ot per_layer_token_embd=CPU`), el archivo IQ2_XXS_ROCMIQ (23,7 GB, 12,2 GB en GPU) permite ejecutar el modelo en GPUs de 16 GB, adecuado para pruebas y demos.
- Servidor de inferencia local con `llama-server`: el ejemplo de arranque con `--jinja -c 32768` y parámetros de muestreo del modelo permite exponer una API compatible con endpoints para aplicaciones internas.

## Benchmarks y rendimiento

El autor publica métricas de cuantización (divergencia KL, coincidencia de top token, perplexidad y tasa de rechazo) medidas en CPU sobre WikiText-2:

| Archivo | Tamaño total | Tabla n-gram | Resto del modelo | KL vs BF16 | Top token igual | Perplexidad | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 59,0 GB | 21,8 GB | 37,2 GB | 0,028 | 93,2% | 6,58 | 0/8 |
| Q6_K_ROCMFPX (eliminado) | 51,6 GB | 21,8 GB | 29,9 GB | 0,032 | 92,5% | 6,57 | 0/8 |
| Q4_0_ROCMFP4_Q8BASE | 37,0 GB | 15,4 GB | 21,6 GB | 0,068 | 89,4% | 6,61 | 0/8 |
| IQ2_XXS_ROCMIQ | 23,7 GB | 11,5 GB | 12,2 GB | 0,369 | 76,4% | 7,30 | 0/8 |
| mmproj F16 (visión) | 0,90 GB | - | 0,90 GB | - | - | - | - |

Referencia BF16: perplexidad 6,60. Comparación con cuantizaciones estándar de llama.cpp del mismo modelo (no subidas): `Q8_0` 60,0 GB con KL 0,030 (93,0%) y `Q4_K_M` 36,1 GB con KL 0,111 (86,4%). El Q4 ROCmFPX es claramente más cercano a BF16 que el `Q4_K_M` estándar (0,068 frente a 0,111) a tamaño similar.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada (solo "resto del modelo" más contexto, con tabla n-gram en RAM/SSD): 37,2 GB (Q8), 21,6 GB (Q4), 12,2 GB (IQ2_XXS).
- VRAM estimada (carga completa en GPU): 59,0 GB (Q8), 37,0 GB (Q4), 23,7 GB (IQ2_XXS), más contexto.
- GPUs recomendadas: Strix Halo o DGX Spark de 128 GB para Q8; GPUs de 24-32 GB (por ejemplo RX 7900 con gfx1100) para Q4; GPUs de 16 GB para IQ2_XXS con tabla n-gram fuera de VRAM.
- Cabe en GPU de consumo: sí, con IQ2_XXS en 16 GB o Q4 en 24-32 GB, siempre que la tabla n-gram se ubique en RAM o SSD.
- Opciones de despliegue: ROCmFPX (rama `main` desde el 19 de diciembre de 2026 o posterior), con `llama-cli`, `llama-server` y `llama-mtmd-cli`; compilación con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (gfx1100 para RX 7900). Compatible con endpoints.
- Latencia y throughput: no disponible para este modelo. El autor menciona como referencia que DeepSeek-V4.1-Flash-1214 corre a ~21 tokens/s en un Strix Halo de 128 GB, medido por la comunidad.
- Nota importante: el autor indica que solo se ha comprobado en CPU, no en GPUs AMD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROCmFPX (este) | 56,4B totales / ~3B activos | No disponible | GGUF ROCmFPX | Apache 2.0 | Hugging Face, 16.657 descargas |
| Qwen4-35B-A3B-Uncensored (base) | 56,4B totales / ~3B activos | No disponible | BF16 / GGUF | Apache 2.0 | Hugging Face (OpenUncensored) |
| Cuantizaciones estándar llama.cpp del mismo modelo (Q8_0, Q4_K_M) | 56,4B totales / ~3B activos | No disponible | GGUF estándar | Apache 2.0 | No subidas por el autor; KL 0,030 y 0,111 |

No se dispone de datos de rendimiento (benchmarks) para comparar frente a alternativas de la misma categoría. La ventaja diferencial de esta publicación es el soporte ROCmFPX para AMD y la separación de la tabla n-gram, que reduce el requisito de VRAM.

## Limitaciones y advertencias

- Estado de validación preliminar: el autor indica explícitamente que solo se ha comprobado en CPU y no en GPUs AMD; el soporte ROCm requiere ROCmFPX `main` desde el 19 de diciembre de 2026.
- Modelo "uncensored": las capas de rechazo se han eliminado, por lo que puede generar contenido que modelos alineados rechazarían (el autor verificó 8 solicitudes sensibles con 0/8 rechazos). No es adecuado para despliegues orientados al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; la perplexidad de 6,58-7,30 no informa sobre alucinación.
- La cuantización IQ2_XXS_ROCMIQ está mucho más lejos de BF16 (KL 0,369, 76,4% de coincidencia de top token) y puede degradar la calidad en tareas exigentes.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible en la información; el ejemplo usa 32.768 tokens, pero no se confirma el máximo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es una variante sin censura de Qwen4; conviene revisar los términos del modelo base original.
- El archivo Q6 fue eliminado el 20 de diciembre de 2026; los nombres de archivo no cambiaron tras la actualización uncensored del 5 de diciembre, por lo que descargas antiguas pueden contener pesos anteriores.
- Tamaño del repositorio: 346,9 GB, lo que implica requisitos de almacenamiento considerables para descargar todos los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-ROCmFPX
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio ROCmFPX: https://github.com/HV3002/ROCmFPX
- Modelo relacionado (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
