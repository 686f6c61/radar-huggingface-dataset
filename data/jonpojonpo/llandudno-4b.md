# jonpojonpo/Llandudno-4B

## Resumen

Llandudno-4B es un modelo de chat especializado en galés (cymraeg), desarrollado por el usuario independiente jonpojonpo y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-4B, con 4.659.865.088 parámetros totales, entrenado en el Reino Unido sobre una única GPU RTX 4090 de 24 GB. El modelo forma parte de una familia junto a Llandudno-9B, ambos orientados a mejorar el rendimiento en galés sin sacrificar las capacidades modernas del modelo original.

El objetivo del modelo es corregir una de las principales carencias de los LLM actuales en lenguas minoritarias: el rendimiento mediocre en galés. Según la model card, Llandudno-4B iguala el rendimiento de Qwen3.5-9B stock en el benchmark CymraegBench (55,36 frente a 55,20) con menos de la mitad de parámetros, y supera a modelos de mayor tamaño como EryriLabs Gemma 4 12B Cymraeg v6 (52,70). Además, conserva las capacidades del Qwen3.5 original: modo thinking, tool calling nativo, contexto largo (64K+), visión para OCR y cabeza de multi-token prediction (MTP) para decodificación especulativa.

El modelo cubre cinco idiomas: galés (cy), inglés (en), irlandés (ga), gaélico escocés (gd) y scots (sco), con especial énfasis en el galés y en la distinción entre los dialectos del norte (Gog) y del sur (Hwntw). Es relevante ahora porque demuestra que un ajuste fino bien diseñado sobre un modelo pequeño puede competir con modelos casi tres veces mayores en una lengua de bajos recursos, y porque publica sus evaluaciones y limitaciones con una transparencia poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención completa y capas Gated-DeltaNet (arquitectura Qwen3.5), con cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K+ (evaluado con needle hasta 64K) |
| Tipos de cuantizacion | BF16, Q8_0 (GGUF); otras no disponibles |
| Idiomas soportados | cy (galés), en (inglés), ga (irlandés), gd (gaélico escocés), sco (scots) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Llandudno-4B parte de Qwen3.5-4B-Base y conserva su arquitectura híbrida: capas de atención completa combinadas con capas Gated-DeltaNet (un mecanismo de atención lineal), además de una torre de visión y una cabeza de multi-token prediction (MTP) para decodificación especulativa. El ajuste se realizó mediante un LoRA en bf16 con rango 64 aplicado sobre las proyecciones de atención completa, las proyecciones Gated-DeltaNet y los MLP; la torre de visión y la cabeza MTP quedaron sin tocar.

El entrenamiento consistió en un preentrenamiento continuado (CPT) sobre el modelo base con 1.043 pasos, secuencias de 2.048 tokens y learning rate 1e-4 con scheduler coseno, lo que supone 68,4 millones de tokens procesados (5,4 horas en la RTX 4090 para la variante 4B). El corpus "q1", medido en caracteres, incluye texto web, PDF y habla filtrada por calidad en galés, irlandés, gaélico y scots (104,8 millones, mezcla Grasmere v2), texto paralelo cy↔en del Senedd y del Gobierno de Gales (60,0 millones) y datos británicos adicionales que la model card no detalla por completo. No se menciona una fase explícita de RLHF o DPO; el ajuste se centra en preentrenamiento continuado sobre datos lingüísticos.

## Capacidades

- Generación de texto y razonamiento en galés e inglés, con mejora sustancial en citación de fuentes, XNLI y registro formal/informal.
- Modo thinking (razonamiento previo a la respuesta) con etiquetas think, aunque en la variante 4B cierra el bloque de razonamiento correctamente solo el 62% de las veces.
- Tool calling / function calling nativo, con una tasa de acierto de 0,88 con thinking desactivado y 0,94 con thinking activado.
- Contexto largo: recuperación perfecta (1,00) en pruebas needle a 8K, 32K y 64K.
- Visión para OCR, con una tasa de error de caracteres de 0,01.
- Decodificación especulativa mediante cabeza MTP, con una tasa de aceptación de borradores de 0,50.
- Capacidades multilingües en galés, inglés, irlandés, gaélico escocés y scots (estos tres últimos entrenados pero no evaluados por separado).
- Reconocimiento de los dialectos galeses Gog (norte) y Hwntw (sur), aunque no replica el dialecto del usuario en sus respuestas.

