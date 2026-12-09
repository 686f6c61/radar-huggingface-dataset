# feeday/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de la variante abierta de la serie Qwen4, construida sobre la misma arquitectura y técnicas de entrenamiento que el modelo insignia Qwen4-Max. Su diseño prioriza la eficiencia en inferencia: combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una arquitectura MoE de 256 expertos, activando solo 3B de los 35B parámetros del modelo de lenguaje en cada paso.

La innovación más destacable es su ventana de contexto nativa de 1.048.576 tokens, lograda gracias a la arquitectura híbrida de atención que reduce drásticamente la huella de caché. Además, incorpora 20B de parámetros en embeddings n-gram y 2B en un módulo MTP (Multi-Token Prediction) para decodificación especulativa, lo que acelera la inferencia. La suma real de parámetros en safetensors asciende a 56.376.690.560 (56,4B), incluyendo todos los componentes.

Esta ficha corresponde a la cuantización GGUF publicada por el usuario `feeday`, generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs). El repositorio ocupa 734,9 GB e incluye múltiples niveles de cuantización. El modelo está pensado para despliegue local y autoalojado, con capacidades agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y procesamiento de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y embeddings n-gram |
| Parametros totales | 56.376.690.560 (35B LM + 20B n-gram embedding + 2B MTP, según model card) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF Dynamic v3.1 de Unsloth (múltiples niveles; se menciona explícitamente 3-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B se organiza en 40 capas con un layout de 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es de 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256, dimensión RoPE de 64 y una estructura de indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens.

El componente MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (10.000.000 de bigramas/trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de 1 capa, entrenado con múltiples pasos, habilita decodificación especulativa. El modelo ha pasado por preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens ni la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo (thinking) claramente diferenciados y más concisos que en generaciones anteriores.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), gracias al codificador de visión integrado.
- Generación de código, con especial énfasis en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de conocimiento con múltiples rondas de interacción.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más breve por ronda.
- Decodificación especulativa mediante MTP integrado en todas las cuantizaciones para acelerar la inferencia.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes de conocimiento de largo horizonte: el modelo puede mantener tareas que requieren contexto extenso y múltiples pasos gracias a su ventana nativa de 1.048.576 tokens, adecuado para investigación documental o análisis de repositorios completos.
- Desarrollo frontend asistido: genera componentes y páginas web completas, con capacidad de razonar sobre imágenes de referencia (mockups) gracias al codificador de visión.
- Modelado 3D y desarrollo de videojuegos: la model card destaca su rendimiento en herramientas profesionales de creación, por lo que encaja en pipelines de generación de assets y lógica de juego.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF Dynamic v3.1 permiten ejecutar una versión de 3 bits con 18 GB de RAM usando Unsloth Desktop, con offload del Engram a SSD.
- Procesamiento de documentos con imagen y texto: extracción y razonamiento sobre capturas, diagramas o documentos escaneados combinados con texto largo.
- Automatización agéntica de tareas de oficina: al reducir rondas de interacción y coste por tarea, es adecuado para flujos de trabajo multi-step con presupuesto ajustado.
- Inferencia de alto rendimiento en servidores: la combinación de atención lineal, atención dispersa y MTP reduce la caché y acelera la generación en despliegues con vLLM o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B "se están finalizando y se actualizarán en esta sección".

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. La model card menciona que la cuantización de 3 bits puede ejecutarse con 18 GB de RAM mediante el offload del Engram a SSD en Unsloth Desktop.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño (35B LM con 3B activos), un despliegue completo en precisión alta requeriría GPUs de centro de datos (A100/H100); las cuantizaciones GGUF permiten GPUs consumer con suficiente VRAM, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: sí, al menos en cuantización de 3 bits con 18 GB de RAM (posiblemente con offload a SSD); no se detallan otras configuraciones.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no se confirman en la información disponible.
- Latencia y throughput: no disponibles. La model card afirma que MTP integrado acelera la inferencia y que la arquitectura reduce la caché, pero sin cifras concretas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de largo horizonte.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se especifican los idiomas soportados ni posibles degradaciones en contextos extremos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de las herramientas de cuantización (Unsloth) por separado.
- Caveat para producción: los benchmarks aún no están publicados, por lo que la evaluación de calidad debe hacerse mediante pruebas propias antes de desplegar.
- La model card menciona etiquetas think para los modos de razonamiento; su comportamiento exacto no está detallado.
- El repositorio GGUF ocupa 734,9 GB, lo que exige planificación de almacenamiento y ancho de banda considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/feeday/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs Dynamic v3.0/v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guía del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
