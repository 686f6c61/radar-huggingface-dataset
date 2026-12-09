# dunno-mrgrt/MamayLM-4B-grade5-math-uk-merged

## Resumen

MamayLM-4B-grade5-math-uk-merged es un ajuste fino mediante LoRA del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario dunno-mrgrt en el contexto del curso UCU AI 2026 (Homework 4). El modelo está especializado en la resolución de problemas de matemáticas de quinto de primaria en ucraniano, con razonamiento paso a paso y una respuesta final en el formato canónico `Відповідь: <número>`. Se trata de un modelo derivado de la familia Gemma 3 de Google, con 4.300.079.472 parámetros totales y un repositorio de 8,6 GB en formato safetensors.

El problema que aborda es la mejora de la precisión en un dominio muy concreto: problemas verbales de matemáticas de nivel escolar en ucraniano. La relevancia es limitada y académica, ya que se trata de un ejercicio de curso con cero descargas y cero likes en el momento de la consulta, y no de un lanzamiento de producción. No obstante, resulta interesante como ejemplo de destilación de un profesor (Qwen3-4B) sobre un alumno (MamayLM-Gemma-3-4B) con filtrado por rejection sampling.

La arquitectura subyacente es la del modelo base Gemma 3 4B (transformer decoder-only), sobre el que se aplica un adaptador LoRA fusionado. El contexto y los idiomas soportados heredan las capacidades del modelo base, aunque el ajuste se ha realizado exclusivamente en ucraniano y para una tarea matemática concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), con adaptador LoRA fusionado |
| Parámetros totales | 4.300.079.472 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantización | QLoRA 4-bit durante el entrenamiento; pesos publicados en safetensors (fp16/BF16 presumiblemente) |
| Idiomas soportados | Ucraniano (uk); el modelo base soporta multilingüe, pero el ajuste es específico de ucraniano |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (repo de 8,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un ajuste instruction-tuned del Gemma 3 4B. Sobre él se aplica un LoRA con r=16, alpha=16, dropout 0, sobre todas las proyecciones de atención y MLP del modelo de lenguaje, manteniendo congelado el vision tower. El entrenamiento se realizó con Unsloth + TRL SFT en una GPU Kaggle T4, con QLoRA (base en 4-bit), 2 épocas, learning rate 0,0002, schedule lineal, warmup 10, AdamW 8-bit, batch efectivo 16 y longitud máxima 1024. La pérdida se calcula solo sobre la respuesta del asistente (prompt enmascarado).

Los datos de entrenamiento proceden del split de train del dataset del curso (Kmit Math 5, solo texto), excluyendo un split fijo de validación de 306 problemas. Las soluciones fueron generadas por destilación del modelo Qwen/Qwen3-4B en modo no-thinking, con 4 muestras por problema (T=0,7, top_p=0,8, top_k=20). Se aplicó rejection sampling: solo se conservaron soluciones cuyo resultado final coincidía con la respuesta de referencia, no truncadas, en ucraniano, sin caracteres CJK, con la línea final reescrita al formato canónico y como máximo 2 soluciones distintas por problema (prefiriendo las más cortas y sin LaTeX). Para los problemas sin muestra correcta se hizo una pasada de rescate usando las pistas y pasos intermedios del dataset (nunca la respuesta). El conjunto final consta de 2178 ejemplos provenientes de 1215 problemas. La precisión greedy del profesor en el split de validación fue de 0,9477.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso en ucraniano.
- Resolución de problemas verbales de matemáticas de quinto de primaria (aritmética, decimales, fracciones, redondeo).
- Formato de salida controlado: termina con `Відповідь: <número>` en formato entero, decimal con punto o fracción irreducible a/b.
- Capacidades multilingües heredadas del modelo base Gemma 3 (no evaluadas tras el ajuste).
- Capacidades de visión heredadas del modelo base, aunque el vision tower quedó congelado durante el ajuste y no se entrenó para esta tarea.
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni multi-step reasoning más allá del chain-of-thought matemático.
- No se documenta modo thinking explícito ni etiquetas think en la model card.

## Casos de uso

- Evaluación académica de técnicas de destilación: el modelo sirve como caso de estudio de destilación de Qwen3-4B sobre Gemma 3 4B con rejection sampling, útil en cursos y trabajos de investigación sobre ajuste fino eficiente.
- Tutor de matemáticas de primaria en ucraniano: puede integrarse en una aplicación educativa que reciba el enunciado y devuelva la solución paso a paso con la respuesta final en formato parseable.
- Generación de datasets sintéticos de matemáticas en ucraniano: el modelo puede producir soluciones paso a paso que, tras validación, alimenten otros pipelines de entrenamiento.
- Benchmarking de modelos pequeños en razonamiento matemático multilingüe: sirve como referencia de precisión en un dominio acotado (0,9673 en validación) para comparar con otros ajustes.
- Prototipado de asistentes educativos de bajo coste: al ser un modelo de 4B, puede desplegarse en hardware modesto para demos y pruebas de concepto.
- Investigación sobre formatos de salida estructurada: el formato `Відповідь: <número>` es un ejemplo de condicionamiento de la salida final para facilitar la evaluación automática por exact match.
- Fine-tuning posterior en otros dominios escolares: el adaptador fusionado puede servir como punto de partida para ajustes en otras asignaturas o niveles, aunque requeriría validación adicional.

## Benchmarks y rendimiento

La model card reporta precisión en un split de validación de 306 problemas (exact match tras normalización):

| Modelo | Decodificación | Precisión |
|---|---|---|
| MamayLM base | greedy CoT | 0,8758 |
| MamayLM base | self-consistency con 8 muestras | 0,9510 |
| Este modelo | greedy CoT (Unsloth, fp16, T4) | 0,9673 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,6 GB en fp16 (tamaño del repo); en cuantización 4-bit podría reducirse a unos 2,5-3 GB, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3090/4090, A100, H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: Unsloth, TRL, transformers, llama.cpp (si se generan GGUF), vLLM y TGI (compatibles con Gemma 3, aunque no verificados para este ajuste concreto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en validación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MamayLM-4B-grade5-math-uk-merged) | 4,3B | No disponible | 0,9673 (greedy CoT) | gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4,3B | No disponible | 0,8758 (greedy CoT) | gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor) | 4B | No disponible | 0,9477 (greedy, validación) | Apache 2.0 (según modelo) | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero hereda los sesgos del modelo base Gemma 3 y del profesor Qwen3-4B.
- Riesgo de alucinación: presente, especialmente en problemas fuera del dominio de quinto de primaria o con enunciados ambiguos.
- Limitaciones de contexto o idioma: el ajuste es específico de ucraniano y de matemáticas de quinto de primaria; el rendimiento en otros idiomas o niveles no está evaluado.
- Restricciones de licencia: licencia gemma, sujeta a los Gemma Terms of Use, que imponen restricciones de uso comercial y requieren el cumplimiento de la política de uso aceptable.
- Caveat para producción: el modelo tiene cero descargas y cero likes, fue creado en diciembre de 2026 como ejercicio de curso y no ha pasado por una validación independiente; no se recomienda su uso en producción sin una evaluación exhaustiva.
- El formato de salida `Відповідь: <número>` es frágil y puede romperse con prompts fuera de distribución.
- El vision tower está congelado y no se entrenó; las capacidades de visión no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/dunno-mrgrt/MamayLM-4B-grade5-math-uk-merged
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor (Qwen3-4B): https://huggingface.co/Qwen/Qwen3-4B
- Gemma 3 (familia base): https://huggingface.co/google/gemma-3-4b-it
- Unsloth: https://github.com/unslothai/unsloth
- TRL SFT: https://huggingface.co/docs/trl/sft_trainer
