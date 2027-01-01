# hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por el usuario hletrd en Hugging Face. Se trata de un modelo de generación de texto de 4.000 millones de parámetros, orientado a razonamiento con modo "thinking" (etiquetas think), que ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo y moderación del modelo original, dando lugar a una variante "uncensored".

La relevancia de esta ficha radica en que combina tres características poco habituales: cuantización 4-bit optimizada para Apple Silicon mediante el framework MLX, un modo de razonamiento explícito heredado de la familia Qwen3, y una eliminación deliberada de las salvaguardas de contenido. El repositorio ocupa 2,3 GB y su acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de la descarga.

El modelo base, Qwen3-4B-Thinking-2507, pertenece a la familia Qwen3 y está asociado al paper arxiv:2505.09388. Los idiomas declarados en la model card son inglés, chino y coreano. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, modo thinking) |
| Parametros totales | 4B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-4B-Thinking-2507, un transformer denso de 4.000 millones de parámetros de la familia Qwen3. El sufijo "Thinking" indica que el modelo base está entrenado para generar cadenas de razonamiento explícitas antes de la respuesta final, mediante etiquetas think. El sufijo "2507" corresponde a la versión de julio de 2025 del modelo base.

Sobre esa base, el autor hletrd ha aplicado dos transformaciones. Primero, un proceso de abliteration que elimina las direcciones de activación asociadas al rechazo de peticiones, produciendo la variante "Uncensored". Segundo, una cuantización a 4 bits en el formato de MLX, el framework de Apple para ejecución de modelos en chips Apple Silicon (series M). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base más allá de lo que documenta la model card original de Qwen3-4B-Thinking-2507.

## Capacidades

- Generación de texto en inglés, chino y coreano.
- Razonamiento multi-paso con modo thinking explícito (etiquetas think).
- Generación de código y resolución de problemas matemáticos, heredadas del modelo base Qwen3.
- Conversación multi-turno (pipeline declarado: text-generation, conversational).
- Al no estar documentado en la información disponible, no se confirma soporte de tool calling, function calling, agentes, visión ni audio.
- Comportamiento sin moderación de contenido como consecuencia del proceso de abliteration.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento de un modelo de razonamiento tras eliminar las direcciones de rechazo, comparando respuestas con el Qwen3-4B-Thinking-2507 original.
- Evaluación de cuantización 4-bit en Apple Silicon: sirve para medir la degradación de calidad del razonamiento al pasar de precisión completa a 4 bits en MLX, ejecutando el modelo localmente en un Mac con chip M.
- Generación de texto creativo sin filtros: escritura de ficción o guiones donde el autor necesita respuestas sin rechazos temáticos, ejecutando el modelo en local sin enviar prompts a servicios externos.
- Prototipado de asistentes conversacionales en local: el formato MLX y el tamaño de 2,3 GB permiten iterar rápidamente en un portátil Apple sin depender de la nube.
- Análisis de contenido sensible en entornos controlados: clasificación o resumen de textos que otros modelos rechazarían por política de contenido, en un contexto de investigación con datos propios.
- Docencia y demostraciones: ilustrar en un aula el funcionamiento del modo thinking y el efecto de la cuantización, con un modelo que cabe en memoria unificada de un equipo de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de métricas propias de esta variante cuantizada ni de comparaciones con el modelo base en la model card consultada.

## Requisitos de hardware

- El repositorio ocupa 2,3 GB, lo que da una cota superior del espacio en disco necesario; la VRAM o memoria unificada requerida para inferencia es algo mayor por los buffers de contexto y el runtime de MLX.
- Diseñado para ejecutarse con MLX en Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPUs NVIDIA en su formato actual.
- Cabe en equipos de consumo con memoria unificada de 8 GB o superior, aunque no se especifica el mínimo exacto.
- Opciones de despliegue: el runtime de MLX (mlx-lm) es la vía natural; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit | 4B | No disponible | MLX 4-bit | Apache 2.0 | Variante abliterated, acceso gated |
| Qwen/Qwen3-4B-Thinking-2507 | 4B | No disponible | safetensors | Apache 2.0 | Modelo base oficial, con moderación |
| Otras variantes abliterated de Qwen3-4B | 4B | No disponible | GGUF/safetensors | Apache 2.0 | No verificadas en esta búsqueda |

La comparación directa con el modelo base es la más relevante: misma arquitectura y tamaño, pero distinto comportamiento de rechazo y distinto formato de pesos. No se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sesgado sin advertencia; no es apto para producción orientada al público sin filtros externos.
- Riesgo de alucinación inherente a los modelos de 4B, agravado por la cuantización 4-bit.
- Idiomas limitados a inglés, chino y coreano; el español no está declarado como soportado.
- Longitud de contexto no documentada en la información disponible.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- La licencia Apache 2.0 permite uso comercial del código y los pesos, pero el comportamiento derivado de la abliteration puede incumplir políticas de uso aceptable de plataformas o marcos regulatorios.
- El autor es un usuario individual (hletrd), no el equipo oficial de Qwen; no hay garantía de mantenimiento ni de reproducibilidad del proceso de abliteration.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
