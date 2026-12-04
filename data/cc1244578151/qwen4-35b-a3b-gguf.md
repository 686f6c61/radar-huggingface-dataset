# cc1244578151/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, publicado bajo licencia Apache 2.0. Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido. El modelo declara 35.000 millones de parámetros con 3.000 millones activos, a los que se suman 20.000 millones de parámetros de embedding n-gram y 2.000 millones de un módulo MTP (multi-token prediction) para decodificación especulativa.

La relevancia de este modelo radica en su ventana de contexto nativa de 1.048.576 tokens combinada con un diseño de caché reducido gracias a la atención lineal, lo que lo orienta a cargas de trabajo agénticas de largo horizonte: tareas que requieren múltiples rondas de interacción, uso sostenido de herramientas y contexto extenso. El modelo incluye además un codificador de visión, lo que lo habilita para tareas image-text-to-text.

La ficha que nos ocupa corresponde a una cuantización GGUF publicada por el usuario cc1244578151, derivada de los GGUFs dinámicos v3.1 de Unsloth. El repositorio ocupa 734,9 GB y no registra descargas ni valoraciones en el momento de la consulta. El dato de parámetros totales en safetensors del modelo base asciende a 56.376.690.560, cifra que incluye los parámetros de embedding n-gram y del módulo MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con MoE |
| Parametros totales | 35B (LM) + 20B (embedding n-gram) + 2B (MTP); 56.376.690.560 en safetensors del modelo base |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | GGUF (incluye variantes de 3 bits según la model card); Unsloth Dynamic v3.1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con una dimensión oculta de 2048 y un layout de 10 bloques repetidos, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de MoE y 1 subcapa de Qwen Sparse Attention seguida de MoE. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida; el presupuesto de atención es de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. El bloque incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El vocabulario de entrada y salida es de 248.320 tokens (con padding). El modelo incluye una tabla de embedding n-gram de 10.000.000 de entradas (bigramas y trigramas) en la capa 2, que según la model card mejora la calidad sin coste adicional de cómputo ni de memoria de acelerador. El módulo MTP consta de 1 capa entrenada con múltiples pasos y se integra en cada cuantización para acelerar la inferencia mediante decodificación especulativa. El entrenamiento comprende fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. La model card menciona que los resultados de benchmarks están pendientes de finalización.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, con modo de pensamiento (thinking mode) y niveles de esfuerzo configurables.
- Procesamiento de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Capacidades de programación, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según la model card.
- Razonamiento agéntico de largo horizonte: tareas sostenidas con múltiples rondas de interacción y uso de herramientas.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso en cada nivel de esfuerzo.
- Contexto nativo de 1.048.576 tokens para documentos y conversaciones extensas.
- Decodificación especulativa integrada mediante el módulo MTP en todas las cuantizaciones.
- Soporte de descarga de la tabla de embedding n-gram a SSD (Engram) para reducir el uso de RAM y VRAM.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener una tarea de conocimiento durante múltiples rondas de interacción y llamadas a herramientas, aprovechando su contexto de 1.048.576 tokens y su entrenamiento orientado a la entrega sostenida de tareas.
- Análisis de documentos extensos: informes, expedientes o bases de código de gran tamaño caben en una única ventana de contexto nativa, lo que evita estrategias de fragmentación y recuperación.
- Desarrollo frontend y creativo: según la model card, el modelo rinde mejor en programación de entregables visuales y creativos, como interfaces, modelado 3D y desarrollo de videojuegos con software profesional.
- Despliegue local con RAM limitada: la combinación de cuantización GGUF de 3 bits, descarga del embedding n-gram a SSD y Unsloth Desktop permite ejecutar el modelo en equipos con 18 GB de RAM según la documentación de Unsloth.
- Procesamiento de imágenes con texto: al incluir codificador de visión, puede emplearse en tareas image-text-to-text como descripción de imágenes, extracción de información de capturas o preguntas sobre documentos escaneados.
- Inferencia de baja latencia en producción: la atención lineal reduce la huella de caché y el módulo MTP acelera la generación, lo que resulta adecuado para servicios interactivos con requisitos de latencia ajustados.
- Automatización de flujos de trabajo profesionales: el modelo está orientado a actuar como asistente de trabajo con conocimiento ampliado de flujos de conocimiento, útil para pipelines internos que requieran razonamiento y uso de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base indica que los resultados de Qwen4-35B-A3B están pendientes de finalización y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. La model card de Unsloth indica que una cuantización de 3 bits puede ejecutarse con 18 GB de RAM gracias a la descarga del embedding n-gram a SSD.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado. El requisito de 18 GB de RAM con cuantización de 3 bits y descarga a SSD sugiere que el modelo no cabe íntegramente en VRAM de GPUs de consumo convencionales sin esa estrategia.
- Opciones de despliegue: llama.cpp y Unsloth Desktop según la model card; el repositorio incluye la etiqueta endpoints_compatible. No se confirma soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de lenguaje generativo, es susceptible de producir contenido inexacto, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; aunque el contexto nativo es de 1.048.576 tokens, el rendimiento efectivo en contextos extremos no está documentado con benchmarks.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio es una cuantización de terceros (cc1244578151) con 0 descargas y 0 valoraciones; no hay evidencia de validación independiente de la calidad de la cuantización.
- El tamaño del repositorio (734,9 GB) implica requisitos de almacenamiento considerables para su descarga y despliegue.
- Los benchmarks oficiales del modelo base aún no se han publicado, por lo que no es posible verificar el rendimiento declarado de forma independiente.
- La model card menciona el uso de etiquetas think para el modo de razonamiento; deben gestionarse correctamente en los pipelines de producción.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/cc1244578151/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución de Qwen4-35B-A3B de Unsloth: https://unsloth.ai/docs/models/qwen4
- Documentación de GGUFs dinámicos v3.1 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (descarga del embedding n-gram): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth/
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Discord de Unsloth: https://discord.gg/unsloth
