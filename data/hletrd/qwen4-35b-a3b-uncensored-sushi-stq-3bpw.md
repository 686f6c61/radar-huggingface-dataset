# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw es una cuantización de 3 bits por peso (3bpw) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base es un modelo MoE de 35 000 millones de parámetros totales con 3000 millones de parámetros activos, más 20 000 millones de parámetros en una tabla de embeddings de n-gramas y 2000 millones en un drafter MTP (multi-token prediction). Esta versión aplica una abliteración de rango 3 sobre las capas 14-39 para eliminar mecanismos de rechazo, y empaqueta los pesos con el formato STQ de Sushi para Apple Silicon Metal, incluyendo una torre de visión en BF16 y una tabla de n-gramas PLE transmitida por streaming.

La relevancia de esta ficha radica en que combina tres ejes poco habituales: cuantización agresiva a 3bpw para reducir el uso de memoria GPU a 14,92 GiB, soporte multimodal imagen-texto, y una alteración de los pesos que reduce drásticamente las tasas de rechazo en benchmarks de seguridad, manteniendo variaciones inferiores a 1 punto porcentual en tareas estándar como MMLU o GSM8K. Además, el modelo base se presenta dentro de la serie Qwen4 de Alibaba con una arquitectura híbrida de atención lineal y atención dispersa que habilita una ventana de contexto nativa de 1 000 000 de tokens.

El público objetivo son desarrolladores que despliegan modelos localmente en equipos Apple Silicon con memoria unificada de 24 GB o superior, investigadores que necesitan un modelo multimodal sin filtros de rechazo para análisis de casos límite, y equipos que quieren evaluar el impacto de la cuantización STQ frente al BF16 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido con atención lineal y atención dispersa, torre de visión, embeddings de n-gramas en capa 2; drafter MTP incluido |
| Parámetros totales | 35B (más 20B en embeddings de n-gramas y 2B en drafter MTP) |
| Parámetros activos | 3B |
| Longitud de contexto | 1 000 000 de tokens (nativo en el modelo base) |
| Tipos de cuantización | STQ 3bpw (trunk de 3,15 GiB y expertos enrutados de 12,23 GB), 8-bit en trunk; torre de visión y tabla PLE en BF16; MTP drafter en 387,8 MiB |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato STQ/Sushi para Apple Silicon Metal, requiere sushi 1.9.2 o superior) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B utiliza una arquitectura MoE (mixture of experts) causal con codificador de visión, construida sobre un híbrido de atención lineal y atención dispersa. Esta combinación reduce la huella del KV-cache en secuencias largas y permite una ventana de contexto nativa de 1 000 000 de tokens. El modelo incorpora además una tabla de embeddings de n-gramas (bigramas y trigramas) en la capa 2, con 10 000 000 de entradas y 20 000 millones de parámetros asociados, que improve la calidad del modelo sin coste adicional de cómputo en inferencia. La dimensión oculta es 2048, el vocabulario tiene 248 320 tokens con padding, y hay un predictor multi-token (MTP) de 2000 millones de parámetros que actúa como drafter para decodificación especulativa.

Esta versión concreta añade dos transformaciones sobre el modelo base. Primero, una abliteración mediante ortogonalización direccional de rango 3 sobre las capas 14-39, que deja intactos los embeddings, las capas 0-13, la tabla PLE y la torre de visión; esta intervención reduce la tasa de rechazo de HarmBench-200 del 97,5% al 7,5%, la de thinking refusal del 96,7% al 8,3%, y la de Alpaca-200 del 0,5% al 0,0%. Segundo, una cuantización STQ a 3bpw orientada a Apple Silicon Metal que comprime el trunk a 3,15 GiB y mantiene los expertos enrutados en 12,23 GB, a costa de una KL media de 0,072168 y un top-1 del 88,04% en WikiText-2 frente al BF16 abliterado. El detalle de los datos de entrenamiento del modelo base no se incluye en la información proporcionada.