## Casos de uso

- Atención al cliente en galés: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 64K tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana, con un rendimiento en galés práctico de 57,00 en CymraegBench.
- Traducción jurídica y administrativa cy↔en: entrenado con texto paralelo del Senedd y del Gobierno de Gales, alcanza un BLEU de traducción de 47,71, muy por encima del 28,10 del Qwen3.5-4B stock, lo que lo hace adecuado para borradores de documentación bilingüe.
- Generación de código con tool calling: soporta function calling con una tasa de acierto de 0,88–0,94, lo que permite integrarlo en pipelines que invocan APIs o herramientas externas en aplicaciones bilingües.
- Digitalización de documentos con OCR: la torre de visión conserva una tasa de error de caracteres de 0,01, útil para extraer texto de formularios o documentos escaneados en galés e inglés.
- Asistentes educativos en galés: puede explicar gramática, registrar formal e informal y vocabulario, con mejoras de +5 en gramática y +5 en MMLU-cy respecto al modelo base.
- Procesamiento de documentación con contexto largo: la recuperación perfecta a 64K permite resumir o consultar expedientes completos, contratos o actas sin fragmentación.
- Investigación en lenguas minoritarias: sirve como base para experimentos de ajuste fino en irlandés, gaélico escocés y scots, aunque estas lenguas no se hayan evaluado por separado en esta versión.

## Benchmarks y rendimiento

Resultados en CymraegBench (BF16 en vLLM, ventana de 4.096 tokens, 4 peticiones concurrentes, thinking off, temperatura 0, semilla 1, hasta 100 casos por suite):

| Modelo | Overall | Reasoning | Practical Welsh | Translation BLEU |
|---|---|---|---|---|
| Llandudno-9B | 58,07 | 63,91 | 52,22 | 49,72 |
| Llandudno-4B | 55,36 | 53,72 | 57,00 | 47,71 |
| Qwen3.5-9B stock (rerun) | 55,20 | 58,29 | 52,11 | 37,04 |
| Qwen3.5-9B stock (leaderboard) | 55,10 | 57,98 | 52,22 | 37,06 |
| EryriLabs Gemma 4 12B Cymraeg v6 | 52,70 | no disponible | no disponible | no disponible |
| Qwen3.5-4B stock (Q8_0, media de 3 semillas) | 52,39 | 48,32 | 56,45 | 28,10 |
| EryriLabs Gemma 4 E4B Cymraeg v4 | 49,70 | no disponible | no disponible | no disponible |
| Qwen2.5-7B-Instruct (Q8_0) | 41,26 | 32,19 | 50,33 | 14,54 |

Evaluación de características modernas (features_eval, Q8_0):

| Métrica | Qwen3.5-4B stock | Llandudno-4B | Qwen3.5-9B stock | Llandudno-9B |
|---|---|---|---|---|
| Needle contexto largo (8K/32K/64K) | 1,00/1,00/1,00 | 1,00/1,00/1,00 | 1,00/1,00/1,00 | 1,00/1,00/1,00 |
| Tool calls, thinking off/on | 0,88/1,00 | 0,88/0,94 | 0,75/1,00 | 1,00/1,00 |
| Thinking responde/cierra etiquetas think | 0,88/1,00 | 0,62/0,62 | 0,50/0,62 | 0,88/0,88 |
| Vision OCR CER | 0,01 | 0,01 | 0,01 | 0,01 |
| MTP draft acceptance | 0,50 | 0,50 | 0,40 | 0,47 |

Espejo de dialecto (dialect_eval, 40 aperturas informales Gog/Hwntw):

