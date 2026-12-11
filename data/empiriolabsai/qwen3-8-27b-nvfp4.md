# empiriolabsai/Qwen3.8-27B-NVFP4

## Resumen

Qwen3.8-27B-NVFP4 es una cuantización en formato NVFP4 (FP4 de NVIDIA, 4 bits) del modelo Qwen3.8-27B, publicado por el usuario empiriolabsai como espejo sin modificar del repositorio original de Inferact. El modelo base, Qwen3.8-27B, es un modelo multimodal de tipo image-text-to-text de la familia Qwen3.5, con 27.781.427.952 parámetros totales según los pesos en safetensors. La cuantización reduce el peso del repositorio a 26,4 GB, lo que permite desplegarlo en GPUs con menos memoria que la versión en precisión completa.

La relevancia de esta ficha es doble. Por un lado, documenta una variante cuantizada de un modelo multimodal de ~27,8B parámetros bajo licencia Apache 2.0, lo que facilita su uso comercial. Por otro, advierte de que el repositorio es un espejo: no hay desarrollo propio por parte de empiriolabsai, sino una copia byte a byte del trabajo de Inferact, con los mismos nombres, tamaños y hashes SHA-256. Cualquier actualización o soporte debe buscarse en el repositorio original.

La información pública disponible es escasa: la model card se limita a indicar que es una versión cuantizada del modelo Qwen y a declarar el pipeline image-text-to-text. No se detallan composición del dataset, número de tokens de entrenamiento, idiomas soportados ni resultados de benchmarks, por lo que esta ficha marca explícitamente esos campos como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA, 4 bits), generado con modelopt; el repo se etiqueta como 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B pertenece a la familia Qwen3.5 y está orientado a tareas image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto. Los pesos publicados suman 27.781.427.952 parámetros. No se dispone de información sobre el número de capas, dimensión oculta, mecanismo de atención, número de tokens de entrenamiento, composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica concreta (atención lineal, decodificación especulativa, etc.) en la información proporcionada.

La variante NVFP4 es una cuantización a 4 bits en formato FP4 de NVIDIA, generada con la herramienta modelopt según las etiquetas del repositorio. El resultado son pesos safetensors de 26,4 GB, compatibles con transformers y con endpoints. Al ser un espejo, no hay entrenamiento adicional ni ajuste fino: la model card indica que todos los ficheros coinciden en nombre, tamaño y SHA-256 con el repositorio original de Inferact.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto), según el pipeline image-text-to-text declarado.
- Conversación multi-turno (etiqueta conversational).
- Procesamiento de imágenes junto con instrucciones en lenguaje natural.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Modo thinking, visión, audio u otras capacidades especiales: solo se confirma la entrada de imagen; el resto no está documentado.

## Casos de uso

- Descripción y etiquetado automático de imágenes: el pipeline image-text-to-text permite generar descripciones o metadatos a partir de imágenes, útil para catalogación de activos digitales y accesibilidad.
- Extracción de información de documentos escaneados: al aceptar imagen y texto, puede emplearse para responder preguntas sobre capturas, facturas o formularios, siempre que se valide la precisión en el dominio concreto.
- Asistentes conversacionales con entrada visual: integrado en un chat, puede mantener conversaciones multi-turno en las que el usuario adjunta imágenes.
- Moderación de contenido visual asistida: generación de descripciones y clasificaciones textuales de imágenes para revisión humana posterior.
- Prototipado rápido en investigación multimodal: al estar bajo Apache 2.0 y en formato transformers, sirve para experimentar con modelos de ~27,8B parámetros cuantizados en entornos con VRAM limitada.
- Despliegue en endpoints compatibles: las etiquetas indican compatibilidad con endpoints, lo que facilita servirlo como API interna para pruebas de concepto.
- Evaluación comparativa de cuantizaciones: útil para medir la pérdida de calidad de NVFP4 frente a la versión en precisión completa del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 26,4 GB en safetensors NVFP4; se necesita al menos esa cantidad de VRAM más overhead de activaciones y KV cache, por lo que en la práctica conviene contar con 32 GB o más.
- GPU recomendadas: no hay datos oficiales. Por tamaño, encaja en GPUs de 32-48 GB (por ejemplo, A100 40 GB, L40S 48 GB) y en H100 80 GB con margen amplio.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090) con el repositorio completo; sería necesario particionado, offloading a CPU o una cuantización adicional.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados para este formato NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| empiriolabsai/Qwen3.8-27B-NVFP4 | 27,78B | no disponible | apache-2.0 | safetensors NVFP4 | Espejo de Inferact/Qwen3.8-27B-NVFP4 |
| Qwen/Qwen3.8-27B | 27,78B | no disponible | no disponible en esta ficha | no disponible | Modelo base sin cuantizar |
| Inferact/Qwen3.8-27B-NVFP4 | 27,78B | no disponible | apache-2.0 | safetensors NVFP4 | Repositorio original del que este es copia |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un espejo: no hay mantenimiento, soporte ni garantías por parte de empiriolabsai; hay que remitirse al repositorio original de Inferact.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo en precisión completa; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- No se documentan sesgos conocidos, pero todo modelo entrenado con datos web puede reflejarlos.
- Riesgo de alucinación inherente a los modelos generativos; especialmente crítico en tareas de extracción de información de imágenes.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- Longitud de contexto no disponible: limita la planificación de aplicaciones con documentos largos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.8-27B antes de un uso comercial en producción.
- El formato NVFP4 requiere soporte específico de hardware y software; no todos los motores de inferencia lo aceptan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/empiriolabsai/Qwen3.8-27B-NVFP4
- Repositorio original (Inferact): https://huggingface.co/Inferact/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
