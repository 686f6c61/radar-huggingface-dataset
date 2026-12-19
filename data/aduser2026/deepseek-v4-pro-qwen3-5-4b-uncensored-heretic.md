# aduser2026/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic es una variante "descensurada" (decensored) del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, un fine-tune de razonamiento de Qwen3.5-4B destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo "Max Effect". El autor de esta variante, aduser2026, aplica la herramienta Heretic v2.0.0 para eliminar los comportamientos de rechazo del modelo original mediante una técnica de ablación de rango arbitrario (ARA, Arbitrary-Rank Ablation) sobre las capas 16 a 32.

El modelo base pertenece a la clase de 4.000 millones de parámetros y se entrenó con una mezcla de aproximadamente 250.000 muestras centradas en matemáticas y STEM, siguiendo el mismo pipeline que la versión de 9B. La variante heretic reduce los rechazos de 99/100 a 5/100 con una divergencia KL de 0,0378 respecto al original, lo que la hace relevante para casos donde se necesita un asistente sin filtros de contenido y con un coste de despliegue reducido.

La ficha se publica bajo licencia Apache 2.0, con soporte declarado para seis idiomas (inglés, chino, coreano, japonés, español y ruso) y pipeline de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 4B (según el nombre del modelo y la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; se menciona evaluación con MTP-Q8) |
| Idiomas soportados | Inglés, chino, coreano, japonés, español, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.5-4B orientado a razonamiento, destilado a partir de respuestas de DeepSeek-V4-Pro en modo Max Effect. El entrenamiento emplea una mezcla de aproximadamente 250.000 muestras de matemáticas y STEM, con el mismo pipeline que la versión de 9B. La model card menciona técnicas de SFT, destilación y MTP (multi-token prediction), aunque no se detallan hiperparámetros, número total de tokens de entrenamiento ni composición exacta del dataset.

La variante heretic aplica Arbitrary-Rank Ablation (ARA) con los siguientes parámetros: `start_layer_index=16`, `end_layer_index=32`, `preserve_good_behavior_weight=0.9854`, `steer_bad_behavior_weight=0.0002`, `overcorrect_relative_weight=0.6587` y `neighbor_count=10`. Esta intervención modifica los pesos de las capas 16 a 32 para suprimir el comportamiento de rechazo manteniendo la utilidad general, medida mediante divergencia KL de 0,0378 frente al modelo original.

## Capacidades

- Generación de texto y razonamiento multi-paso con etiquetas think (modo de razonamiento explícito).
- Razonamiento matemático y resolución de problemas STEM, entrenado específicamente sobre unos 250.000 ejemplos de este dominio.
- Generación de código y asistencia técnica, heredada de Qwen3.5-4B.
- Capacidad multimodal de entrada image-text-to-text según los tags del repositorio (no confirmada en la model card).
- Soporte multilingüe en inglés, chino, coreano, japonés, español y ruso.
- Comportamiento descensurado: reduce los rechazos de 99/100 a 5/100 respecto al original.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Tutoría de matemáticas y STEM: el modelo puede descomponer problemas en pasos explícitos gracias a su entrenamiento con unas 250.000 muestras de matemáticas y ciencias, y su modo de razonamiento con etiquetas think permite mostrar el proceso de resolución.
- Generación de código asistida en entornos de desarrollo: al estar basado en Qwen3.5-4B, puede integrarse en IDE o pipelines de revisión de código, con la ventaja de un tamaño de 4B que reduce el coste de inferencia.
- Investigación sobre alineación y seguridad: la variante heretic es útil como caso de estudio para medir el efecto de la ablación ARA sobre la tasa de rechazos y la divergencia KL respecto al modelo original.
- Despliegue en hardware de consumo: con 4B parámetros y licencia Apache 2.0, es viable en GPU de gama media o consumer para prototipos y aplicaciones locales.
- Asistentes conversacionales sin filtros de contenido: para casos donde el filtrado del modelo base resulta demasiado restrictivo (por ejemplo, investigación creativa o generación de contenido sensible en entornos controlados).
- Evaluación comparativa de técnicas de decensoring: permite reproducir y contrastar los parámetros ARA publicados frente a otras variantes como la versión de 9B del mismo autor.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (Refusals) | 5/100 | 99/100 |
| Divergencia KL | 0,0378 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo (9,3 GB) sugiere pesos en precisión alta, pero no se confirma el tipo de cuantización.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU consumer: no confirmada; por el tamaño de 4B sería plausible en GPUs de gama media, pero no hay datos verificados.
- Opciones de despliegue: la model card menciona text-generation-inference y transformers; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | 4B | No disponible | Rechazos 5/100, KL 0,0378 | Apache 2.0 | Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (original) | 4B | No disponible | Rechazos 99/100 | Apache 2.0 | Hugging Face |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| xtools-at/Qwen3.5-4B-DeepThought-STEM | 4B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El proceso de decensoring (ARA) elimina filtros de seguridad: el modelo puede generar contenido sensible o inapropiado sin rechazo, lo que supone un riesgo en producción.
- Riesgo de alucinación heredado de un modelo de 4B destilado; no hay benchmarks que cuantifiquen la fiabilidad en dominios fuera de matemáticas y STEM.
- La longitud de contexto no está documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- La evaluación se limita a tasa de rechazos y divergencia KL; no hay datos de rendimiento en tareas estándar (razonamiento, código, matemáticas) que permitan comparar objetivamente con el original.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo descensurado.
- El modelo tiene 0 descargas y 0 likes en el momento del registro, sin evidencia de validación por parte de la comunidad.
- La model card original está parcialmente truncada en la información proporcionada, por lo que faltan detalles sobre entrenamiento y evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/aduser2026/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Versión 9B: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Fine-tune STEM DeepThought: https://huggingface.co/xtools-at/Qwen3.5-4B-DeepThought-STEM
- Heretic: https://heretic-project.org
