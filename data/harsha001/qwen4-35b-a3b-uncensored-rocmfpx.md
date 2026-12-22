# Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX

## Resumen

Qwen4-35B-A3B-Uncensored-ROCmFPX es una cuantización GGUF del modelo Qwen4-35B-A3B-Uncensored (base de OpenUncensored), publicada por el usuario Harsha001. Se trata de un modelo de arquitectura MoE (mixture of experts) de 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, con capacidad de visión (pipeline image-text-to-text) y modo de razonamiento. La versión "Uncensored" elimina los mecanismos de rechazo típicos de los modelos ajustados con seguridad.

La contribución principal de esta ficha es el formato de cuantización ROCmFPX, orientado a GPUs AMD (ROCm, Vulkan) y a máquinas de memoria unificada como Strix Halo o DGX Spark. El autor publica tres archivos (Q8, Q4 e IQ2_XXS) más la torre de visión en F16, con métricas de divergencia KL y perplejidad frente a BF16.

Es relevante ahora porque demuestra una vía práctica de ejecutar un MoE de 35B con visión en GPUs de consumo y hardware AMD, separando la tabla n-gram del resto del modelo para que esta pueda residir en RAM del sistema o en SSD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tabla n-gram (`per_layer_token_embd`), transformer con atención y torre de visión |
| Parámetros totales | 56.376.711.040 (metadatos del Hub); 35B nominales en el nombre del modelo |
| Parámetros activos | 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de arranque usa `-c 32768`) |
| Tipos de cuantización | Q8_0_ROCMFPX, Q4_0_ROCMFP4_Q8BASE, IQ2_XXS_ROCMIQ, mmproj F16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con ROCmFPX / llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B de parámetros nominales y 3B activos, con capacidad de visión y modo de razonamiento ("thinking"). La arquitectura incluye una tabla n-gram de 20.500 millones de pesos (41 GB en BF16) llamada `per_layer_token_embd`, cuyas filas son de 128 valores; por ese ancho, los tipos K-quant caen a Q8_0, Q5_1 o Q5_0 para esa parte. El resto del modelo (expertos, atención y demás) es lo que se cuantiza con ROCmFPX.

