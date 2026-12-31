# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit

## Resumen

El modelo `hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit` es una versión cuantizada a 8 bits en formato MLX del modelo base `Qwen/Qwen4-35B-A3B`, perteneciente a la familia Qwen4 de Alibaba. Se trata de una variante "uncensored" y "abliterated", lo que indica que se han aplicado técnicas de modificación de pesos para eliminar o reducir los mecanismos de rechazo y las restricciones de seguridad del modelo original.

El modelo conserva la arquitectura Mixture-of-Experts (MoE) del Qwen4-35B-A3B, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura del identificador. La cuantización a 8 bits mediante MLX está orientada a la ejecución en hardware Apple Silicon, aprovechando el framework MLX de Apple para inferencia eficiente en chips M-series.

Es relevante para desarrolladores que trabajan en entornos Apple Silicon y necesitan un modelo de gran tamaño con comportamiento menos restrictivo, aunque debe tenerse en cuenta que el acceso está restringido (gated) y que la modificación "abliterated" puede degradar capacidades de razonamiento y aumentar el riesgo de generar contenido problemático.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según nombre del modelo base |
| Parámetros totales | 35B (indicado en el nombre; recuento sin verificar) |
| Parámetros activos | ~3B (indicado en el nombre; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `Qwen/Qwen4-35B-A3B`, que emplea un diseño Mixture-of-Experts con 35.000 millones de parámetros totales y activación de aproximadamente 3.000 millones por token. Esta configuración permite un rendimiento cercano a modelos densos de mayor tamaño con un coste de inferencia mucho menor, ya que solo se activan una fracción de los expertos en cada paso.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La versión publicada por hletrd es un fine-tune modificado mediante técnicas de "abliteration" y "uncensoring", que consisten en la ablación quirúrgica de direcciones en el espacio latente asociadas con el comportamiento de rechazo, seguida de ajustes para reforzar la obediencia a instrucciones sin filtros. La cuantización a 8 bits se realizó con el framework MLX de Apple.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tags conversational).
- Razonamiento y generación de código, como capacidades heredadas del modelo base Qwen4.
- Comportamiento "uncensored" y "abliterated": reduce los rechazos a instrucciones que el modelo original bloquearía.
- Ejecución optimizada en hardware Apple Silicon mediante MLX.
- Capacidades multilingües no detalladas en la información disponible.
- Soporte de tool calling y function calling no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso no confirmadas en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización a 8 bits permiten ejecutar un modelo de 35B en equipos con memoria unificada de 64 GB o superior, aprovechando la aceleración de los chips M-series.
- Investigación sobre seguridad y alineación: la variante abliterated sirve como objeto de estudio para analizar cómo la ablación de direcciones afecta al comportamiento del modelo en tareas sensibles.
- Generación creativa sin filtros restrictivos: escritura de ficción, guiones o contenido temático donde el modelo base aplicaría rechazos.
- Desarrollo de prototipos de conversación multi-turno en local: el pipeline text-generation y el tag conversational permiten integrar el modelo en aplicaciones de chat que se ejecutan íntegramente en el dispositivo.
- Evaluación comparativa de cuantizaciones: comparar el rendimiento del Qwen4-35B-A3B en 8 bits MLX frente a otras cuantizaciones o formatos (GGUF, etc.) para estudiar el impacto en calidad.
- Escenarios de red teaming y pruebas de robustez: el comportamiento agresivo y sin filtros facilita la elaboración de prompts adversarios y la evaluación de sistemas de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria: con 35B parámetros totales en 8 bits, se estiman aproximadamente 35-40 GB de memoria para los pesos; el repo ocupa 60,3 GB, lo que incluye ficheros adicionales y metadatos.
- Cabe en Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Max, M4 Max con 64-128 GB).
- No cabe en GPUs consumer de 24 GB (RTX 4090) en esta cuantización; requeriría cuantizaciones de 4 bits o inferiores.
- Opciones de despliegue: MLX (framework nativo de Apple), con posible conversión a otros formatos no confirmada. vLLM, llama.cpp y Ollama no soportan MLX de forma nativa.
- Latencia y throughput no disponibles en la información proporcionada.
- El modelo está en acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit | 35B (total), ~3B activos | no disponible | Apache 2.0 | Gated | MLX safetensors 8-bit |
| Qwen/Qwen4-35B-A3B (base) | 35B (total), ~3B activos | no disponible | Apache 2.0 | Público | safetensors |
| Otras cuantizaciones GGUF del Qwen4-35B-A3B | 35B (total), ~3B activos | no disponible | Apache 2.0 | variable | GGUF |

La diferencia principal frente al modelo base es la modificación abliterated/uncensored y la cuantización MLX-8bit, orientada a Apple Silicon. Frente a cuantizaciones GGUF, la versión MLX no es portable a GPUs NVIDIA o AMD sin conversión.

## Limitaciones y advertencias

- Modelo "abliterated": la eliminación de mecanismos de rechazo puede degradar el razonamiento en tareas complejas y aumentar la probabilidad de generar contenido dañino, ilegal o sesgado.
- Riesgo de alucinación presente, como en cualquier LLM; no se han publicado evaluaciones de fiabilidad.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento multilingüe.
- Longitud de contexto no disponible; no se recomienda asumir ventanas largas sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo "uncensored" puede implicar riesgos legales y de cumplimiento en producción según la jurisdicción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su distribución automática.
- Orientado exclusivamente a MLX/Apple Silicon; no es directamente compatible con vLLM, TGI, llama.cpp u Ollama sin conversión.
- Recuento de parámetros y tamaño efectivo de pesos sin verificar; el tamaño del repo (60,3 GB) sugiere que hay que planificar memoria en consecuencia.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Framework MLX: https://github.com/ml-explore/mlx
