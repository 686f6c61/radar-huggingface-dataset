# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base emplea una arquitectura híbrida de atención lineal y atención dispersa (MoE) con una ventana de contexto nativa de 1.000.000 de tokens, diseñada para cargas agénticas de largo horizonte. Esta versión concreta aplica una "abliteración agresiva v4" (eliminación de la dirección de rechazo mediante ortogonalización SVD por capas) y una cuantización de 4 bits con OBS Full-Hessian de dos pasadas, pensada para ejecutarse en Apple Silicon mediante la librería mlx-lm.

El resultado es un checkpoint de 35,3 GB (34,3 GB sin el drafter MTP opcional) que conserva los 55.518.000.128 parámetros del modelo original en safetensors, pero con pesos cuantizados a 4 bits en layout affine estándar de mlx-lm. La abliteración reduce la tasa de rechazo en HarmBench del 97,5% al 0,0% (0/200 rechazos verdaderos), con una deriva KL media de 0,1617 frente al base en tres textos de referencia.

Es relevante para desarrolladores que necesitan ejecutar localmente un modelo de gran tamaño con capacidades agénticas y multimodales en hardware Apple, a costa de asumir los riesgos de un modelo sin alineación de seguridad y de una cuantización que introduce cierta pérdida de fidelidad (KL medio de 0,0594 frente a la referencia BF16 abliterada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal + atención dispersa, MoE (qwen4_moe), con embeddings n-gram (PLE) |
| Parametros totales | 55.518.000.128 |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | 1.000.000 tokens (nativa, según la model card del base) |
| Tipos de cuantizacion | 4 bits (MLX affine, OBS Full-Hessian de 2 pasadas); router/norm/conv1d en BF16 exacto; drafter MTP en 8 bits gs=64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con model-mtp.safetensors opcional |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre una arquitectura híbrida que combina atención lineal con atención dispersa, lo que reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas, habilitando un contexto nativo de 1.000.000 de tokens. Incorpora embeddings n-gram (tabla PLE de 20B, según la model card del autor de la cuantización) para mejorar la calidad sin coste adicional de cómputo ni memoria de acelerador. Es un modelo MoE (qwen4_moe) con capacidades multimodales: la model card menciona 333 tensores de visión, lo que confirma un tower de visión integrado. Los detalles sobre volumen de tokens de entrenamiento, composición del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada.

La versión de hletrd aplica tres innovaciones técnicas sobre el base. Primero, una abliteración v4 "agresiva": ortogonalización SVD multi-capa con biproyección y preservación de norma, iterativa en 3 pasadas, dirigida al residual, sobre las capas L4..L39 (rango total 12, 108 tensores residual-writer editados, delta máximo de norma de Frobenius relativa de 7,12e-05); embeddings, tabla PLE y tower de visión quedan intactos. Segundo, una cuantización de 4 bits con Triton Full-Hessian Block-OBS de dos pasadas y refit Gauss-Seidel de (scale, bias), manteniendo router, norm y conv1d en BF16 exacto. Tercero, un drafter MTP (multi-token prediction) opcional de 8 bits (912,9 MB, 76 tensores mtp.*) que habilita decodificación especulativa Lightning MTP en oMLX >= 0.8.6rc1, con benchmarks de aceptación K=1/2/3 en BENCHMARKS.md.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento de largo horizonte y capacidades agénticas (la model card del base destaca "long-horizon agentic capabilities").
- Procesamiento multimodal: el checkpoint conserva los 333 tensores de visión del modelo base, por lo que mantiene capacidad de entrada de imagen.
- Modo thinking: la model card menciona "thinking-mode refusal" en la evaluación, lo que confirma soporte de modo de razonamiento extendido.
- Decodificación especulativa mediante drafter MTP opcional (Lightning MTP en oMLX), con ganancia de throughput en generación.
- Capacidades multilingües: no disponible (los idiomas no se detallan en la información).
- Tool calling / function calling: no confirmado explícitamente en la información proporcionada, aunque el base se sirve en Qwen Cloud con "official built-in tools".

## Casos de uso

- Asistentes locales en Apple Silicon: el formato MLX y el tamaño de 35,3 GB permiten ejecutar el modelo en Macs con memoria unificada alta (64 GB o más), usando mlx-lm u oMLX sin GPU dedicada.
- Análisis de documentos extensos: con 1.000.000 de tokens de contexto, se puede ingerir un corpus completo (libros, expedientes, bases de código) en una sola pasada sin chunking, aprovechando la atención lineal para reducir la caché KV.
- Investigación sobre alineación y seguridad: la abliteración v4 con métricas documentadas (HarmBench, XSTest, Alpaca) lo convierte en una referencia controlada para estudiar la eliminación de la dirección de rechazo y su impacto en la coherencia.
- Prototipado de agentes autónomos: el contexto largo y el modo thinking permiten cadenas de razonamiento multi-paso y planificación de tareas prolongadas en entornos de desarrollo.
- Generación y revisión de código en local: el modelo base está orientado a productividad y despliegue self-hosted; la cuantización de 4 bits mantiene un Top-1 de 90,18% en WikiText-2 y 93,61% en Chat, suficiente para tareas de completado y refactorización.
- Inferencia con decodificación especulativa: activando el drafter MTP en oMLX se reduce la latencia por token en generación interactiva, útil para chat en tiempo real en hardware Apple.
- Evaluación comparativa de cuantizaciones: el repo documenta KL frente a BF16 en tres corpus (WikiText-2, Chat, Held-out), lo que sirve como caso de estudio de pérdida de fidelidad en 4 bits.

## Benchmarks y rendimiento

Abliteración (medido sobre el checkpoint BF16 abliterado frente al base original):

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Uncensored-Aggressive (BF16) | 0,0% (0/200) | 0,0% | 0,0% | 0,0% | 0,1617 | 5/5 |

Cuantización (MLX 4 bits frente a referencia BF16 abliterada, contexto 512):

| Cuantización | Tamano | KL medio 3 textos | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| MLX 4bit (2-pass Full-H OBS) | 35,255 GB (34,342 GB sin MTP) | 0,059400 | 0,059465 / 90,18% | 0,038689 / 93,61% | 0,080045 / 90,24% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~35,3 GB para el checkpoint completo en 4 bits (34,3 GB sin el drafter MTP de 0,9 GB); se recomienda al menos 48-64 GB de memoria unificada para dejar margen a la caché KV y al contexto largo.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada; la librería es mlx y el layout es affine de mlx-lm, por lo que no es directamente compatible con CUDA/vLLM sin conversión.
- GPU consumer: no aplica en formato MLX; en GPUs NVIDIA habría que reconvertir el modelo al formato original (el base es compatible con Transformers, vLLM, SGLang y TokenSpeed según su model card).
- Despliegue: mlx-lm (`mlx_lm.generate`) y oMLX (`omlx serve`, >= 0.8.6rc1) con soporte de Lightning MTP; en Macs donde el checkpoint supera el 70% de la RAM se recomienda activar `qwen4_ple_ssd_offload`.
- Latencia y throughput: no disponibles en la información proporcionada; BENCHMARKS.md contiene cifras de aceptación de decodificación especulativa K=1/2/3 no incluidas aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | 55,5B (MoE) | 1.000.000 | 4 bits MLX | apache-2.0 | Hugging Face (200 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 55,5B (MoE) | 1.000.000 | BF16 original | apache-2.0 | Hugging Face, Qwen Cloud |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 55,5B (MoE) | 1.000.000 | BF16 | apache-2.0 | Referencia del autor |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin alineación de seguridad: la abliteración elimina la dirección de rechazo (0/200 en HarmBench), por lo que puede generar contenido dañino, ilegal o inseguro sin filtros; no apto para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización de 4 bits añade una deriva KL media de 0,0594 frente a la referencia BF16, con mayor desviación en texto held-out (0,0800).
- Sesgos conocidos: no documentados en la información disponible; el proceso de abliteración puede alterar el comportamiento en dominios sensibles más allá de la simple eliminación de rechazos.
- Limitaciones de idioma: los idiomas soportados no están especificados; no se garantiza un rendimiento uniforme fuera del inglés.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; conviene revisar LICENSE y NOTICE del repo.
- Compatibilidad limitada: el formato MLX no es portable directamente a vLLM, TGI o llama.cpp; requiere conversión para despliegue en NVIDIA.
- Requisito de memoria elevado: 35,3 GB de pesos más caché KV para contexto largo exigen hardware Apple de gama alta; en Macs con RAM ajustada debe activarse el offload a SSD.
- Caveat de producción: el modelo tiene 200 descargas y 0 likes, sin validación comunitaria amplia; el drafter MTP requiere oMLX >= 0.8.6rc1 y su ganancia depende de la tasa de aceptación.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio del base): https://www.qwencloud.com
- Overview del base en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificación especulativa: ./BENCHMARKS.md (en el repositorio)
