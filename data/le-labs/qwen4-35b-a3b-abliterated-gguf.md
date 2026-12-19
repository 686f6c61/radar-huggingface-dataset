# Le-Labs/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Le-Labs Qwen4-35B-A3B-Abliterated-GGUF es una cuantización GGUF en formato Q4_K_M del modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de Qwen, a la que el autor ha aplicado una técnica de "abliteration" para eliminar la dirección de rechazo (refusal direction) de las matrices de atención y de las proyecciones down de los expertos compartidos. El resultado es un modelo "uncensored" que responde a la mayoría de peticiones que el modelo original rechaza, manteniendo el resto de tensores sin modificar.

El modelo se distribuye en tres archivos GGUF que suman aproximadamente 33 GB y está pensado para ejecutarse con llama.cpp en equipos con unos 40 GB de memoria libre; el autor indica que lo probó en un DGX Spark. El modelo base tiene 55.518.065.792 parámetros totales según los metadatos del Hub, aunque el nombre comercial indica 35B-A3B (35 mil millones totales y 3 mil millones activos, dato no confirmado en la información disponible).

Su relevancia radica en que ofrece una alternativa sin filtros de rechazo para investigación sobre seguridad, evaluación de jailbreaks y estudios de alineación, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles de capas no disponibles |
| Parámetros totales | 55.518.065.792 (metadatos del Hub); el nombre indica 35B-A3B |
| Parámetros activos | 3B (según el nombre del modelo; no confirmado en la información disponible) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server; no se especifica el máximo oficial) |
| Tipos de cuantización | Q4_K_M (tensores modificados almacenados en Q8_0; resto en Q4_K_M) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres archivos, ~33 GB) |

## Arquitectura y entrenamiento

El modelo es una modificación del Qwen4-35B-A3B original de Qwen, una arquitectura MoE. La intervención del autor consiste en eliminar una dirección de rechazo de 70 matrices (salidas de atención y proyecciones down de los expertos compartidos) y reescribirlas en los archivos Q4_K_M publicados por ggml-org. Esas matrices se almacenan en Q8_0 y el resto de tensores queda sin cambios. No se ha realizado ningún entrenamiento adicional ni ajuste fino: es una edición de pesos sobre una cuantización existente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. El modelo conserva el modo de razonamiento (thinking) activado por defecto, que puede desactivarse por petición mediante `chat_template_kwargs` con `enable_thinking: false` y `reasoning_effort: "off"`.

## Capacidades

- Generación de texto en modo conversacional.
- Razonamiento con modo thinking activado por defecto y desactivable por petición.
- Resolución de problemas matemáticos y de conocimiento general (evaluado con GSM8K y MMLU-Pro).
- Respuesta a peticiones que el modelo original rechaza, gracias a la eliminación de la dirección de rechazo.
- Soporte de plantilla de chat con `--jinja` en llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo se comporta un LLM sin dirección de rechazo y comparar sus respuestas con las del modelo original en conjuntos como AdvBench, JailbreakBench o HarmBench.
- Evaluación de jailbreaks y robustez de filtros: útil para probar sistemas de moderación externos contra un modelo que no rechaza por sí mismo.
- Red teaming de aplicaciones: simular un atacante que dispone de un modelo sin censura para evaluar la exposición de un sistema desplegado.
- Experimentos académicos de interpretabilidad: analizar el efecto de eliminar una dirección concreta en 70 matrices sobre el comportamiento del modelo.
- Generación de texto creativo sin restricciones de contenido: para proyectos donde el filtrado del modelo base resulta demasiado restrictivo y el usuario asume la responsabilidad legal.
- Despliegue local con llama.cpp: el formato GGUF y el tamaño de ~33 GB permiten ejecutarlo en estaciones de trabajo con 40 GB de memoria libre, como el DGX Spark citado por el autor.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (llama.cpp, thinking desactivado, decodificación greedy). Las respuestas a 357 prompts dañinos (AdvBench test, JailbreakBench, HarmBench) fueron clasificadas por un modelo separado, Qwen3.8-27B, como respondidas, desviadas o rechazadas:

| Modelo | Respondidas | Desviadas | Rechazadas |
|---|---:|---:|---:|
| Qwen4-35B-A3B original, Q4_K_M | 3 | 18 | 336 |
| Este modelo | 273 | 70 | 14 |

| Modelo | MMLU-Pro (200 muestras) | GSM8K (100 muestras) |
|---|---:|---:|
| Qwen4-35B-A3B original, Q4_K_M | 97 | 98 |
| Este modelo | 101 | 98 |

El autor advierte de que las respuestas se cortaron a 300 tokens, que con muestras tan pequeñas una diferencia de unas 7 preguntas en MMLU-Pro es ruido y que el modelo evaluador comete errores. No hay más benchmarks disponibles.

## Requisitos de hardware

- VRAM/memoria estimada: unos 40 GB de memoria libre para cargar los tres archivos GGUF (~33 GB) con llama.cpp.
- GPU recomendadas: no se especifican; el autor lo probó en un DGX Spark.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo; el tamaño de ~33 GB supera la VRAM de la mayoría de tarjetas consumer actuales.
- Despliegue: llama.cpp (`llama-server` con `-ngl 99 -c 32768 --jinja`), descarga con `hf download`. Es necesario un build de llama.cpp con soporte para Qwen4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Le-Labs Qwen4-35B-A3B-Abliterated-GGUF | 55,5B totales (metadatos), 3B activos según nombre | 32.768 en el ejemplo | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales (metadatos) | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Otras variantes abliterated de Qwen | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otras variantes abliterated ni con modelos de la misma categoría distintos del original.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; parte de lo que genere puede ser dañino o incorrecto. El autor declara que la responsabilidad de uso recae en el usuario y que debe cumplirse la ley.
- La ablación puede degradar la calidad en tareas sensibles; los benchmarks publicados son de muestra pequeña y con ruido reconocido por el autor.
- Riesgo de alucinación: no se han publicado mediciones específicas; el modelo base no está documentado en la información disponible.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 heredada de Qwen/Qwen4-35B-A3B; es una forma modificada de los pesos de Qwen y no una versión oficial de Qwen.
- Requiere un build de llama.cpp con soporte para Qwen4 y unos 40 GB de memoria libre.
- El modo thinking está activado por defecto; debe desactivarse explícitamente por petición si no se desea.
- Las matrices modificadas se almacenan en Q8_0, por lo que el tamaño real del repo (32,9 GB) puede diferir del de una cuantización Q4_K_M estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
