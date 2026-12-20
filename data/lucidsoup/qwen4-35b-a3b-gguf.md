# LucidSoup/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen y publicado en abierto bajo licencia Apache 2.0. Su arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un diseño híbrido de 40 capas, lo que le permite operar con una ventana de contexto nativa de 1.048.576 tokens manteniendo un coste de caché reducido.

El modelo activa 3.000 millones de parámetros de un total de 35.000 millones, a los que se suman 20.000 millones de parámetros en un módulo de embeddings de n-gramas y 2.000 millones adicionales para decodificación especulativa (MTP). Está orientado a tareas agénticas de larga duración, generación de código (incluido desarrollo frontend, modelado 3D y videojuegos) y flujos de trabajo de conocimiento que requieren múltiples pasos de razonamiento.

La ficha que nos ocupa corresponde a la cuantización GGUF publicada por el usuario LucidSoup, generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs). Esta variante está pensada para inferencia local mediante llama.cpp o la aplicación Unsloth Desktop, e incorpora mecanismos como el offload del módulo Engram a SSD para reducir el consumo de RAM/VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE + n-gram embeddings + MTP |
| Parametros totales | 35.000 millones (más 20.000 millones de n-gram embedding y 2.000 millones de MTP) |
| Parametros activos | 3.000 millones (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente una variante de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 744,4 GB con múltiples cuantizaciones) |
| Dimension oculta | 2048 |
| Capas | 40 (layout: 10 × [3 × (Gated DeltaNet → MoE) → 1 × (Sparse Attention → MoE)]) |
| Cabezas de atencion lineal | 32 para V y 16 para QK, dimensión 128 |
| Cabezas de atencion dispersa | 16 para Q y 2 para KV, dimensión 256, RoPE de 64 |
| Presupuesto de atencion dispersa | 512 bloques o 2048 tokens |
| Vocabulario | 248.320 (padded) |
| N-gram embedding | 10.000.000 (bigramas/trigramas en capa 2) |
| MTP | 1 capa, entrenada con múltiples pasos |
| Parametros de pesos completos (metadatos Hub) | 56.376.690.560 |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B es un transformer híbrido que alterna capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK) con capas de Qwen Sparse Attention (16 cabezas para Q y 2 para KV, con un indexador MQA de 4 cabezas de consulta y 1 de clave compartida). El layout de 40 capas sigue el patrón 10 × [3 × (Gated DeltaNet → MoE) → 1 × (Sparse Attention → MoE)]. Cada capa MoE dispone de 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Se añade un módulo de residual con compuerta de 4 ramas y rango de cuello de botella 256.

Un elemento diferencial es el módulo de n-gram embeddings (10 millones de bigramas/trigramas en la capa 2), que mejora la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador. Además, incorpora una capa MTP (Multi-Token Prediction) entrenada con múltiples pasos que habilita decodificación especulativa para acelerar la inferencia. El modelo se entrenó en dos fases (pre-entrenamiento y post-entrenamiento), aunque la model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Comprensión de imagen y texto (pipeline `image-text-to-text`, con codificador de visión).
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas con múltiples rondas de interacción.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Contexto nativo de 1.048.576 tokens con caché reducida gracias a la atención lineal.
- Decodificación especulativa mediante MTP integrada en todas las cuantizaciones.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no listados).

## Casos de uso

- Desarrollo de software asistido en producción: el modelo puede generar código en múltiples lenguajes y mantener conversaciones largas sobre una base de código completa gracias a su contexto de 1M tokens, integrándose en pipelines de revisión o generación de parches.
- Agentes autónomos de larga duración: tareas que requieren decenas de pasos (investigación, recopilación de datos, edición de archivos) se benefician del contexto extenso y de la eficiencia de tokens, que reduce el número de rondas necesarias.
- Generación de interfaces y experiencias frontend: a partir de descripciones o capturas de pantalla, el modelo puede producir componentes web, estilos y lógica de interacción, aprovechando su codificador de visión.
- Atención al cliente con historial extenso: conversaciones multi-turno con documentos o tickets adjuntos que caben en la ventana de 1M tokens sin truncamiento.
- Análisis de documentos largos con imágenes: informes, contratos o manuales técnicos con figuras y tablas, donde el modelo debe razonar sobre texto e imagen de forma conjunta.
- Modelado 3D y prototipado de videojuegos: generación de scripts, descripciones de escenas y lógica de juego en un entorno de herramientas profesionales.
- Despliegue local en estaciones de trabajo: la cuantización GGUF de 3 bits con offload de Engram a SSD permite ejecutar el modelo en equipos con 18 GB de RAM, útil para entornos sin GPU dedicada o con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B están siendo finalizados y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card menciona que la cuantización de 3 bits con offload de Engram a SSD puede ejecutarse con 18 GB de RAM.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: sí, según la referencia a 18 GB de RAM con cuantización de 3 bits y offload a SSD; no se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp, Unsloth Desktop; el repo incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible. Se menciona que MTP (decodificación especulativa) está integrado en todas las cuantizaciones para acelerar la inferencia.
- Tamaño del repositorio: 744,4 GB (contiene múltiples cuantizaciones GGUF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B totales / 3B activos (+20B n-gram +2B MTP) | 1.048.576 | Apache 2.0 | GGUF en Hugging Face (LucidSoup) |
| Qwen4-Max | no disponible | no disponible | no disponible | blog de Qwen (flagship de la serie) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | mencionado como predecesor de la arquitectura Qwen4 |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; como modelo generativo, debe validarse en aplicaciones críticas.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se especifican idiomas soportados ni su calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: la model card advierte que los benchmarks están pendientes de finalización; el repositorio GGUF es una cuantización de terceros (LucidSoup) basada en el modelo original de Qwen, por lo que la fidelidad respecto al modelo base depende del proceso de cuantización. El tamaño del repo (744,4 GB) implica requisitos de almacenamiento considerables. El offload de Engram a SSD introduce dependencia de almacenamiento persistente y puede afectar a la latencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LucidSoup/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUF dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP (decodificación especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
