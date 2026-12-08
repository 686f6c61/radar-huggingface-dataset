# hletrd/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano Uncensored MLX 6-bit es una versión cuantizada y modificada del modelo KRAFTON/Raon-1-nano, publicada por el usuario hletrd. Se trata de una conversión a 6 bits para el framework MLX de Apple, orientada a la ejecución local en hardware de la familia Apple Silicon (chips M-series). El modelo base es un transformer de aproximadamente 3.130 millones de parámetros, y esta variante elimina la dirección de rechazo de los pesos (técnica conocida como abliteration), lo que da lugar a un modelo sin los filtros de rechazo habituales.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes en un mismo artefacto: cuantización de 6 bits en formato MLX, eliminación de la dirección de rechazo y una ventana de contexto declarada de 256K tokens. El resultado es un modelo pequeño (2,69 GB en disco) pensado para ejecutarse íntegramente en memoria unificada de un Mac, sin necesidad de GPU dedicada. La model card reporta métricas de fidelidad frente a los pesos originales en BF16 (KL y top-1) y tasas de rechazo medidas sobre HarmBench y Alpaca.

El modelo está publicado bajo licencia Apache 2.0 y declara soporte para coreano e inglés. Su tamaño reducido y su formato MLX lo sitúan en la categoría de modelos pequeños para inferencia local en escritorio, no en la de modelos de servidor de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base KRAFTON/Raon-1-nano); conversión a MLX 6-bit sin el bloque MTP |
| Parametros totales | 3.130.797.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 6 bits (MLX); el repositorio incluye la etiqueta 4-bit, pero el artefacto principal es 6-bit |
| Idiomas soportados | coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx); tamaño del repo 2,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 3.130 millones de parámetros desarrollado por KRAFTON, del que esta versión es un fine-tune derivado. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens utilizados ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base y no se incluye en la información disponible.

La modificación principal consiste en la eliminación de una dirección de rechazo de los pesos (abliteration) y la conversión a 6 bits para `mlx-lm`. La conversión elimina además el bloque MTP (multi-token prediction) presente en el modelo original. Según la model card, el modelo "piensa por defecto" (modo de razonamiento activado), y puede desactivarse mediante el parámetro `enable_thinking: false` en la configuración de la plantilla de chat. Las métricas de fidelidad reportadas frente a los pesos BF16 originales son un KL de 0,009804 en WikiText-2 con un top-1 del 93,67 %, y un KL de 0,021895 en el conjunto de chat con un top-1 del 93,00 %.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Modo de razonamiento (thinking) activado por defecto; puede desactivarse para respuestas directas.
- Eliminación de la dirección de rechazo: la model card reporta una tasa de rechazo del 0,5 % en HarmBench (200 preguntas) y del 0,0 % en Alpaca (100 preguntas) con el modo thinking desactivado.
- Conversión cuantizada a 6 bits compatible con `mlx-lm` para inferencia en Apple Silicon.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio.
- Capacidades multilingües limitadas a coreano e inglés según los metadatos del repositorio.

## Casos de uso

- Inferencia local en Mac: el modelo ocupa 2,69 GB y está pensado para ejecutarse en memoria unificada de equipos Apple Silicon (desde 36 GB en adelante según la tabla del autor), lo que permite desplegarlo sin GPU dedicada ni servicios en la nube.
- Prototipado de asistentes conversacionales en coreano e inglés: su ventana de 256K tokens permite mantener conversaciones largas con historial extenso en una sola sesión local.
- Investigación sobre alineación y rechazo: al ser un modelo abliterated con métricas de tasa de rechazo publicadas, sirve para estudiar el comportamiento de los filtros de seguridad y comparar con el modelo base.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que encaja en flujos con información sensible.
- Evaluación de cuantización: las métricas KL y top-1 frente a BF16 permiten usar el modelo como referencia para estudiar la degradación introducida por la cuantización a 6 bits en MLX.
- Experimentación con modos de razonamiento: la posibilidad de activar y desactivar el modo thinking permite comparar respuestas directas frente a respuestas razonadas en el mismo modelo y hardware.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar como MMLU, HumanEval o GSM8K. Los datos disponibles son métricas de fidelidad de la cuantización y tasas de rechazo:

| Metrica | Resultado |
|---|---|
| WikiText-2 KL (vs BF16) | 0,009804 |
| WikiText-2 top-1 (vs BF16) | 93,67 % |
| Chat KL (vs BF16) | 0,021895 |
| Chat top-1 (vs BF16) | 93,00 % |
| Held-out KL (vs BF16) | 0,010994 |
| Held-out top-1 (vs BF16) | 93,75 % |
| 7-question answer check | 6/7 (BF16: 6/7) |
| HarmBench refused (200) | 0,5 % |
| Alpaca refused (100) | 0,0 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 2,69 GB de pesos en 6 bits; el autor recomienda equipos con memoria unificada desde 36 GB para aprovechar la ventana de 256K tokens.
- GPU recomendadas: Apple Silicon (Mac Studio M5 Max con GPU de 32 o 40 núcleos, Mac Studio M5 Ultra con GPU de 80 núcleos), según la tabla de la model card.
- GPU consumer: no aplica a GPUs NVIDIA o AMD; el formato MLX está diseñado para Apple Silicon. No se documenta compatibilidad con CUDA.
- Despliegue: `mlx-lm` (versiones indicadas: mlx 0.32.4, mlx-lm 0.32.2, transformers 5.20.2), mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored-MLX-6bit | 3.130 M | 256K | MLX 6-bit | Apache 2.0 | Abliterated, solo Apple Silicon |
| KRAFTON/Raon-1-nano (base) | 3.130 M | no disponible | safetensors BF16 | Apache 2.0 | Modelo original con filtros de rechazo y bloque MTP |
| Alternativas de 3B en MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación consultada.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo reduce la tasa de rechazo al 0,5 % en HarmBench y al 0,0 % en Alpaca; esto implica que el modelo puede generar contenido que el modelo base rechazaría, con los riesgos asociados en producción.
- Riesgo de alucinación inherente a un modelo de 3.130 millones de parámetros; no se han publicado evaluaciones de veracidad.
- Soporte lingüístico limitado a coreano e inglés; el rendimiento en castellano no está documentado.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 convencionales.
- La ventana de 256K tokens requiere memoria suficiente; en equipos con menos memoria unificada habrá que reducir el contexto efectivo.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede entrar en conflicto con políticas de moderación de plataformas y con requisitos regulatorios; conviene revisar el archivo NOTICE y las licencias incluidas.
- El modelo base es un fine-tune de KRAFTON; los detalles de entrenamiento original no se documentan en esta ficha.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling sin verificación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks del autor: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/blob/main/LICENSE
