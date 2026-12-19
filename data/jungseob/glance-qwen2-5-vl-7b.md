# jungseob/GLANCE-Qwen2.5-VL-7B

## Resumen

GLANCE-Qwen2.5-VL-7B es una cabeza de borrador (draft head) de 1,23B parámetros diseñada para decodificación especulativa sin pérdida sobre el modelo objetivo congelado Qwen/Qwen2.5-VL-7B-Instruct. No es un modelo de lenguaje autónomo, sino un componente auxiliar que acelera la inferencia de un VLM de 7B prediciendo bloques de 16 posiciones en una sola pasada de borrador, que después verifica el modelo objetivo en una pasada. Lo desarrolla Jungseob Lee y colaboradores (Universidad de Corea, proyecto GLANCE) y se publica bajo licencia MIT.

La relevancia radica en que la decodificación especulativa en modelos visión-lenguaje suele tratar los tokens visuales como coste adicional; GLANCE demuestra que leer los estados ocultos fusionados de visión y lenguaje en las capas 1, 7, 13, 19 y 25 permite aceptar bloques más largos con una sola pasada de borrador en lugar de tres. Con temperatura 0 la salida es idéntica token a token a la del objetivo, por lo que la aceleración es exacta y auditable. El repositorio pesa 2,5 GB y los pesos están en safetensors en bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza de difusión por bloques de cinco capas (block-diffusion draft head, basada en DFlash) |
| Parámetros totales | 1.229.499.648 (1,23B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del objetivo Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantización | bf16 (pesos publicados); no se documentan otras |
| Idiomas soportados | No disponible |
| Licencia | MIT (el uso del modelo objetivo se rige por la licencia de Qwen2.5-VL) |
| Formato de pesos | safetensors (model.safetensors) + config.json + dflash.py |
| Modelo objetivo | Qwen/Qwen2.5-VL-7B-Instruct (congelado) |
| Tamaño de bloque | 16 posiciones |
| Capas objetivo leídas | 1, 7, 13, 19 y 25 |
| Presupuesto de árbol | 63 (budget-63) |
| Pipeline | image-text-to-text |
| Librería | transformers (custom_code, trust_remote_code) |

## Arquitectura y entrenamiento

La cabeza GLANCE es un modelo de difusión por bloques de cinco capas que consume los estados ocultos fusionados de visión y lenguaje del objetivo en las capas 1, 7, 13, 19 y 25. En una única pasada de borrador rellena un bloque de 16 posiciones; a partir de las marginales por posición construye un árbol de candidatos ancho (presupuesto 63) que el modelo objetivo verifica en una sola pasada. La clase de la cabeza es `DFlashDraftModel`, procedente del proyecto DFlash (MIT), y GLANCE cita ese trabajo en lugar de reclamarlo como propio.

El entrenamiento se realizó durante 7 épocas con el modelo objetivo congelado. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación destacable es el aprovechamiento de los estados visuales fusionados para predecir bloques más largos con menos pasadas de borrador, manteniendo la salida exacta del objetivo a temperatura 0.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa sin pérdida sobre Qwen2.5-VL-7B-Instruct.
- Borrador por bloques de 16 posiciones en una sola pasada, con árbol de candidatos de presupuesto 63.
- Verificación exacta: a temperatura 0 la salida coincide token a token con la del objetivo.
- Lectura de estados ocultos multimodal (visión y lenguaje fusionados) en cinco capas del objetivo.
- Integración con el pipeline image-text-to-text de transformers mediante `trust_remote_code`.
- No genera texto por sí misma: requiere el modelo objetivo para producir la salida final.
- No se documentan capacidades de tool calling, agentes ni multilingüismo propias de la cabeza.

## Casos de uso

- Servicio de preguntas y respuestas sobre documentos escaneados: la cabeza acelera la generación de respuestas sobre DocVQA e InfoVQA manteniendo la salida exacta del objetivo, lo que reduce latencia en producción sin cambiar el resultado.
- Análisis de gráficos y tablas en informes: con aceptación media de 4,72 tokens por pasada en ChartQA, se acelera la extracción de valores numéricos de gráficos en pipelines de business intelligence.
- Descripción automática de imágenes a gran escala: la aceptación de 4,00 tokens por pasada en captioning permite procesar lotes de imágenes con menor coste de decodificación.
- Atención al cliente multimodal: se acelera la respuesta a consultas con imagen adjunta (capturas, fotos de producto) manteniendo la coherencia del modelo objetivo.
- Evaluación y auditoría de modelos: al ser una decodificación exacta y auditable, sirve para comparar cabezas de borrador (por ejemplo, frente a ViSpec) en condiciones controladas.
- Despliegue en entornos con GPU limitada: al reducir el número de pasadas del objetivo de 7B, se disminuye el tiempo de generación sin necesidad de cuantizar el modelo objetivo.
- Investigación en decodificación especulativa multimodal: referencia reproducible para estudiar el impacto de leer estados visuales en capas intermedias.

## Benchmarks y rendimiento

Longitud de aceptación (tokens confirmados por pasada del objetivo) con árbol de presupuesto 63, frente a la cabeza ViSpec publicada sobre el mismo objetivo. Datos de la tabla principal del paper.

| Borrador (pasadas de borrador por ronda) | Parámetros | Caption | TextVQA | InfoVQA | DocVQA | ChartQA | Sin pérdida |
|---|---|---|---|---|---|---|---|
| ViSpec, cabeza publicada (3) | 0,35B | 3,34 | 3,26 | 3,21 | 3,04 | 3,59 | exacto, auditado |
| GLANCE (1) | 1,23B | 4,00 | 2,61 | 3,47 | 3,12 | 4,72 | exacto, auditado |

GLANCE acepta bloques más largos que la cabeza ViSpec publicada en cuatro de las cinco tareas con una sola pasada de borrador por ronda en lugar de tres. En TextVQA, ViSpec obtiene 3,26 frente a 2,61 de GLANCE.

## Requisitos de hardware

- VRAM estimada para la cabeza: aproximadamente 2,5 GB en bf16 (1,23B parámetros), además de la VRAM del modelo objetivo Qwen2.5-VL-7B-Instruct.
- VRAM del objetivo: alrededor de 15-16 GB en bf16, más memoria para las cachés KV y los tokens visuales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en producción con el objetivo en bf16; RTX 4090 (24 GB) puede alojar el objetivo en bf16 con margen ajustado, o en cuantización de 8/4 bits para mayor holgura.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con el objetivo cuantizado; la cabeza en bf16 ocupa unos 2,5 GB adicionales.
- Opciones de despliegue: el paquete `glance-vlm[decode]` desde el repositorio GitHub, con integración en transformers mediante `AutoModel.from_pretrained(..., trust_remote_code=True)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de latencia o throughput; el único dato de rendimiento es la longitud de aceptación de la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aceptación (Caption / ChartQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLANCE-Qwen2.5-VL-7B | 1,23B | No disponible (heredada del objetivo) | 4,00 / 4,72 | MIT | Hugging Face, GitHub |
| ViSpec (cabeza publicada) | 0,35B | No disponible | 3,34 / 3,59 | No disponible | Publicada |
| GLANCE-Qwen3-VL-8B | No disponible | No disponible | No disponible | MIT | Hugging Face (jungseob/GLANCE-Qwen3-VL-8B) |

La comparación directa con ViSpec es la única con datos de aceptación en la información disponible. GLANCE-Qwen3-VL-8B es la cabeza para el objetivo principal del paper (Qwen3-VL-8B-Instruct), pero no se publican sus cifras en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen2.5-VL-7B-Instruct como objetivo congelado; no genera texto por sí misma.
- La ganancia en TextVQA es inferior a la de ViSpec (2,61 frente a 3,26), por lo que la aceleración depende de la tarea.
- No se documentan sesgos conocidos ni tasas de alucinación propias; la salida exacta a temperatura 0 hereda las del modelo objetivo.
- El uso comercial del objetivo Qwen2.5-VL-7B-Instruct se rige por la licencia de Qwen2.5-VL, no por la MIT de la cabeza.
- Requiere `trust_remote_code=True` y ejecución de código del repositorio (`dflash.py`), lo que implica revisar el código antes de desplegar en producción.
- No se documentan idiomas soportados ni longitud de contexto específica; dependen del objetivo.
- No hay integraciones documentadas con servidores de inferencia estándar (vLLM, TGI, llama.cpp), lo que limita su despliegue fuera del paquete `glance-vlm`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/jungseob/GLANCE-Qwen2.5-VL-7B
- Paper: https://arxiv.org/abs/2609.00355
- Paper DFlash: https://arxiv.org/2602.06036
- Código: https://github.com/js-lee-AI/GLANCE
- Página del proyecto: https://js-lee-ai.github.io/GLANCE/
- Cabeza para Qwen3-VL-8B: https://huggingface.co/jungseob/GLANCE-Qwen3-VL-8B
- Proyecto DFlash: https://z-lab.ai/projects/dflash/
- Modelo objetivo: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
