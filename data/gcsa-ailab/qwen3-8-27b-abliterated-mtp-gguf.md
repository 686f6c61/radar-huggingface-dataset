# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF es una derivación comunitaria no oficial del modelo Qwen/Qwen3.8-27B, publicada por GCSA-AiLab. Se trata de un modelo multimodal denso (pipeline image-text-to-text) con 26.895.998.464 parámetros, distribuido en formato GGUF para su uso con llama.cpp y compatible con decodificación especulativa mediante MTP (multi-token prediction). El repositorio es una colección de múltiples precisiones cuantizadas (Q4_K_M, Q4_K_S, Q6_K y Q8_0), con un tamaño total de 91,0 GB.

La relevancia de esta ficha radica en dos aspectos: por un lado, ofrece una versión cuantizada de un modelo de 27B con capacidades de visión e idiomas múltiples, ejecutable en hardware de consumo; por otro, incorpora una modificación experimental del comportamiento de rechazo ("abliterated") que altera los mecanismos de seguridad del modelo original. Esto lo hace interesante para investigación sobre alineación y refusal, pero exige validación explícita antes de cualquier uso en producción.

El modelo se publica bajo licencia Apache-2.0, heredada del modelo base, y cuenta con 2.418 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), con MTP opcional para decodificación especulativa |
| Parámetros totales | 26.895.998.464 (≈26,9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (15,897 GiB), Q4_K_S (14,985 GiB), Q6_K (21,142 GiB), Q8_0 (27,218 GiB) |
| Idiomas soportados | Multilingüe (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una derivación del Qwen/Qwen3.8-27B, un transformer denso multimodal que acepta entradas de imagen y texto y genera texto. La variante publicada por GCSA-AiLab añade soporte para MTP (multi-token prediction), una técnica de decodificación especulativa que permite predecir varios tokens por paso y acelerar la inferencia en llama.cpp. El modelo base tiene 26,9B de parámetros, lo que lo sitúa en la categoría de modelos de tamaño medio-grande aptos para cuantización agresiva.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La modificación "abliterated" (término asociado a la técnica de abliteration, que elimina o atenúa direcciones de activación responsables del comportamiento de rechazo) es un cambio experimental aplicado sobre el modelo base; la model card advierte explícitamente que estas modificaciones "pueden alterar las salvaguardas" y que deben validarse los resultados y las medidas de seguridad antes de su uso. No se documenta la metodología exacta de la abliteración ni el impacto cuantificado sobre el rendimiento.

## Capacidades

- Generación de texto conversacional y razonamiento multilingüe.
- Comprensión de imágenes (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y diálogo sobre imágenes.
- Decodificación especulativa mediante MTP para acelerar la generación en llama.cpp.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de cuantización en múltiples precisiones para ajustar calidad y huella de memoria.
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en local: el modelo puede procesar imágenes y mantener conversaciones multi-turno sobre ellas, ejecutándose en una GPU de consumo con cuantización Q4_K_M (15,9 GiB), lo que permite desplegar un asistente multimodal sin depender de APIs externas.
- Investigación sobre alineación y refusal: la modificación abliterated lo convierte en un objeto de estudio para analizar cómo se comporta un modelo cuando se atenúan las direcciones de rechazo, comparando sus respuestas con las del Qwen3.8-27B original.
- Prototipado de aplicaciones de visión por computador con texto: clasificación y descripción de imágenes en pipelines de investigación, aprovechando el formato GGUF para integrarse en flujos con llama.cpp.
- Generación de texto multilingüe en entornos sin conexión: el soporte multilingüe y la disponibilidad en GGUF permiten desplegar el modelo en estaciones de trabajo aisladas para tareas de redacción y traducción.
- Aceleración de inferencia con decodificación especulativa: el soporte MTP permite reducir la latencia en aplicaciones interactivas donde el tiempo de respuesta es crítico, siempre que se valide la calidad de la salida frente a la decodificación estándar.
- Evaluación comparativa de cuantizaciones: la colección de cuatro precisiones (Q4_K_S a Q8_0) permite medir el compromiso entre calidad y memoria en un mismo modelo, útil para calibrar despliegues en producción.
- Base para fine-tuning comunitario: al estar bajo Apache-2.0 y en formato GGUF, sirve como punto de partida para experimentos de ajuste o destilación en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GiB con Q4_K_M (15,897 GiB de pesos), 15 GiB con Q4_K_S, 21 GiB con Q6_K y 27 GiB con Q8_0, más overhead de contexto y activaciones.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo de gama alta con 24 GB o más (RTX 4090, RTX 3090) para Q4_K_M y Q4_K_S; Q6_K y Q8_0 requieren 24-32 GB.
- Cabe en GPU de consumo: sí, con Q4_K_S y Q4_K_M en tarjetas de 16-24 GB; Q8_0 queda al límite en 24 GB y puede requerir offload a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible. El soporte MTP está orientado a mejorar el throughput mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-GGUF | 26,9B | No disponible | Apache-2.0 | GGUF | Derivación comunitaria con abliteration y MTP |
| Qwen/Qwen3.8-27B (base) | 26,9B | No disponible | Apache-2.0 | Safetensors (presumible) | Modelo original, sin modificación de refusal |
| Alternativas de 27B multimodales | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación más directa es con el modelo base Qwen/Qwen3.8-27B: misma arquitectura y tamaño, pero sin la modificación abliterated ni el empaquetado GGUF con MTP. No se dispone de datos de benchmarks que permitan comparar el rendimiento entre ambos.

## Limitaciones y advertencias

- La modificación abliterated altera el comportamiento de rechazo del modelo; la model card advierte que puede cambiar las salvaguardas y que deben validarse los resultados y las medidas de seguridad antes del uso.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el riesgo habitual de los modelos generativos de 27B.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Idiomas soportados: la model card indica "multilingual" sin enumerar los idiomas concretos ni su nivel de calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la modificación de refusal puede entrar en conflicto con políticas de seguridad de organizaciones; se recomienda revisar los términos upstream del modelo base.
- Al ser una derivación comunitaria no oficial, no cuenta con el respaldo ni las garantías de Qwen; la reproducibilidad de la abliteration no está documentada.
- El repositorio completo ocupa 91,0 GB; descargar la colección entera implica obtener todas las precisiones, por lo que conviene seleccionar un único subrepositorio de precisión.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no deben asumirse en producción sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Guía en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF/blob/main/docs/en.md
- Guía en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF/blob/main/docs/zh-CN.md
- Detalles técnicos (inglés): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF/blob/main/docs/technical-en.md
- Subrepositorio Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Subrepositorio Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Subrepositorio Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Subrepositorio Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