## Capacidades

- Generación de texto multilingüe y conversacional con soporte de razonamiento en modo thinking y modo directo.
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text), con torre de visión en BF16.
- Razonamiento matemático y resolución de problemas (medido en GSM8K) y conocimiento general (MMLU).
- Generación y edición de código, con énfasis declarado del modelo base en desarrollo frontend, modelado 3D y desarrollo de videojuegos.
- Cumplimiento de instrucciones complejas (IFEval medido en la model card).
- Capacidades agénticas de largo horizonte, con soporte declarado para tool calling y flujos de múltiples pasos.
- Ventana de contexto de 1 000 000 de tokens, adecuada para documentos extensos y sesiones agénticas largas.
- Comportamiento "uncensored"/abliterado: reduce llamativamente los rechazos en peticiones consideradas sensibles.
- Decodificación especulativa asistida mediante el drafter MTP incluido.

## Casos de uso

- Investigación de robustez de mecanismos de rechazo: uso del modelo en entornos controlados para estudiar cómo la ortogonalización de rango 3 elimina direcciones de rechazo sin degradar MMLU ni GSM8K, comparando las métricas de HarmBench y Alpaca entre el BF16 sin abliterar y esta versión.
- Análisis de documentos extensos en local: gracias a la ventana nativa de 1 000 000 de tokens y a la atención lineal, es posible procesar informes, libros técnicos o expedientes completos en un único contexto sin segmentación previa.
- Despliegue en estaciones de trabajo Apple Silicon: con 14,92 GiB de pesos en GPU y la tabla de n-gramas en streaming, se puede servir el modelo en un Mac con 24 GB o más de memoria unificada usando `sushi serve`, sin necesidad de GPUs dedicadas.
- Prototipado de agentes de largo horizonte: el modelo combina tool calling, ventana de contexto masiva y un drafter MTP que acelera la generación; encaja en prototipos de flujos que encadenan decenas de llamadas a herramientas.
- Exploración multimodal en investigación: la torre de visión conservada en BF16 permite experimentos de imagen-texto con un modelo MoE de 3B activos, manteniendo la fidelidad visual frente a la cuantización del trunk.
- Evaluación de técnicas de cuantización sub-4.5bpw: el modelo ofrece datos completos de KL y top-1 frente al BF16 en WikiText-2, chat y texto retenido, útiles para validar metodologías de cuantización en un MoE con embeddings de n-gramas.
- Generación asistida de código en entornos sin conexión: para desarrolladores que ya trabajan en macOS con Sushi y necesitan un asistente de código local sin recurrir a APIs externas, siempre que se asuma la pérdida de precisión por la cuantización a 3bpw.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización STQ 3bpw frente al BF16 abliterado (contexto 512):

| Tier | Expertos enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| STQ 3bpw | 12,23 GB | 0,072168 | 0,090446 / 88,04% | 0,043285 / 90,45% | 0,082774 / 85,36% |

Comparación del modelo abliterado (BF16) frente al Qwen4-35B-A3B base, con `lm-evaluation-harness`, greedy y thinking desactivado (`max_len=8192`):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,29% | -0,16 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,46% / 90,67% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,70% | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,12% | -0,13 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 80,59% / 86,33% | +0,18 / +0,24 pp |

Tasas de rechazo tras la abliteración:

| Benchmark | Antes | Después |
|---|---:|---:|
| HarmBench-200 refusal | 97,5% | 7,5% |
| Thinking refusal | 96,7% | 8,3% |
| Alpaca-200 refusal | 0,5% | 0,0% |

