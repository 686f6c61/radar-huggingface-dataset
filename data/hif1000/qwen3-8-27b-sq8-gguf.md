# hif1000/Qwen3.8-27B-SQ8-GGUF

## Resumen

Qwen3.8-27B-SQ8-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-27B, publicada por el usuario hif1000 mediante la técnica Shifter, un esquema de cuantización de enteros nativos descrito en el paper arXiv:2611.33080. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo denso de 27.331.563.520 parámetros con arquitectura híbrida que combina Gated DeltaNet (atención lineal) y Gated Attention clásica, además de un codificador de visión que lo convierte en un modelo nativo visión-lenguaje.

La relevancia de esta ficha concreta reside en el formato: no es una cuantización GGUF convencional cargable con llama.cpp, sino un checkpoint SQ8 que requiere el runtime Shifter (Linux x86-64 con CUDA) para su inferencia. El modelo base destaca por su contexto nativo de 262.144 tokens extensible hasta 1.000.000, su control flexible del modo de razonamiento y su orientación a tareas agénticas de largo horizonte.

La licencia Apache 2.0 del checkpoint Shifter y del modelo base facilita el uso comercial, aunque la dependencia de un runtime propietario del ecosistema Shifter condiciona su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated DeltaNet (atención lineal) y Gated Attention, más codificador de visión |
| Parametros totales | 27.331.563.520 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | SQ8 (Shifter, enteros nativos de 8 bits) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Shifter SQ8); el modelo base en safetensors/Transformers |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura causal con codificador de visión, dimensión oculta de 5120, 64 capas y un layout oculto de 16 bloques compuestos por 3 subcapas de Gated DeltaNet más FFN seguidos de 1 subcapa de Gated Attention más FFN. La Gated DeltaNet usa 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention emplea 24 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. El FFN tiene dimensión intermedia de 17.408 y el embedding de tokens es de 248.320 (con padding). Incluye entrenamiento con Multi-Token Prediction (MTP) en varios pasos, lo que habilita decodificación especulativa.

El entrenamiento del modelo base combina preentrenamiento y postentrenamiento (el card menciona post-training, sin detallar composición del dataset ni si hubo RLHF o DPO explícitos). El checkpoint SQ8 es una cuantización posterior realizada con la técnica Shifter, que según el paper referenciado busca representaciones compactas para computación entera nativa. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del corpus.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento activado por defecto y desactivable por petición.
- Control flexible del razonamiento mediante el parámetro `reasoning_effort` y retención de contexto de razonamiento histórico con `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Capacidades de codificación y trabajo profesional orientadas a tareas de largo horizonte.
- Ejecución agéntica con planificación autónoma y manejo de retroalimentación del entorno.
- Compatibilidad con harnesses y herramientas de desarrollo populares (soporte de tool calling implícito en el diseño agéntico).
- Capacidades multilingües: no detalladas en la información disponible.
- Etiquetas think para el razonamiento interno, gestionadas por el runtime.

## Casos de uso

- Análisis de documentación técnica extensa: con 262.144 tokens de contexto nativo, el modelo puede ingerir manuales completos, repositorios de código o expedientes y responder preguntas cruzadas sin truncar información.
- Automatización de agentes de larga duración: su planificación autónoma y manejo de feedback del entorno lo hacen adecuado para pipelines que ejecutan tareas de varios pasos con verificación intermedia.
- Procesamiento de vídeo para análisis: la comprensión de vídeos de hasta una hora permite tareas de resumen, detección de eventos o extracción de información en grabaciones de reuniones o material audiovisual.
- Asistencia en ingeniería y análisis de diagramas STEM: el codificador de visión permite interpretar esquemas, gráficos y figuras técnicas junto con el texto que las acompaña.
- Generación y revisión de código en entornos de desarrollo: su orientación a codificación y su integración con harnesses populares facilitan su uso en asistentes de IDE y revisión automatizada de PRs.
- Investigación asistida: el contexto largo y el razonamiento controlable permiten sintetizar literatura científica y mantener hilos de razonamiento persistentes entre turnos.
- Atención al cliente técnica multi-turno: la retención de contexto de razonamiento y la ventana amplia permiten conversaciones prolongadas con historial completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model card del modelo base incluye tablas de rendimiento en texto y visión, pero su contenido no se ha reproducido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 60,3 GB en formato SQ8, por lo que la inferencia requiere al menos ~60 GB de VRAM para cargar los pesos completos en GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para carga completa; el runtime Shifter requiere Linux x86-64, glibc 2.35 o superior y driver NVIDIA compatible con CUDA.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB en una sola unidad sin técnicas de offloading no documentadas.
- Opciones de despliegue: exclusivamente el runtime Shifter (`pip install shifter-launcher` y `shifter serve`). llama.cpp estándar no puede cargar estos ficheros según el propio autor. vLLM, TGI, SGLang y Ollama no son compatibles con este checkpoint SQ8 (sí con el modelo base en Transformers).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Vision |
|---|---|---|---|---|---|
| Qwen3.8-27B-SQ8-GGUF (este) | 27B | 262.144 (ext. 1M) | Apache 2.0 | GGUF Shifter SQ8 / Shifter | Sí |
| Qwen3.8-27B (base) | 27B | 262.144 (ext. 1M) | Apache 2.0 | Safetensors / Transformers, vLLM, SGLang | Sí |
| Cuantizaciones GGUF convencionales de Qwen3.8-27B | 27B | 262.144 | Apache 2.0 | GGUF / llama.cpp, Ollama | Depende del runtime |

La comparativa se limita al ecosistema Qwen3.8 porque la información proporcionada no incluye datos de modelos de otros fabricantes con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Dependencia de runtime: el checkpoint SQ8 solo es cargable con Shifter; no funciona en llama.cpp estándar, lo que limita la portabilidad y obliga a instalar un runtime específico con requisitos de sistema concretos.
- Ecosistema inmaduro: el launcher descarga el runtime desde GitHub Releases en el primer arranque, lo que introduce dependencia de red y de la disponibilidad del proyecto.
- Requisito de VRAM elevado: 60,3 GB de pesos impiden su uso en GPUs de consumo, encareciendo el despliegue frente a cuantizaciones GGUF de menor precisión.
- Idiomas: no se detalla la cobertura lingüística en la información disponible; conviene validar el comportamiento en castellano antes de producción.
- Riesgo de alucinación: inherente a los modelos generativos; el modo de pensamiento activado por defecto puede aumentar la latencia y no garantiza corrección factual.
- Sesgos: no documentados en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del runtime Shifter, que es software separado del checkpoint.
- Contexto extendido a 1M: la extensión más allá de 262.144 tokens puede degradar la calidad y aumentar el consumo de memoria; no se documentan métricas de rendimiento en ese régimen.
- Reproducibilidad: el checkpoint es una cuantización de terceros (hif1000), no oficial de Qwen; la fidelidad respecto al modelo base no está cuantificada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hif1000/Qwen3.8-27B-SQ8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de Shifter Quantization: https://arxiv.org/abs/2611.33080
- Guía de instalación de Shifter: https://github.com/yufenghuang/shifter/blob/main/docs/install.md
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Overview de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
