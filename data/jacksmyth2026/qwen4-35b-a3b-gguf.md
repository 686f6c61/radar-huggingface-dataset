# JackSmyth2026/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con solo 3.000 millones activos por token, diseñado para inferencia eficiente en despliegues locales y autoalojados. Esta ficha concreta corresponde a la cuantización GGUF publicada por el usuario JackSmyth2026, generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs) a partir del modelo base Qwen/Qwen4-35B-A3B.

La arquitectura Qwen4 combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un esquema híbrido de 40 capas, lo que permite una ventana de contexto nativa de 1.048.576 tokens con una huella de caché drásticamente reducida. Además, incorpora embeddings de n-gramas (20.000 millones de parámetros adicionales) y un módulo MTP (Multi-Token Prediction) de 2.000 millones de parámetros para decodificación especulativa, sumando un total real de 56.376.690.560 parámetros en los pesos safetensors.

El modelo está orientado a tareas agénticas de largo horizonte, generación de código (incluido frontend, modelado 3D y desarrollo de videojuegos) y flujos de trabajo de conocimiento profesional. Su licencia Apache 2.0 y su compatibilidad con llama.cpp y Unsloth Desktop lo convierten en una opción relevante para desarrolladores que necesitan un modelo multimodal de gran contexto ejecutable en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parámetros totales | 56.376.690.560 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | GGUF (Unsloth Dynamic v3.1), incluida variante de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 744,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de 4 capas cada uno: tres capas de Gated DeltaNet seguidas de una capa de Qwen Sparse Attention, todas ellas con capas MoE intercaladas. La dimensión oculta es de 2048, con embedding de tokens de 248.320 (con padding) y un embedding de n-gramas de 10.000.000 entradas (bigramas y trigramas en la capa 2). Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 cabeza de clave compartida) con presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos de dimensión intermedia 512, activando 8 enrutados más 1 compartido. El residual con compuerta tiene 4 ramas con rango de cuello de botella 256.

El entrenamiento consta de fases de preentrenamiento y postentrenamiento. La model card no especifica el número de tokens de entrenamiento ni la composición del dataset. El módulo MTP de una capa se entrena con múltiples pasos y está integrado en todas las cuantizaciones para acelerar la inferencia mediante decodificación especulativa. La innovación principal es la combinación de atención lineal y dispersa para reducir el coste de caché en secuencias largas, junto con los embeddings de n-gramas que mejoran la calidad sin coste adicional de cómputo o memoria de acelerador. El modelo base incluye un codificador de visión, por lo que admite entrada image-text-to-text.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con ventana de 1M de tokens.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Generación de código, incluidos frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso para tareas sostenidas de productividad profesional.
- Decodificación especulativa mediante MTP integrado en todas las cuantizaciones.
- Modo de pensamiento con niveles de esfuerzo diferenciados (según la model card, "thinking" más conciso y con niveles mejor separados).
- Soporte de offload del Engram a SSD para reducir uso de RAM/VRAM.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponible en detalle.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de múltiples pasos durante sesiones extensas gracias a su contexto nativo de 1M de tokens, adecuado para automatizar flujos de trabajo de conocimiento profesional.
- Desarrollo de frontend y aplicaciones web: genera código de interfaz y componentes visuales, integrándose en pipelines de CI/CD mediante tool calling para iterar sobre borradores y revisiones.
- Modelado 3D y desarrollo de videojuegos: la model card destaca su rendimiento en entregables creativos con software profesional, útil para generar scripts y assets en motores de juego.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, puede procesar informes, planos o capturas junto con texto largo en una sola ventana de contexto.
- Despliegue local en hardware de consumo: la variante de 3 bits con offload del Engram a SSD permite ejecución en equipos con 18 GB de RAM mediante Unsloth Desktop o llama.cpp, útil para prototipado sin GPU de datacenter.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad de razonamiento agéntico para resolver incidencias que requieran consultar documentación extensa.
- Investigación y experimentación con arquitecturas híbridas: sirve como banco de pruebas para estudiar atención lineal, atención dispersa y embeddings de n-gramas en entornos autoalojados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B se están finalizando y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; la model card menciona que la variante de 3 bits con offload del Engram a SSD funciona con 18 GB de RAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, según la model card, mediante la cuantización de 3 bits y offload del Engram a SSD; no se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente); el tag endpoints_compatible sugiere compatibilidad con endpoints estándar.
- Latencia y throughput: no disponible; se indica que MTP acelera la inferencia y que la arquitectura reduce la huella de caché en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, GGUF) | 56,4B (incluye n-gram y MTP) | 3B | 1.048.576 | Apache 2.0 | GGUF |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como predecesor de la arquitectura, pero no proporciona sus especificaciones numéricas, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas no está verificado.
- La model card no detalla sesgos conocidos ni riesgos específicos de alucinación; como todo modelo generativo, existe riesgo de fabricar información, especialmente en tareas de largo horizonte.
- Los idiomas soportados no están documentados, lo que impide garantizar calidad multilingüe.
- El repositorio GGUF tiene 744,4 GB, lo que exige planificación de almacenamiento incluso para descargar una sola cuantización.
- El offload del Engram a SSD añade dependencia de la velocidad del disco y puede afectar la latencia.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JackSmyth2026/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUF dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
