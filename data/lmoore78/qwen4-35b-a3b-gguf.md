# Lmoore78/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, al que se suman 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (multi-token prediction). El repositorio analizado es una cuantización GGUF publicada por el usuario Lmoore78, generada con las herramientas de Unsloth, del modelo base original.

La relevancia del modelo reside en su arquitectura híbrida: combina capas de atención lineal (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention) en un patrón de 10 bloques, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Además, incorpora embeddings n-gram en la capa 2 para mejorar la calidad sin incrementar el coste computacional por token.

El modelo está orientado a tareas agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y eficiencia de tokens en tareas multi-turno. La licencia es Apache 2.0, lo que facilita su uso comercial. El repositorio GGUF tiene un tamaño de 744,4 GB, lo que refleja la inclusión de múltiples niveles de cuantización y los embeddings n-gram adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con embeddings n-gram y MTP |
| Parametros totales | 35B (LM) + 20B (n-gram embedding) + 2B (MTP); el safetensors reporta 56.376.690.560 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); el repo incluye 3-bit y otros niveles; se menciona ejecución en 18 GB de RAM con 3-bit y offload del Engram a SSD |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con 40 capas organizadas en 10 bloques de 4 capas cada uno: tres capas de Gated DeltaNet seguidas de una capa de Qwen Sparse Attention, cada una asociada a su bloque MoE. La dimensión oculta es 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512 por experto. La capa de embeddings n-gram (bigramas y trigramas) se sitúa en la capa 2 con 10.000.000 de entradas, y el módulo MTP de una capa se entrena con múltiples pasos para decodificación especulativa. El modelo incorpora además un gated residual con 4 ramas y rango de cuello de botella 256. El vocabulario es de 248.320 tokens (padded). No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset o las etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo incluye un codificador de visión.
- Generación de código, con énfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas con múltiples pasos e interacción con herramientas.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda, con niveles de esfuerzo claramente separados.
- Decodificación especulativa mediante MTP integrado en cada cuantización para acelerar la inferencia.
- Embeddings n-gram (bigramas/trigramas) que mejoran la calidad sin coste adicional de cómputo o memoria de acelerador.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque las capacidades agénticas declaradas lo sugieren.
- Capacidades multilingües: no disponible.

## Casos de uso

- Desarrollo de frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de descripciones o capturas de pantalla, gracias a su codificador de visión y a su contexto de 1M tokens que permite mantener todo el código de un proyecto en la ventana.
- Agentes de largo horizonte para tareas de conocimiento: tareas que requieren decenas de pasos (investigación, síntesis de documentos, edición de ficheros) se benefician del contexto nativo de 1M tokens y del razonamiento multi-paso con tool calling.
- Modelado 3D y desarrollo de videojuegos: generación de scripts, shaders y lógica de juego integrada en herramientas profesionales, con capacidad de razonar sobre capturas del editor.
- Análisis de documentos extensos con imagen: informes, planos o manuales de cientos de páginas se pueden procesar en una sola pasada sin truncamiento, combinando texto e imágenes.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF de 3 bits con offload del Engram a SSD permiten ejecutar el modelo en equipos con 18 GB de RAM, adecuado para prototipado y uso personal.
- Automatización de atención al cliente multi-turno: conversaciones largas con historial completo dentro de la ventana de contexto, reduciendo la pérdida de información en diálogos extensos.
- Generación de código en pipelines de CI/CD: integración mediante llama.cpp o Unsloth Desktop para tareas de revisión, generación de tests y parcheo automático, con MTP para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de Qwen4-35B-A3B «se están finalizando y se actualizarán en esta sección».

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo GGUF ocupa 744,4 GB e incluye múltiples niveles de cuantización. La cuantización de 3 bits se puede ejecutar con 18 GB de RAM según la model card, gracias al offload del Engram a SSD.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del modelo y la arquitectura MoE con 3B activos, se espera que las cuantizaciones bajas quepan en GPU de consumo, pero no hay datos confirmados.
- Cabe en GPU de consumo: la model card menciona ejecución en 18 GB de RAM con 3-bit y offload a SSD, lo que sugiere viabilidad en equipos con 18-24 GB de memoria unificada o VRAM, sin confirmación oficial.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente); vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. Se menciona que MTP está integrado en cada cuantización para acelerar la inferencia, pero sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos comparables no está verificado.
- El repositorio es una cuantización de terceros (Lmoore78) generada con Unsloth, no una publicación oficial de Qwen; la fidelidad respecto al modelo base depende del proceso de cuantización.
- El tamaño del repo (744,4 GB) implica un coste de almacenamiento y descarga considerable; conviene seleccionar únicamente el fichero GGUF del nivel de cuantización deseado.
- La ejecución en 18 GB de RAM requiere offload del Engram a SSD, lo que puede introducir latencia adicional dependiente del almacenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantización de terceros conviene verificar los términos del modelo base y las condiciones de la herramienta de cuantización.
- El pipeline declarado es image-text-to-text, pero no se detallan las capacidades de visión más allá de la existencia del codificador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lmoore78/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
