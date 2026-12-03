# litert-community/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado originalmente por Alibaba (Qwen) y distribuido en este repositorio por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo (*on-device*) mediante el runtime LiteRT-LM de Google. El modelo emplea una arquitectura híbrida poco habitual: bloques de atención lineal GatedDeltaNet intercalados con un número reducido de bloques de atención completa con compuertas, lo que reduce drásticamente el coste de memoria asociado al contexto.

La relevancia de esta conversión radica en que permite ejecutar un modelo de 4B en hardware de consumo (smartphones Android, portátiles Apple Silicon) sin necesidad de infraestructura GPU dedicada, manteniendo una huella de memoria casi constante respecto a la longitud de contexto gracias a los 24 bloques de atención lineal que sustituyen la caché KV creciente por un estado recurrente de tamaño fijo. Solo los 8 bloques de atención completa conservan caché KV, con un presupuesto de 4096 tokens.

El paquete contiene únicamente el decodificador de texto: la torre de visión y las cabezas MTP del checkpoint original de Qwen3.5 se han eliminado, siguiendo el contrato de carga text-only de `Qwen3_5ForCausalLM`. Se ofrecen cinco variantes de cuantización (int8, mixed int4 e int8/mixed int4 con composites GPU) con tamaños entre 2,70 GB y 4,42 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas de atención lineal GatedDeltaNet + 8 capas de atención completa con compuertas |
| Parámetros totales | 4B (aproximado, según denominación del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens de caché KV en las 8 capas de atención completa; las capas lineales mantienen estado de tamaño constante |
| Tipos de cuantización | int8 dinámico, mixed int4 (blockwise-32 en pesos fully connected, int8 en embedding y lm_head, proyecciones de compuerta/decaimiento en float) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 de Alibaba, descrita como híbrida: combina bloques de GatedDeltaNet (atención lineal basada en regla delta con compuertas) con bloques de atención completa con compuertas. En esta variante de 4B, la proporción es de 24 capas lineales frente a 8 capas de atención completa. Las capas lineales mantienen por capa una convolución de tamaño constante más un estado recurrente, en lugar de una caché KV que crece con el contexto; esto hace que el consumo de memoria sea prácticamente plano respecto a la longitud de secuencia. Solo las 8 capas de atención completa retienen caché KV, con un presupuesto de 4096 tokens.

La conversión se realizó con `litert-torch` (anteriormente `ai-edge-torch`), el conversor de PyTorch a LiteRT. Según la model card, una conversión sin modificaciones con `litert_torch.convert` coincidió con el modelo original hasta 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16). El kernel gated-delta de rango ≤4 es delegable a GPU. Se aplicaron dos correcciones específicas para el modelo de 4B documentadas en las notas de conversión. Los ficheros de noviembre de 2026 se exportaron con el propio grafo Qwen3.5 de litert-torch. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat que incluye conmutador de modo pensamiento (*thinking*), canal de razonamiento y metadato `supports_thinking`.
- Razonamiento de varios pasos mediante el canal de razonamiento expuesto en la plantilla de chat.
- Ejecución en dispositivo (*on-device*) en Android y Apple Silicon mediante LiteRT-LM.
- Inferencia con memoria casi constante respecto al contexto gracias a las capas de atención lineal.
- Aceleración por GPU mediante los ficheros con composites GPU (LiteRT-LM 0.19.x y 0.20.0).
- Soporte de cuantización mixta int4/int8 para reducir huella a 2,70 GB.
- Capacidades de visión: no incluidas en este paquete (torre de visión eliminada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en smartphone: el modelo se ejecuta íntegramente en el dispositivo con la variante `mixed_int4_gpu_composite_v0200` (2,70 GB), lo que permite conversaciones multi-turno sin enviar datos a la nube y con memoria estable gracias a las capas de atención lineal.
- Procesamiento de documentos largos en edge: con 4096 tokens de caché KV en las 8 capas de atención completa y estado constante en las 24 lineales, resulta adecuado para resumir o extraer información de documentos de extensión moderada en dispositivos con memoria limitada.
- Razonamiento con modo pensamiento en local: la plantilla de chat con conmutador de thinking permite activar cadenas de razonamiento para tareas de lógica o matemáticas sin conexión de red.
- Aplicaciones Android offline: integrable mediante la librería `com.google.ai.edge.litert:litert` y el runtime LiteRT-LM ≥ 0.15, útil para apps de productividad, accesibilidad o asistentes de campo sin cobertura.
- Prototipado en Apple Silicon: los ficheros verificados en litert-lm 0.18.0 y 0.15.0 sobre Mac permiten desarrollar y validar flujos de inferencia local antes de desplegar en Android.
- Filtrado y clasificación de texto en el dispositivo: la variante int8 (4,42 GB) en CPU permite tareas de clasificación, etiquetado o moderación local sin coste de API.
- Evaluación de arquitecturas híbridas: investigadores pueden comparar el comportamiento de GatedDeltaNet frente a atención completa en un modelo de 4B con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una métrica de fidelidad de conversión: la salida de `litert_torch.convert` coincidió con el modelo original hasta 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05).

