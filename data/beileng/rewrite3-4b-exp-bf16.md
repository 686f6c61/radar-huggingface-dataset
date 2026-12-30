# beileng/rewrite3-4b-exp-bf16

## Resumen

rewrite3-exp-4B es un modelo de lenguaje de 4B parámetros desarrollado por el usuario beileng, derivado de Qwen3.5-4B mediante LoRA SFT y posterior fusión de pesos, especializado en una tarea muy concreta: reescribir texto generado por IA (en concreto, novelas web) para que suene a escritura humana, preservando el significado original y eliminando los patrones estilísticos típicos de las máquinas. El modelo analiza cada frase de forma explícita mediante una cadena de pensamiento (CoT) entrenada, y después emite una nueva versión del texto.

La innovación principal respecto a la generación anterior (rewrite2) es el CoT nativo: el modelo puntúa mentalmente cada frase según su nivel de "artificialidad" (apoyándose en las puntuaciones del modelo jevnovel, que se inyectan en la entrada como etiquetas del tipo `【0.04】`) y decide cuánto debe modificar cada oración. Se entrenó con pares de textos humanos y textos degradados artificialmente con deepseek v4.1 flash 1017, junto con análisis generados con gemini 4 argon, y la reescritura resultante. Incluye además una cabeza MTP (multi-token prediction) entrenada para decodificación especulativa.

