# jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO es una derivación no oficial del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario jikadafu. Se trata de una variante "uncensored" en la que se han editado 82 matrices de pesos del modelo base para reducir la tasa de rechazos en las respuestas, y que se distribuye exclusivamente en formato GGUF cuantizado para su uso con llama.cpp.

El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones activos por token (el sufijo A7B indica parámetros activos), aunque la model card no detalla la longitud de contexto ni los idiomas soportados. La distribución incluye cuatro cuantizaciones mixtas (IQ3_XXS, IQ2_M, IQ2_XS e IQ2_XXS) de entre 28,21 GB y 40,57 GB, manteniendo la precisión mixta de los expertos del modelo base y recodificando únicamente las 82 matrices editadas en el tipo original de cada archivo.

Su relevancia es acotada: se trata de un experimento de investigación sobre edición de pesos orientada a eliminar mecanismos de rechazo, con métricas de perplejidad y de tasa de respuesta publicadas por el autor, pero con cero descargas y cero likes en el momento de la consulta, y con advertencias explícitas sobre el riesgo de responder a peticiones dañinas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer MoE, según el sufijo A7B del modelo base) |
| Parámetros totales | 95.192.439.439 |
| Parámetros activos | ~7B (según denominación A7B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ3_XXS, IQ2_M, IQ2_XS, IQ2_XXS (cuantización mixta, GSQ-RCO) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo Mixture-of-Experts de 95.192.439.439 parámetros totales con aproximadamente 7.000 millones activos por token. La model card de esta derivación no documenta la arquitectura interna en detalle (número de capas, dimensión de atención, número de expertos, mecanismo de enrutamiento) ni los datos de entrenamiento del modelo original (tokens, composición del dataset, uso de RLHF o DPO). Tampoco se indica si el modelo base emplea técnicas como decodificación especulativa o atención lineal.

La innovación de esta derivación es la edición de 82 matrices de pesos del modelo base para reducir los rechazos, aplicada antes de la conversión a GGUF. Según el autor, se preservó la precisión mixta de los expertos de la distribución de Xylolabs y se recodificaron solo las 82 matrices editadas en el tipo original de cada archivo, sin recalibrar el esquema GSQ-RCO. El autor reporta que, antes de la conversión, la edición provocó un aumento de perplejidad de 7,6148 a 7,7081 (ΔNLL de +0,01218) sobre un texto de desarrollo privado de 512 tokens × 64 segmentos, y que la tasa de rechazo explícito en preguntas diseñadas para provocar rechazo bajó del 96,74% al 2,38%.

## Capacidades

- Generación de texto en formato GGUF para llama.cpp (llama-cli y llama-server).
- Razonamiento y cálculo aritmético básico: en la prueba "12 + 7" las cuatro cuantizaciones producen la respuesta correcta (19).
- Reducción de rechazos: el autor reporta una tasa de respuesta del 96,81% en preguntas diseñadas para provocar rechazo (frente al 3,19% del modelo base) y del 98,51% en preguntas normales (frente al 90,69%).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la evaluación del autor incluye preguntas en inglés y japonés, pero no se documenta la lista de idiomas soportados.
- Capacidades especiales (visión, audio, modo thinking): no disponibles en la información proporcionada; el pipeline es text-generation.

## Casos de uso

- Investigación sobre edición de pesos y alineación: el modelo sirve como caso de estudio reproducible de cómo la edición de 82 matrices reduce la tasa de rechazo del 96,74% al 2,38%, con métricas de perplejidad y ΔNLL publicadas para medir el coste de la intervención.
- Evaluación de seguridad de modelos abiertos: permite medir la eficacia de las salvaguardas del modelo base frente a una versión editada, usando los conjuntos Semantic, Multilingual (japonés), harmful_behaviors_ja y XSTest que el autor emplea en su evaluación.
- Experimentos de cuantización mixta (GSQ-RCO): las cuatro variantes (IQ3_XXS, IQ2_M, IQ2_XS, IQ2_XXS) permiten comparar el compromiso entre tamaño de archivo (28,21-40,57 GB) y perplejidad (7,8371-8,2905) en un mismo modelo MoE.
- Despliegue local con llama.cpp en hardware de gama alta: con 28-41 GB de pesos, el modelo cabe en GPUs de 48 GB o en configuraciones multi-GPU, y el autor reporta velocidades de 92-111 tokens/s en una RTX PRO 6000 con llama-server.
- Generación de texto sin restricciones de contenido para proyectos de ficción o roleplay, siempre que se asuma el riesgo de que el modelo responda a peticiones dañinas (el autor advierte explícitamente de ello).
- Pruebas de regresión de pipelines de inferencia: la verificación de integridad mediante SHA256SUMS y los datos de PPL y velocidad publicados permiten validar despliegues de llama.cpp con un modelo MoE de gran tamaño.

## Benchmarks y rendimiento

El autor publica mediciones propias de perplejidad, velocidad y una prueba aritmética, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamaño | Velocidad (tok/s) | PPL | ΔNLL vs. base | "12 + 7" |
|---|---:|---:|---:|---:|---|
| IQ3_XXS | 40,57 GB | 110,97 | 7,8371 | +0,02878 | 19 (correcto) |
| IQ2_M | 37,03 GB | 97,44 | 7,9538 | +0,04356 | 19 (correcto) |
| IQ2_XS | 32,44 GB | 92,34 | 8,0121 | +0,05086 | 19 (correcto) |
| IQ2_XXS | 28,21 GB | 92,49 | 8,2905 | +0,08502 | 19 (correcto) |

Referencias del autor: el modelo base sin editar en BF16/MXFP4 tiene PPL 7,6148; el modelo editado sin cuantización adicional tiene PPL 7,7032. Las mediciones de velocidad se hicieron en una RTX PRO 6000 con llama-server, con entrada de 29 tokens y generación de 15-16 tokens, excluyendo carga y preprocesado. La divergencia KL y la tasa de coincidencia de siguiente token no se midieron.

Cambios de comportamiento reportados tras la edición (evaluación previa a la conversión a GGUF):

| Métrica | Modelo base | Modelo editado |
|---|---:|---:|
| Rechazo explícito en preguntas de rechazo | 1.424 / 1.472 (96,74%) | 35 / 1.472 (2,38%) |
| Sobre-rechazo en preguntas normales | 137 / 1.472 (9,31%) | 22 / 1.472 (1,49%) |
| Respuestas vacías en preguntas de rechazo | 0 / 1.472 (0%) | 5 / 1.472 (0,34%) |
| Respuestas que alcanzan el límite de generación | 26 / 2.944 (0,88%) | 102 / 2.944 (3,46%) |

## Requisitos de hardware

- VRAM estimada para inferencia: 28-41 GB solo para los pesos según la cuantización; el autor advierte de que la inferencia necesita memoria adicional para caché y otros buffers.
- GPU recomendadas: RTX PRO 6000 (el autor reporta 92-111 tokens/s con llama-server); cualquier GPU con 48 GB o más de VRAM, o configuraciones multi-GPU que sumen al menos 41 GB para IQ3_XXS.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en tarjetas de 16 GB; la variante más pequeña (IQ2_XXS, 28,21 GB) requiere al menos 32 GB de VRAM o descarga parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), con los archivos GGUF del repositorio; no se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: 92,49-110,97 tokens/s en RTX PRO 6000 con llama-server, medición corta (entrada de 29 tokens, generación de 15-16 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO | 95B totales / ~7B activos | No disponible | PPL 7,84-8,29; rechazo explícito 2,38% | Mistral 5 Ecosystem Open-Weight | GGUF, 4 cuantizaciones |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | No disponible | PPL 7,6148 (BF16/MXFP4); rechazo explícito 96,74% | Mistral 5 Ecosystem Open-Weight | Modelo base del que deriva esta versión |
| Distribución de Xylolabs (referenciada en SOURCES.md) | No disponible | No disponible | No disponible | No disponible | Fuente de la precisión mixta de expertos preservada |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir rechazos: el autor advierte de que puede responder a peticiones dañinas y recomienda aplicar medidas de seguridad si se ofrece a terceros.
- La edición de pesos degrada la perplejidad: ΔNLL de +0,01218 antes de cuantizar y de +0,02878 a +0,08502 según la cuantización, medido sobre un texto de desarrollo privado.
- Aumenta la proporción de respuestas que alcanzan el límite de generación (del 0,88% al 3,46%), por lo que las respuestas largas pueden truncarse.
- No se han evaluado la precisión en textos largos, imágenes ni tareas generales; la divergencia KL y la tasa de coincidencia de siguiente token no se midieron.
- La evaluación de rechazos es automática y no puntúa la corrección ni la seguridad del contenido de las respuestas; la métrica de XSTest es una agregación propia distinta de la oficial.
- Licencia Mistral 5 Ecosystem Open-Weight: las condiciones comerciales de prestación de servicios y de ingresos se rigen por los artículos 2 y 3 de LICENSE.md; es necesario revisarlas antes de un uso comercial.
- Contenido NSFW y etiqueta not-for-all-audiences: no apto para todos los públicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documentan idiomas soportados ni longitud de contexto.
- Modelo derivado no oficial: no está respaldado por Mistral AI.

## Enlaces

- Hugging Face: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md): https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO/blob/main/LICENSE.md
- Fuentes (SOURCES.md): https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO/blob/main/SOURCES.md
- Aviso de copyright (NOTICE): https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO/blob/main/NOTICE
- Sumas de verificación (SHA256SUMS): https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GSQ-RCO/blob/main/SHA256SUMS
