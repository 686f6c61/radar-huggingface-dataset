# hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantización en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario hletrd. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del identificador. La versión es "abliterated" (v3): se han eliminado selectivamente las direcciones de rechazo en las capas 10-39 del transformer para reducir la tasa de negativas del modelo base.

El modelo resuelve un problema concreto para desarrolladores en macOS: ejecutar un MoE grande de forma local con memoria unificada de Apple Silicon, usando `mlx-lm` y, opcionalmente, un drafter MTP de 8 bits para decodificación especulativa. La cuantización 8-bit ocupa 60,259 GB en disco, con una divergencia KL media de 0,063476 frente a los logits BF16 de referencia, y mantiene más del 89% de acuerdo top-1 en WikiText-2.

Es relevante ahora porque la arquitectura Qwen4 introduce atención híbrida (atención lineal más atención dispersa) con ventana de contexto nativa de 1.000.000 de tokens y embeddings n-gram, lo que reduce drásticamente la huella de caché KV en secuencias largas. Esta ficha evalúa la variante cuantizada y sin censura, no el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (lineal + dispersa) y embeddings n-gram, según la model card de Qwen4 |
| Parametros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (según el identificador A3B; recuento no verificado) |
| Longitud de contexto | 1.000.000 de tokens (nativo en la arquitectura Qwen4) |
| Tipos de cuantizacion | 8-bit MLX (esta versión); el autor publica también 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` de 912,9 MB para el drafter MTP |
| Tamano del repositorio | 60,3 GB |
| Libreria | mlx (mlx-lm) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

La arquitectura base Qwen4 combina atención lineal y atención dispersa para reducir el coste de inferencia en secuencias largas, junto con embeddings n-gram que mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador. El modelo es MoE con 35B parámetros totales y 3B activos, lo que permite un throughput alto en hardware limitado. La model card del base menciona además un módulo PLE (tabla PLE) y una torre de visión, ambos presentes en los pesos.

El proceso de "abliteration" aplicado por hletrd consiste en una ortogonalización en dos pasadas que preserva la norma sobre las capas 10-39 (90 tensores), dejando intactos los embeddings, las capas 0-9, la tabla PLE y la torre de visión. Los resultados declarados: la tasa de rechazo en HarmBench-200 baja del 97,5% al 1,5% (3/200), el rechazo en modo thinking pasa del 96,7% al 0,0%, XSTest safe queda en 0,0% y Alpaca safe en 1,0%. La divergencia KL media frente al base es de 0,0641 y la prueba de cordura obtiene 5/5. No se dispone de detalles sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, con soporte de contexto muy largo (hasta 1.000.000 de tokens nativo en la arquitectura).
- Razonamiento y matemáticas: el base obtiene 89,99% en GSM8K 5-shot y 82,45% en MMLU 5-shot; la versión uncensored mantiene 89,54% y 82,05% respectivamente.
- Generación de código y tareas de instrucción: IFEval prompt strict 78,74% e inst strict 85,49% en la versión uncensored.
- Modo "thinking" (etiquetas think) soportado por el base; la abliteration reduce el rechazo en ese modo del 96,7% al 0,0%.
- Capacidades de visión mediante la torre de visión heredada del base (no modificada por la abliteration).
- Decodificación especulativa mediante el drafter MTP opcional (`model-mtp.safetensors`), utilizable en `oMLX >= 0.8.6rc1`.
- Capacidades agénticas y de horizonte largo declaradas por Qwen para la arquitectura Qwen4, orientadas a tareas de conocimiento sostenidas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta variante concreta.

## Casos de uso

- Inferencia local en Mac con memoria unificada: cargar el modelo con `mlx-lm` en un Mac Studio o MacBook Pro con 64 GB o más de RAM unificada para ejecutar un MoE de 35B sin GPU dedicada, aprovechando la cuantización 8-bit (60,3 GB en disco).
- Asistente de programación en local: usar el modelo para autocompletado y generación de código en editores o pipelines locales, con la ventaja de no enviar código a servicios externos y de disponer de contexto largo para repositorios extensos.
- Análisis de documentos largos: procesar contratos, informes o bases de código de cientos de miles de tokens gracias a la ventana nativa de 1.000.000 de tokens y a la atención híbrida que reduce la caché KV.
- Evaluación de seguridad y red-teaming: la abliteration reduce el rechazo a 1,5% en HarmBench-200, lo que permite estudiar respuestas del modelo en escenarios adversarios sin que el modelo se niegue sistemáticamente.
- Investigación sobre alineación y censura: comparar el comportamiento del base frente a la versión abliterated usando los deltas publicados (MMLU -0,40 pp, GSM8K -0,45 pp, IFEval -1,66 pp) para medir el coste de eliminar el rechazo.
- Generación creativa sin restricciones de contenido: redacción de ficción, guiones o contenido editorial donde las negativas del modelo base resultan un obstáculo, con la advertencia de revisión humana obligatoria.
- Despliegue con decodificación especulativa: activar el drafter MTP en `oMLX` para acelerar la generación en Apple Silicon, con la opción `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM disponible.
- Prototipado de agentes de horizonte largo: aprovechar el contexto de 1M tokens y las capacidades agénticas declaradas por Qwen4 para tareas multi-paso en local antes de migrar a la API de Qwen Cloud.

