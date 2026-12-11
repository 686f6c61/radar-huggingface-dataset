# Margret88o888/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos, de los cuales se activan 8 enrutados más 1 compartido. El modelo declara 35.000 millones de parámetros con 3.000 millones activos, a los que se suman 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (multi-token prediction) para decodificación especulativa.

La propuesta central del modelo es la eficiencia en secuencias largas: gracias a la combinación de atención lineal y atención dispersa con un presupuesto de 2048 tokens, ofrece una ventana de contexto nativa de 1.048.576 tokens con una huella de caché drásticamente reducida. Además, incorpora embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El modelo está orientado a tareas agénticas de largo horizonte, codificación de entregables visuales y creativos, y eficiencia de tokens en tareas multi-turno.

Este repositorio concreto es una cuantización GGUF del modelo base, publicada por el usuario Margret88o888 y generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs). El pipeline declarado es image-text-to-text, lo que confirma el soporte multimodal del modelo base. La licencia es Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 744,4 GB, coherente con un conjunto completo de cuantizaciones que incluye los embeddings n-gram de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 35B en el modelo de lenguaje (dato declarado en model card); 56.376.690.560 en safetensors del repo (incluye embeddings n-gram y MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente un GGUF de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); el modelo base en safetensors |

Otros datos técnicos declarados: dimensión oculta 2048, 40 capas, layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), 256 expertos con dimensión intermedia 512, embedding de tokens de 248.320 (padded), embedding n-gram de 10.000.000 entradas, MTP de 1 capa entrenada con múltiples pasos, y residual con compuerta de 4 ramas y rango de cuello de botella 256.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con un layout repetitivo de 40 capas organizado en bloques de 10 grupos, donde cada grupo contiene tres subcapas de Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention, cada una emparejada con su capa MoE. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador con estructura MQA (4 cabezas de consulta, 1 cabeza de clave compartida) y presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos con 8 enrutados más 1 compartido activos por token.

El modelo incorpora embeddings n-gram de bigramas y trigramas en la capa 2, con 10 millones de entradas, que mejoran la calidad sin incrementar el cómputo ni la memoria del acelerador. También incluye una capa MTP (multi-token prediction) entrenada con múltiples pasos, que habilita decodificación especulativa opcional para acelerar la inferencia. Según la model card, el entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento, con énfasis en flujos de trabajo de trabajo del conocimiento y en codificación de entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de videojuegos). No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo de pensamiento claramente separados y más concisos que en versiones anteriores.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión integrado.
- Codificación orientada a entregables visuales y creativos: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de múltiples pasos y de larga duración.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos y conversaciones extensas.
- Decodificación especulativa mediante MTP integrada en cada cuantización.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más breve por ronda.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica del modelo lo hace probable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener una tarea de trabajo del conocimiento durante muchas iteraciones gracias a su contexto de 1M tokens y a su entrenamiento específico en flujos de trabajo prolongados, reduciendo el número de rondas necesarias.
- Análisis de repositorios y documentación extensa: con 1.048.576 tokens de contexto y atención lineal más dispersa, puede procesar bases de código completas o conjuntos de documentos sin truncar y con una caché de atención reducida.
- Desarrollo frontend y prototipado visual: el codificador de visión permite interpretar maquetas o capturas y generar código de interfaz, integrándose en flujos de diseño a código.
- Modelado 3D y desarrollo de videojuegos: la model card destaca el rendimiento en herramientas profesionales de creación, por lo que encaja en pipelines que combinan código, activos visuales y lógica de juego.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF de Unsloth permiten ejecutar la variante de 3 bits con 18 GB de RAM mediante offload del Engram a SSD con Unsloth Desktop, lo que habilita inferencia local en equipos sin GPU de gama alta.
- Procesamiento de imágenes y texto en producción: al ser un modelo image-text-to-text, sirve para tareas de extracción de información de documentos escaneados o descripción de imágenes dentro de aplicaciones con contexto largo.
- Servicio de inferencia con decodificación especulativa: el MTP integrado en cada cuantización acelera la generación en despliegues llama.cpp, útil en entornos con requisitos de latencia ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B están siendo finalizados y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. La model card menciona que un GGUF de 3 bits puede ejecutarse con 18 GB de RAM mediante offload del Engram a SSD con Unsloth Desktop.
- El repositorio completo ocupa 744,4 GB, lo que refleja el conjunto de cuantizaciones con distintos niveles de bits, no una sola.
- GPU recomendadas: no disponibles en la información proporcionada. El modelo base de 35B con 3B activos y contexto de 1M sugiere GPUs de centro de datos (A100, H100) para contexto completo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado. El dato de 18 GB de RAM para la variante de 3 bits con offload sugiere viabilidad en equipos consumer, pero no se especifica qué GPU.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente). vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables de la misma categoría (MoE disperso con contexto de 1M), por lo que no se puede establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Los benchmarks oficiales no están publicados; no hay evidencia numérica de rendimiento frente a alternativas.
- El repositorio es una cuantización de terceros (usuario Margret88o888), no una publicación oficial de Qwen; la calidad de la cuantización y su integridad no están verificadas por el autor del modelo base.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- La model card no especifica los idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- No se detalla la composición del dataset de entrenamiento ni los procesos de alineación (RLHF/DPO), lo que limita la evaluación de sesgos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- El tamaño del repo (744,4 GB) implica requisitos de almacenamiento considerables para descargar el conjunto completo de cuantizaciones.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una cuantización conviene verificar los términos del modelo base Qwen/Qwen4-35B-A3B.
- El contexto nativo de 1M tokens puede degradar la calidad en los extremos de la ventana; no se documentan evaluaciones de aguja en pajar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Margret88o888/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de Unsloth para ejecutar Qwen4: https://unsloth.ai/docs/models/qwen4
- Guía de GGUF dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
