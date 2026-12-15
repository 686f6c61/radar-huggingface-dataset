# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF es una cuantización GGUF dinámica de Unsloth (matriz UD) del modelo base ukisai/Swift-Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4 con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token. La ficha la publica el usuario CreeJee y combina dos LoRA de corrección: Baguvics langleak-fix (scale=1.0, 190 módulos trunk) y LPFchan Multilingual-Fix v3.2 (rank=37, scale=0.80, sobre lm_head), fusionadas en una sola pasada en FP32 desde BF16 puro y cuantizadas a Q8_0.

El modelo está orientado a inferencia multimodal (pipeline image-text-to-text) con soporte de visión mediante un proyector mmproj-BF16.gguf, decodificación MTP (Multi-Token Prediction) en blk.40 y etiquetas think para razonamiento. Se distribuye en seis variantes de cuantización dinámica (desde UD-IQ4_XS de 30,21 GiB hasta UD-Q8_K_XL de 56,90 GiB) más el proyector de visión, con licencia Apache 2.0 y compatibilidad con llama.cpp, LM Studio, Ollama y Unsloth.

Su relevancia actual radica en que ofrece una matriz GGUF lista para producción de un modelo MoE de última generación con correcciones multilingües y de fuga de contexto (langleak) ya integradas, además de una guía explícita de asignación de hardware por VRAM (desde 8 GB hasta 48 GB+ GPU) que facilita el despliegue en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Qwen4, con MTP (Multi-Token Prediction) en blk.40 y proyector de visión |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); nombre comercial 35B-A3B |
| Parametros activos | 3B (según denominación A3B del modelo) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama-server usa -c 65536) |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL, Q5_1 o Q8_0 según variante |
| Idiomas soportados | No disponible (etiqueta "korean" y "multilingual-fix" sugieren soporte multilingüe, sin lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de la familia Qwen4 con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. Incluye expertos destilados token-efficient de UkisAI Swift y decodificación MTP (Multi-Token Prediction) en el bloque blk.40, que permite generar varios tokens por paso de decodificación. El pipeline es image-text-to-text, con un proyector de visión separado (mmproj-BF16.gguf, 0,84 GiB).

El proceso de construcción de esta ficha GGUF parte de ukisai/Swift-Qwen4-35B-A3B-GGUF y aplica dos LoRA: Baguvics langleak-fix (scale=1.0, 190 módulos trunk) y LPFchan Multilingual-Fix v3.2 (rank=37, scale=0.80, sobre lm_head). Las deltas se fusionan en FP32 desde BF16 puro, se transforman al layout GGUF qwen4exp (PERM32 / gdn_index) y se cuantizan una sola vez a Q8_0. El informe de fidelidad publicado reporta un coseno medio de peso de 0,999977 (mínimo 0,999943) en los 130 tensores trunk y 0,999984 en output.weight, lo que indica una pérdida de precisión mínima en la fusión. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento con etiquetas think.
- Capacidad multimodal image-text-to-text mediante el proyector mmproj-BF16.gguf.
- Decodificación MTP (Multi-Token Prediction) para acelerar la generación.
- Correcciones específicas de fuga de contexto (langleak-fix) y multilingües (Multilingual-Fix v3.2), con etiqueta korean que sugiere soporte reforzado de coreano.
- Compatibilidad con llama.cpp, LM Studio, Ollama y Unsloth.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno con contexto largo (el ejemplo de llama-server usa 65.536 tokens) y las LoRA Multilingual-Fix reducen fugas de idioma entre turnos, lo que es adecuado para soporte en varios idiomas desde un mismo despliegue.
- Asistentes con visión en producción: al ser image-text-to-text con proyector mmproj-BF16, permite describir imágenes, extraer texto de capturas o responder preguntas sobre documentos escaneados en flujos de atención o back-office.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes UD-IQ4_XS (30,21 GiB) y UD-Q4_K_XL (33,87 GiB) caben en GPUs de 24 GB con PLE en RAM del host, lo que permite ejecutar un MoE de 35B en RTX 3090/4090.
- Razonamiento con modo think: las etiquetas think permiten activar cadenas de razonamiento para tareas de análisis, planificación o resolución de problemas antes de emitir la respuesta final.
- Generación acelerada con MTP: el bloque blk.40 de Multi-Token Prediction reduce la latencia por token en servicios interactivos donde el throughput importa.
- Evaluación y benchmarking de cuantizaciones: la matriz de seis variantes con SHA-256 y auditorías de tensores publicadas en verification/ permite comparar fidelidad frente a precisión en pipelines de investigación.
- Inferencia local con llama.cpp/Ollama/LM Studio: la guía de asignación por VRAM (desde 8 GB hasta 48 GB+) facilita elegir la cuantización adecuada según el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según la guía del autor:
  - 8–12 GB GPU + 32 GB RAM: GSQ-RCO-IQ2_S o Q2_K_XL (13,2–14,1 GiB) + PLE IQ4_NL de 10,7 GiB en RAM.
  - 16 GB GPU (RTX 4060 Ti / 4080 / 5070 Ti): GSQ-RCO-IQ3_XXS o IQ3_S (15,1–16,0 GiB) + PLE IQ4_NL de 10,7 GiB.
  - 20–24 GB GPU (RTX 3090 / 4090 / 5090 laptop): UD-IQ4_XS o UD-Q4_K_XL (19,5–23,1 GiB) + PLE IQ4_NL de 10,7 GiB.
  - 32 GB GPU (RTX 5090): UD-Q5_K_XL (25,9 GiB + PLE Q5_1 de 14,3 GiB) o UD-Q4_K_XL + PLE Q8_0 de 20,3 GiB.
  - 48 GB+ GPU / 64–128 GB+ Unified / EPYC: UD-Q6_K_XL o UD-Q8_K_XL (28,4–36,6 GiB) + PLE Q8_0 de 20,3 GiB.
- GPU recomendadas: RTX 4060 Ti, 4080, 5070 Ti, 3090, 4090, 5090, y GPUs de 48 GB+ o sistemas EPYC/Unified con 64–128 GB de RAM.
- Cabe en GPU de consumo: sí, desde 16 GB con cuantizaciones IQ3 y PLE en RAM del host; en 24 GB con UD-IQ4_XS o UD-Q4_K_XL.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y Unsloth.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría con datos de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible; como cualquier modelo generativo, puede producir contenido incorrecto.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en la ficha; el soporte multilingüe se infiere de las LoRA aplicadas pero no hay lista oficial de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y LoRA de origen (ukisai, Baguvics, LPFchan) antes de producción.
- Caveat de cuantización: las variantes UD-Q6_K_XL y UD-Q8_K_XL incluyen PLE Q8_0 de 20,27 GiB en Shard 2, que permanece en RAM del host; sin 64 GB+ de RAM no se aprovecha esa mejora.
- El ejemplo de llama-server usa --cache-type-k q8_0 y --cache-type-v q8_0, lo que implica que la ventana de contexto efectiva depende de la memoria disponible.
- No se dispone de datos de benchmark ni de latencia que permitan garantizar rendimiento en producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Modelo base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Verificación y auditorías: carpeta verification/ dentro del repositorio de Hugging Face
