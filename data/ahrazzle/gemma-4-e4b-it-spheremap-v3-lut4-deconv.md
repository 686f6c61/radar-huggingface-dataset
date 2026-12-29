# ahrazzle/Gemma-4-E4B-IT-SphereMap-v3-LUT4-Deconv

## Resumen

Gemma-4-E4B-IT-SphereMap-v3-LUT4-Deconv es un checkpoint cuantizado del modelo google/gemma-4-E4B-it, publicado por el usuario ahrazzle en Hugging Face. Se trata de una variante de precisión mixta que almacena 95 proyecciones como índices de búsqueda de 4 bits (LUT4) y 248 como pesos con signo de 8 bits, con una escala de media precisión por cada grupo de 64 columnas. El objetivo es reducir el espacio de almacenamiento y la memoria de inferencia manteniendo la fidelidad respecto al modelo BF16 original.

El modelo conserva la arquitectura y el tokenizador del Gemma 4 E4B IT de Google, con 6.413.466.682 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 6,5 GB. La innovación principal es un proceso de calibración que ajusta las escalas existentes y la normalización final mediante correcciones por fila de salida y por grupo, con multiplicadores limitados al rango 0,75–1,25. Según el autor, esto reduce la divergencia KL respecto al profesor BF16 en un 20,61% sobre 16.384 objetivos de WikiText-2, sin añadir parámetros ni aritmética en inferencia.

Es relevante para desarrolladores que necesitan ejecutar un modelo conversacional de la familia Gemma 4 en GPU de portátil con 8 GiB de VRAM, manteniendo una huella de memoria de aproximadamente 4.073 MiB pico medidos con NVML y un rendimiento de unos 40,6 tokens por segundo en una RTX 3080 Laptop GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_text (transformer, según el tag de arquitectura del Hub; detalles internos no disponibles) |
| Parametros totales | 6.413.466.682 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: 95 proyecciones en LUT4 (índices de 4 bits) y 248 en 8 bits con signo; escalas FP16 por grupo de 64 columnas; etiqueta 8-bit en el Hub |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de google/gemma-4-E4B-it, un modelo de la familia Gemma 4 con arquitectura de transformer de texto (tag `gemma4_text`). No se dispone de detalles sobre el número de capas, dimensión de atención, mecanismos de atención ni datos del preentrenamiento original de Google en la información proporcionada. El proceso de cuantización aplicado por el autor sustituye 95 proyecciones por índices de búsqueda de 4 bits y 248 proyecciones por pesos de 8 bits con signo, agrupando las columnas de 64 en 64 con una escala de media precisión por grupo.

La calibración se realizó con 16.384 objetivos, compuestos al 75% de prosa y al 25% de código, divididos en conjuntos de ajuste, selección de lectura y validación final de 48, 8 y 8 ventanas de 256 objetivos respectivamente. Se ajustó una corrección común por fila de salida y otra por grupo dentro de cada fila, con multiplicadores acotados a 0,75–1,25 y redondeo de cada escala antes de calcular la siguiente capa. También se ajustó la normalización final para aproximar la distribución de tokens del profesor y proteger la separación entre los dos logits más altos. Los códigos de proyección, las dos tablas de embeddings y el código de inferencia no se modificaron; el ajuste no añade parámetros ni aritmética en inferencia.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat (`apply_chat_template`) y soporte de modo thinking opcional mediante el parámetro `enable_thinking`.
- Razonamiento y matemáticas básicas, evidenciado por la evaluación sobre GSM8K en la model card.
- Capacidad de respuesta a preguntas y razonamiento de sentido común, evaluado sobre ARC-Challenge.
- Generación de código, presente en el conjunto de calibración (25% código) y en los tags del modelo.
- No se documenta soporte de tool calling, function calling, agentes ni multimodalidad en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo `language: [en]`.

## Casos de uso

- Asistente conversacional local en portátil: el checkpoint está diseñado para ejecutarse en una GPU de portátil con 8 GiB de VRAM, con un pico de 4.073 MiB medido con NVML, lo que permite mantener conversaciones multi-turno en equipos consumer sin depender de la nube.
- Generación de código en entornos con recursos limitados: el conjunto de calibración incluye un 25% de código y el modelo mantiene la fidelidad al profesor BF16 (91,21% de coincidencia top-1 en WikiText-2), lo que lo hace adecuado para autocompletado y generación de fragmentos en estaciones de trabajo modestas.
- Resolución de problemas matemáticos de primaria y secundaria: la evaluación sobre GSM8K muestra una perplejidad calibrada de 11,986 y un 95,85% de coincidencia top-1 con el profesor, indicando que el modelo conserva la capacidad de seguir cadenas de razonamiento aritmético.
- Respuesta a preguntas de conocimiento general: el rendimiento en ARC-Challenge (perplejidad calibrada 23,381, top-1 91,89%) lo hace utilizable para sistemas de QA en inglés en entornos educativos o de consulta.
- Evaluación de técnicas de cuantización: el repositorio incluye manifiesto de tensores (`quant_manifest.json`), mediciones (`measurements.json`), scripts de verificación (`test_cpu.py`, `verify_gpu.py`) y sumas SHA256, lo que lo convierte en un caso de estudio reproducible para investigadores que comparan esquemas LUT4 frente a cuantización uniforme.
- Despliegue en pipelines de generación de texto con Transformers: el modelo es compatible con la librería `transformers` (versión 5.24.0 probada) y con el pipeline `text-generation`, lo que facilita su integración en servicios existentes que ya usan el ecosistema Hugging Face.
- Benchmarking de eficiencia energética en GPU consumer: la model card proporciona telemetría NVML de potencia y energía por token (1,58973 J/token en la versión calibrada), útil para estudios de consumo en inferencia local.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad respecto al profesor BF16 (KL en nats por token, perplejidad y coincidencia top-1), no accuracy de tareas:

