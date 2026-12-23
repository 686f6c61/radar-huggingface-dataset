# goodmai/Qwen3.6-35B-A3B-8bit

## Resumen

Qwen3.6-35B-A3B-8bit es una conversión a formato MLX en cuantización de 8 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario goodmai. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas multimodales de imagen-texto a texto (pipeline image-text-to-text). La conversión está pensada para ejecutarse en Apple Silicon mediante la librería MLX, con soporte adicional a través de la herramienta Basalt del mismo autor.

El modelo base pertenece a la familia Qwen3.6 de Alibaba, con licencia Apache 2.0. Esta variante cuantizada a 8 bits reduce el espacio en disco del repositorio a 37,7 GB, lo que facilita su ejecución en equipos con memoria unificada de Apple Silicon. La relevancia de esta ficha radica en que permite ejecutar localmente un modelo MoE multimodal de gran tamaño en hardware de consumo Apple, sin necesidad de GPU dedicada.

La información disponible sobre el modelo base es limitada en esta ficha: no se especifican datos de entrenamiento, benchmarks ni composición del dataset. Se recomienda consultar la model card original de Qwen/Qwen3.6-35B-A3B para detalles completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo qwen3_5_moe, multimodal imagen-texto |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE (Mixture of Experts) identificada en los tags como qwen3_5_moe, con 35.000 millones de parámetros totales y 3.000 millones activos por token. Es multimodal, con soporte para entrada de imagen y texto (pipeline image-text-to-text). La conversión a MLX se realizó con mlx-vlm versión 0.4.4 a partir del modelo base Qwen/Qwen3.6-35B-A3B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El modelo base es de Alibaba (familia Qwen), pero esta ficha no incluye datos de entrenamiento del modelo original.

## Capacidades

- Generación de texto y conversación multi-turno (tag conversational).
- Procesamiento multimodal imagen-texto a texto: descripción de imágenes, preguntas sobre imágenes.
- Razonamiento y generación de código (capacidades inferidas de la familia Qwen3.6; no verificadas en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): visión confirmada por el pipeline image-text-to-text; otras no disponibles.

## Casos de uso

- Descripción automática de imágenes en local: el modelo puede generar descripciones textuales de imágenes directamente en un Mac con Apple Silicon, sin enviar datos a la nube, gracias a su pipeline image-text-to-text y su formato MLX.
- Asistente conversacional multimodal en escritorio: integrado mediante Basalt o mlx-vlm, permite mantener conversaciones que combinan texto e imágenes en un entorno local con API compatible con OpenAI y Anthropic.
- Análisis de documentos con imágenes: extracción de información de capturas, diagramas o figuras en flujos de trabajo locales, aprovechando la ventana de contexto (longitud no disponible) y la capacidad multimodal.
- Prototipado de aplicaciones de visión por computador sin GPU: investigadores pueden probar pipelines de imagen-texto en equipos Apple Silicon usando MLX, con un modelo MoE de 35B en cuantización 8-bit.
- Servidor local de inferencia con API REST: mediante `basalt serve --model goodmai/Qwen3.6-35B-A3B-8bit --rest`, se expone un endpoint local compatible con OpenAI y Anthropic para integrar el modelo en aplicaciones existentes.
- Evaluación de modelos MoE multimodales en hardware de consumo: útil para benchmarking local de arquitecturas MoE con activación dispersa (3B activos) en memoria unificada de Apple Silicon.
- Generación de código asistida por imagen: a partir de capturas de pantalla o diagramas, el modelo puede generar o explicar código (capacidad inferida de la familia Qwen; no verificada en esta ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 37,7 GB en disco (pesos en 8-bit). La memoria necesaria en inferencia será del orden de los 37,7 GB más overhead, aunque el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible para GPU dedicadas; el modelo está orientado a Apple Silicon (MLX).
- Compatibilidad con GPU de consumo: diseñado para Apple Silicon con memoria unificada; no se especifican requisitos mínimos de memoria.
- Opciones de despliegue: mlx-vlm (Python), Basalt (macOS, Swift 6.4, Apple Silicon, sin Python), con soporte de API REST compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.6-35B-A3B-8bit | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | MLX safetensors 8-bit | Hugging Face |
| mlx-community/Qwen3.6-35B-A3B-8bit | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | MLX safetensors 8-bit | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | safetensors (original) | Hugging Face |

La diferencia principal entre esta variante y la de mlx-community es el mantenedor y el empaquetado de herramientas (Basalt); los pesos son conversiones del mismo modelo base. El modelo original de Qwen no está cuantizado a 8 bits y no está en formato MLX.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible; se recomienda validar salidas en producción.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero cada repositorio de modelo lleva su propia licencia de pesos; verificar la licencia del modelo base Qwen/Qwen3.6-35B-A3B.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir del nombre del modelo.
- El modelo está orientado exclusivamente a Apple Silicon (MLX); no es directamente ejecutable en GPU NVIDIA/AMD sin conversión.
- La model card indica que la conversión se realizó con mlx-vlm 0.4.4; versiones distintas pueden requerir ajustes.
- El número de descargas (50) y likes (0) es bajo, lo que sugiere poca validación comunitaria de esta variante concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.6-35B-A3B-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Conversión MLX de referencia: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-8bit
- Licencia: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Basalt (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Web de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador 1-Click: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.6-35B-A3B-8bit&role=moe-stream
