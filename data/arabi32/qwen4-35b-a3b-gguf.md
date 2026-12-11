# Arabi32/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con solo 3.000 millones activos por token, diseñado para aplicaciones agénticas de largo horizonte y despliegue local eficiente. Esta ficha corresponde a la cuantización GGUF publicada por el usuario Arabi32, generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs), que permite ejecutar el modelo en hardware de consumo.

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un esquema híbrido de 40 capas, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Incorpora además 20.000 millones de parámetros en embeddings n-gram (bigramas y trigramas en la capa 2) y 2.000 millones en un módulo MTP (multi-token prediction) para decodificación especulativa.

Es relevante ahora porque representa la primera generación abierta de la arquitectura Qwen4, orientada a cargas de trabajo de agentes de larga duración, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y despliegue self-hosted con requisitos de memoria reducidos gracias a técnicas como el offload del Engram a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (atención dispersa) con MoE |
| Parametros totales | 35B (más 20B de embeddings n-gram y 2B de MTP); 56.376.690.560 parámetros reales en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 e Indexer con estructura MQA (4 cabezas de query y 1 cabeza de clave compartida, dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el embedding de tokens es de 248.320 (con padding).

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incorpora un Gated Residual con 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de 1 capa, entrenado con múltiples pasos, habilita decodificación especulativa. El modelo pasa por pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se aplicó RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo de pensamiento (etiquetas think) claramente separados y más concisos.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, con énfasis en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: entrega sostenida de tareas a lo largo de múltiples pasos e interacciones.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más breve por ronda.
- Contexto ultra-largo de hasta 1.048.576 tokens para documentos y sesiones extensas.
- Decodificación especulativa mediante MTP integrado en cada cuantización.
- Intercambio de n-grams del Engram para ajustar el comportamiento del modelo.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.

## Casos de uso

- Agentes de larga duración: el modelo puede mantener tareas de múltiples pasos durante sesiones extensas gracias a su contexto de 1M de tokens y a la reducción de la caché KV que permite la atención lineal, lo que abarata el coste por ronda en flujos de trabajo de conocimiento.
- Desarrollo frontend asistido: generación de componentes y maquetación con soporte de visión para interpretar capturas o diseños, adecuado por su entrenamiento específico en entregables visuales y creativos.
- Modelado 3D y desarrollo de videojuegos: integración en herramientas profesionales para generar scripts, assets descriptivos y lógica de juego, aprovechando el modo agéntico y el razonamiento multi-paso.
- Análisis de documentos extensos: resumen y extracción de información sobre corpus de cientos de miles de tokens en una sola pasada, sin truncamiento, gracias a la ventana nativa de 1M.
- Despliegue local en estación de trabajo: la cuantización 3-bit GGUF permite ejecución con 18 GB de RAM usando el offload del Engram a SSD mediante Unsloth Desktop, útil para prototipado sin GPU de datacenter.
- Asistente conversacional self-hosted: al ser Apache 2.0 y compatible con llama.cpp, puede integrarse en productos propios sin coste de licencia ni dependencia de API externa.
- Automatización de pipelines con decodificación especulativa: el MTP integrado acelera la inferencia en producción, reduciendo latencia en servicios de generación de código o texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B «se están finalizando y se actualizarán en esta sección».

## Requisitos de hardware

- VRAM/RAM estimada: la model card afirma que la cuantización 3-bit GGUF puede ejecutarse con 18 GB de RAM gracias al offload del Engram a SSD. El repositorio completo ocupa 744,4 GB, por lo que conviene descargar solo la cuantización deseada.
- GPU recomendadas: no disponible de forma explícita; por el tamaño de parámetros activos (3B) y la arquitectura MoE, el modelo está pensado para despliegue local, aunque no se detallan modelos concretos de GPU.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; el dato de 18 GB de RAM sugiere viabilidad en equipos con memoria unificada o RAM amplia, no necesariamente en VRAM de GPU dedicada.
- Opciones de despliegue: llama.cpp y la aplicación Unsloth Desktop (con gestión automática del offload del Engram). El tag endpoints_compatible sugiere compatibilidad con servidores de endpoints.
- Latencia y throughput: no disponibles. Se menciona que el MTP integrado acelera la inferencia, pero sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia estructural, el propio ecosistema Qwen4 incluye Qwen4-Max (modelo insignia ultra-disperso para aplicaciones agénticas), pero no se aportan parámetros, contexto ni rendimiento comparables.

## Limitaciones y advertencias

- No se han publicado benchmarks oficiales, por lo que el rendimiento real frente a modelos comparables no puede verificarse todavía.
- La model card no especifica idiomas soportados; el rendimiento multilingüe es desconocido.
- No se detalla la composición del dataset de entrenamiento ni si se aplicaron técnicas de alineación (RLHF/DPO), lo que impide evaluar sesgos conocidos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay documentación específica sobre mitigaciones en esta model card.
- La cuantización GGUF de terceros (Arabi32) puede degradar la calidad respecto al modelo base en safetensors; conviene validar en la tarea concreta.
- El repositorio ocupa 744,4 GB; es necesario seleccionar la cuantización adecuada para evitar descargas masivas innecesarias.
- Aunque la licencia Apache 2.0 permite uso comercial, debe verificarse que la cuantización derivada mantiene dicha licencia y que el modelo base no impone restricciones adicionales.
- El offload del Engram a SSD requiere almacenamiento rápido para evitar cuellos de botella en inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Arabi32/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog oficial Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
