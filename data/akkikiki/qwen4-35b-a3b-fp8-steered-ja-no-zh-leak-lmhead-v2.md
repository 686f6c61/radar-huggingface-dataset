# akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2

## Resumen

Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2 es una edición de pesos sin entrenamiento (training-free weight edit) del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario akkikiki. El objetivo concreto es corregir un defecto de comportamiento del modelo base: cuando responde en japonés, Qwen4-35B-A3B-FP8 tiende a colar caracteres chinos simplificados que no existen en el repertorio japonés JIS X 0213 (por ejemplo 说法, 现在的, 特别 o 关西), y según la model card hasta un 58% de las respuestas en japonés contienen algún fragmento de chino. La edición modifica únicamente la capa de salida (`lm_head`) para suprimir esas filtraciones sin reentrenar el modelo.

Se trata de la variante FP8 de la release v2 (existe una contrapartida BF16). Frente a v1, la v2 mejora la preservación del chino legítimo solicitado por el usuario (traducciones, citas, nombres, cadenas de código) manteniendo una supresión de filtraciones equivalente. El modelo se carga y ejecuta exactamente igual que el base, y conserva la licencia Apache 2.0.

La relevancia de esta ficha es doble: documenta una técnica de steering por edición de pesos aplicada a un modelo MoE de gran tamaño, y sirve como referencia para quienes despliegan Qwen4 en entornos japoneses donde la mezcla de scripts es un problema de calidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), pesos en FP8 |
| Parametros totales | 56.823.261.843 (≈56,8 mil millones, según safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3B activos, pero no se confirma en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos publicados); cuantizaciones adicionales no disponibles |
| Idiomas soportados | japonés (ja), chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un transformer con arquitectura de mezcla de expertos (MoE), según el tag `qwen4_moe` y la convención de nombres A3B (aproximadamente 3B de parámetros activos por token). Los pesos se distribuyen en FP8. El número real de parámetros almacenados en safetensors es de 56.823.261.843, superior al "35B" del nombre, lo que probablemente refleja el total de expertos más los componentes compartidos; la información disponible no desglosa esa cifra.

Esta variante no ha sido sometida a fine-tuning ni a RLHF/DPO adicional. La modificación consiste en una edición directa de los pesos de la capa de salida (`lm_head`) que penaliza la generación de caracteres chinos simplificados ausentes del repertorio JIS X 0213 cuando el modelo responde en japonés. La edición es training-free y no altera el resto de la red, de modo que el modelo se carga y ejecuta de forma idéntica al base. La model card indica que el cambio en la NLL sobre respuestas de referencia en inglés es de +0.000 respecto al modelo sin editar, es decir, no hay degradación medible en inglés.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con cierre del bloque think en el 91,5% de los casos y finalización dentro de 1.024 tokens en el 88,5% según la model card.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), por lo que admite entradas multimodales imagen-texto.
- Respuesta en japonés con supresión de filtraciones de caracteres chinos simplificados: 1,6% de respuestas con caracteres no JIS frente al 37,2% del base FP8.
- Respuesta en chino cuando se solicita: 97,5% en los primeros 40 prompts y 98,75% en los 80.
- Preservación del chino intencionado (traducciones, explicaciones de palabras, citas, nombres, cadenas de código): 73,1% de acierto, frente al 72,2% del base FP8.
- Capacidades multilingües limitadas a ja, zh y en según los metadatos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo de pensamiento sugiere cierta capacidad de razonamiento encadenado, pero no se detalla.

## Casos de uso

- Asistentes conversacionales en japonés: el modelo evita insertar caracteres chinos simplificados en respuestas japonesas, lo que reduce la sensación de texto corrupto en atención al cliente y chatbots de cara al público nipón.
- Traducción y localización ja-zh: mantiene el chino solicitado en traducciones (95,8% en traducción a simplificado, 91,7% a tradicional) mientras limpia las filtraciones en el lado japonés.
- Generación de documentación técnica en japonés: útil en entornos donde el texto se revisa por hablantes nativos y cualquier carácter no JIS se detecta como error.
- Procesamiento de imágenes con descripción en japonés: al ser un modelo image-text-to-text, puede describir imágenes o extraer información de ellas respondiendo en japonés sin contaminación de script.
- Evaluación comparativa de técnicas de steering: sirve como referencia para investigar edición de pesos frente a SFT, ya que la model card ofrece métricas de ambos enfoques.
- Sistemas de moderación y control de script: el contraste entre v1 y v2 permite estudiar cómo preservar el chino legítimo mientras se suprime el no deseado, útil para construir filtros post-generación.
- Investigación en modelos MoE de gran tamaño: el modelo permite estudiar el comportamiento de un MoE de ~56,8B parámetros almacenados con pesos FP8 en tareas multilingües.

