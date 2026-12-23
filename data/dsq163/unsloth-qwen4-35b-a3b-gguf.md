# dsq163/unsloth-Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, desarrollado por Qwen (Alibaba), que combina una arquitectura híbrida de atención lineal y atención dispersa con un Mixture of Experts (MoE) de 256 expertos. El modelo tiene 35.000 millones de parámetros totales con 3.000 millones activados por token, más 20.000 millones de parámetros en embeddings de n-gramas y 2.000 millones en un módulo MTP (multi-token prediction). Su contexto nativo es de 1.048.576 tokens.

La versión publicada en este repositorio es una cuantización GGUF realizada por dsq163 usando la metodología Unsloth Dynamic v3.1, orientada a inferencia local y autoalojada. Destaca por su eficiencia en secuencias largas gracias a la combinación de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, que reduce drásticamente la huella de caché KV. El modelo está pensado para aplicaciones agénticas de largo horizonte, generación de código, desarrollo frontend y tareas que requieren múltiples rondas de interacción con alta eficiencia de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE, más codificador de visión y embeddings de n-gramas |
| Parametros totales | 35B (más 20B en embeddings de n-gramas y 2B en MTP); 56.376.690.560 según metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1, incluye variante de 3 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantización); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido con 40 capas organizadas en un patrón de 10 bloques, cada uno con 3 subbloques de Gated DeltaNet seguidos de MoE y 1 subbloque de Qwen Sparse Attention seguido de MoE. La dimensión oculta es 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones, un indexador MQA con 4 cabezas de consulta y 1 de clave compartida, y un presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido. Incluye un Gated Residual con 4 ramas y rango de cuello de botella 256. Los embeddings de n-gramas (bigramas y trigramas en la capa 2) suman 10.000.000 entradas y mejoran la calidad sin coste adicional de cómputo. El módulo MTP de 1 capa, entrenado con múltiples pasos, permite decodificación especulativa.

El entrenamiento se divide en preentrenamiento y postentrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. La arquitectura está optimizada para eficiencia en secuencias largas: la combinación de atención lineal y dispersa reduce la caché KV y acelera la inferencia. Además, el modelo incorpora un mecanismo de offload de n-gramas a SSD (denominado Engram) que permite ejecutar la cuantización de 3 bits con 18 GB de RAM.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Capacidades de visión: el pipeline es image-text-to-text, con codificador de visión integrado.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Soporte de tool calling y function calling (etiqueta `endpoints_compatible` y naturaleza conversacional).
- Capacidades agénticas de largo horizonte: ejecución de tareas sostenidas con múltiples rondas de interacción.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda.
- Decodificación especulativa mediante MTP integrado en cada cuantización.
- Contexto nativo de 1M tokens para tareas que requieren documentos o historiales extensos.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistentes de conocimiento de largo horizonte: el modelo puede mantener tareas agénticas sostenidas con un contexto de 1M tokens, lo que permite procesar repositorios completos, documentación extensa o historiales de conversación largos sin truncamiento.
- Desarrollo frontend y generación de código visual: con codificador de visión y entrenamiento específico en frontend, 3D y videojuegos, puede generar componentes de interfaz a partir de capturas o descripciones y asistir en pipelines de desarrollo.
- Atención al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de producto adjunta, manteniendo coherencia en interacciones largas.
- Agentes autónomos con tool calling: el soporte de function calling y la eficiencia de tokens lo hacen adecuado para agentes que ejecutan múltiples llamadas a herramientas en tareas de automatización de flujos de trabajo.
- Análisis de documentos extensos con visión: al combinar visión y contexto de 1M tokens, puede procesar informes, contratos o documentación técnica con imágenes y texto en una sola pasada.
- Despliegue local en estaciones de trabajo: la cuantización de 3 bits con offload de n-gramas a SSD permite ejecutar el modelo en equipos con 18 GB de RAM, facilitando prototipado y uso personal sin infraestructura de servidor.
- Generación de código en producción con decodificación especulativa: el MTP integrado acelera la inferencia, útil en pipelines de CI/CD o asistentes de código con requisitos de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B están siendo finalizados y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card menciona que la cuantización de 3 bits con offload de n-gramas a SSD puede ejecutarse con 18 GB de RAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: la variante de 3 bits con offload está diseñada para equipos con 18 GB de RAM, lo que sugiere compatibilidad con GPU de consumo de gama alta, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados en la model card); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. El modelo base es Qwen/Qwen4-35B-A3B, pero no se incluyen métricas de comparación con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; como todo modelo generativo, existe riesgo inherente.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M tokens, pero no se especifican idiomas soportados ni posibles degradaciones en secuencias muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no obstante, el repositorio es una cuantización de terceros (dsq163) y conviene verificar la licencia del modelo base.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, creado y actualizado el 2026-12-23; el tamaño del repo es de 744,4 GB, lo que implica un coste de almacenamiento y descarga considerable. La model card advierte de que los benchmarks están pendientes de finalización. El uso de offload a SSD (Engram) puede introducir latencia adicional en inferencia local.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsq163/unsloth-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución de Qwen4-35B-A3B (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (offload de n-gramas): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP (decodificación especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
