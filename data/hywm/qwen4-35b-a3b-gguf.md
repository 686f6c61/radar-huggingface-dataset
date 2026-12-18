# hywm/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por Qwen (Alibaba) y convertido a GGUF por el usuario hywm con la metodología de Unsloth Dynamic v3.1. El modelo emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa MoE de 256 expertos, con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, lo que lo hace adecuado para inferencia local eficiente.

La propuesta de valor principal es un contexto nativo de 1.048.576 tokens con una huella de caché drásticamente reducida gracias a la atención lineal, además de un módulo de n-gram embeddings (Engram) de 20.000 millones de parámetros que puede descargarse a SSD para reducir el consumo de RAM/VRAM. El modelo está orientado a tareas agénticas de largo horizonte, generación de código y desarrollo visual (frontend, 3D, videojuegos), y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión |
| Parámetros totales | 35B (más 20B de n-gram embedding y 2B de MTP) |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | GGUF (Unsloth Dynamic v3.1; se menciona 3-bit como opción) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 744,4 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con encoder de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La columna vertebral consta de 40 capas organizadas en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; la Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de 64 y un indexador MQA (4 query heads, 1 shared key head) con presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. La dimensión oculta es 2048 y el vocabulario de 248.320 tokens (con padding).

Dos innovaciones destacan: por un lado, los n-gram embeddings (Engram) en la capa 2, con 10 millones de entradas de bigramas/trigramas y 20.000 millones de parámetros, que mejoran la calidad sin coste computacional adicional y pueden descargarse a SSD; por otro, un módulo MTP (Multi-Token Prediction) de 1 capa entrenado con múltiples pasos que habilita decodificación especulativa opcional. La combinación de atención lineal y dispersa reduce drásticamente la huella de la caché KV, permitiendo el contexto de 1M tokens nativo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con niveles de esfuerzo diferenciados y thinking más conciso.
- Comprensión de imágenes (pipeline image-text-to-text) mediante encoder de visión.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: entrega sostenida de tareas, razonamiento multi-paso y menor número de rondas de interacción.
- Eficiencia de tokens mejorada: menos rondas y pensamiento más breve por ronda.
- Contexto de 1M tokens para documentos y conversaciones extensas.
- Decodificación especulativa opcional vía MTP integrado en cada cuantización.
- Uso de n-gram embeddings intercambiables (mix & match).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el contexto de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncamiento.
- Asistentes agénticos de conocimiento: tareas de largo horizonte que requieren mantener el estado durante muchas rondas, con thinking conciso que reduce el coste por tarea completada.
- Generación de código en producción: integración en pipelines de CI/CD para revisión, generación y corrección de código, con la ventaja de un modelo de 3B activos que reduce el coste de inferencia.
- Desarrollo frontend y prototipado visual: combinación de encoder de visión y generación de código para iterar sobre interfaces a partir de capturas o mockups.
- Análisis de documentos extensos: resumen y extracción de información sobre contratos, informes o repositorios completos gracias a la ventana de 1M tokens.
- Despliegue local en estaciones de trabajo: con cuantización 3-bit y Engram en SSD, el modelo puede ejecutarse en entornos con 18 GB de RAM, apto para equipos sin GPU de gran VRAM.
- Modelado 3D y videojuegos: asistencia en scripting y herramientas profesionales para producción creativa.
- Procesamiento de imágenes con texto asociado: descripción, extracción de datos o preguntas sobre contenido visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B están siendo finalizados y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 35B parámetros activos de 3B y cuantización 3-bit, la model card indica que el Engram puede descargarse a SSD y que una cuantización 3-bit puede ejecutarse con 18 GB de RAM mediante Unsloth Desktop.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar GPUs de gama alta (A100, H100) para cuantizaciones mayores, pero no se especifica en la información.
- Cabe en consumer GPU: sí, según la model card, mediante cuantización 3-bit y offload del Engram a SSD con 18 GB de RAM; no se detalla qué GPU concretas.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente); el tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput: no disponible. Se menciona que MTP acelera la inferencia y que la arquitectura híbrida reduce la caché KV, pero sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- Los resultados de benchmarks no están publicados todavía; el rendimiento real frente a modelos comparables es desconocido.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingüe no está verificado.
- El repo ocupa 744,4 GB, lo que implica un coste de almacenamiento considerable si se descargan varias cuantizaciones.
- El modelo base es un modelo de investigación/comunidad con fecha de creación futura en los metadatos (2026-12-18); conviene verificar la vigencia y el soporte de la versión.
- Riesgo de alucinación: no disponible en la información; aplican las advertencias habituales de modelos generativos en producción.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar avisos de copyright y atribución.
- El offload del Engram a SSD introduce dependencia de almacenamiento y puede afectar a la latencia en entornos con I/O lento.
- La cuantización GGUF de terceros puede degradar la calidad respecto al modelo original; no hay evaluación publicada de la fidelidad de esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hywm/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (mix & match): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
