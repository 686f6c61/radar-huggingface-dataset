# jubair239/Index-Nailong-2B-instruction-v1-gguf

## Resumen

Index-Nailong-2B-instruction-v1-gguf es una conversión al formato GGUF de un modelo de lenguaje de 1.881.825.088 parámetros (aproximadamente 2B) publicado por el usuario jubair239. El repositorio incluye tanto el modelo de texto en precisión BF16 como un proyector multimodal (`mmproj`), lo que indica que el modelo base es un modelo de visión-lenguaje (VLM) capaz de procesar imágenes además de texto. La conversión se ha realizado con Unsloth y está orientada a su uso con llama.cpp y llama-cpp.

El modelo se presenta como una variante de instrucciones ("instruction-v1") etiquetada con la familia `qwen3_5`, lo que sugiere que deriva de la arquitectura Qwen 3.5, aunque no se proporcionan detalles sobre el entrenamiento, el dataset ni los procesos de ajuste. El repositorio ocupa 4,4 GB y está pensado para ejecutarse en entornos locales con llama.cpp, incluyendo soporte multimodal mediante `llama-mtmd-cli`.

Su relevancia radica en ofrecer una opción compacta (2B) con capacidades de visión y conversación en formato GGUF, adecuada para despliegues en hardware modesto. Sin embargo, la información pública disponible es muy limitada: no constan licencia, idiomas soportados, benchmarks ni detalles de arquitectura más allá de las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como `qwen3_5`; se infiere transformer, no confirmado) |
| Parametros totales | 1.881.825.088 (~2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (archivos publicados); no se listan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (BF16 y BF16-mmproj para multimodal) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. Las etiquetas del repositorio indican `qwen3_5` y `vision-language-model`, lo que apunta a un transformer multimodal derivado de la familia Qwen 3.5, con un proyector visual (`mmproj`) que permite el procesamiento de imágenes. El tamaño de 1.881.825.088 parámetros es coherente con un modelo de aproximadamente 2B.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La conversión a GGUF se realizó con Unsloth, pero no se documenta el proceso de ajuste de instrucciones ni el origen exacto de los pesos base. Tampoco se mencionan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Procesamiento multimodal de imágenes mediante el proyector `mmproj` (etiqueta `vision-language-model`).
- Ejecución local con llama.cpp y llama-cpp, incluyendo el modo multimodal con `llama-mtmd-cli`.
- Compatibilidad con plantillas Jinja (`--jinja`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en entornos sin conexión mediante llama.cpp, aprovechando su tamaño de 2B para ejecutarse en hardware de consumo.
- Descripción y análisis de imágenes: gracias al proyector `mmproj`, puede emplearse con `llama-mtmd-cli` para tareas de visión por computador como etiquetado de imágenes o respuesta a preguntas visuales (VQA).
- Prototipado rápido de aplicaciones multimodales: su formato GGUF y su compatibilidad con endpoints permiten integrarlo en prototipos de asistentes que combinen texto e imagen sin infraestructura de GPU dedicada.
- Educación e investigación: útil como modelo de referencia compacto para experimentar con técnicas de cuantización, plantillas Jinja y despliegue local con llama.cpp.
- Automatización de tareas de oficina: generación de resúmenes o borradores de texto a partir de documentos e imágenes en flujos de trabajo locales.
- Evaluación comparativa de modelos pequeños: sirve como baseline de 2B con capacidades de visión para comparar frente a otros modelos ligeros en pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,4 GB en BF16; en BF16 se requiere aproximadamente 4-5 GB de VRAM, y con cuantizaciones de menor precisión (no publicadas) podría reducirse a 2-3 GB.
- GPU recomendadas: no se especifican; por tamaño, cabría en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090, así como en A100/H100 para despliegues de mayor escala.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en BF16.
- Opciones de despliegue: llama.cpp, llama-cpp, llama-cli, llama-mtmd-cli (multimodal) y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Index-Nailong-2B-instruction-v1-gguf | ~2B | No disponible | No disponible | GGUF | Multimodal (mmproj), derivado de Qwen 3.5 según etiquetas |
| Qwen2-VL-2B | ~2B | No disponible en esta ficha | Apache 2.0 (según distribución pública de Qwen) | Safetensors/GGUF | Referencia multimodal de 2B de la familia Qwen |
| Llama 3.2 3B | ~3B | No disponible en esta ficha | Llama Community License | GGUF/Safetensors | Modelo de texto de tamaño similar |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado para contrastar con las alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial permitido; es imprescindible verificar la licencia del modelo base antes de usarlo en producción.
- Idiomas soportados no documentados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en razonamiento, código o matemáticas.
- Riesgo de alucinación: inherente a modelos de 2B sin datos de ajuste documentados.
- Longitud de contexto desconocida: limita la planificación de aplicaciones con ventanas largas.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de uso.
- Solo se publican pesos BF16: no hay cuantizaciones de menor precisión listadas, lo que puede dificultar el despliegue en hardware muy limitado.
- El proyector multimodal requiere el uso de `llama-mtmd-cli`; no se documenta compatibilidad con otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/jubair239/Index-Nailong-2B-instruction-v1-gguf
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
