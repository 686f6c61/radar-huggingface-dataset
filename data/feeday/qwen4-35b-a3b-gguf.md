# feeday/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Pertenece a la serie abierta Qwen4 y se presenta como un modelo de mezcla de expertos (MoE) diseñado para inferencia eficiente: declara 35.000 millones de parámetros totales con solo 3.000 millones activados por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones correspondientes a un módulo MTP (multi-token prediction).

La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un layout híbrido de 40 capas, lo que reduce drásticamente la huella de caché y permite una ventana de contexto nativa de 1.048.576 tokens. Incorpora además embeddings n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste adicional de cómputo ni memoria de acelerador. El modelo está orientado a tareas agénticas de largo horizonte, generación de código y flujos de trabajo de conocimiento sostenidos.

El repositorio analizado (`feeday/Qwen4-35B-A3B-GGUF`) es una cuantización GGUF del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario feeday y generada con la herramienta Unsloth (Dynamic v3.1 GGUFs). El repositorio tiene 734,9 GB y, en el momento de la consulta, no registra descargas ni likes. La licencia declarada es Apache 2.0. Es relevante porque permite ejecutar localmente un modelo de la familia Qwen4 con contexto de un millón de tokens y capacidades multimodales mediante llama.cpp o la aplicación Unsloth Desktop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 35B (más 20B de embeddings n-gram y 2B de MTP); 56.376.690.560 parámetros según safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente una cuantización de 3 bits ejecutable en 18 GB de RAM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo emplea un transformer causal híbrido de 40 capas organizadas en un patrón de 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de dimensión 64 y un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida) con presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens tiene 248.320 entradas y el vocabulario de salida coincide. El MoE cuenta con 256 expertos de dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido por token. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con múltiples pasos para decodificación especulativa.

El entrenamiento consta de fases de preentrenamiento y postentrenamiento (la model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO). La innovación principal es la combinación de atención lineal y dispersa para reducir la caché KV en secuencias largas, junto con los embeddings n-gram (10 millones de bigramas y trigramas insertados en la capa 2) que mejoran la calidad sin aumentar el cómputo. La capa MTP integrada en todas las cuantizaciones permite decodificación especulativa opcional para acelerar la inferencia. Según la model card, el modelo está optimizado para eficiencia de tokens: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de pensamiento configurable por niveles de esfuerzo.
- Comprensión de imágenes: pipeline `image-text-to-text` con codificador de visión integrado.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso para tareas de productividad sostenidas en el tiempo.
- Contexto nativo de 1.048.576 tokens, adecuado para documentos y repositorios completos.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso.
- Decodificación especulativa mediante MTP opcional integrado en cada cuantización.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de productividad durante múltiples rondas de interacción gracias a su contexto de 1.048.576 tokens y a su entrenamiento orientado a flujos de trabajo sostenidos.
- Análisis de repositorios completos: con un millón de tokens de ventana, es posible cargar un proyecto entero y realizar tareas de revisión, refactorización o documentación sin fragmentar el contexto.
- Desarrollo frontend y creativo: la model card destaca mejoras en código para entregables visuales (frontend, 3D, videojuegos), lo que lo hace adecuado para generar y depurar componentes con herramientas profesionales.
- Procesamiento de documentos extensos con imágenes: al combinar visión y contexto largo, puede extraer información de informes, planos o capturas junto con su texto asociado en una sola pasada.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF de Unsloth permiten ejecutar una versión de 3 bits en 18 GB de RAM, lo que habilita prototipos y asistentes personales en hardware de consumo.
- Inferencia de bajo coste en servidores: con solo 3B parámetros activos por token y atención híbrida, el coste por token es reducido, adecuado para servicios de generación a escala con llama.cpp.
- Decodificación especulativa en producción: la capa MTP integrada permite acelerar la generación en despliegues que priorizan latencia, sin necesidad de un modelo borrador externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B están pendientes de finalización y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. La model card menciona que la cuantización de 3 bits puede ejecutarse con 18 GB de RAM mediante el offload de Engram a SSD que ofrece Unsloth Desktop.
- El repositorio GGUF completo ocupa 734,9 GB, por lo que conviene descargar solo la cuantización necesaria.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base (35B totales, 3B activos) se requiere hardware con memoria suficiente para los pesos de la cuantización elegida.
- Cabe en GPU de consumo: la cuantización de 3 bits se cita como ejecutable en 18 GB de RAM; no se confirma el comportamiento en GPUs concretas.
- Opciones de despliegue: llama.cpp y la aplicación Unsloth Desktop son las vías indicadas en la model card. Otros motores (vLLM, TGI, Ollama) no se mencionan.
- Latencia y throughput: no disponibles. La arquitectura híbrida y la capa MTP están diseñadas para reducir la caché y acelerar la inferencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | GGUF (repo), safetensors (base) | Híbrido atención lineal + dispersa, visión, MTP |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia ultra-disperso de la serie Qwen4, citado en la model card |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas no está validado.
- El repositorio GGUF no registra descargas ni likes en el momento de la consulta; es una publicación reciente y sin validación comunitaria.
- La model card no detalla la composición del dataset de entrenamiento ni si se aplicaron RLHF o DPO, lo que limita la evaluación de sesgos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de mitigación.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Soporte de tool calling y function calling no confirmado explícitamente.
- El tamaño del repositorio (734,9 GB) exige descargar selectivamente la cuantización deseada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `Qwen/Qwen4-35B-A3B` antes de un uso comercial a gran escala.
- El offload de Engram a SSD y el uso de MTP son funciones dependientes de herramientas concretas (Unsloth Desktop, llama.cpp) y pueden no estar disponibles en otros motores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/feeday/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución de Qwen4-35B-A3B (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (offload a SSD): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
