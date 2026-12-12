# brosnanyuen/gemma-4-12B-titanvul-lora

## Resumen

El modelo `brosnanyuen/gemma-4-12B-titanvul-lora` es un adaptador LoRA publicado por el usuario brosnanyuen que convierte el modelo base `google/gemma-4-12B-it` (11.960 millones de parámetros) en un clasificador binario de vulnerabilidades a nivel de funcion. El adaptador se entrena sobre la partición completa de entrenamiento del corpus TitanVul y se evalúa sobre el benchmark BenchVul, ofreciendo una mejora medible frente al modelo base en tareas de detección de código inseguro.

El problema que resuelve es concreto: dada una función de código fuente (C, entre otros lenguajes), determinar si contiene una vulnerabilidad explotable. El adaptador no es un generador libre, sino un clasificador de verosimilitud de secuencia de dos vías: se lee la probabilidad relativa de los tokens de respuesta `Yes`/`No` en la posición de respuesta, lo que produce una puntuación continua y determinista en un único forward pass.

Es relevante para equipos que integran análisis de seguridad en pipelines de CI/CD o en revisiones de código automatizadas, porque añade capacidad de detección de vulnerabilidades sobre un modelo multimodal ya existente sin requerir un modelo especializado adicional, y porque el autor publica resultados reproducibles sobre BenchVul, además de variantes cuantizadas para GPUs de consumo. La arquitectura subyacente es la del modelo base (transformer multimodal `Gemma4UnifiedForConditionalGeneration`); el adaptador añade 21,3 millones de parámetros entrenables (0,178 % del total).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base `Gemma4UnifiedForConditionalGeneration`); adaptador LoRA sobre proyecciones de atención |
| Parametros totales | 11,96 mil millones (modelo base); adaptador LoRA: 21.331.968 parámetros entrenables (0,178 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usa max-len 1024 y truncado de código a 900 tokens) |
| Tipos de cuantizacion | bf16 (referencia), 8-bit IQ8R, 4-bit codebook (variantes Radiance publicadas); entrenamiento solo en bf16 |
| Idiomas soportados | código (C entre otros) e inglés (`code`, `en`) |
| Licencia | other (heredada del modelo base Gemma; sujeta a los términos de uso de Gemma) |
| Formato de pesos | safetensors (adaptador PEFT); variantes publicadas en bf16 fusionado y contenedores Radiance IQ8R/IQ4 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-12B-it`, un transformer multimodal de 11,96 mil millones de parámetros con la clase `Gemma4UnifiedForConditionalGeneration`. El LoRA tiene rango r=16, α=32, dropout 0,05 y actúa sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, sumando 21.331.968 parámetros entrenables. El entrenamiento se realizó en bf16 sin cuantización, con gradient checkpointing, sobre 2× AMD Radeon AI PRO R9700 (gfx1201, ROCm 7.2), con AdamW a lr 5e-5, schedule coseno, warmup del 3 % y clipping de gradiente 1,0.

Los datos de entrenamiento son la partición de entrenamiento de TitanVul: 65.802 muestras de funciones (32.947 vulnerables y 32.855 corregidas), agrupadas por repositorio de GitHub para evitar fugas entre splits. Se eliminaron 347 muestras de TitanVul byte-idénticas a funciones de BenchVul y el split quedó congelado por hash (`split_manifest.json`). La secuencia máxima fue de 1024 tokens, con un máximo de 900 tokens de código (media de 530,8 tokens por muestra). El entrenamiento completó 4.112 actualizaciones del optimizador en una época, 11,4 horas de reloj en las dos R9700 (escalado de 1,34×, no 1,8×), sin batches descartados ni valores no finitos, con pérdida descendiendo de 12,57 a 0,324.

La innovación técnica principal no está en la arquitectura sino en el protocolo de puntuación: clasificación por verosimilitud de secuencia de dos vías sobre los tokens `Yes` (id 10784) y `No` (id 3771), con `p_vulnerable = softmax([lp_Yes, lp_No])[0]`. Es determinista, de un solo forward pass y produce una puntuación continua apta para ROC-AUC, PR-AUC y ECE. El prompt aplica un truncado presupuestado de tokens con 60 % de cabeza y 40 % de cola de la función.

## Capacidades

- Clasificación binaria de vulnerabilidades a nivel de función sobre código fuente, con salida de probabilidad continua.
- Detección de código inseguro en C y otros lenguajes soportados por el corpus TitanVul.
- Puntuación determinista y reproducible en un único forward pass, adecuada para umbrales fijos en producción.
- Integración como adaptador PEFT sobre el modelo base, sin necesidad de un modelo especializado adicional.
- Variantes cuantizadas (8-bit IQ8R, 4-bit codebook) con degradación de precisión dentro del ruido estadístico según el autor.
- Capacidades heredadas del modelo base Gemma 4 12B-it (generación de texto, código y multimodalidad); la información proporcionada no detalla su alcance completo.
- Soporte de despliegue en GPUs AMD mediante el servidor Radiance, que sirve el adaptador como un id de modelo propio.
- No se documenta en la información proporcionada soporte específico de tool calling, agentes o modo thinking para el adaptador.

## Casos de uso

- Revisión de código automatizada en pull requests: el adaptador puntúa cada función modificada y marca como sospechosas aquellas con `p_vulnerable` alta, permitiendo bloquear merges o solicitar revisión manual antes de integrar cambios.
- Análisis estático en pipelines de CI/CD: al ser determinista y de un solo forward pass, puede ejecutarse como paso de seguridad sobre el diff de cada build, con umbral fijado sobre datos de validación de TitanVul (no sobre BenchVul, para evitar fuga).
- Triaje de hallazgos de SAST: se usa como segunda opinión para priorizar entre alertas de analizadores estáticos, reduciendo el ruido de falsos positivos mediante la puntuación continua y el umbral ajustable.
- Auditoría de dependencias y código de terceros: clasificación por función de bibliotecas vendorizadas o repositorios heredados, agrupando por repositorio para informes de riesgo.
- Investigación en detección de vulnerabilidades: reproducción de los resultados de BenchVul y comparación de variantes cuantizadas (bf16, 8-bit, 4-bit) con las métricas publicadas y el manifiesto de split congelado.
- Formación y evaluación de equipos de seguridad: generación de casos etiquetados con puntuaciones calibradas para estudiar la frontera entre funciones vulnerables y sus parches.
- Despliegue en estaciones de trabajo con GPU AMD: uso de los contenedores Radiance IQ8R (14,3 GB) o IQ4 (9,5 GB) para servir el clasificador en hardware de consumo profesional sin infraestructura NVIDIA.

## Benchmarks y rendimiento

BenchVul completo (n = 2.099):

| Condición | MCC | Accuracy | F1 | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|
| Base (zero-shot) | 0,6128 | 0,8032 | 0,7879 | 0,8711 | 0,8892 |
| + adaptador | 0,7181 | 0,8590 | 0,8573 | 0,9202 | 0,9301 |
| Delta | +0,105 | +0,056 | +0,069 | +0,049 | +0,041 |

Subconjuntos de BenchVul: real (n = 379) MCC 0,7685, Acc 0,8839, F1 0,8811, ROC-AUC 0,9460; sintético (n = 1.720) MCC 0,7234, Acc 0,8616, F1 0,8603, ROC-AUC 0,9196.

Test retenido de TitanVul (n = 518, en distribución):

| Motor | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|
| PyTorch bf16 | 0,2109 | 0,6042 | 0,5720 | 0,6529 |
| Radiance bf16 | 0,2140 | 0,6062 | 0,6291 | 0,6551 |
| Radiance 8-bit (IQ8R) | 0,2136 | 0,6062 | 0,6264 | 0,6561 |
| Radiance 4-bit (codebook) | 0,2222 | 0,6100 | 0,6354 | 0,6496 |

Sonda BenchVul (n = 244) por precisión:

| Modelo | MCC | Accuracy | F1 | ROC-AUC | Contenedor |
|---|---:|---:|---:|---:|---|
| Radiance bf16 | 0,6969 | 0,8484 | 0,8465 | 0,8941 | 24 GB |
| Radiance 8-bit | 0,6967 | 0,8484 | 0,8490 | 0,8932 | 14,3 GB |
| Radiance 4-bit | 0,7459 | 0,8730 | 0,8735 | 0,8957 | 9,5 GB |

El autor señala que el MCC ≈ 0,21 en el test retenido de TitanVul es esperado: reproduce el hallazgo de que los splits retenidos estilo TitanVul/PrimeVul son casi irresolubles a nivel de función (coseno TF-IDF mediano de 0,992 entre una función vulnerable y su propio parche). La delta de +0,049 en MCC de la variante 4-bit (n = 244) queda dentro del intervalo de confianza de ±0,06 y se reporta como ausencia de degradación medible, no como mejora.

## Requisitos de hardware

- VRAM estimada en bf16: contenedor Radiance de 24 GB para el modelo completo con adaptador; la variante 8-bit IQ8R ocupa 14,3 GB y la 4-bit codebook 9,5 GB.
- GPUs recomendadas: 2× AMD Radeon AI PRO R9700 (gfx1201) para entrenamiento; para inferencia, GPUs AMD compatibles con ROCm 7.2 y Radiance, y GPUs NVIDIA con suficiente VRAM para el modelo base de 12B en bf16.
- En GPU de consumo: la variante 4-bit (9,5 GB) cabe en tarjetas de 12-16 GB; la 8-bit (14,3 GB) requiere 16 GB o más; bf16 (24 GB) requiere una RTX 4090 de 24 GB o superior.
- Opciones de despliegue: PEFT + Transformers (código de ejemplo con `AutoModelForImageTextToText` y `PeftModel`), servidor Radiance en GPUs AMD; para NVIDIA, vLLM, TGI o llama.cpp no están documentados en la información proporcionada para este adaptador.
- Latencia y throughput: el autor reporta 1.500 tok/s en entrenamiento bf16 con Qwen3.5-9B a secuencia 976 en el mismo stack AMD, frente a 155 tok/s en 4-bit nf4 y 59 tok/s en 8-bit int8; no se publican cifras de latencia de inferencia para este adaptador.
- Nota de precisión: la cuantización de entrenamiento en gfx1201 es más lenta (6-25×) porque no hay ruta de tensor cores int4/int8 en ese stack ROCm/torch/bitsandbytes y las matmuls se ejecutan en fp32; la cuantización de inferencia sí reduce VRAM sin degradación medible según las sondas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-titanvul-lora (este) | 11,96 B + 21,3 M LoRA | no disponible | Clasificador binario de vulnerabilidades sobre Gemma 4 | other (Gemma) | Hugging Face, 0 descargas |
| google/gemma-4-12B-it (base) | 11,96 B | no disponible | Modelo multimodal generalista | other (Gemma) | Hugging Face |
| Alternativas especializadas en detección de vulnerabilidades | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de otros modelos comparables sobre BenchVul ni de adaptadores equivalentes sobre la misma base, por lo que la comparativa cuantitativa se limita a la mejora frente al modelo base reportada en la sección de benchmarks.

## Limitaciones y advertencias

- El adaptador es un clasificador, no un generador: no debe usarse para producir parches ni explicaciones; el protocolo exige leer log-probabilidades de `Yes`/`No`.
- El umbral 0,5 se usó en todas las métricas publicadas; ajustarlo sobre BenchVul constituiría fuga de datos y cualquier umbral debe elegirse sobre validación de TitanVul.
- El MCC ≈ 0,21 en el test retenido de TitanVul indica que la detección en distribución es muy difícil a nivel de función; no debe interpretarse como un fallo del adaptador, pero limita su uso en escenarios cercanos a ese tipo de split.
- El rendimiento está medido mayoritariamente sobre BenchVul, con un 82 % de muestras sintéticas; el subconjunto real (n = 379) es más pequeño y las métricas tienen intervalos de confianza más amplios.
- Sesgos conocidos: no se documentan en la información proporcionada; el corpus se limita a funciones de repositorios de GitHub y puede no representar código propietario o lenguajes poco presentes en TitanVul.
- Riesgo de alucinación: bajo en el sentido generativo, pero la puntuación puede ser errónea en funciones con contexto incompleto por el truncado a 900 tokens (60 % cabeza / 40 % cola).
- Licencia `other` heredada de Gemma: el uso comercial está sujeto a los términos de uso de Gemma, que deben revisarse antes de desplegar en producción.
- El adaptador tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni auditoría externa.
- El despliegue en GPUs NVIDIA no está documentado para este adaptador; el autor valida el stack AMD ROCm 7.2 y Radiance, y las cifras de throughput de entrenamiento no son extrapolables a inferencia en otras plataformas.
- El repositorio ocupa 0,2 GB y solo contiene el adaptador; las variantes fusionadas y cuantizadas se publican en repos separados que no se detallan en la información proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/brosnanyuen/gemma-4-12B-titanvul-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorios de variantes fusionadas y cuantizadas (`…-bf16`, `…-iq8r`, `…-iq4`): no disponible la URL exacta en la información proporcionada
- Notas de prompts (`notes/prompts.md`): referenciadas en el repositorio del adaptador
- Manifiesto de split (`split_manifest.json`): incluido en el repositorio del adaptador
- Paper o blog de TitanVul/BenchVul: no disponible en la información proporcionada
- Documentación de Radiance: no disponible en la información proporcionada
