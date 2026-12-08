# anon767tom/smolaya

## Resumen

smolaya es una variante reducida del modelo `convaiinnovations/laya`, un modelo de decisión tipada no autorregresivo. En lugar de generar texto token a token, recibe una pregunta sobre un texto y devuelve una probabilidad para cada opción candidata en un único pase forward. Lo desarrolla el usuario anon767tom como fine-tune del checkpoint original de ConvAI Innovations, y está publicado bajo licencia Apache 2.0.

La arquitectura es idéntica a la de laya, salvo que el encoder ModernBERT-large conserva únicamente las primeras 20 de sus 28 capas, lo que reduce el tamaño de 421M a 323M parámetros. Mantiene el mismo tokenizador, la misma cabeza de decisión y el mismo formato de entrada, por lo que es intercambiable con el checkpoint original cargándolo con el paquete `laya` o con `transformers` y `trust_remote_code=True`.

Su relevancia práctica está en la eficiencia: según el autor, supera a laya en las cinco tareas de evaluación publicadas y ejecuta aproximadamente 2,8 veces más rápido en CPU con cuantización int8. Está pensado para clasificación zero-shot, enrutamiento de intenciones y motores de decisión ligeros que deben correr sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-large truncado a 20 de 28 capas, con cabeza de decisión tipada no autorregresiva |
| Parametros totales | 323.235.590 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 dinámico por canal (variante `smolaya-int8`, 456 MB); pesos en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0,6 GB); variante int8 publicada aparte |

## Arquitectura y entrenamiento

smolaya hereda el diseño de laya: un encoder ModernBERT-large seguido de una cabeza de decisión que responde a un esquema de preguntas tipadas. El modelo no genera texto; procesa un texto y una pregunta con criterios y emite logits por cada opción en un solo pase forward. El esquema soporta tres tipos de pregunta: `choice` (elegir entre criterios), `score` (ordenar criterios en una escala) y `noul` (probabilidad sí/no independiente). Se pueden plantear varias preguntas simultáneamente en el mismo pase.

El fine-tune abarca las 20 capas del encoder, los embeddings y la cabeza de decisión, entrenados sobre una mezcla de datasets públicos etiquetados: SST-2, BoolQ, MultiNLI, SNLI, Yelp Polarity, ANLI, GLUE, CLINC OOS, TweetEval, jailbreak-classification, SciQ, OpenBookQA, QASC y CommonsenseQA. No se detalla en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El código de modelado, configuración y pipeline se distribuye en tres archivos dentro del repo (`configuration_laya.py`, `modeling_laya.py`, `pipeline_laya.py`), y el autor afirma que los logits coinciden exactamente con los del paquete `laya` (diferencia absoluta máxima de 0,0 en 50 ítems de evaluación).

## Capacidades

- Clasificación zero-shot de texto con etiquetas arbitrarias definidas en tiempo de inferencia.
- Preguntas personalizadas mediante el parámetro `question`, en lugar de la pregunta por defecto.
- Clasificación multietiqueta con `multi_label=True`, que calcula una probabilidad sí/no independiente por etiqueta.
- Esquema completo de preguntas de laya: tipo `choice`, tipo `score` (ordenación de criterios en una escala) y tipo `noul` (sí/no), con varias preguntas resueltas en un único forward pass.
- Detección de intenciones y enrutamiento (el modelo base se entrenó, entre otros, con CLINC OOS).
- Clasificación de contenido sensible, incluida la detección de jailbreak (dataset jailbreak-classification).
- Razonamiento de sentido común y preguntas de opción múltiple de ciencia a nivel básico (ARC-Easy, SciQ, OpenBookQA, QASC, CommonsenseQA en el entrenamiento).
- Inferencia en CPU sin GPU, con variante int8 prequantizada.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso agéntico: es un modelo de extracción de características y decisión, no un LLM generativo.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: con el esquema `choice` y una pregunta como "¿cuál es la intención del usuario?", el modelo clasifica cada turno entre un conjunto cerrado de intenciones (banca, viajes, cocina, etc.) en un solo pase forward, lo que encaja en pipelines de baja latencia sobre CPU.
- Moderación y filtrado de contenido: clasificación zero-shot de textos entrantes contra categorías definidas por el operador, aprovechando el entrenamiento con TweetEval y jailbreak-classification para detectar intentos de manipulación de prompts.
- Análisis de sentimiento y opinión en reseñas: clasificación binaria o multietiqueta (sentimiento, aspectos como cámara, batería o precio) con el modo `multi_label`, útil para paneles de producto que procesan grandes volúmenes de reseñas.
- Etiquetado automático de datasets: dado un corpus sin anotar, el modelo asigna etiquetas de forma zero-shot para preanotar y reducir el trabajo manual antes de una revisión humana.
- Deduplicación y triaje de tickets de soporte: clasificación de cada ticket contra categorías de incidencia y prioridad mediante preguntas `choice` y `score`, desplegado en CPU dentro del propio backend de soporte.
- Filtro previo en pipelines RAG: decidir si una consulta del usuario es respondible con la documentación indexada (pregunta `noul`) antes de invocar un LLM generativo, lo que ahorra coste y latencia.
- Evaluación de calidad de respuestas: comparar una respuesta candidata contra criterios definidos y obtener una puntuación ordinal con el tipo `score`, como paso de un sistema de evaluación automática.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) en la model card:

