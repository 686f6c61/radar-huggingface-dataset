# hletrd/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano-Uncensored-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo KRAFTON/Raon-1-nano, publicada por el usuario hletrd. Se trata de un ajuste fino del modelo base al que se le ha aplicado una técnica de "abliteration" (eliminación de la dirección de rechazo en los pesos) para reducir las tasas de negativa a responder, y posteriormente se ha cuantizado a 6 bits para su uso en Apple Silicon mediante la librería `mlx-lm`.

El modelo está orientado a generación de texto conversacional en coreano e inglés, con licencia Apache 2.0, y se distribuye como un repositorio de 2,7 GB en safetensors. Su relevancia radica en ofrecer una variante sin censura y optimizada para hardware Apple, con métricas de fidelidad frente al modelo original en BF16 (KL y top-1) documentadas por el autor.

No se dispone de información detallada sobre la arquitectura interna, el número de parámetros ni la longitud de contexto en la documentación proporcionada, más allá de que el modelo base es KRAFTON/Raon-1-nano y que la variante MLX omite el bloque MTP (multi-token prediction).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: KRAFTON/Raon-1-nano; variante MLX sin bloque MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el tag del repo indica también 4-bit |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base KRAFTON/Raon-1-nano (tipo de transformer, número de capas, dimensiones, datos de entrenamiento o si hubo RLHF/DPO). Lo que sí se indica es que esta variante es un ajuste fino del modelo base al que se ha aplicado abliteration y una cuantización de 6 bits en MLX, eliminando el bloque MTP presente en el modelo original.

El autor documenta métricas de fidelidad de la cuantización frente al modelo original en BF16: divergencia KL en Wiki de 0,009804 con 93,67 % de acuerdo top-1, KL en Chat de 0,021895 con 93,00 % top-1, y KL en Held de 0,010994 con 93,75 % top-1. Además, reporta tasas de negativa en HarmBench-200 del 0,5 % y en Alpaca-100 del 0,0 % (con el modo thinking desactivado), lo que confirma el efecto de la abliteration. El modelo acierta 6 de 7 preguntas ("Answers"), igual que la versión BF16.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Modo de razonamiento configurable mediante la plantilla de chat (`enable_thinking`), que puede activarse o desactivarse.
- Comportamiento "uncensored": tasas de rechazo muy bajas según las métricas del autor (0,5 % en HarmBench-200, 0,0 % en Alpaca-100).
- Ejecución nativa en Apple Silicon mediante `mlx-lm`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos Apple Silicon, aprovechando la cuantización de 6 bits para reducir el uso de memoria frente a BF16.
- Generación de texto creativo sin filtros: la abliteration reduce las negativas, lo que resulta adecuado para escritura creativa o guiones donde el modelo base rechazaría ciertos temas.
- Prototipado de chatbots en coreano e inglés: al soportar ambos idiomas, sirve para pruebas de conversación multi-turno en aplicaciones bilingües.
- Investigación sobre alineación y seguridad: las métricas de HarmBench y Alpaca permiten estudiar el efecto de la abliteration en un modelo cuantizado.
- Evaluación de cuantización MLX: el repositorio incluye comparativas de KL y top-1 frente a BF16, útil para validar pipelines de cuantización en Apple Silicon.
- Despliegue en entornos con recursos limitados: el tamaño de 2,7 GB del repositorio facilita su carga en equipos con memoria unificada moderada.
- Generación de respuestas directas: con `enable_thinking` desactivado, el modelo responde sin cadenas de razonamiento, adecuado para aplicaciones de baja latencia.

## Benchmarks y rendimiento

| Build | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 6-bit | 2,69 GB | 0,009804 / 93,67 % | 0,021895 / 93,00 % | 0,010994 / 93,75 % | 6/7 (BF16: 6/7) | 0,5 % / 0,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son de fidelidad de cuantización y de tasas de negativa, no de capacidad.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,7 GB en disco; la memoria en inferencia será del orden de esa cifra más overhead, aunque no se especifica oficialmente.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no se documenta compatibilidad con GPU NVIDIA.
- Cabe en consumer hardware: sí, en equipos Apple con memoria unificada suficiente (estimación no oficial).
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 según la model card), con dependencias `mlx==0.32.4` y `transformers==5.20.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-MLX-6bit | no disponible | no disponible | KL/top-1 documentados frente a BF16 | Apache 2.0 | Hugging Face (MLX) |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | referencia BF16 | no disponible | Hugging Face |
| Otras variantes MLX de modelos nano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La abliteration reduce las negativas, lo que puede aumentar la probabilidad de generar contenido sensible o inapropiado; requiere filtros adicionales en producción.
- Riesgo de alucinación no cuantificado en la documentación.
- Solo se documentan coreano e inglés; el rendimiento en otros idiomas es desconocido.
- La longitud de contexto no está especificada, lo que limita la planificación de aplicaciones con contexto largo.
- La cuantización de 6 bits introduce divergencia respecto a BF16 (KL de hasta 0,021895 en Chat), aunque el acuerdo top-1 se mantiene por encima del 93 %.
- El modelo está pensado para MLX y Apple Silicon; no se documenta soporte para CUDA, vLLM, llama.cpp ni Ollama.
- El tag del repositorio incluye "4-bit" además de "6-bit", lo que puede generar confusión sobre la cuantización real.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- BENCHMARKS.md: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Gráfica KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-kl-dark.png
- Gráfica top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-top1-dark.png