La cuantización se generó con una importance matrix (imatrix) y se evaluó en CPU sobre 40 fragmentos de 512 tokens de WikiText-2 contra el BF16 sin censura. El autor reporta perplejidad BF16 de 6,60 y valores de KL divergencia de 0,028 (Q8), 0,068 (Q4) y 0,369 (IQ2_XXS), con porcentaje de coincidencia de top token de 93,2 %, 89,4 % y 76,4 % respectivamente. No se detalla en la información disponible el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO. La variante "Uncensored" elimina los rechazos: en 8 peticiones que los modelos ajustados con seguridad suelen rechazar, todos los archivos respondieron las 8.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`, `endpoints_compatible`).
- Razonamiento con modo thinking (etiquetas think) y esfuerzo de razonamiento configurable (`high` por defecto con `--jinja`).
- Capacidad de visión: pipeline `image-text-to-text` con torre de visión F16 (`mmproj-Qwen4-35B-A3B-F16.gguf`).
- Generación de código: el autor verificó una función Python `merge_sorted(a, b)` y un one-liner bash para contar líneas de archivos `.py`.
- Conocimiento factual: verificado con una pregunta sobre las tres ciudades más grandes de Alemania.
- Respuestas sin rechazos ante peticiones que los modelos ajustados con seguridad rechazan (comportamiento "uncensored").
- Soporte de plantilla de chat vía `--jinja`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en hardware AMD: el modelo puede ejecutarse con ROCmFPX en GPUs AMD (gfx1151 para Strix Halo, gfx1100 para RX 7900) usando `llama-server` con `--jinja`, lo que permite un chatbot con modo thinking y contexto de 32K tokens.
- Análisis de imágenes en local: cargando la torre de visión con `--mmproj`, el modelo puede describir o razonar sobre imágenes en máquinas de memoria unificada sin depender de APIs externas.
- Generación de código en pipelines de desarrollo: el modelo produce funciones Python y scripts bash correctos, por lo que puede integrarse en flujos de asistencia de código en local.
- Evaluación de cuantizaciones para investigación: los archivos con métricas de KL divergencia y perplejidad permiten estudiar el impacto de la cuantización ROCmFPX frente a cuantizaciones estándar de llama.cpp (Q8_0, Q4_K_M).
- Despliegue en máquinas de 128 GB (Strix Halo, DGX Spark): el archivo Q8 (59 GB, 37,2 GB en GPU más tabla n-gram) es la opción más cercana a BF16 para servidores de escritorio con memoria unificada.
- Despliegue en GPUs de 24-32 GB: el archivo Q4 (37 GB totales, 21,6 GB en GPU más tabla) cabe en GPUs de consumo con la tabla n-gram en RAM del sistema o SSD.
- Pruebas de robustez y seguridad en investigación: la variante sin rechazos permite estudiar el comportamiento de modelos sin ajuste de seguridad en entornos controlados.

## Benchmarks y rendimiento

El autor publica métricas de cuantización (no benchmarks estándar como MMLU o HumanEval):

| Archivo | Tamaño total | Tabla n-gram | Resto del modelo | KL vs BF16 | Top token igual | Perplejidad | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 59,0 GB | 21,8 GB | 37,2 GB | 0,028 | 93,2 % | 6,58 | 0/8 |
| Q4_0_ROCMFP4_Q8BASE | 37,0 GB | 15,4 GB | 21,6 GB | 0,068 | 89,4 % | 6,61 | 0/8 |
| IQ2_XXS_ROCMIQ | 23,7 GB | 11,5 GB | 12,2 GB | 0,369 | 76,4 % | 7,30 | 0/8 |
| mmproj F16 | 0,90 GB | - | 0,90 GB | - | - | - | - |

Referencia BF16: perplejidad 6,60. Comparación con cuantizaciones estándar de llama.cpp (no subidas): Q8_0 60,0 GB con KL 0,030 (93,0 %); Q4_K_M 36,1 GB con KL 0,111 (86,4 %). Medido en CPU con 40 fragmentos de 512 tokens de WikiText-2.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8 requiere 37,2 GB en GPU (más contexto); Q4 requiere 21,6 GB; IQ2_XXS requiere 12,2 GB. La tabla n-gram puede residir en GPU, RAM del sistema o SSD.
- GPUs recomendadas: Strix Halo (gfx1151) y DGX Spark para Q8 en 128 GB; RX 7900 (gfx1100) y GPUs de 24-32 GB para Q4; GPUs de 16 GB para IQ2_XXS.
- Cabe en GPU de consumo: sí, con Q4 en 24-32 GB e IQ2_XXS en 16 GB, dejando la tabla n-gram en RAM o SSD.
- Opciones de despliegue: ROCmFPX (fork de llama.cpp) con `llama-cli`, `llama-server` y `llama-mtmd-cli`; compilación con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`.
- Latencia y throughput: no disponible (el autor indica que solo se ha comprobado en CPU, no en GPUs AMD).
- Requiere ROCmFPX `main` del 19 de diciembre de 2026 o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-ROCmFPX (esta ficha) | 56,4B totales / 3B activos (MoE) | No disponible | apache-2.0 | GGUF en Hugging Face (16.657 descargas) |
| Qwen4-35B-A3B-Uncensored (modelo base) | 35B / 3B activos (MoE) | No disponible | apache-2.0 | Hugging Face |
| Cuantizaciones estándar llama.cpp del mismo modelo (Q8_0, Q4_K_M) | 35B / 3B activos | No disponible | apache-2.0 | No subidas; KL 0,030 y 0,111 respectivamente |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor indica que el modelo solo se ha comprobado en CPU, no en GPUs AMD: el funcionamiento en hardware ROCm no está verificado.
- Es una cuantización: Q4 e IQ2_XXS se alejan de BF16 (KL 0,068 y 0,369), con degradación de calidad esperable; IQ2_XXS solo coincide en el 76,4 % de top tokens.
- La variante "Uncensored" elimina rechazos de seguridad: puede generar contenido dañino o ilegal (el autor cita ejemplos como puentear un coche o fabricar una bump key). No es apta para producción sin filtros adicionales.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fiabilidad factual.
- Idiomas soportados no disponibles; el alcance multilingüe no está documentado.
- Licencia apache-2.0, pero el uso comercial debe verificar las condiciones del modelo base y del ajuste "Uncensored".
- El nombre del archivo Q6_K corresponde a pesos `Q6_0_ROCMFPX`, no a Q6_K estándar; el archivo Q6 fue eliminado el 20 de diciembre.
- Los nombres de archivo no incluyen "Uncensored" (solo el nombre del repositorio); hay que descargar de nuevo si los archivos son anteriores al 5 de diciembre.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- ROCmFPX (repositorio): https://github.com/HV3002/ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo (mencionado por el autor): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
