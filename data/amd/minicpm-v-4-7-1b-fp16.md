# amd/MiniCPM-V-4.7-1B-fp16

## Resumen

MiniCPM-V-4.7-1B-fp16 es una conversión a formato ONNX en precisión FP16 del modelo multimodal MiniCPM-V-4.7-1B desarrollado por OpenBMB. AMD ha generado esta versión mediante su herramienta Mobius Builder con el objetivo de optimizar el despliegue sobre hardware AMD, empleando el runtime onnxruntime-genai y el execution provider HIP-EP. El modelo original es un vision-language model de aproximadamente 1.000 millones de parámetros que acepta entradas de imagen y texto y produce texto, lo que lo sitúa en la categoría de modelos multimodales ligeros aptos para entornos con recursos limitados.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: mantiene la arquitectura, los pesos y las capacidades del modelo base de OpenBMB, pero los empaqueta en ONNX para su ejecución eficiente en GPUs AMD mediante onnxruntime-genai. El repositorio ocupa 3,2 GB y no incluye cuantización, ya que tanto el decodificador como el codificador visual y las embeddings se mantienen en FP16.

Al estar publicado bajo licencia Apache 2.0 y soportar únicamente inglés y chino, está pensado para prototipos de visión-lenguaje, demostraciones y pipelines de inferencia en hardware AMD más que para despliegues multilingües en producción. La información pública disponible sobre el modelo base es limitada en esta ficha, por lo que varios parámetros técnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (codificador visual + decodificador transformer); detalles internos del modelo base no disponibles |
| Parametros totales | ~1B (según el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 únicamente (sin cuantización en esta versión) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16), runtime onnxruntime-genai |
| Tamano del repositorio | 3,2 GB |
| Pipeline | image-text-to-text |
| Execution provider | HIP-EP (AMD) |
| Herramienta de conversión | Mobius Builder (AMD) |
| Modelo base | openbmb/MiniCPM-V-4.7-1B |

## Arquitectura y entrenamiento

Esta versión es una conversión directa del modelo openbmb/MiniCPM-V-4.7-1B a ONNX en FP16, realizada por AMD con su herramienta Mobius Builder. No se ha reentrenado ni ajustado: se conservan íntegramente los pesos del modelo base, incluyendo el codificador visual, el decodificador y las embeddings, todos en FP16. La arquitectura subyacente es la de un vision-language model de la familia MiniCPM-V, que combina un codificador de imágenes con un decodificador de lenguaje; los detalles concretos sobre el número de capas, dimensiones ocultas, mecanismo de atención o estrategia de fusión visión-texto del modelo base no están disponibles en la información proporcionada.

Tampoco se dispone de datos sobre el corpus de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. La contribución de esta versión se limita al plano del despliegue: el grafo ONNX y el execution provider HIP-EP permiten ejecutar el modelo sobre GPUs AMD con onnxruntime-genai, lo que facilita la integración en aplicaciones que ya usan ese runtime. La conversión no introduce cambios en la semántica del modelo, por lo que su comportamiento cualitativo debe coincidir con el del modelo base.

## Capacidades

- Generación de texto condicionada por imágenes (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y diálogo multimodal.
- Conversación multi-turno con entradas de imagen y texto combinadas.
- Comprensión de imágenes en inglés y chino, los dos únicos idiomas declarados.
- Ejecución mediante onnxruntime-genai con el execution provider HIP-EP para GPUs AMD.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada; no se documentan en la model card de esta conversión.
- Modo thinking, visión adicional, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Descripción automática de imágenes en aplicaciones de accesibilidad: el modelo puede recibir una imagen y generar una descripción textual en inglés o chino, integrándose en un pipeline onnxruntime-genai sobre GPU AMD para servir la funcionalidad con baja latencia.
- Respuesta a preguntas sobre documentos escaneados: dado que acepta imagen y texto, puede usarse para extraer información de capturas, formularios o figuras y responder preguntas concretas sobre su contenido.
- Moderación de contenido visual asistida: clasificación y descripción de imágenes en flujos de revisión, con el modelo generando anotaciones textuales que un sistema posterior filtra o prioriza.
- Prototipado rápido en hardware AMD: al estar empaquetado en ONNX con HIP-EP, sirve para validar aplicaciones de visión-lenguaje en GPUs AMD sin necesidad de convertir manualmente el modelo base.
- Asistente conversacional con soporte de imágenes en entornos de demostración: diálogos multi-turno donde el usuario adjunta imágenes, útil para demos y pruebas de concepto en inglés o chino.
- Extracción de información de gráficos e infografías: el modelo puede describir tendencias o valores visibles en una figura y devolverlos como texto estructurado para su posterior procesamiento.
- Integración en aplicaciones de escritorio o edge con GPU AMD: el tamaño de ~1B parámetros en FP16 (repositorio de 3,2 GB) permite desplegarlo en equipos con GPU de gama media, siempre que el runtime onnxruntime-genai con HIP-EP esté disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~3,2 GB solo para los pesos en FP16, más memoria para el grafo ONNX, el codificador visual y el KV cache; se recomienda un mínimo de 6-8 GB de VRAM, aunque la cifra exacta no está disponible.
- GPU recomendadas: GPUs AMD compatibles con HIP-EP y onnxruntime-genai (la model card no especifica modelos concretos); en el ecosistema AMD, tarjetas de la serie Radeon o Instinct con soporte ROCm.
- Compatibilidad con GPU de consumo: probable en GPUs AMD de gama media-alta con ROCm, dado el tamaño de ~1B parámetros en FP16; no se confirma en la información disponible.
- Opciones de despliegue: onnxruntime-genai con execution provider HIP-EP es el camino documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| amd/MiniCPM-V-4.7-1B-fp16 | ~1B | No disponible | en, zh | Apache 2.0 | ONNX FP16 | Conversión AMD para onnxruntime-genai/HIP-EP |
| openbmb/MiniCPM-V-4.7-1B | ~1B | No disponible | en, zh | Apache 2.0 | No disponible | Modelo base original de OpenBMB |
| Otros VLM ligeros de ~1B | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se declaran capacidades multilingües adicionales.
- Es una conversión de despliegue, no un modelo nuevo: hereda cualquier sesgo, limitación o riesgo de alucinación del modelo base openbmb/MiniCPM-V-4.7-1B.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al describir imágenes con detalles no visibles o ambiguos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y las condiciones de uso de onnxruntime-genai y del execution provider HIP-EP.
- El despliegue está orientado a hardware AMD con HIP-EP; en otras plataformas puede requerir conversión adicional o no funcionar directamente.
- No se documentan en esta ficha la longitud de contexto, los benchmarks ni las capacidades de tool calling o agentes, por lo que no deben asumirse en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/MiniCPM-V-4.7-1B-fp16
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- onnxruntime-genai: no disponible en la información proporcionada
- Documentación de HIP-EP: no disponible en la información proporcionada
- Paper, blog o demo del modelo base: no disponible en la información proporcionada
