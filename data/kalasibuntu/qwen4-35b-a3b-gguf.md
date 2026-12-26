# kalasibuntu/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) de tipo causal con codificador de visión, desarrollado por el equipo Qwen y distribuido en este repositorio como cuantizaciones GGUF por el usuario kalasibuntu, con cuantizaciones dinámicas de Unsloth. Se trata de un modelo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, más 20.000 millones de parámetros en embeddings de n-gramas y 2.000 millones para MTP (multi-token prediction). El objetivo es ofrecer inferencia eficiente en local con una ventana de contexto nativa de 1.048.576 tokens.

La arquitectura híbrida combina capas de atención lineal Gated DeltaNet con atención dispersa Qwen Sparse Attention, lo que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas. El modelo está orientado a tareas agénticas de largo horizonte: conocimiento profesional, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de juegos) y reducción del coste por tarea gracias a un modo de razonamiento más conciso por nivel de esfuerzo.

Este repositorio es relevante porque pone a disposición del público cuantizaciones GGUF de un modelo cuyos benchmarks aún están siendo finalizados, con soporte para offload del Engram a SSD y decodificación especulativa MTP opcional, lo que permite ejecutar la cuantización de 3 bits en tan solo 18 GB de RAM según la documentación de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida causal con codificador de visión: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 35B (más 20B en embeddings de n-gramas y 2B en MTP); 56.376.690.560 pesos en el Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1; se menciona explícitamente 3 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 744,4 GB) |

## Arquitectura y entrenamiento

El modelo tiene 40 capas organizadas en un patrón de 10 bloques donde cada bloque contiene 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048, con 248.320 tokens en el vocabulario (con padding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza de 256, RoPE de 64 dimensiones, un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2048 tokens. En la capa 2 se incorporan 10.000.000 de bigramas/trigramas como n-gram embedding, y el residuo con puerta tiene 4 ramas con rango de cuello de botella 256. El bloque MoE cuenta con 256 expertos con dimensión intermedia 512.

El entrenamiento pasó por pre-entrenamiento y post-entrenamiento, e incorpora una capa MTP entrenada con multi-steps para decodificación especulativa. La innovación estructural clave es la combinación de atención lineal y dispersa con embeddings de n-gramas: la primera reduce el coste de caché y acelera secuencias largas, mientras que los n-gramas mejoran la calidad sin coste adicional de cómputo ni memoria. El offload del Engram a SSD, documentado por Unsloth, permite liberar RAM/VRAM sustituyendo n-gramas por los propios del usuario. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto causal en contexto conversacional.
- Comprensión de imágenes y entradas image-text-to-text mediante codificador de visión.
- Razonamiento en modo «thinking» con niveles de esfuerzo separados y más concisos que en versiones anteriores.
- Capacidades agénticas de largo horizonte: tareas prolongadas de conocimiento profesional y trabajo de asistente.
- Generación de código orientada a entregables visuales: frontend, modelado 3D y desarrollo de juegos con herramientas y software profesionales.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más corto por ronda, con menor coste total por tarea.
- Decodificación especulativa mediante MTP opcional integrado en cada cuantización.
- Contexto nativo de 1.000.000 de tokens para documentos extensos y conversaciones de largo alcance.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Idiomas y multilingüismo: no disponible.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo está entrenado específicamente para tareas sostenidas de conocimiento profesional, con 1M de tokens de contexto y decodificación especulativa MTP que acelera las rondas repetidas de agente.
- Desarrollo frontend asistido: la capacidad reforzada de Qwen4 en código para entregables creativos permite generar componentes y maquetación integrando capturas o diseños como entrada image-text-to-text.
- Modelado 3D y scripting de herramientas: el modelo puede razonar sobre código de herramientas profesionales y material visual, adecuado para pipelines de generación de assets descriptivos.
- Análisis de documentos extensos: con 1.048.576 tokens nativos y atención híbrida de bajo coste de caché, se pueden procesar informes, bases de código o expedientes completos en una sola ventana.
- Despliegue local en estación de trabajo: la cuantización de 3 bits GGUF puede ejecutarse en 18 GB de RAM con offload del Engram a SSD, adecuado para desarrolladores con equipos de gama alta sin GPU profesional.
- Prototipado rápido en llama.cpp: al ser GGUF compatible con llama.cpp y la app Unsloth Desktop, el modelo puede servir en pruebas locales antes de migrar a infraestructura de mayor escala.
- Agente de razonamiento con presupuesto de cómputo ajustable: los niveles de esfuerzo del modo think permiten elegir entre respuestas rápidas y razonamientos profundos según el coste por tarea requerido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B «están siendo finalizados y se actualizarán en esta sección».

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 744,4 GB; la cuantización de 3 bits se ha demostrado con 18 GB de RAM usando offload del Engram a SSD según Unsloth.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU consumer: no disponible de forma explícita; el dato documentado es el despliegue en 18 GB de RAM con cuantización de 3 bits y offload a SSD.
- Opciones de despliegue: llama.cpp y la app Unsloth Desktop (soportan GGUF); el repo está marcado como compatible con endpoints.
- Latencia y throughput: no disponibles; se menciona que MTP opcional y el offload de cuantizaciones dinámicas mejoran la inferencia local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo GGUF) | 35B totales, 3B activos + 20B n-gramas + 2B MTP | 1.048.576 | Benchmarks pendientes | Apache 2.0 | GGUF en Hugging Face; llama.cpp y Unsloth Desktop |
| Qwen4-Max | Ultra-esparso, no disponible | No disponible | Flagship de la serie Qwen4 según el blog | No disponible | Qwen Qwen4-Max (blog) |
| Qwen3.8-Flash-Next | No disponible | No disponible | Arquitectura Qwen4 previa adoptada por la comunidad | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, creado el mismo día de la consulta; no existe validación comunitaria de las cuantizaciones publicadas.
- Los benchmarks oficiales del modelo todavía no se han publicado, por lo que no hay evidencia numérica comparativa del rendimiento de esta cuantización frente a FP16.
- La cubicación del repositorio (744,4 GB) implica un consumo de almacenamiento elevado; los requisitos reales dependen de la cuantización concreta descargada.
- Los idiomas soportados no se detallan en la información disponible.
- No se detallan sesgos conocidos ni tasas de alucinación; el modo think y las tareas agénticas de largo horizonte requieren supervisión en producción.
- El offload del Engram a SSD reduce RAM/VRAM, pero introduce dependencia de almacenamiento y latencia de lectura cuando el working set no cabe en memoria.
- La licencia Apache 2.0 permite uso comercial, pero no se han publicado restricciones o términos adicionales específicos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalasibuntu/Qwen4-35B-A3B-GGUF
- Guía de ejecución de Qwen4-35B-A3B (Unsloth): https://unsloth.ai/docs/models/qwen4
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de GGUF dinámicos v3.1 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram (mix and match): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- App Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Comunidad en Discord: https://discord.gg/unsloth
