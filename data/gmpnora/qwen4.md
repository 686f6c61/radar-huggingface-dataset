# gmpNora/qwen4

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), distribuido en este repositorio por el usuario gmpNora como una conversión a GGUF basada en el trabajo de Unsloth. Se trata de un modelo Mixture of Experts (MoE) de 35 000 millones de parámetros totales con solo 3000 millones activos por token, lo que lo sitúa en la categoría de modelos ultrarrápidos y eficientes para inferencia local. La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), e incorpora incrustaciones de n-gramas (20 000 millones de parámetros adicionales) y una capa MTP para decodificación especulativa.

La característica más destacada es su ventana de contexto nativa de 1 048 576 tokens, habilitada por la arquitectura híbrida de atención, que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas. El modelo está orientado a tareas agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo de conocimiento profesional.

Este repositorio concreto contiene cuantizaciones GGUF dinámicas v3.1 de Unsloth, diseñadas para maximizar la precisión en inferencia local. El tamaño del repositorio (743,7 GB) refleja la inclusión de múltiples variantes de cuantización. La licencia Apache 2.0 permite uso comercial sin restricciones significativas. Es relevante ahora porque representa la llegada de la arquitectura Qwen4 al ecosistema abierto, con soporte para despliegue en hardware de consumo mediante la técnica de offload de Engram a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (atención dispersa) + MoE con n-gram embeddings |
| Parametros totales | 35B (modelo principal) + 20B (n-gram embeddings) + 2B (MTP); total safetensors reportado: 56 376 690 560 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1 048 576 tokens nativo |
| Tipos de cuantizacion | GGUF dinámicas v3.1 de Unsloth (incluye 3-bit con offload de Engram a SSD) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como base del modelo original) |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B se organiza en 40 capas con un layout oculto de 10 bloques compuestos por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, cada una acompañada de su correspondiente capa MoE. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention utiliza 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256 y un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimensión intermedia 512, de los cuales se activan 8 enrutados más 1 compartido por token. La dimensión oculta es 2048 y el embedding de tokens tiene 248 320 entradas (con padding).

Una innovación clave son las incrustaciones de n-gramas: 10 millones de bigramas/trigramas en la capa 2, que mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El modelo también incorpora una capa MTP (Multi-Token Prediction) de 1 capa entrenada con múltiples pasos, que habilita decodificación especulativa opcional integrada en cada cuantización para acelerar la inferencia. El entrenamiento pasó por fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La arquitectura híbrida de atención reduce la huella de caché y permite el contexto nativo de un millón de tokens con inferencia más rápida en secuencias largas.

## Capacidades

- Generación de texto y razonamiento multi-step con modo de pensamiento (thinking) y niveles de esfuerzo configurables.
- Comprensión de imágenes mediante codificador de visión integrado (pipeline image-text-to-text).
- Generación de código, con énfasis en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas complejas con múltiples rondas de interacción.
- Soporte de tool calling y function calling (etiqueta endpoints_compatible en el repositorio).
- Decodificación especulativa mediante MTP para acelerar la generación.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar componentes UI, maquetación y lógica de interacción en frameworks modernos, aprovechando su entrenamiento específico en entregables visuales y su ventana de contexto de 1M tokens para mantener coherencia en proyectos grandes.
- Agentes autónomos de larga duración: con 1 048 576 tokens de contexto y capacidades agénticas mejoradas, puede gestionar flujos de trabajo que requieren decenas de pasos sin perder el hilo de la tarea, ideal para automatización de procesos de conocimiento.
- Análisis de documentos extensos con visión: al combinar contexto de un millón de tokens con codificador de visión, puede procesar informes, contratos o manuales con imágenes intercaladas y responder preguntas sobre ellos.
- Asistencia en modelado 3D y videojuegos: el modelo está entrenado para usar software profesional y herramientas de creación, por lo que puede guiar o generar scripts para Blender, Unity u otros entornos.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones GGUF de 3 bits y al offload de Engram a SSD, puede ejecutarse en equipos con 18 GB de RAM, lo que lo hace viable para desarrolladores sin acceso a GPUs de datacenter.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y endpoints compatibles, puede integrarse en herramientas de revisión automática, generación de tests o documentación técnica.
- Atención al cliente automatizada: su eficiencia de tokens y capacidad multi-turno con contexto largo permiten gestionar conversaciones prolongadas con historial extenso sin degradación significativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de benchmarks para Qwen4-35B-A3B "se están finalizando y se actualizarán en esta sección".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; la model card menciona que una cuantización de 3 bits con offload de Engram a SSD puede ejecutarse con 18 GB de RAM.
- El repositorio completo ocupa 743,7 GB, lo que sugiere múltiples variantes de cuantización (desde 3-bit hasta posiblemente 8-bit o superiores).
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de parámetros activos (3B), es plausible que quepa en GPUs de consumo, pero no se confirma.
- Opciones de despliegue: Unsloth Desktop (con offload automático de Engram a SSD) y llama.cpp. El tag endpoints_compatible sugiere compatibilidad con APIs de endpoints.
- Latencia y throughput: no disponibles. La arquitectura híbrida de atención y el MTP están diseñados para reducir latencia y aumentar throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B + 20B n-gram + 2B MTP | 3B | 1 048 576 | Apache 2.0 | GGUF, safetensors |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen4-Max | no disponible (ultra-sparse) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a otros modelos no está validado de forma independiente.
- La model card no detalla los idiomas soportados ni la composición del dataset de entrenamiento, lo que impide evaluar sesgos lingüísticos o culturales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y sin validación comunitaria.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base Qwen/Qwen4-35B-A3B podría tener condiciones adicionales no reflejadas en este repositorio; se recomienda verificar la licencia del modelo original.
- El offload de Engram a SSD introduce dependencia de almacenamiento y puede afectar a la latencia en comparación con la inferencia totalmente en memoria.
- La ventana de contexto de 1M tokens es nativa, pero el rendimiento en los extremos de esa ventana no está documentado con benchmarks.
- El tamaño del repositorio (743,7 GB) requiere espacio de almacenamiento considerable y una gestión cuidadosa de las variantes de cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gmpNora/qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de Unsloth para ejecutar Qwen4-35B-A3B: https://unsloth.ai/docs/models/qwen4
- Guía de GGUF dinámicas v3.0/v3.1 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (offload a SSD): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP (decodificación especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
