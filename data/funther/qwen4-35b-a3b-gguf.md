# Funther/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de 35 000 millones de parámetros totales con solo 3000 millones activos por token, diseñado para inferencia eficiente en despliegues locales y autoalojados. La versión aquí descrita es una cuantización GGUF publicada por el usuario Funther, generada con la herramienta Unsloth y basada en los pesos originales de Qwen.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un esquema híbrido de 40 capas, lo que permite una ventana de contexto nativa de 1 048 576 tokens con una huella de caché drásticamente reducida. Incorpora además 20 000 millones de parámetros en embeddings n-gram y 2 000 millones en un módulo MTP (multi-token prediction) para decodificación especulativa.

El modelo está orientado a tareas agénticas de largo horizonte, generación de código (incluido desarrollo frontend, modelado 3D y videojuegos) y eficiencia de tokens en tareas multi-turno. Su licencia Apache 2.0 y su naturaleza MoE lo hacen especialmente atractivo para despliegues en hardware de consumo mediante cuantización agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con Gated Residual y MTP |
| Parametros totales | 56 376 690 560 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1 048 576 tokens (nativo) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1), incluida cuantización de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 compartida de key) con presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el vocabulario de 248 320 tokens (con padding).

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. El Gated Residual tiene 4 ramas con rango de cuello de botella 256. Los embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) mejoran la calidad sin coste computacional adicional. El módulo MTP de 1 capa, entrenado con múltiples pasos, habilita decodificación especulativa. El entrenamiento incluye pre-entrenamiento y post-entrenamiento, aunque no se especifican el número de tokens ni la composición del dataset en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Generación de código, incluido desarrollo frontend, modelado 3D y videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas con múltiples rondas de interacción.
- Soporte de tool calling y function calling (etiqueta endpoints_compatible).
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda.
- Procesamiento de contexto ultra-largo (hasta 1M tokens) gracias a la atención híbrida.
- Capacidades multilingües: no disponible en detalle.

## Casos de uso

- Asistencia agéntica de conocimiento: el modelo puede mantener tareas de productividad sostenidas durante muchas rondas gracias a su contexto de 1M tokens y su diseño para largo horizonte, adecuado para automatizar flujos de trabajo de oficina.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y refactorizar código, con especial rendimiento en frontend y herramientas creativas.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar libros completos, informes o bases de código sin fragmentación, con caché reducida por la atención lineal.
- Desarrollo de videojuegos y 3D: el modelo está entrenado para asistir en modelado 3D y desarrollo de juegos con software profesional, útil como copiloto en estudios pequeños.
- Despliegue local en hardware de consumo: la cuantización de 3 bits de Unsloth permite ejecutar el modelo con 18 GB de RAM mediante offload del Engram a SSD, ideal para entornos sin GPU dedicada.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, con coste reducido por la eficiencia de tokens y la activación de solo 3B parámetros.
- Investigación y experimentación: al ser Apache 2.0 y estar disponible en GGUF, sirve para fine-tuning y evaluación en entornos académicos sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B están siendo finalizados y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; la cuantización de 3 bits puede ejecutarse con 18 GB de RAM según Unsloth, con offload del Engram a SSD.
- El repo GGUF ocupa 744,4 GB en total (incluye múltiples cuantizaciones).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño MoE (3B activos) es plausible en GPUs de consumo con cuantización, pero no se confirma.
- Cabe en GPU de consumo: sí, según Unsloth, con cuantización de 3 bits y 18 GB de RAM (no especifica VRAM de GPU).
- Opciones de despliegue: Unsloth Desktop, llama.cpp; compatible con endpoints (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles; el MTP integrado en cada cuantización acelera la inferencia mediante decodificación especulativa.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información recibida.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Idiomas soportados no especificados; el soporte multilingüe no está confirmado.
- La cuantización GGUF puede degradar la precisión respecto a los pesos originales en safetensors, especialmente en 3 bits.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria de la calidad de la cuantización.
- El uso del Engram con offload a SSD requiere herramientas específicas (Unsloth Desktop) y puede introducir latencia adicional.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen/Qwen4-35B-A3B.
- El tamaño del repo (744,4 GB) implica requisitos de almacenamiento considerables para descargar todas las cuantizaciones.

## Enlaces

- [Hugging Face: Funther/Qwen4-35B-A3B-GGUF](https://huggingface.co/Funther/Qwen4-35B-A3B-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Guía de Qwen4-35B-A3B en Unsloth](https://unsloth.ai/docs/models/qwen4)
- [GGUF dinámicos v3.1 de Unsloth](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs)
- [Repositorio de Unsloth en GitHub](https://github.com/unslothai/unsloth/)
- [Guía del Engram](https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram)
- [Guía de MTP y decodificación especulativa](https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding)
- [Unsloth Desktop](https://unsloth.ai/docs/desktop)
- [Blog de Qwen4-35B-A3B](https://qwen.ai/blog?id=qwen4-35b-a3b)
- [Blog de Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [Discord de Unsloth](https://discord.gg/unsloth)
