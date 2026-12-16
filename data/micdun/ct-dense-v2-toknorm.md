# micdun/ct-dense-v2-toknorm

## Resumen

ct-dense-v2-toknorm es un ajuste fino denso (todos los pesos entrenables) del modelo multimodal Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. El modelo está especializado en la generación de informes y hallazgos a partir de imágenes de tomografía computarizada (CT), tratando volúmenes axiales como vídeos de slabs consecutivos. Se entrenó sobre una mezcla de tres conjuntos de datos de CT (Merlin abdominal, RadGenome-ChestCT y MultiCaRe) que suman 78.136 filas y aproximadamente 290 millones de tokens.

La relevancia de este modelo radica en su enfoque de entrenamiento: a diferencia de su predecesor ct-dense-v1, la función de pérdida se normaliza por el total de tokens supervisados de cada paso completo del optimizador, de modo que las respuestas largas (informes) ponderan en proporción a su longitud en lugar de dar el mismo peso a cada fila. Esto lo hace interesante para experimentos de generación de informes radiológicos con modelos de 3B parámetros, aunque se trata de un modelo de investigación sin evaluación held-out publicada y explícitamente no apto para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL, vision-language) |
| Parametros totales | 3.754.622.976 (aproximadamente 3,75B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 7,5 GB |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL-3B-Instruct, un transformer multimodal capaz de procesar texto e imágenes, y se carga con `transformers` mediante la clase `Qwen2_5_VLForConditionalGeneration`. El ajuste fino fue denso, con todos los pesos entrenables, durante 1 época con AdamW, learning rate 2e-5, 10% de warmup, semilla 42, gradient checkpointing y batch efectivo de 192 (1 por GPU × 48 pasos de acumulación × 4 GPUs), lo que resultó en 407 pasos de optimizador.

Los datos de entrenamiento combinan tres conjuntos de CT: Merlin (32.349 filas, CT abdominal, 64 slabs axiales a 336 px como vídeo a 1 fps, tareas de hallazgos e informe), RadGenome-ChestCT (24.128 filas, volúmenes CT-RATE, mismo formato de vídeo, tareas multiturno de presencia de hallazgos, anomalía, localización, región, trastornos, tamaño e informe) y MultiCaRe (21.659 filas, figuras de CT con 1-16 imágenes, tareas de caption y hallazgos). Los splits de validación no se utilizaron. La innovación técnica principal es la normalización de la pérdida por los tokens supervisados de todo el paso de optimizador (los 48 micro-batches en las 4 GPUs), de forma que las respuestas largas ponderan según su longitud; se usó entropía cruzada lineal fusionada de Liger y pesos maestros en float32 con autocast bf16, convertidos a bf16 al guardar. La pérdida de entrenamiento final fue de aproximadamente 0,84 (0,98 de media en la época), sin evaluación held-out ejecutada.

## Capacidades

- Generación de texto e informes radiológicos a partir de imágenes y vídeos de CT.
- Procesamiento de secuencias de imágenes (1-16 imágenes) y de vídeos de slabs axiales (64 slabs a 336 px, 1 fps).
- Razonamiento multiturno sobre hallazgos: presencia, anomalía, localización, región anatómica, trastornos y tamaño.
- Generación de captions y hallazgos para figuras de CT.
- Capacidad multimodal heredada de Qwen2.5-VL (image-text-to-text).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Generación de informes radiológicos experimentales: el modelo recibe una secuencia de slabs axiales de CT como vídeo y produce un informe estructurado, aprovechando el entrenamiento específico sobre Merlin y RadGenome-ChestCT.
- Investigación en visión-lenguaje médica: sirve como punto de partida para estudiar el efecto de la normalización de pérdida por tokens en tareas de generación de texto largo.
- Análisis de figuras de CT en publicaciones: con MultiCaRe, puede generar captions y descripciones de hallazgos a partir de 1-16 imágenes.
- Preguntas multiturno sobre hallazgos: permite consultas encadenadas sobre presencia de anomalías, localización y tamaño en un volumen CT.
- Comparación de estrategias de entrenamiento: al diferir de ct-dense-v1 solo en la normalización de la pérdida, es útil para estudios controlados de ablación.
- Prototipado de pipelines de imagen médica con transformers: se carga con la clase estándar `Qwen2_5_VLForConditionalGeneration`, lo que facilita su integración en prototipos de investigación.
- Evaluación de modelos de 3B en dominios especializados: referencia para medir hasta dónde llega un modelo pequeño ajustado con datos de CT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha ejecutado evaluación held-out; solo se reporta la pérdida de entrenamiento (aproximadamente 0,84 al final, 0,98 de media en la época), que no es comparable con la de ct-dense-v1 por el cambio en la normalización.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 7,5-8 GB en bf16 (pesos de 3,75B parámetros); aproximadamente 4-5 GB en cuantización de 8 bits y 2,5-3 GB en 4 bits, según estimación estándar (no confirmada en la información proporcionada).
- GPU recomendadas: A100, H100 o similares para entrenamiento (el entrenamiento usó 4 GPUs); para inferencia, RTX 4090, A10G o L4 son suficientes en bf16.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM en bf16 (por ejemplo, RTX 3070/4060 Ti en adelante); en 4 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (clase `Qwen2_5_VLForConditionalGeneration`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub); compatibilidad con vLLM, llama.cpp u Ollama no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ct-dense-v2-toknorm | 3,75B | No disponible | Sin evaluación held-out; pérdida final ~0,84 | No disponible | Hugging Face (micdun) |
| ct-dense-v1 | No disponible | No disponible | Pérdida no comparable; sin evaluación held-out | No disponible | Hugging Face (micdun) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3,75B | No disponible en la información | Base generalista con benchmarks publicados por Qwen | No disponible en la información | Hugging Face (Qwen) |

La comparación con ct-dense-v1 es la más directa: comparten base y datos, y solo difieren en la normalización de la pérdida. Frente al modelo base Qwen2.5-VL-3B-Instruct, ct-dense-v2-toknorm está especializado en CT pero carece de evaluación pública que permita cuantificar la mejora.

## Limitaciones y advertencias

- Modelo de investigación: la model card indica explícitamente "Not for clinical use"; no debe usarse en entornos clínicos ni para decisiones médicas.
- Sin evaluación held-out: no hay métricas de validación o test publicadas, por lo que el rendimiento real es desconocido.
- Sesgos conocidos: no disponibles en la información proporcionada; los datos de CT pueden tener sesgos de población y de adquisición.
- Riesgo de alucinación: inherente a los modelos generativos; en informes médicos el riesgo es crítico y no está cuantificado.
- Limitaciones de contexto e idioma: no disponibles; el entrenamiento se realizó con prompts en inglés.
- Restricciones de licencia: la licencia no está indicada, por lo que no se puede asumir uso comercial permitido.
- Caveats de producción: el repo tiene 0 descargas y 0 likes; el modelo se creó y actualizó el mismo día (16 de diciembre de 2026), sin señales de mantenimiento.
- El formato de entrada requiere convertir volúmenes CT en vídeos de slabs axiales a 336 px y 1 fps, lo que añade preprocesamiento específico.

## Enlaces

- Hugging Face: https://huggingface.co/micdun/ct-dense-v2-toknorm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Versión anterior: https://huggingface.co/micdun/ct-dense-v1
