# cyankiwi/Qwen4-35B-A3B-QAT

## Resumen

Qwen4-35B-A3B-QAT es una cuantización con entrenamiento consciente de la cuantización (Quantization-aware Training, QAT) del modelo Qwen4-35B-A3B, publicada por cyankiwi sobre los pesos del modelo base de Qwen. El modelo pertenece a la familia Qwen4, una arquitectura híbrida de atención lineal y atención dispersa diseñada para inferencia eficiente en secuencias largas, con una ventana de contexto nativa de 1.000.000 de tokens y un nombre que indica un modelo Mixture-of-Experts de 35.000 millones de parámetros totales y 3.000 millones activos.

Esta variante QAT aplica cuantización de baja precisión sobre el modelo base manteniendo la calidad mediante calibración y entrenamiento, e incorpora un módulo de n-gram embeddings en FP8 de 20,52 GB que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. El repositorio ocupa 94,5 GB y declara un tamaño de modelo de 26,71 GB, lo que reduce sustancialmente los requisitos de memoria frente a los pesos sin cuantizar.

Es relevante ahora porque la arquitectura Qwen4 está orientada a despliegue local y autoalojado, y esta cuantización permite ejecutar un modelo de 35B con MoE disperso en hardware más modesto manteniendo compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con arquitectura híbrida de atención lineal y atención dispersa, más n-gram embeddings y módulo de Multi-Token Prediction (MTP); tipo de modelo `qwen4_moe` |
| Parametros totales | 35B (según el nombre del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | 1.000.000 de tokens (ventana nativa según la model card) |
| Tipos de cuantizacion | QAT (quantization-aware training); n-gram embeddings en FP8; formato `compressed-tensors`; esquemas concretos de cuantización de los pesos principales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | cyankiwi-community-model-license-1.0 (licencia de comunidad de cyankiwi, versión 1.0) |
| Formato de pesos | safetensors (formato `compressed-tensors`), compatible con Transformers |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4, que combina atención lineal con atención dispersa para reducir el coste de inferencia y la huella de caché KV en secuencias largas, lo que permite una ventana nativa de 1.000.000 de tokens. Sobre esa base, el modelo es un Mixture-of-Experts (nombre Qwen4-35B-A3B: 35B totales y 3B activos por token) que incorpora n-gram embeddings para mejorar la calidad del modelo sin incrementar el cómputo ni la memoria de acelerador.

El modelo original es un modelo post-entrenado publicado en formato Hugging Face Transformers, con un módulo de Multi-Token Prediction (MTP) actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generación (los pesos principales no cambiaron). Esta versión concreta aplica QAT sobre los pesos del modelo base, calibrada con el dataset `cyankiwi/calibration-medium`, y añade n-gram embeddings en FP8. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card menciona mejoras en eficiencia de tokens, pero el texto disponible está truncado y no detalla los métodos.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto nativa de hasta 1.000.000 de tokens.
- Procesamiento de entradas de imagen y texto (`pipeline_tag: image-text-to-text`), es decir, capacidades multimodales de entrada.
- Capacidades de agente de largo horizonte (long-horizon agentic capabilities), orientadas a tareas sostenidas de asistencia de trabajo.
- Programación con herramientas profesionales, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con software profesional.
- Compatibilidad con ecosistemas de inferencia y despliegue: Transformers, vLLM, SGLang y TokenSpeed.
- Decodificación acelerada mediante el módulo de Multi-Token Prediction (MTP).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (la model card menciona herramientas integradas solo para la API oficial de Qwen Cloud).
- Capacidades multilingües: no disponible (idiomas no declarados en la información proporcionada).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Agentes de largo horizonte para tareas de productividad: el modelo está diseñado específicamente para tareas sostenidas de asistencia de trabajo y dispone de 1.000.000 de tokens de contexto, lo que permite mantener el estado de tareas prolongadas sin truncar el historial.
- Análisis de documentos extensos y bases de código completas: la ventana de 1M tokens permite cargar repositorios o corpus documentales completos en una sola pasada, y la arquitectura híbrida reduce el coste de caché KV en esas secuencias.
- Desarrollo frontend y generación de artefactos visuales: la model card destaca mejoras en programación para entregables visuales y creativos, incluido desarrollo web y con herramientas profesionales.
- Modelado 3D y desarrollo de videojuegos asistido: el modelo está entrenado para trabajar con software y herramientas profesionales en estos flujos, por lo que puede actuar como asistente dentro de pipelines de creación.
- Inferencia autoalojada con requisitos de memoria reducidos: al ser una cuantización QAT de un MoE de 35B con 3B activos, permite desplegar el modelo en infraestructura propia con una huella de pesos de 26,71 GB, compatible con vLLM, SGLang y Transformers.
- Procesamiento multimodal de documentos: al aceptar entradas de imagen y texto, puede usarse para extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Evaluación y prototipado de la arquitectura Qwen4: útil para investigadores que quieran experimentar con la arquitectura híbrida lineal/dispersa y el MTP en un entorno local sin necesidad de los pesos completos sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 94,5 GB y el tamaño declarado de modelo es de 26,71 GB, más 20,52 GB de n-gram embeddings en FP8; no se dispone de una estimación oficial de VRAM por cuantización, pero los pesos cuantizados declarados sugieren que la inferencia requiere del orden de decenas de GB, muy por encima de lo que cabe en una GPU de consumo de 24 GB.
- GPU recomendadas: no disponible de forma explícita en la información proporcionada; por tamaño de pesos, el despliegue se orienta a aceleradores de datacenter (A100, H100, etc.) o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No hay datos que confirmen que quepa en GPU de consumo; con 26,71 GB de modelo más 20,52 GB de n-gram embeddings en FP8, no cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed (según la model card); también existe servicio gestionado oficial vía Qwen Cloud con el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles; la model card menciona la actualización del módulo MTP para mejorar la velocidad de generación, pero sin cifras.
- Nota: el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT (este modelo) | 35B totales / 3B activos (no verificado) | 1.000.000 tokens | Sin benchmarks publicados en la información disponible | cyankiwi-community-model-license-1.0 | Hugging Face, Transformers, vLLM, SGLang, TokenSpeed |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (según nombre) | 1.000.000 tokens (arquitectura Qwen4) | Sin benchmarks en la información disponible | no disponible | Hugging Face; servicio gestionado Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog de Qwen; modelo insignia de la serie Qwen4 para aplicaciones agénticas de largo horizonte |
| Otros modelos de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye modelos comparables de otros fabricantes con datos verificables; por tanto, la comparativa se limita a variantes de la propia familia Qwen4.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos ni evaluaciones de seguridad.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de gran tamaño, debe asumirse riesgo de alucinación en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; el contexto nativo es de 1.000.000 de tokens, pero no se dispone de datos de rendimiento efectivo a longitudes extremas.
- Licencia: la licencia `cyankiwi-community-model-license-1.0` es una licencia de comunidad; deben revisarse sus términos antes de uso comercial, ya que las condiciones exactas no están detalladas en la información disponible.
- El recuento de parámetros (35B totales / 3B activos) no está verificado y procede del nombre del modelo.
- El repositorio ocupa 94,5 GB, aunque el tamaño de modelo declarado es de 26,71 GB; la diferencia se explica por los archivos de apoyo (incluidos n-gram embeddings en FP8 de 20,52 GB y el módulo MTP).
- Calidad tras la cuantización: la model card no publica evaluaciones comparativas entre la versión QAT y el modelo base, por lo que la degradación de calidad no está cuantificada.
- La model card del repositorio original menciona mejoras en eficiencia de tokens, pero el texto disponible está truncado; deben consultarse las fuentes oficiales para detalles completos.
- El servicio gestionado Qwen Cloud es independiente de este repositorio y añade herramientas integradas no presentes en los pesos locales.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/cyankiwi/Qwen4-35B-A3B-QAT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio web de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X de cyankiwi: https://x.com/cyankiwi_ai
- Reddit de cyankiwi: https://www.reddit.com/r/cyankiwi/
- Email de contacto: mailto:ton@cyan.kiwi
- Licencia de la comunidad cyankiwi: https://huggingface.co/cyankiwi/Qwen4-35B-A3B-QAT-HAWQ/blob/main/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration-medium
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Vista del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
