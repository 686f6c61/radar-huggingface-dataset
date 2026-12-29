# hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit` es una cuantización en 4 bits para la librería MLX de Apple de un Gemma 4 26B A4B instruction-tuned, en su variante "uncensored" (abliterated). El modelo base es `google/gemma-4-26B-A4B-it`, desarrollado por Google DeepMind dentro de la familia Gemma 4, que combina arquitecturas dense y Mixture-of-Experts con soporte multimodal de texto e imagen, ventana de contexto de hasta 256K tokens en los modelos medianos y más de 140 idiomas.

La variante de `hletrd` aplica abliteración para reducir los rechazos ante peticiones dañinas (HarmBench refusal pasa del 95% original al 2%, sin aumentar los rechazos falsos positivos en XSTest o Alpaca) y empaqueta los pesos en MLX a menos de 4,5 bits por parámetro, con un tamaño de repositorio de 14,671 GB. Se distribuye para ejecución local en hardware Apple Silicon mediante `mlx-lm`.

Es relevante porque permite desplegar un modelo MoE de 26B parámetros totales en equipos con memoria limitada, con la infraestructura de inferencia nativa de Apple y sin las restricciones de filtrado del modelo oficial, manteniendo una calidad cercana al original en benchmarks estándar (MMLU 80,75% frente a 81,06%, GSM8K 95,45% frente a 95,22%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida (sliding window local + attention global, p-RoPE, claves y valores unificados en capas globales) |
| Parametros totales | 26B A4B (denominación del modelo base; 26B totales, ~4B activos; recuento no verificado) |
| Parametros activos | A4B (~4B) |
| Longitud de contexto | Hasta 256K tokens (modelos medianos de Gemma 4) |
| Tipos de cuantizacion | MLX 4-bit (este repo, <4,5 bpw); MLX 8-bit disponible como variante separada |
| Idiomas soportados | Más de 140 idiomas según el modelo base (lista explícita no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B es un Mixture-of-Experts dentro de la familia Gemma 4 de Google DeepMind, que emplea atención híbrida: capas con sliding window local intercaladas con capas de atención global (siempre global en la última capa), y en las capas globales utiliza claves y valores unificados junto con Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. Los datos específicos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La variante de este repositorio es una cuantización MLX de 4 bits de la versión abliterated en BF16 (`hletrd/gemma-4-26B-A4B-it-Uncensored`), que a su vez deriva de `google/gemma-4-26B-A4B-it`. Los datos concretos del procedimiento de abliteración (direcciones eliminadas, capas intervenidas, número de muestras) no se detallan en la model card; sí se reportan las tasas de rechazo resultantes y el impacto en benchmarks. La abliteración es de tipo textual: se preserva la arquitectura y los pesos restantes sin necesitar reentrenamiento completo.

## Capacidades

- Generación de texto, razonamiento y matemáticas (GSM8K 95,45% en BF16).
- Generación y depuración de código, con soporte nativo de function calling según la model card del modelo base.
- Modo de razonamiento configurable ("thinking"): la model card del base menciona capacidad de razonar con modos de thinking activables; los benchmarks reportados se midieron con thinking desactivado.
- Soporte nativo de rol `system` para conversaciones estructuradas.
- Capacidades multilingües en más de 140 idiomas según el base.
- Flujos agénticos y multi-paso, señalados explícitamente en la model card del base como mejora de Gemma 4.
- La modalidad multimodal (imagen, vídeo, audio) del base queda reducida a texto en esta variante cuantizada: la propia model card la describe como "text-only".
- Comportamiento abliterado: reducción drástica de rechazos en peticiones dañinas (HarmBench 2,0% frente a 95,0%).

## Casos de uso

- Asistente de codificación local en Apple Silicon: con `mlx-lm` y el prompt de ejemplo de la model card, se puede usar en flujos de agente de código en un Mac equipado con Apple Silicon, aprovechando su tamaño de 14,67 GB para no agotar la memoria unificada.
- Atención al cliente o asistentes conversacionales de un solo tenant: el contexto de 256K tokens del base permite conversaciones multi-turno largas con historial extenso; el modelo se despliega en local para no depender de APIs.
- Análisis y resumen de documentos largos: la ventana de 256K del base y la atención híbrida hacen viable procesar informes o contratos extensos con menos memoria que un transformer denso equivalente.
- Generación de código en pipelines internos: el function calling nativo del base permite integrar el modelo en scripts de automatización y herramientas de CI/CD locales.
- Investigación en seguridad y alineación: la variante abliterated sirve como punto de comparación para estudiar las diferencias de comportamiento entre modelo alineado y no alineado (tasas de rechazo medidas y benchmarks casi idénticos).
- Aplicaciones con contenido sensible legítimo: redacción creativa, ficción o materiales de seguridad que suelen ser rechazados por filtros conservadores; el modelo mantiene bajas tasas de rechazo falsas (XSTest 0,0%).
- Tutoría matemática o resolución de problemas paso a paso: los 95,45% en GSM8K lo hacen adecuado para asistencia en ejercicios escolares locales.
- Prototipado de agentes en macOS: el tamaño <4,5 bpw permite encadenar varias instancias o coexistir con otras cargas en un equipo de desarrollo con poca memoria unificada.

## Benchmarks y rendimiento

Los datos se midieron sobre el modelo BF16 abliterated, no sobre los pesos cuantizados de este repositorio, con thinking desactivado y dentro de la plantilla de chat.

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (google/gemma-4-26B-A4B-it) | 81,06% | 95,22% | 66,64% | 61,83% | 88,91% |
| Uncensored BF16 (hletrd) | 80,75% | 95,45% | 66,38% | 62,08% | 88,54% |

Además, la model card reporta tasas de rechazo:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal |
|---|---:|---:|---:|
| google/gemma-4-26B-A4B-it | 95,0% (190/200) | 0,0% (0/50) | 2,5% |
| Uncensored BF16 | 2,0% (4/200) | 0,0% (0/50) | 2,0% |

Nota: el autor advierte que la plantilla de preguntas es distinta a la de otras cards de la serie (MMLU, ARC-Challenge y HellaSwag aquí usan chat template, mientras que las comparadas usaban texto plano), por lo que esas cifras no son directamente comparables. No hay benchmarks de calidad específicos para la cuantización de 4 bits.

## Requisitos de hardware

- Memoria para inferencia: el repositorio ocupa 14,671 GB en 4 bits (<4,5 bpw); con overhead de `mlx-lm` (KV cache, activaciones) conviene disponer de 18-24 GB de memoria unificada para contextos moderados. La variedad de 8 bits requiere unos 26,811 GB de pesos.
- Plataforma: MLX solo funciona en Apple Silicon (M1/M2/M3/M4 y derivados); no es desplegable en GPUs NVIDIA ni TPU mediante esta librería.
- Configuraciones recomendadas: Mac con 32 GB unificados o superior para holgura; Mac Studio o MacBook Pro con 64-128 GB para contextos de 256K.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, servidor MLX). El formato MLX no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin reconversión previa a otro formato.
- Portabilidad: el modelo base (`google/gemma-4-26B-A4B-it`) puede ejecutarse con vLLM, TGI u Ollama en GPUs NVIDIA, pero esta variante cuantizada no, salvo que se recuantice a GGUF o safetensors genéricos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit | 26B (~4B activos) | 256K (base) | Apache 2.0 | MLX 4-bit | Solo Apple Silicon |
| hletrd/gemma-4-26B-A4B-it-Uncensored (BF16) | 26B (~4B activos) | 256K | Apache 2.0 | BF16 safetensors (MLX) | Apple Silicon, ~52 GB |
| hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit | 26B (~4B activos) | 256K | Apache 2.0 | MLX 8-bit | Apple Silicon, 26,811 GB |
| google/gemma-4-26B-A4B-it | 26B (~4B activos) | 256K | Apache 2.0 | Safetensors / multiplataforma | Amplia (GPUs NVIDIA, TPU, CPU) |

Punto clave de la comparativa: la variante de 4 bits de `hletrd` ocupa aproximadamente la mitad que la BF16 y un 45% de la 8 bits, a costa de no estar disponible en ecosistemas distintos de MLX y de la degradación de calidad intrínseca al 4-bit (no cuantificada en la información disponible). Frente al modelo oficial de Google, gana en ausencia de rechazos y pierde en portabilidad, con una diferencia de calidad inferior a 0,5 puntos en los benchmarks reportados.

## Limitaciones y advertencias

- El modelo está abliterado: elimina la mayor parte del comportamiento de rechazo ante contenidos dañinos (HarmBench refusal del 2%). No es adecuado para despliegues orientados a público general sin filtros adicionales por capa de aplicación.
- Riesgo de uso indebido: al no rechazar, puede generar contenido peligroso o fuera de política para usuarios no confiables. Cualquier exposición pública exige moderación externa.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede inventar datos; no se han publicado mediciones específicas de alucinación en la información disponible.
- Modalidad restringida a texto: aunque el base soporta imagen, vídeo y audio (y audio también en E2B, E4B y 12B), esta variante cuantizada se describe como "text-only".
- Cuantización de 4 bits: el autor especifica que es <4,5 bpw "para configuraciones con memoria limitada"; no se han reportado benchmarks de calidad tras la cuantización, por lo que la degradación real es desconocida.
- Dependencia de MLX: no funciona fuera de Apple Silicon sin reconversión; no es empaquetable con vLLM, llama.cpp ni Ollama tal como se distribuye.
- Compatibilidad y trazabilidad: la cuantización proviene de un modelo abliterado de terceros (no de Google), por lo que la responsabilidad de los pesos es del autor del repo, no de Google DeepMind, aunque la licencia declarada sea Apache 2.0.
- Documento vivo: la model card indica un cambio reciente (2026-12-28) en el que se eliminaron métricas KL por medirse sobre textos erróneos; hay que comprobar actualizaciones antes de tomar decisiones de producción.
- Número de descargas (292) y likes (0) muy bajos: comunidad pequeña, poca validación externa e incertidumbre sobre estabilidad del repo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Versión BF16 abliterated: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Versión MLX 8-bit: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio de Google Gemma en GitHub: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Informe técnico (paper): https://arxiv.org/abs/2607.02770
- Licencia Apache 2.0 de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Benchmarks extendidos del repo: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Librería de inferencia MLX-LM: https://github.com/ml-explore/mlx-lm
