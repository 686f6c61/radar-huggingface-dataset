# ggml-org/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo image-text-to-text desarrollado por meta-models, distribuido aquí en formato GGUF por ggml-org para su ejecución con llama.cpp. El modelo resuelve tareas de comprensión y generación conjunta de imagen, vídeo y texto, y está orientado a despliegue en dispositivo (on-device) con capacidades agénticas, según el paper asociado en arXiv.

La conversión GGUF incluye tres componentes separados: el modelo principal (27.854.794.240 parámetros según metadatos del Hub), un proyector de imagen y vídeo (`mmproj-*`) y un asistente DFlash-2 para decodificación especulativa. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El modelo emplea el tokenizador BPE de Llama 4 con un vocabulario de 202.048 tokens.

Su relevancia actual radica en ser una alternativa abierta de 30B con soporte nativo de vídeo e imagen en llama.cpp, con cuantizaciones que permiten ejecución en hardware de consumo y decodificación especulativa integrada para reducir latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; tokenizador BPE de Llama 4) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (modelo principal); BF16, Q8_0 (proyector); BF16, Q8_0, Q4_0 (asistente DFlash-2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del transformer ni el volumen o composición de los datos de entrenamiento. El paper asociado (arXiv 2610.24628v1) describe el modelo como un "On-Device Agentic Model" y confirma el uso del tokenizador BPE de Llama 4 (Meta AI, 2025) con 202.048 tokens de vocabulario. No se especifican en la información proporcionada si hubo RLHF, DPO u otras etapas de alineamiento.

La innovación técnica destacable en esta distribución es la decodificación especulativa mediante el asistente DFlash-2, activable con `--spec-type draft-dflash2` en llama.cpp. La conversión Q4_K_M mantiene los embeddings de tokens, la salida y los pesos de atención en Q8_0, lo que preserva precisión en capas sensibles mientras reduce el tamaño del resto. El proyector multimodal está separado del modelo principal y debe usarse la versión 1.5 del proyector (la del Glimmer original emplea una codificación de posición de imagen distinta).

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `conversational`).
- Comprensión de imagen y vídeo (pipeline `image-text-to-text`).
- Soporte de decodificación especulativa con el asistente DFlash-2.
- Capacidades agénticas y de razonamiento multi-paso, según la descripción del paper ("On-Device Agentic Model").
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en dispositivo: el modelo puede procesar imágenes y vídeo junto con texto en local mediante llama.cpp, adecuado para aplicaciones de privacidad donde los datos no deben salir del dispositivo.
- Análisis de vídeo en tiempo real o diferido: el proyector `mmproj-*` permite alimentar frames de vídeo y generar descripciones o resúmenes, útil en vigilancia, accesibilidad o indexación de contenido audiovisual.
- Agentes autónomos locales: su orientación agéntica y el soporte de decodificación especulativa lo hacen apto para flujos multi-paso ejecutados en hardware de consumo sin depender de la nube.
- Generación de descripciones y metadatos para bibliotecas de imágenes: con cuantización Q4_K_M cabe en GPUs de consumo y puede etiquetar grandes volúmenes de imágenes por lotes.
- Asistencia a desarrolladores con capturas de pantalla: interpretación de errores en pantalla, diagramas o interfaces para generar explicaciones o código correctivo.
- Chatbot multimodal de atención al cliente: con contexto conversacional y entrada de imagen, puede gestionar consultas donde el usuario adjunta fotos de productos o incidencias.
- Prototipado de pipelines de visión-lenguaje: la disponibilidad en GGUF con llama.cpp facilita pruebas rápidas en estaciones de trabajo sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 27.854.794.240 parámetros. En BF16 requeriría aproximadamente 55-56 GB; en Q8_0 en torno a 28-30 GB; en Q4_K_M aproximadamente 15-17 GB (más el proyector y el asistente DFlash-2, que añaden varios GB adicionales).
- GPU recomendadas: A100 80GB o H100 para BF16; A100 40GB para Q8_0; GPUs de 24 GB (RTX 4090, RTX 3090) para Q4_K_M.
- Cabe en consumer GPU: sí, en Q4_K_M con GPUs de 24 GB de VRAM; en configuraciones de 16 GB puede requerir descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf ggml-org/Muse-Glimmer-1.5-30B-GGUF:Q4_K_M`), con soporte de imagen y vídeo desde llama.cpp #35153 o posterior. Compatible con endpoints.
- Latencia y throughput estimados: no disponible. La decodificación especulativa con DFlash-2 está pensada para reducir latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (GGUF) | 27,85B | no disponible | Imagen y vídeo | Apache 2.0 | GGUF en HF, llama.cpp |
| Alternativas de 30B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes sobre modelos comparables de la misma categoría para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo multimodal, puede producir descripciones inexactas de imágenes o vídeos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- El proyector debe ser la versión 1.5; usar el proyector del Glimmer original produce resultados incorrectos por diferencias en la codificación de posición de imagen.
- El soporte de imagen y vídeo requiere llama.cpp #35153 o posterior; versiones anteriores no funcionan correctamente.
- La cuantización Q4_K_M mantiene embeddings, salida y atención en Q8_0; otras conversiones podrían degradar más la calidad.
- El repositorio ocupa 120,6 GB por incluir múltiples cuantizaciones; descargar solo los archivos necesarios.
- La conversión es automática mediante ggml-org/convert; no se garantiza validación manual exhaustiva de cada cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Paper (arXiv): https://arxiv.org/html/2610.24628v1
- PR de llama.cpp con soporte de imagen y vídeo: https://github.com/ggml-org/llama.cpp/pull/35153
- Herramienta de conversión: https://github.com/ggml-org/convert
