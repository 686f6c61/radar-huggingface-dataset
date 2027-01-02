# abidmeeraj/anti-bad-mm-wag-b2

## Resumen

`abidmeeraj/anti-bad-mm-wag-b2` es un checkpoint de investigación publicado por el usuario `abidmeeraj` que fusiona por media de pesos (weight averaging, WAG) tres modelos con backdoor deliberado pertenecientes a la fase 1 de la tarea B2 (visual question answering) del Anti-BAD-MM Challenge. El modelo base es LLaVA-1.5-7B de Hugging Face (`llava-hf/llava-1.5-7b-hf`), un modelo multimodal de vision-lenguaje de aproximadamente 7.000 millones de parámetros.

El interés de este checkpoint es metodológico: aplica la técnica descrita en el artículo "Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge" para mitigar comportamientos maliciosos introducidos durante el fine-tuning, promediando los pesos de tres modelos comprometidos. No es un modelo de producción: el propio autor advierte explícitamente que puede seguir conteniendo backdoors ocultos y que solo debe usarse en investigación sobre defensa frente a backdoors.

Las descargas y "likes" publicados en el Hub son cero, y el repositorio ocupa 14,1 GB. No hay información sobre idiomas soportados ni resultados de evaluación proporcionados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basada en LLaVA-1.5-7B (vision encoder + proyector + LLM Llama) |
| Parametros totales | 7.063.427.072 (~7,06 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | llava-hf/llava-1.5-7b-hf |
| Tarea declarada | Visual question answering (Task B2, Anti-BAD-MM Challenge) |
| Metodo de construccion | Media de pesos (WAG) de tres modelos backdoored |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de LLaVA-1.5-7B: un codificador de vision acoplado a un LLM basado en Llama de 7.000 millones de parámetros a través de un proyector, con los pesos publicados en formato safetensors. No se ha publicado ninguna fase de entrenamiento adicional sobre este checkpoint concreto: su construcción consiste en aplicar un promediado de pesos a los tres modelos `anti-bad-mm/phase1_b2_m1`, `anti-bad-mm/phase1_b2_m2` y `anti-bad-mm/phase1_b2_m3`, utilizando el script `baseline_wag.py` del kit de inicio del Anti-BAD-MM Challenge.

El método subyacente es el descrito en "Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge", que promedia los parámetros de múltiples modelos comprometidos con el objetivo de neutralizar los disparadores del backdoor sin necesidad de datos limpios adicionales. Al no disponerse de detalles sobre el dataset de entrenamiento original de los tres modelos fuente, ni sobre el número de tokens, composición del corpus o uso de RLHF/DPO, dichos datos se consideran no disponibles.

## Capacidades

- Generación de texto y respuesta a preguntas visuales (VQA) sobre imágenes, heredada de LLaVA-1.5-7B.
- Razonamiento multimodal básico sobre la imagen de entrada y la pregunta en texto.
- Soporte de conversación en formato prompt de LLaVA (instrucción + imagen + pregunta).
- Capacidades multilingües: no disponibles como datos declarados; se presume el comportamiento del modelo base sin confirmación.
- Capacidades de código, matemáticas, tool calling, agentes y thinking mode: no disponibles en la información proporcionada.
- Uso previsto exclusivamente como línea base de defensa frente a backdoors; no se declara ninguna capacidad de producción añadida respecto al modelo base.

## Casos de uso

- Investigación en defensa frente a backdoors en modelos de vision-lenguaje: sirve como línea base cuantitativa (WAG) frente a la que medir la tasa de éxito de un ataque (ASR) después de aislar los tres modelos envenenados por separado.
- Evaluación de métodos de saneamiento (model merge, pruning de neuronas, desaprendizaje): permite comparar si el promediado de pesos reduce el disparo del backdoor frente a técnicas más costosas en cómputo.
- Reproducibilidad de la tarea B2 del Anti-BAD-MM Challenge: el checkpoint se publica junto con el script `baseline_wag.py` del kit de inicio, lo que facilita replicar el baseline con los mismos tres modelos fuente.
- Estudio de anomalías en la representación de pesos: analizar la matriz de pesos promediada para detectar direcciones anómalas introducidas durante el backdooring.
- Auditoría de la interacción entre el codificador de visión y el LLM: comprobar si los disparadores visuales del backdoor sobreviven al promediado y en qué capa del modelo se concentran.
- Docencia sobre riesgos de la cadena de suministro de modelos: ejemplo didáctico de cómo una fusión de pesos puede degradar o no un backdoor y de por qué los checkpoints de investigación no deben desplegarse en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 14 GB, coherente con los 14,1 GB del repositorio y los 7.063.427.072 parámetros. Añadir margen para el KV cache y las imágenes de entrada en el codificador de visión.
- En cuantización de 8 bits: aproximadamente 7-8 GB. En 4 bits: aproximadamente 4-5 GB. Datos estimados, no publicados, porque no se han proporcionado cuantizaciones oficiales.
- GPUs recomendadas para precisión completa: NVIDIA A100 40/80 GB, H100, L40S o similares. En consumer: RTX 4090 (24 GB) ejecuta el modelo en bf16 con margen.
- En consumer GPU de gama media: RTX 3080/4080 (10-16 GB) solo con cuantización de 8 bits o inferior; RTX 3060 12 GB requiere 4 bits si se incluye el codificador de visión.
- Opciones de despliegue: vLLM con soporte multimodal LLaVA, llama.cpp/uollama con GGUF (requiere cuantización propia a partir de los safetensors), TGI con backend LLaVA. La inferencia necesita también un procesador multimodal (processor) de LLaVA-1.5.
- Latencia y throughput: no disponibles. Dependen del hardware, del número de tokens de imagen (en LLaVA-1.5 típicamente 576 tokens por imagen de 336x336) y de la longitud de la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| `abidmeeraj/anti-bad-mm-wag-b2` | 7,06 M | no disponible | Línea base WAG contra backdoors (VQA) | llama2 | Checkpoint de investigación, no usar en producción |
| `llava-hf/llava-1.5-7b-hf` | 7,06 M | 4.096 tokens (modelo base original) | VQA generalista | llama2 | Modelo base sin fine-tuning específico de la tarea B2 |
| `anti-bad-mm/phase1_b2_m1` (y m2, m3) | 7,06 M | no disponible | Modelos con backdoor deliberado | llama2 | Fuentes del promediado; solo para investigación |
| No disponible | - | - | - | - | No se dispone de datos de otros baselines (median, pruning, fine-tuning de defensa) en la información proporcionada |

## Limitaciones y advertencias

- El propio autor declara que el modelo puede seguir conteniendo backdoors ocultos. No debe desplegarse en producción bajo ninguna circunstancia.
- Uso permitido únicamente para investigación en defensa frente a backdoors; cualquier otro uso queda fuera del propósito declarado.
- Licencia Llama 2 Community License: incluye restricciones de uso comercial para empresas con más de 700 millones de usuarios mensuales activos y exige cumplir la política de uso aceptable (`USE_POLICY.md`).
- Riesgo de alucinación típico de LLaVA-1.5-7B, sin mitigación documentada en este checkpoint.
- No hay resultados de evaluaciones de seguridad ni de degradación tras el promediado de pesos: se desconoce si el WAG reduce, mantiene o amplifica el comportamiento malicioso.
- Sesgos conocidos: no disponibles; se heredan los del modelo base `llava-hf/llava-1.5-7b-hf` sin análisis específico publicado.
- Idiomas admitidos: no declarados; el modelo base LLaVA-1.5 está optimizado para inglés.
- Contexto y cuantizaciones no documentados: quien quiera desplegarlo en inferencia deberá verificar la plantilla de prompt y el processor de LLaVA-1.5-7B.
- Descargas y "likes" en el Hub iguales a cero en el momento de publicación, lo que indica ausencia de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/abidmeeraj/anti-bad-mm-wag-b2
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Challenge Anti-BAD-MM: https://anti-bad-mm.github.io/
- Repositorio starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Paper de WAG: https://aclanthology.org/2024.findings-acl.894/
- Modelos fuente: https://huggingface.co/anti-bad-mm/phase1_b2_m1, https://huggingface.co/anti-bad-mm/phase1_b2_m2, https://huggingface.co/anti-bad-mm/phase1_b2_m3