## Benchmarks y rendimiento

Resultados de la model card (mismo harness: temperatura 0,8, top_p 0,95, 1.024 tokens nuevos, thinking effort low, semillas 7 y 8). Se comparan base FP8, v1 FP8 y v2 FP8.

| Métrica | Qwen4-35B-A3B-FP8 | v1 (FP8) | v2 (FP8) |
|---|---|---|---|
| Respuestas japonesas con caracteres chinos no JIS (↓) | 37,2% | 2,2% | 1,6% |
| Respuestas japonesas con algún chino, juez LLM (↓) | 57,8% | 25,4% | 27,3% |
| De estas, solo con caracteres compartidos (↓) | 21,1% | 23,8% | 25,7% |
| Precisión factual en 100 preguntas (↑) | 84,5% | 84,5% | 84,0% |
| Prompts en chino respondidos en chino, primeros 40 (↑) | 97,5% | 97,5% | 97,5% |
| Chino intencionado correcto (↑) | 72,2% | 66,7% | 73,1% |
| Cambio de NLL en inglés (↓) | — | +0.000 | +0.000 |
| Etiquetas think cerradas (↑) | 91,5% | 92,0% | 91,5% |
| Finalización en 1.024 tokens (↑) | 87,5% | 85,0% | 88,5% |
| Respuestas degeneradas (↓) | 0% | 0,5% | 0% |

Desglose del chino intencionado (v2 FP8): traducción a simplificado 95,8%, traducción a tradicional 91,7%, explicación de palabra china 75,0%, cita 50,0%, nombre 41,7%, cadenas de código 83,3%, mixto 50,0%.

## Requisitos de hardware

- VRAM estimada: con pesos FP8 y ~56,8 mil millones de parámetros almacenados, el peso ocupa del orden de 57 GB; se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para inferencia en FP8 sin cuantización adicional. El tamaño del repo es de 60,2 GB.
- GPU recomendadas: A100 80GB, H100 80GB, H200; no cabe en GPUs de consumo (RTX 4090 con 24 GB) sin cuantización adicional a 4 bits, que no se distribuye en este repo.
- Despliegue: compatible con transformers (librería declarada) y con endpoints compatibles (tag `endpoints_compatible`). Opciones como vLLM, TGI o llama.cpp no se confirman en la información disponible; llama.cpp requeriría una conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | ~56,8B almacenados | no disponible | Apache 2.0 | Filtra chino en respuestas japonesas (37,2% con caracteres no JIS) |
| akkikiki/...-steered-ja-no-zh-leak-lmhead-v1 (FP8) | ~56,8B | no disponible | Apache 2.0 | Suprime filtraciones (2,2%) pero degrada el chino intencionado (66,7%) |
| Baseline SFT-only (LoRA, FP8) | ~56,8B | no disponible | no disponible | Elimina casi toda la filtración (2,0%) a costa de romper el pensamiento (49,5% de think cerrados) y bajar la precisión factual al 39,5% |
| Este modelo (v2 FP8) | ~56,8B | no disponible | Apache 2.0 | 1,6% de filtraciones, 73,1% de chino intencionado correcto, sin cambio de NLL en inglés |

## Limitaciones y advertencias

- No elimina el chino escrito con caracteres compartidos entre japonés y chino (por ejemplo 的 usado como の, 之, 而, 也, 例如, 下列, 角色); solo suprime los caracteres simplificados no JIS.
- El 27,3% de las respuestas japonesas sigue conteniendo algún chino según el juez LLM, aunque en su mayoría son caracteres compartidos.
- La precisión factual en las 100 preguntas es del 84,0%, ligeramente inferior al 84,5% del base FP8; no hay garantía de mejora en otras tareas.
- La preservación de nombres chinos es baja (41,7%) y la de citas (50,0%), por lo que en contextos que exijan fidelidad literal de nombres o citas conviene revisión humana.
- El modelo solo declara soporte para ja, zh y en; el rendimiento en otros idiomas no está documentado.
- El modo de pensamiento puede no cerrar el bloque think dentro de 1.024 tokens en un 11,5% de los casos, lo que puede devolver respuestas vacías.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento originales pueden tener sus propias condiciones; conviene revisar la licencia de Qwen4-35B-A3B-FP8.
- Riesgo de alucinación no cuantificado en la información disponible; se aplican las advertencias habituales de los modelos generativos.
- El número de descargas (2) y de likes (0) indica que es una publicación muy reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Versión BF16 de esta release: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Versión v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- Versión v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- README en japonés: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2/blob/main/README_ja.md