| Test | Objetivos | KL original | KL calibrada | Reducción KL | PPL original | PPL calibrada | Top-1 calibrada | Ventanas con menor KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| WikiText-2 | 16.384 | 0,063268 | 0,050229 | 20,61% | 77,918 | 69,251 | 91,21% | 32/32 |
| WikiText-2 | 2.048 | 0,064618 | 0,050713 | 21,52% | 95,209 | 83,946 | 89,55% | 8/8 |
| GSM8K | 2.048 | 0,031185 | 0,025491 | 18,26% | 12,635 | 11,986 | 95,85% | 7/8 |
| ARC-Challenge | 2.048 | 0,047965 | 0,040634 | 15,28% | 25,109 | 23,381 | 91,89% | 8/8 |

En continuaciones greedy, las coincidencias con los 16 tokens del profesor fueron de 3 sobre 8 en GSM8K y 5 sobre 8 en ARC, los mismos recuentos que el modelo empaquetado original. El autor indica explícitamente que estas muestras miden imitación y que no se calificó la precisión de las respuestas.

Rendimiento en RTX 3080 Laptop GPU (128 pasos greedy, caché estática y CUDA graph, mediana de tres pares):

| Modelo | tok/s | Pico PyTorch (MiB) | Pico NVML (MiB) | Potencia media NVML (W) | Energía (J/token) |
|---|---:|---:|---:|---:|---:|
| Original | 40,665 | 3.499,45 | 4.073,19 | 64,142 | 1,57310 |
| Calibrado | 40,569 | 3.499,45 | 4.073,19 | 64,493 | 1,58973 |

El cambio mediano de throughput fue de −0,154%. El autor advierte que la telemetría de potencia es provisional y no controlada (estado térmico, temperatura ambiente, curva de ventilador y límites dinámicos de potencia).

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 4.073 MiB medido con NVML en RTX 3080 Laptop GPU; la tabla de embeddings por capa ocupa unos 2,63 GiB en memoria de host fijada (pinned host memory) y no debe moverse a GPU con `model.to("cuda")`.
- GPU recomendadas: el autor valida en RTX 3080 Laptop GPU (8 GiB); por huella de memoria, cabría en cualquier GPU consumer con 8 GiB o más (RTX 3060 Ti, 3070, 4060, 4070, etc.), aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU consumer: sí, en GPUs de 8 GiB según la medición del autor.
- Opciones de despliegue: cargador PyTorch propio incluido en el repositorio (`gemma4_lut4.load_packed`), con dependencias Triton 3.9.0, PyTorch 2.15.0, Transformers 5.24.0 y safetensors 0.8.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 40,569 tok/s en RTX 3080 Laptop GPU con 128 pasos greedy tras prefill, caché estática y CUDA graph.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ahrazzle/Gemma-4-E4B-IT-SphereMap-v3-LUT4-Deconv | 6.413.466.682 | no disponible | KL 0,050229 en WikiText-2; 40,57 tok/s en RTX 3080 Laptop | apache-2.0 | Hugging Face |
| google/gemma-4-E4B-it (BF16) | no disponible en la información | no disponible | Profesor de referencia; KL 0 por definición | Apache-2.0 (según el autor) | Hugging Face |
| Modelo empaquetado original (precalibración) | 6.413.466.682 | no disponible | KL 0,063268 en WikiText-2; 40,665 tok/s | apache-2.0 | no disponible como repositorio separado |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés según el campo `language: [en]`; no se documenta rendimiento multilingüe.
- La cuantización introduce divergencia respecto al profesor BF16: la KL calibrada en WikiText-2 es de 0,050229 nats por token y la coincidencia top-1 es del 91,21%, lo que implica un 8,79% de discrepancias en la elección del token más probable.
- El autor no calificó la precisión de las respuestas en GSM8K ni ARC; las métricas reportadas miden imitación del profesor, no corrección de tareas.
- Los resultados de calibración se obtuvieron con conjuntos pequeños (8 ventanas de 256 objetivos para selección y validación); la generalización a dominios distintos de prosa y código no está verificada.
- Otros kernels o dispositivos pueden cambiar el redondeo y, por tanto, los logits; las verificaciones de hash de logits solo son válidas en el stack probado (Python 3.12, PyTorch 2.15.0, Transformers 5.24.0, Triton 3.9.0).
- La telemetría de potencia y energía es provisional y no controlada; no debe usarse como afirmación de eficiencia en entornos de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- La licencia declarada es apache-2.0, pero el `license_link` apunta a la licencia de Gemma 4 de Google; conviene revisar los términos de uso de Gemma 4 antes de un despliegue comercial.
- No se documenta soporte de tool calling, agentes ni multimodalidad, por lo que no es adecuado para flujos que requieran esas capacidades.
- El cargador personalizado (`gemma4_lut4`) no es estándar de Transformers; la integración en pipelines existentes requiere adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Gemma-4-E4B-IT-SphereMap-v3-LUT4-Deconv
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Mediciones y muestras de potencia (relativo al repo): measurements.json
- Manifiesto de layout de tensores (relativo al repo): quant_manifest.json
- Licencia y avisos del repo: LICENSE, NOTICE, NOTICE_UPSTREAM_LICENSE.txt