| Tarea | Dataset | Metrica | smolaya |
|---|---|---|---|
| Clasificación zero-shot | SST-2 (validation) | Accuracy | 0,942 |
| Clasificación zero-shot | ARC-Easy (test) | Accuracy | 0,602 |
| Clasificación zero-shot | BoolQ (validation) | Accuracy | 0,851 |
| Clasificación zero-shot | MNLI matched (validation) | Accuracy | 0,892 |
| Clasificación zero-shot | AG News (test) | Accuracy | 0,929 |

El autor afirma que smolaya supera a laya en las cinco tareas y que es aproximadamente 2,8 veces más rápido en CPU con int8. No se publican en la información disponible los valores numéricos de laya para esas mismas tareas, ni mediciones de latencia o throughput absolutas.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 0,6 GB, por lo que la inferencia en fp32 requiere aproximadamente 1,3 GB de memoria; la variante int8 ocupa 456 MB y necesita alrededor de 0,5 GB.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas o en CPU.
- El caso de uso principal es CPU: el autor publica una variante int8 específicamente orientada a inferencia rápida sin GPU.
- Opciones de despliegue: `transformers` 4.57+ o 5.x con `trust_remote_code=True`, el paquete `laya` (versión 0.3.20 o superior) y el pipeline `zero-shot-classification`. No se mencionan integraciones con vLLM, TGI, llama.cpp u Ollama, y al no ser un modelo generativo estas herramientas no encajan de forma natural.
- Latencia y throughput: no se publican cifras absolutas; solo la comparación relativa de 2,8 veces más rápido que laya en CPU con int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolaya | 323M | No disponible | Decision tipada no autorregresiva (ModernBERT truncado) | Apache 2.0 | Hugging Face |
| convaiinnovations/laya | 421M | No disponible | Decision tipada no autorregresiva (ModernBERT-large completo) | No disponible en la informacion | Hugging Face |
| Encoders de clasificación tipo DeBERTa/RoBERTa fine-tuneados | 100M-400M | 512 tokens tipicamente | Clasificación supervisada con clases fijas | MIT/Apache 2.0 segun checkpoint | Hugging Face |

Frente a laya, smolaya reduce parámetros (323M frente a 421M) y, según el autor, mejora en las cinco tareas evaluadas con menor coste de CPU. Frente a encoders de clasificación clásicos, la diferencia clave es que smolaya admite etiquetas arbitrarias en tiempo de inferencia (zero-shot) y preguntas tipadas, mientras que un clasificador fine-tuneado requiere reentrenamiento para cada nuevo conjunto de clases. No se dispone de datos de benchmarks de terceros para establecer una comparación numérica con alternativas.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no produce texto, no hace tool calling y no ejecuta razonamiento multi-paso. Usarlo como sustituto de un LLM en tareas de generación no es viable.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en la model card).
- El rendimiento en ARC-Easy es notablemente inferior (0,602) al del resto de tareas, lo que sugiere menor fiabilidad en razonamiento científico y de sentido común.
- Riesgo de alucinación en el sentido de asignar probabilidades altas a etiquetas incorrectas cuando el texto de entrada queda fuera de la distribución de entrenamiento; conviene calibrar umbrales por caso de uso.
- Al ser un fine-tune sobre una mezcla de datasets públicos, puede heredar sesgos presentes en SST-2, TweetEval, MultiNLI y el resto de corpus utilizados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del modelo; conviene revisar los tres archivos de código incluidos antes de desplegarlo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `convaiinnovations/laya` no tiene licencia indicada en la información disponible, por lo que conviene verificar la cadena de licencias antes de un despliegue en producción.
- No se especifica la longitud máxima de contexto, lo que dificulta planificar el truncado de entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anon767tom/smolaya
- Variante int8: https://huggingface.co/anon767tom/smolaya-int8
- Modelo base: https://huggingface.co/convaiinnovations/laya
