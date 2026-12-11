# avathehelp/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE), diseñado para aplicaciones agénticas de largo horizonte y despliegue local eficiente. El modelo activa solo 3.000 millones de parámetros de un total de 35.000 millones, lo que reduce drásticamente el coste de inferencia frente a modelos densos de tamaño comparable.

La innovación principal reside en su ventana de contexto nativa de 1.048.576 tokens, posible gracias a la arquitectura híbrida de atención y a un mecanismo de embeddings de n-gramas (hasta 10 millones de bigramas/trigramas) que mejora la calidad sin incrementar el coste computacional. Además, incorpora decodificación especulativa MTP (Multi-Token Prediction) integrada en cada cuantización para acelerar la inferencia.

Esta ficha corresponde a la versión cuantizada en GGUF publicada por el usuario `avathehelp`, derivada de los GGUFs dinámicos de Unsloth (Dynamic v3.1), que priorizan la precisión en inferencia local. El repositorio ocupa 744,4 GB e incluye múltiples niveles de cuantización, desde 3 bits hasta formatos de mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE + Gated Residual + embeddings de n-gramas + MTP |
| Parametros totales | 35B (modelo) + 20B (embedding n-gramas) + 2B (MTP); 56.376.690.560 parámetros reales en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF dinámico v3.1 (Unsloth), incluye 3 bits y superiores; niveles exactos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas con un patrón repetido de 10 bloques: tres capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de una capa de Qwen Sparse Attention (16 cabezas para Q, 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de consulta y 1 compartida, presupuesto de 512 bloques o 2048 tokens). La dimensión oculta es de 2048 y el embedding de tokens de 248.320 (con padding).

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Incorpora Gated Residual con 4 ramas y rango de cuello de botella de 256. Los embeddings de n-gramas (10 millones de bigramas/trigramas en la capa 2) añaden calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de 1 capa, entrenado con múltiples pasos, habilita decodificación especulativa opcional para acelerar la inferencia. El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento; no se detalla la composición del dataset ni el uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo diferenciados.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Capacidades de codificación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento agéntico de largo horizonte y tareas multi-paso sostenidas.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda.
- Soporte de tool calling y function calling (implícito en el enfoque agéntico y endpoints compatibles).
- Capacidades multilingües: no disponible el detalle de idiomas.
- Decodificación especulativa MTP opcional integrada en cada cuantización.
- Offload de embeddings de n-gramas (Engram) a SSD para reducir uso de RAM/VRAM.

## Casos de uso

- Asistentes agénticos de largo horizonte: el modelo puede mantener tareas prolongadas con múltiples pasos y herramientas gracias a su contexto de 1M tokens y su entrenamiento orientado a productividad sostenida.
- Análisis de documentos extensos y bases de código completas: la ventana nativa de 1.048.576 tokens permite procesar repositorios o expedientes enteros sin fragmentación.
- Desarrollo frontend y creativo: genera interfaces, modelado 3D y lógica de videojuegos integrando herramientas profesionales, adecuado por su entrenamiento específico en entregables visuales.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con historial largo y tool calling para consultar sistemas internos, con coste reducido por la activación de solo 3B parámetros.
- Despliegue local en estaciones de trabajo: los GGUFs de 3 bits con offload de Engram permiten ejecución en equipos con 18 GB de RAM, útil para entornos con privacidad estricta.
- Procesamiento de imágenes y texto combinados: extracción de información de capturas, diagramas o documentos escaneados mediante el codificador de visión.
- Pipelines de CI/CD y automatización de código: integrable vía llama.cpp o Unsloth Desktop para revisión y generación de código con latencia reducida gracias a MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B se están finalizando y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada: no disponible el desglose exacto por cuantización; el repo completo ocupa 744,4 GB, por lo que cada archivo GGUF individual es sustancialmente menor.
- La cuantización de 3 bits con offload de Engram puede ejecutarse en 18 GB de RAM según Unsloth.
- GPU recomendadas: no disponible de forma explícita; por el tamaño y la arquitectura MoE se beneficiaría de GPU con memoria amplia (A100, H100) para los formatos de mayor precisión.
- Cabe en GPU de consumo: sí, en formatos cuantizados bajos con offload; modelos concretos no disponibles.
- Opciones de despliegue: llama.cpp, Unsloth Desktop; endpoints compatibles según tags.
- Latencia y throughput: no disponibles; se espera mejora por MTP y atención lineal, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | GGUF comunitario |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog oficial |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; todo modelo de lenguaje puede reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Idiomas soportados: no especificados, lo que impide garantizar calidad multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Repositorio comunitario con 0 descargas y 0 likes: sin validación de la comunidad; verificar integridad de los archivos GGUF antes de usarlos en producción.
- Benchmarks no publicados: no es posible evaluar el rendimiento real frente a alternativas.
- El offload de Engram a SSD introduce dependencia de almacenamiento y puede afectar la latencia.
- El tamaño del repo (744,4 GB) exige planificación de almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/avathehelp/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía Unsloth para ejecutar Qwen4: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Discord Unsloth: https://discord.gg/unsloth
