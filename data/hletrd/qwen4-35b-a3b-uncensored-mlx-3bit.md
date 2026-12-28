# hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, realizada por el usuario hletrd. La variante "Uncensored" incorpora una ablación (abliteration v3) de los mecanismos de rechazo del modelo base, de modo que el modelo responde a peticiones que el modelo original rechazaría. Está pensada para ejecutarse en Apple Silicon mediante `mlx-lm`, lo que la hace relevante para usuarios que quieren modelos grandes de arquitectura MoE en memoria unificada de equipos Mac.

El modelo base, Qwen4-35B-A3B, emplea una arquitectura híbrida de atención lineal y atención dispersa (sparse attention), con embeddings n-gram para mejorar la calidad sin sobrecoste de cómputo o memoria, y una ventana de contexto nativa de 1.000.000 de tokens. Es un modelo de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos, lo que lo hace eficiente en inferencia.

Esta versión concreta incluye además un drafter MTP opcional en 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificación especulativa con `oMLX`. El repositorio pesa 28,7 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención lineal + atención dispersa, embeddings n-gram), nombre de arquitectura `qwen4_moe` |
| Parámetros totales | 35B (según nomenclatura del modelo base; no verificado) |
| Parámetros activos | 3B (según nomenclatura del modelo base; no verificado) |
| Longitud de contexto | 1.000.000 tokens nativa (según el modelo base) |
| Tipos de cuantización | MLX 3-bit (esta versión); el autor publica además versiones 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model-mtp.safetensors` opcional en 8 bits para MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre una arquitectura Qwen4 que combina atención lineal con atención dispersa, lo que reduce la huella de caché y acelera la inferencia en secuencias largas; soporta de forma nativa un contexto de 1.000.000 de tokens. Añade embeddings n-gram para mejorar la calidad sin coste adicional de memoria del acelerador. El modelo es de tipo Mixture-of-Experts, con 35B parámetros totales y 3B activos por token, lo que permite un mayor throughput que un modelo denso equivalente.

Esta versión de hletrd aplica una cuantización MLX de 3 bits sobre el modelo base ya abliterado (v3). El proceso de abliteración usa una ortogonalización norm-preserving en dos pasadas sobre las capas 10-39 (90 tensores); los embeddings, las capas 0-9, la tabla PLE y la torre de visión quedan sin modificar. El autor reporta que la tasa de rechazo en HarmBench-200 pasa del 97,5% al 1,5% (3/200), y en modo thinking del 96,7% (29/30) al 0,0%. La divergencia KL frente al modelo base es de 0,0693 en WikiText-2 y 0,0771 en texto held-out. Incluye además un drafter MTP opcional de 8 bits (912,9 MB) para decodificación especulativa con `oMLX >= 0.8.6rc1`.

## Capacidades

- Generación de texto y razonamiento conversacional, con pipeline `text-generation` y tag `conversational`.
- Modo thinking (el modelo base lo soporta; la ficha reporta métricas de "thinking refusal" y "thinking off").
- Capacidades de visión mediante torre de visión (la abliteración deja la torre de visión intacta, según la model card).
- Contexto largo nativo de hasta 1.000.000 tokens.
- Razonamiento multi-paso y uso agéntico de horizonte largo (característica destacada del modelo base Qwen4).
- Soporte MTP (multi-token prediction) con decodificación especulativa mediante drafter opcional.
- Sin mecanismos de rechazo activos (abliterated): el filtrado de contenido dañino del modelo base ha sido reducido significativamente.

## Casos de uso

- **Inferencia local en Apple Silicon**: con `mlx-lm` (0.32.2 no lo soporta; requiere la rama del PR #2140), se puede ejecutar en Macs con memoria unificada suficiente (28,7 GB de pesos, más margen para caché KV y el drafter MTP).
- **Agentes de horizonte largo**: el contexto nativo de 1.000.000 tokens y el diseño para aplicaciones agénticas del modelo base permiten cadenas de razonamiento y acción prolongadas sin truncar.
- **Generación en producción para temas filtrados**: al haber eliminado la mayoría de mecanismos de rechazo (1,5% de rechazos en HarmBench-200), es adecuado para casos que el modelo alineado rechazaría por defecto, como investigación de seguridad o análisis de texto sensible.
- **Decodificación especulativa acelerada**: el drafter MTP de 8 bits permite inferencia más rápida con `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`.
- **Despliegue con offload SSD**: si los pesos superan el 70% de la RAM, `qwen4_ple_ssd_offload` permite descargar la tabla PLE a disco y mantener el modelo ejecutable.
- **Comparativas y evaluación de cuantización**: el autor publica comparativas entre cuantizaciones de 3, 4, 6 y 8 bits con métricas KL y top-1 en WikiText-2, chat y texto held-out, útiles para elegir el compromiso tamaño/calidad.
- **Visión**: la torre de visión intacta permite tareas de descripción y análisis de imágenes, aunque no se documentan benchmarks específicos en la ficha.

## Benchmarks y rendimiento

Los benchmarks de capacidad se midieron sobre el modelo BF16 (no sobre los pesos de este repo), con thinking off:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B original | 82,45% | 96,21% | 72,53% | 85,25% | 80,41% |
| Uncensored (BF16) | 82,05% | 95,98% | 72,44% | 85,16% | 78,74% |

Métricas de cuantización (KL frente a BF16 y top-1, contexto 512, referencia BF16 MLX):

| Cuantización | Tamaño | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| **MLX 3-bit** (este repo) | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

La cuantización de 3 bits degrada notablemente la fidelidad (top-1 de 85,04% en WikiText-2 frente al 89,35% del 8-bit; KL mean de 0,154670 frente a 0,063476), un compromiso relevante para memoria limitada.

## Requisitos de hardware

- **Tamaño de pesos**: 28,7 GB el repositorio; la cuantización de 3 bits ocupa 28,669 GB. El drafter MTP opcional añade 912,9 MB.
- **Memoria recomendada**: Apple Silicon con al menos ~36-40 GB de memoria unificada para cargar los pesos con margen de caché KV; el autor recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM.
- **GPU**: está orientado exclusivamente a Apple Silicon mediante MLX; no está pensado para GPU NVIDIA/AMD con vLLM o llama.cpp (aunque el modelo base sí es compatible con vLLM, SGLang y TokenSpeed en formato Transformers BF16).
- **Despliegue**: `mlx-lm` (requiere la rama del PR #2140) o `oMLX >= 0.8.6rc1` con `omlx serve --model-dir models` y `mtp_enabled = true`.
- **Latencia y throughput**: no disponibles (el autor referencia BENCHMARKS.md y accuracy-by-size.csv, pero no se incluyen valores concretos en la ficha).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-3bit (este) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | MLX 3-bit, Apple Silicon |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B / 3B activos | 1.000.000 | Apache 2.0 | MLX 4-bit (35,255 GB) |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B / 3B activos | 1.000.000 | Apache 2.0 | MLX 8-bit (60,259 GB) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | 1.000.000 | Apache 2.0 | Transformers BF16 (vLLM, SGLang, TokenSpeed) |

Entre las variantes del mismo autor, la de 3 bits es la de menor tamaño y menor fidelidad (mean KL 0,154670 frente a 0,063476 del 8-bit). No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Modelo abliterado**: se ha eliminado gran parte de los mecanismos de rechazo (HarmBench-200 de 97,5% a 1,5%; XSTest safe 0,0%; Alpaca safe 1,0%). Esto implica un riesgo elevado de generar contenido dañino o no seguro sin advertencia, lo que requiere filtrado externo en producción.
- **Degradación de calidad por cuantización**: el 3-bit es la opción de menor fidelidad, con KL media de 0,154670 y top-1 del 85,04% en WikiText-2, frente al 89,35% en 8-bit. Aceptable para memoria limitada, no para máxima calidad.
- **Riesgo de alucinación**: no se reportan métricas específicas de alucinación en la ficha.
- **Idiomas**: no disponible; no se documenta qué idiomas soporta el modelo.
- **Compatibilidad de software**: requiere `mlx-lm` con el PR #2140 o `oMLX >= 0.8.6rc1`; con la versión 0.32.2 de `mlx-lm` no funciona. Exclusivo de Apple Silicon.
- **Licencia**: Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad del contenido generado sin los filtros del modelo base.
- **Benchmarks**: los benchmarks de capacidad se midieron sobre el modelo BF16, no sobre los pesos de este repo; las métricas de cuantización se midieron a contexto 512.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 uncensored v3: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Variantes cuantizadas: [MLX 8-bit](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit), [MLX 6-bit](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit), [MLX 4-bit](https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit)
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit/blob/main/accuracy-by-size.csv
