# cyankiwi/Qwen4-35B-A3B-QAT

## Resumen

Qwen4-35B-A3B-QAT es una versión cuantizada con entrenamiento consciente de la cuantización (QAT) del modelo multimodal Qwen4-35B-A3B, publicada por la organización cyankiwi sobre el modelo base Qwen/Qwen4-35B-A3B. El modelo pertenece a la arquitectura Qwen4, que combina atención lineal y atención dispersa (sparse attention), tokens de contexto nativos de hasta 1.000.000 de posiciones y embeddings de n-gramas para mejorar la calidad sin coste adicional de cómputo. Está orientado a tareas image-text-to-text y su nombre indica una configuración MoE con 35.000 millones de parámetros totales y 3.000 millones activos.

La relevancia actual del modelo radica en su enfoque de despliegue local y autoalojado: la cuantización QAT permite reducir el peso del modelo a unos 26,71 GB (más 20,52 GB en FP8 para los embeddings de n-gramas), manteniendo la compatibilidad con transformers, vLLM, SGLang y TokenSpeed. El repositorio ocupa 94,5 GB y acumula 1.946 descargas y 13 likes desde su publicación el 7 de diciembre de 2026.

La model card destaca mejoras en capacidades agénticas de largo horizonte, eficiencia de tokens y generación de código para entregables visuales y creativos, como desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con híbrido de atención lineal y atención dispersa; embeddings de n-gramas; módulo de predicción multi-token (MTP) |
| Parámetros totales | 35B (según el nombre del modelo; no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | 1.000.000 de tokens (nativa) |
| Tipos de cuantización | QAT (entrenamiento consciente de cuantización) con compressed-tensors; tamaño del modelo 26,71 GB; embeddings de n-gramas de 20,52 GB en FP8 |
| Idiomas soportados | no disponible |
| Licencia | cyankiwi-community-model-license-1.0 (licencia "other") |
| Formato de pesos | safetensors (transformers, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea la arquitectura Qwen4, un diseño MoE construido sobre un híbrido de atención lineal y atención dispersa. Según la model card, esta combinación proporciona una inferencia más rápida y una huella de caché drásticamente reducida en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. Además, incorpora embeddings de n-gramas, que mejoran la calidad del modelo sin coste extra de cómputo ni de memoria del acelerador. El módulo de predicción multi-token (MTP) fue actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generación, sin cambios en los pesos principales.

Esta variante QAT fue cuantizada por cyankiwi con su procedimiento de entrenamiento consciente de cuantización, calibrado con el conjunto de datos cyankiwi/calibration-medium y etiquetado como versión cyankiwi 26.12.15. El modelo base es de tipo post-trained, según indica la model card, y está pensado para despliegue con transformers, vLLM, SGLang y TokenSpeed. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni un proceso específico de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline image-text-to-text, es decir, acepta imágenes y texto como entrada.
- Capacidades de agente de largo horizonte: ejecución sostenida de tareas y flujos de trabajo de knowledge work.
- Generación de código, incluidos entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Ventana de contexto de 1.000.000 de tokens apta para tareas de secuencia larga.
- Eficiencia de tokens mejorada según la model card.
- Predicción multi-token (MTP) orientada a acelerar la decodificación.
- Compatibilidad con endpoints y librerías de inferencia estándar (transformers, vLLM, SGLang, TokenSpeed).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y consultas con documentación extensa gracias a su ventana de contexto nativa de 1.000.000 de tokens, sin necesidad de truncar historial.
- Análisis de documentos e imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas y documentos escaneados junto con texto, integrándolo en flujos de back-office.
- Asistentes agénticos de largo horizonte: la arquitectura está optimizada para tareas sostenidas y flujos de knowledge work, como la automatización de procesos que requieren múltiples pasos encadenados.
- Generación de código frontend y creativo: adecuado para producir interfaces, escenas 3D o lógica de videojuegos integrando herramientas profesionales, según las mejoras destacadas en la model card.
- Despliegue local y autoalojado: su cuantización QAT reduce el modelo a 26,71 GB, lo que facilita la inferencia en infraestructura propia con vLLM, SGLang o TokenSpeed.
- Monitorización de código y logs en secuencias largas: la atención híbrida reduce la caché KV en contextos extensos, útil para revisar repositorios completos o trazas de sistemas.
- Procesamiento de conocimiento con embeddings de n-gramas: la inclusión de estos embeddings mejora la calidad en tareas de recuperación y comprensión sin coste adicional de memoria, útil en pipelines RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso cuantizado indicado es de 26,71 GB, más 20,52 GB en FP8 para los embeddings de n-gramas; la VRAM total dependerá de la caché KV y del backend. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; el tamaño del modelo y de los embeddings sugiere que no cabe en GPUs de consumo habituales, pero no se confirma en la información.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed; también compatible con endpoints. No se mencionan llama.cpp, GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles; la model card menciona mejoras de velocidad mediante el módulo MTP actualizado, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyankiwi/Qwen4-35B-A3B-QAT | 35B totales / 3B activos (según nombre, no verificado) | 1.000.000 tokens | No disponible | cyankiwi-community-model-license-1.0 | Hugging Face y ModelScope |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (según nombre, no verificado) | 1.000.000 tokens | No disponible | Licencia del modelo base (no disponible) | Hugging Face |
| Qwen4-Max | no disponible | no disponible | No disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | No disponible | no disponible | mencionado en la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta un análisis específico; como modelo generativo multimodal, debe validarse en producción.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingüe antes de desplegarlo en entornos no ingleses.
- Restricciones de licencia: la licencia cyankiwi-community-model-license-1.0 es una licencia "other"; es necesario revisar el archivo LICENSE del repositorio para confirmar las condiciones de uso comercial.
- Tamaño del repositorio: 94,5 GB, lo que exige planificar el almacenamiento y el ancho de banda de descarga.
- Embeddings de n-gramas adicionales: añaden 20,52 GB en FP8, un overhead relevante de memoria que debe tenerse en cuenta en el dimensionamiento.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir el tamaño real de los pesos ni la VRAM.
- El módulo MTP se actualizó el 7 de diciembre de 2026; la model card indica que los pesos principales no cambiaron, pero conviene fijar la revisión del repositorio en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyankiwi/Qwen4-35B-A3B-QAT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web oficial de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X (Twitter): https://x.com/cyankiwi_ai
- Reddit: https://www.reddit.com/r/cyankiwi/
- Correo de contacto: mailto:ton@cyan.kiwi
- Licencia: https://huggingface.co/cyankiwi/Qwen4-35B-A3B-QAT-HAWQ/blob/main/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration-medium
- Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