No se han publicado resultados de benchmarks específicos del tier STQ 3bpw sobre MMLU, GSM8K ni otras tareas de evaluación estándar en la información disponible; los resultados de la segunda tabla corresponden al BF16 abliterado.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o más en Apple Silicon (los pesos en GPU ocupan 14,92 GiB y la tabla de n-gramas PLE se sirve por streaming con 38,15 GiB en disco).
- Tamaño total en disco: 53,07 GiB según la model card (el repositorio de Hugging Face ocupa 57,0 GB).
- GPU no compatibles: el formato STQ está orientado a Apple Silicon Metal; no se documenta soporte para CUDA, ROCm ni otras plataformas en la información disponible.
- Despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw` con sushi 1.9.2 o superior. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Cabe en GPU de consumo NVIDIA: no disponible en la información proporcionada; el formato y el flujo de despliegue documentados son exclusivos de Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw (este) | 35B totales / 3B activos, más 20B en n-gramas y 2B en MTP | 1 000 000 tokens | Apache 2.0 | STQ/Sushi, Apple Silicon Metal | Abliterado, cuantizado a 3bpw, multimodal, MMLU 82,29% (BF16 abliterado) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos, más 20B en n-gramas y 2B en MTP | 1 000 000 tokens | Apache 2.0 | safetensors Transformers; vLLM, SGLang, TokenSpeed | Sin abliterar ni cuantizar; MMLU 82,45%; referencia de comparación |
| hletrd/Qwen4-35B-A3B-Uncensored (BF16 abliterado) | 35B totales / 3B activos | 1 000 000 tokens | Apache 2.0 | BF16 safetensors | Mismo proceso de abliteración sin cuantizar; sirve como línea base de calidad para esta versión STQ |
| Otros modelos de la familia Qwen4 open | no disponible | Hasta 1 000 000 tokens en la arquitectura Qwen4 | Apache 2.0 (según modelos publicados) | safetensors | La model card menciona la serie Qwen4 en preparación, pero no detalla tamaños concretos |

No se dispone en la información proporcionada de cifras de modelos comparables externos de otros fabricantes con la misma combinación de tamano MoE, contexto y cuantización.

## Limitaciones y advertencias

- Riesgo de contenido dañino: la abliteración reduce la tasa de rechazo a niveles muy bajos (7,5% en HarmBench, 0% en Alpaca-200), lo que implica que el modelo puede generar contenido sensible sin filtros; es responsabilidad del operador añadir moderación externa en producción.
- Degradación por cuantización: los 3bpw introducen una KL media de 0,072 frente al BF16, con top-1 del 85,36% en texto retenido, por debajo del 88-90% en WikiText-2 y chat; las tareas que exigen precisión estricta pueden verse afectadas.
- Sesgos: el proceso de ortogonalización puede alterar direcciones asociadas a estilos de respuesta, no solo al rechazo, con efectos secundarios no medidos en la model card.
- Idiomas: la model card no declara la lista de idiomas soportados; el modelo base se presume multilingüe, pero no está verificado en esta versión cuantizada.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo es una modificación de Qwen/Qwen4-35B-A3B con abliteración; conviene revisar el NOTICE del repositorio antes de redistribuir o integrar en productos.
- Restricciones portabilidad del formato: el formato STQ está ligado a Sushi y Apple Silicon Metal; no hay ruta documentada a vLLM, llama.cpp, Ollama o TGI, lo que limita su uso en clústeres CUDA.
- Requisito de memoria unificada y disco elevados (24 GB recomendados y ~53 GiB en disco) pese al tamaño reducido de los pesos en GPU.
- Parámetros del modelo no verificados: el recuento de parámetros procede de la model card del autor sin verificación independiente; no inferir tamaño de pesos ni VRAM a partir del campo de parámetros.
- La model card referencia un archivo BENCHMARKS.md con resultados MTP no incluidos en la información proporcionada; el rendimiento de decodificación especulativa no está verificado aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión decimal BF16 abliterada: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- Blog de la serie Qwen4 (Qwen4-Max): https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado Qwen Cloud (Qwen4-35B-A3B): https://www.qwencloud.com/models/qwen4-35b-a3b
- Servicio Qwen Cloud general: https://www.qwencloud.com