## Requisitos de hardware

- VRAM/RAM estimada: entre 2,70 GB (`mixed_int4_gpu_composite_v0200`) y 4,42 GB (`int8`) para los pesos; añadir el estado recurrente de las capas lineales y la caché KV de 4096 tokens en las 8 capas de atención.
- GPU recomendadas: GPU integrada de smartphone (verificado en Galaxy S26 y Pixel 11 Pro) mediante los ficheros con composites GPU; en escritorio, Apple Silicon con litert-lm 0.15.0 y 0.18.0 verificado en Mac.
- Cabe en GPU de consumo: sí, en hardware móvil de gama alta y en Apple Silicon; no se dispone de datos para RTX 4090, A100 o H100.
- Opciones de despliegue: runtime LiteRT-LM (versiones 0.15.0 a 0.20.0 según el fichero), CLI de Android, librería `com.google.ai.edge.litert:litert`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (litert-community) | 4B | 4096 tokens KV (8 capas) | `.litertlm` | Apache 2.0 | Hugging Face, on-device |
| Qwen3.5-0.8B (litert-community) | 0,8B | No disponible | `.litertlm` | No disponible | Hugging Face, on-device |
| Qwen/Qwen3.5-4B (original) | 4B | No disponible | No disponible | No disponible | Hugging Face, multimodal |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- El paquete es solo el decodificador de texto: no incluye torre de visión ni cabezas MTP, por lo que no puede procesar imágenes.
- La caché KV está limitada a 4096 tokens en las 8 capas de atención completa, lo que restringe el contexto efectivo máximo.
- En GPU, la variante `Qwen3.5-4B_int8.litertlm` repite dos líneas después de la respuesta cuando supera los 400 tokens (comportamiento observado también en `int8_gpu_composite_v0190`); para GPU se recomiendan los ficheros mixed int4.
- El fichero `Qwen3.5-4B_mixed_int4.litertlm` abortó la creación del motor GPU en un Pixel 11 Pro con la CLI de Android de LiteRT-LM v0.19.0.
- La compatibilidad depende estrictamente de la versión del runtime: usar el fichero equivocado con la versión de LiteRT-LM puede provocar fallos.
- Idiomas soportados no documentados; el rendimiento fuera de los idiomas principales de Qwen no está verificado.
- Riesgo de alucinación inherente a modelos de 4B; no se han publicado evaluaciones de fidelidad factual.
- No se dispone de información sobre sesgos conocidos ni sobre restricciones adicionales de la licencia Apache 2.0 para uso comercial (la licencia Apache 2.0 permite uso comercial con atribución).
- El repositorio ocupa 61,6 GB, aunque los ficheros individuales son de 2,70 a 4,42 GB.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo hermano: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Benchmark de referencia citado: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