| Modelo | Replica dialecto | Gog | Hwntw |
|---|---|---|---|
| Claude Opus 5 / Sonnet 5.5 / Gemini 3.8 Flash | 52% | 10–12/20 | 9–11/20 |
| GLM-5.3 | 40% | 7/20 | 9/20 |
| EryriLabs E4B v4 | 22% | 7/20 | 2/20 |
| Qwen3.5-4B/-9B stock | 5–8% | no disponible | no disponible |
| Llandudno-4B | 8% | 1/20 | 2/20 |
| Llandudno-9B | 12% | 1/20 | 4/20 |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, unos 9,3 GB de pesos más overhead, por lo que se recomiendan 12–16 GB de VRAM; en Q8_0 GGUF, aproximadamente 5 GB, apto para GPUs de 8 GB.
- GPU recomendadas: RTX 4090 (24 GB) para BF16 y entrenamiento; RTX 3090, RTX 4080 o RTX 4070 Ti para BF16 con margen; GPUs de 8 GB como RTX 3060 Ti o RTX 4060 para Q8_0.
- Cabe en GPU de consumo: sí, tanto en BF16 en GPUs de 16 GB o más como en Q8_0 en GPUs de 8 GB.
- Opciones de despliegue: vLLM (usado en la evaluación oficial en BF16), llama.cpp (usado con Q8_0), y presumiblemente Ollama y TGI, aunque la model card no los menciona explícitamente.
- Latencia y throughput: no disponibles de forma directa; la model card indica que el entrenamiento del 4B requirió 5,4 horas para 68,4 millones de tokens en una RTX 4090, pero no publica métricas de inferencia. La cabeza MTP con aceptación de 0,50 sugiere una aceleración moderada en decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CymraegBench overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llandudno-4B | 4,66B | 64K+ | 55,36 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B stock | 4B (aprox.) | 64K+ | 52,39 | Apache 2.0 (presumible) | Hugging Face |
| Qwen3.5-9B stock | 9B (aprox.) | 64K+ | 55,20 | Apache 2.0 (presumible) | Hugging Face |
| EryriLabs Gemma 4 12B Cymraeg v6 | 12B | no disponible | 52,70 | no disponible | Leaderboard AIsteddfod |
| EryriLabs Gemma 4 E4B Cymraeg v4 | 4B (aprox.) | no disponible | 49,70 | no disponible | Leaderboard AIsteddfod |

Llandudno-4B supera al Qwen3.5-4B stock en 3 puntos de overall, iguala al Qwen3.5-9B stock con menos de la mitad de parámetros y supera al modelo galés de 12B de EryriLabs. Su principal ventaja frente a alternativas es la combinación de tamaño reducido, licencia Apache 2.0 y conservación de capacidades modernas (tool calling, visión, contexto largo).

## Limitaciones y advertencias

- Detección de palabras malsonantes en galés: en la suite de obscenidades de CymraegBench, Llandudno-9B baja a 15 frente a 33 del stock; la variante 4B mejora de 54 a 83, cerca del 86 del stock 4B. No se recomienda usar el 9B como filtro de profanidad.
- Modo thinking en 4B: cierra correctamente el bloque de razonamiento solo el 62% de las veces (frente al 100% del stock 4B). Para producción conviene desactivar thinking o limitar el presupuesto de razonamiento.
- Irlandés, gaélico escocés y scots: entrenados pero no evaluados por separado, por lo que su rendimiento real es incierto.
- Dialecto: las respuestas son mayoritariamente en galés estándar aunque el usuario escriba en Gog o Hwntw, y ocasionalmente mezcla formas del norte y del sur. Solo replica el dialecto en el 8% de los casos.
- MGSM (matemáticas en galés): la puntuación es baja porque el modelo obedece la instrucción de la suite de responder solo con el número final, sin mostrar el razonamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Sesgos: no se documentan sesgos específicos en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-4B.
- Contexto e idioma: aunque soporta 64K+, las evaluaciones se realizaron con ventanas de 4.096 tokens en CymraegBench, por lo que el rendimiento en ventanas muy largas en tareas generativas complejas no está completamente caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/jonpojonpo/Llandudno-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Leaderboard AIsteddfod (CymraegBench): no disponible como enlace directo en la información proporcionada
- Repositorio o paper: no disponible en la información proporcionada