Se trata de una versión **experimental (exp)** cuya definición de tarea es la "reducción": el output siempre es más corto que el input (objetivo 0,4–1,0×, mediana ~0,7×), por lo que no pretende preservar la longitud. El repo contiene pesos en bf16 (3 shards: 2 para el backbone y 1 para la cabeza MTP), junto con instrucciones de uso y ejemplos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (LoRA SFT fusionado), con cabeza MTP adicional para speculative decoding |
| Parametros totales | 4B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no es MoE según la documentación) |
| Longitud de contexto | 32 768 tokens (configuración recomendada en vLLM) |
| Tipos de cuantizacion | No especificada en el repo; los pesos se publican en bf16 |
| Idiomas soportados | No disponible (no se indica explícitamente) |
| Licencia | No disponible en la ficha; la model card indica que los pesos siguen la licencia del base Qwen3.5 |
| Formato de pesos | safetensors (3 shards; ~9,3 GB en el repo, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y se afina mediante LoRA SFT, cuyos adaptadores se fusionan en los pesos base. Además se entrena por separado una cabeza MTP (multi-token prediction) de 230 MB que ya viene integrada en los pesos publicados y que permite speculative decoding con vLLM ≥ 0,28 (teacher-forced top-1 del 72,8 %, accept_proxy del 83,7 %). El CoT de análisis (por qué una frase suena artificial, qué tipo de patrón es y cómo se piensa modificar) forma parte del objetivo de entrenamiento, no es una instrucción añadida en inferencia.

El dataset de entrenamiento se construye a partir de 20 000 textos de novelas web humanas (dominios convencionales y marginales), a los que se aplican más de 100 tipos de patrones "AIGC" identificados manualmente para generar versiones degradadas con deepseek v4.1 flash 1017. Cada frase del texto degradado se puntúa con jovenovel3 27B (probabilidad de ser "totalmente arruinada"), y con gemini 4 argon se generan las cadenas de análisis (por qué es artificial, qué puntuación corresponde, cómo lo haría un humano). El entrenamiento resultante combina pares (degradado, humano), puntuaciones y cadenas de análisis CoT. La tarea se modela como reducción de longitud: el output debe estar entre 0,4 y 1,0 veces el input, con mediana en 0,7.

## Capacidades

- Reescritura de novelas web generadas por IA para reducir patrones de escritura artificial (frases, ritmo, tono, imágenes, transiciones, tendencia a explicar en exceso).
- Cadena de pensamiento (CoT) entrenada: antes de la salida, el modelo analiza cada frase y estima su nivel de artificialidad. Las etiquetas `think` delimitan la parte de análisis de la de salida.
- Consumo de puntuaciones jevnovel incrustadas por frase (`【0.04】`); si no hay puntuación se usa `【NA】`.
- Generación de texto en formato de prosa larga (apto para textos de varios miles de caracteres sin segmentación previa).
- Compatibilidad con `llama.cpp` (campo `reasoning_content` para el análisis) y con el backend propio bei-leng/rewrite.
- Integración con SillyTavern y exposición como API de reescritura a través del backend companion.
- No se documentan capacidades de visión, audio, tool calling, agentes ni matemáticas/código.

## Casos de uso

- **Limpieza de manuscritos AIGC en editoriales y plataformas**: el modelo toma un capítulo generado por IA con etiquetas jevnovel por frase y devuelve una versión más humana y más densa (objetivo 0,7×), reduciendo el trabajo de edición posterior del autor.
- **Integración en SillyTavern (autotavern)**: el backend bei-leng/rewrite permite conectar rewrite3-exp como modelo de reescritura en tiempo real del texto producido por un personaje de rol, mejorando el estilo sin reescribir manualmente.
- **API de reescritura para plataformas de publicación**: el backend companion expone un endpoint HTTP para reescribir capítulos completos en pipelines automáticos (preprocesado + rewrite3-exp + postprocesado de autor).
- **Evaluación de calidad estilística en I+D**: gracias al CoT emitido (separado por la etiqueta think), el equipo puede auditar el análisis frase a frase para comprender por qué el modelo decide reescribir, útil para depurar datasets de entrenamiento y prompts.
- **Procesado por lotes de catálogos heredados**: capítulos muy largos (varios miles de caracteres) se pueden procesar en una sola pasada gracias al contexto de 32 768 tokens y a la buena generalización de longitud que aporta el CoT; el requisito `max_tokens=6144` garantiza espacio para análisis + output.
- **Comparación de estilos en herramientas de autor**: el backend autotavern ya incluye 3 casos reales (`samples_autotavern.jsonl`) para demostrar el efecto antes/después en piezas de ficción interactiva.
- **Investigación sobre reducción de "AIGC" en texto narrativo**: los pesos y el `INSTRUCTION.txt` sirven como referencia para estudiar cómo combinar puntuaciones de un clasificador externo (jevnovel) con SFT + CoT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de la cabeza MTP:

| Métrica MTP | Valor |
|---|---|
| teacher-forced top-1 | 72,8 % |
| accept_proxy | 83,7 % |

## Requisitos de hardware

- **VRAM estimada (bf16)**: ~9,3 GB solo de pesos, más estados de KV y activaciones; cómodo en GPUs de 24 GB a 32 768 tokens de contexto.
- **VRAM estimada (cuantización baja, p. ej. GGUF 4-5 bits)**: no publicada; orientativamente ~3–4 GB de pesos, útil para GPUs consumer.
- **GPU recomendadas**: A100/H100 (inferencia bf16 con vLLM + MTP); también RTX 4090/5090 o similares de 24 GB para bf16 con contexto moderado.
- **GPU consumer**: cabe en tarjetas de 24 GB en bf16 y en tarjetas de 16 GB o inferiores si se cuantiza a GGUF (el autor referencia explícitamente "tarjetas de gama baja" para speculative decoding).
- **Opciones de despliegue**: `vllm serve` ≥ 0,28 con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`; `llama.cpp server` (expone el análisis en `reasoning_content`); backend bei-leng/rewrite; SillyTavern a través del backend companion.
- **Ajustes recomendados**: `temperature=0.9`, `top_p=0.95`, `repetition_penalty=1.05`, `max_tokens=6144`; `--max-model-len 32768`, `--gpu-memory-utilization 0.85`.
- **Latencia y throughput**: no disponibles. La cabeza MTP está pensada para acelerar en GPUs modestas, pero no se publican cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Notas |
|---|---|---|---|---|---|
| rewrite3-exp-4B (este) | 4B | 32 768 | Reescritura anti-AIGC con CoT | Hereda Qwen3.5 (no detallada aquí) | Versión experimental, "reducción" obligatoria 0,4–1,0× |
| rewrite2-4B (mismo autor) | 4B | No disponible | Reescritura anti-AIGC sin CoT | No disponible | Generalización de longitud peor; requiere trocear el texto |
| jevnovel3 27B (mismo ecosistema) | 27B | No disponible | Puntuación frase a frase de "artificialidad" | No disponible | Se usa como teacher y como marcador en la entrada, no como reescritor |
| jev-novel-3-0.8B-FP8 (mismo ecosistema) | 0,8B | No disponible | Puntuador ligero | No disponible | Recomendado para producir las etiquetas `【...】` en producción |

No se dispone de comparación con modelos de reescritura de terceros en la información proporcionada.

## Limitaciones y advertencias

- **Versión experimental (exp)**: no recibirá actualizaciones; el autor recomienda usar la versión formal de rewrite3 cuando se publique.
- **Salida siempre más corta**: la tarea define el output en 0,4–1,0× el input (mediana 0,7×); cualquier flujo que requiera mantener la longitud original no es compatible con esta versión.
- **Dependencia de puntuaciones externas**: sin puntuaciones jevnovel (todo `【NA】`), la reescritura es más conservadora; se recomienda acompañar con jev-novel-3-0.8B-FP8.
- **Prompt de sistema obligatorio**: cada versión de rewrite3 usa un system prompt distinto; usar uno incorrecto degrada la salida. El repositorio incluye `INSTRUCTION.txt`.
- **Riesgo de alucinación**: no cuantificado; como modelo de reescritura debe revisarse el contenido factual antes de publicar (la tarea permite reorganización del texto).
- **Riesgo de sobre-reducción**: la mediana en 0,7× puede eliminar matices legítimos si el texto original ya era humano; conviene aplicar el modelo por separado a pasajes AIGC.
- **Idiomas**: no se documenta explícitamente el reparto multilingüe; el caso de uso descrito es texto en chino, pero no hay una lista oficial de idiomas soportados.
- **Licencia**: hereda la de Qwen3.5; las condiciones concretas de uso comercial no se detallan en esta ficha y deben verificarse en el repositorio del modelo base.
- **Recuento de parámetros sin verificar**: el nombre indica 4B; no se ha comprobado el número exacto de pesos (el repo de 9,3 GB en bf16 es coherente con ~4B + cabeza MTP).
- **Tamaño de `max_tokens`**: recomendaciones como `max_tokens=6144`; valores menores pueden dejar la salida solo con la parte de análisis (`think`) y sin texto reescrito.

## Enlaces

- [Ficha en Hugging Face: beileng/rewrite3-4b-exp-bf16](https://huggingface.co/beileng/rewrite3-4b-exp-bf16)
- [Backend companion bei-leng/rewrite (GitHub)](https://github.com/bei-leng/rewrite)
- [rewrite2-4B GGUF (modelo anterior, mismo autor)](https://huggingface.co/beileng/rewrite2-4b-gguf)
- [jev-novel-3-0.8B-FP8 (puntuador ligero recomendado)](https://huggingface.co/beileng/jev-novel-3-0.8b-fp8)
- [Modelo base Qwen3.5-4B (referencia de arquitectura y licencia)](https://huggingface.co/Qwen/Qwen3.5-4B)
- [vLLM (documentación para speculative decoding con MTP)](https://docs.vllm.ai/)