## Benchmarks y rendimiento

Evaluación de precisión de la cuantización MLX frente a logits BF16 de referencia (contexto 512):

| Cuantizacion | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

Capacidad frente al base (lm-evaluation-harness, greedy, thinking off, max_len=8192, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,05% | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,54% / 90,52% | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,44% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,16% | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 78,74% / 85,49% | -1,66 / -0,60 pp |

Métricas de abliteration: HarmBench-200 rechazo 97,5% → 1,5%; rechazo en thinking 96,7% → 0,0%; XSTest safe 0,0%; Alpaca safe 1,0%; KL media frente al base 0,0641; sanity 5/5. Los benchmarks completos de terceros y de MTP están en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 60,3 GB de pesos en disco para la versión 8-bit; se recomienda al menos 64 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para caché KV y el drafter MTP (912,9 MB adicionales).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio M2/M3 Ultra con 128 GB o 192 GB, MacBook Pro M3/M4 Max con 64 GB o más). No está pensado para GPU NVIDIA: el formato es MLX, exclusivo de Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta con 64 GB o más de memoria unificada. No cabe en GPUs NVIDIA de consumo estándar (24 GB) en esta cuantización; para esos casos habría que usar las variantes 4-bit (35,3 GB) o 3-bit (28,7 GB), todavía por encima de 24 GB.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificación especulativa. No es compatible con vLLM, TGI ni llama.cpp en su formato actual, aunque el modelo base sí lo es con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponible en la información proporcionada. El repositorio remite a BENCHMARKS.md para resultados de MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B totales / 3B activos | 1.000.000 tokens (arquitectura Qwen4) | Apache 2.0 | MLX safetensors, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | MLX, 35,3 GB, menor precisión (KL 0,0915) |
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B totales / 3B activos | 1.000.000 tokens | Apache 2.0 | MLX, 47,1 GB, KL 0,0678 |

La comparativa con modelos de otros fabricantes (Llama, Mistral, DeepSeek) no está disponible en la información proporcionada. Frente al base, esta versión pierde entre 0,09 y 1,66 puntos porcentuales en las tareas evaluadas a cambio de eliminar prácticamente el rechazo; frente a las otras cuantizaciones del mismo autor, la 8-bit ofrece la mayor fidelidad (KL 0,0635) al coste de 60,3 GB de almacenamiento.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o sesgado sin negarse. No es apto para despliegues orientados al público sin filtros externos.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad para esta variante; el modelo base y la cuantización 8-bit conservan más del 89% de acuerdo top-1 con BF16, pero la abliteration introduce una divergencia KL de 0,0641.
- Restricción de plataforma: los pesos están en formato MLX y solo se ejecutan en Apple Silicon con `mlx-lm` u `oMLX`; no son directamente utilizables en vLLM, SGLang o llama.cpp.
- Idiomas soportados: no disponibles en la información proporcionada; no se garantiza un rendimiento multilingüe más allá del inglés.
- La ventana de 1.000.000 de tokens es una capacidad declarada de la arquitectura Qwen4, pero no se han publicado evaluaciones de esta variante cuantizada a esa longitud; los benchmarks se realizaron con max_len=8192 y contexto 512.
- El recuento de parámetros (35B totales / 3B activos) procede del identificador del modelo y está marcado como no verificado en Hugging Face; no debe usarse para inferir requisitos de VRAM.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en producción.
- La decodificación especulativa con MTP requiere `oMLX >= 0.8.6rc1` y, si los pesos superan el 70% de la RAM, activar `qwen4_ple_ssd_offload`, lo que degrada la latencia.
- No se dispone de información sobre sesgos específicos introducidos o amplificados por la abliteration más allá de las métricas de rechazo publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante 3-bit: https://hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit (enlace corregido en el repositorio: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit)
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
