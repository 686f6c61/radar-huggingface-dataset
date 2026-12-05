# Ainvest-World/Ainvest-Decision-31b-v2.0

## Resumen

Ainvest-Decision-31b-v2.0 es un modelo de decisión tipada derivado de google/gemma-4-31B-it, desarrollado por Ainvest-World. A diferencia de un modelo generativo convencional, no produce texto libre: puntúa un conjunto de opciones suministradas por el usuario mediante la lectura nativa de logits en el token de etiqueta situado tras `Answer:`. Esto lo convierte en un componente especializado para tareas de clasificación y elección entre alternativas dentro de pipelines de decisión automatizada.

El modelo parte de la arquitectura nativa `Gemma4ForConditionalGeneration` (aproximadamente 31 273 millones de parámetros) y se publica en bfloat16 sin cuantización ni reconversión de pesos. Ainvest-World ha realizado un ajuste fino de todos los parámetros del backbone lingüístico, manteniendo congelados los embeddings de tokens y la cabeza de salida, sobre más de 2 millones de ejemplos de decisión textual supervisados con etiquetas suaves generadas por modelos profesor.

La novedad principal de esta versión es el modo "read twice": para preguntas completas de hasta 3000 tokens (contados antes de la repetición), el modelo duplica el estado, las instrucciones, la pregunta y las opciones, lo que permite una segunda pasada de atención sobre la misma información antes de emitir la decisión. Soporta dos tipos de pregunta (`choice` con entre 2 y 255 opciones, y `noul` con probabilidad de verdadero), hasta 64 preguntas por petición y un límite de 262 144 tokens por pregunta. La licencia es Apache 2.0 y el modelo está pensado exclusivamente para texto: no se ha entrenado ni evaluado para visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención completa/deslizante (Gemma4ForConditionalGeneration) |
| Parametros totales | 31.273.086.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens por pregunta (incluyendo repeticiones, estado, pregunta, opciones y plantilla) |
| Tipos de cuantizacion | bfloat16 nativo; no se publican versiones cuantizadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards, ~62,55 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura nativa de Gemma 4 31B IT: transformer causal con atención completa y deslizante, aproximadamente 31 000 millones de parámetros y una cabeza de lectura de etiqueta nativa tras el token `Answer:`, con el soft-cap de logits original del checkpoint. La inferencia no genera tokens de respuesta: se calcula una softmax en FP64 sobre los logits de las etiquetas válidas de las opciones, y se devuelve la opción seleccionada junto con todas las probabilidades. El empaquetado causal nativo aísla cada pregunta, reinicia sus posiciones y lee únicamente etiquetas de opción válidas; no se emplea caché KV, fusión de pesos en tiempo de servicio ni repetición de capas intermedias.

El entrenamiento consistió en un ajuste fino de todos los parámetros del backbone lingüístico (embeddings y cabeza de salida congelados) sobre más de 2 millones de ejemplos de decisión textual limpios, supervisados con etiquetas suaves (distribuciones de probabilidad sobre las opciones) generadas por modelos profesor. El renderizado de chat sigue el estilo KnowLine con el modo thinking deshabilitado. El modo "read twice" duplica la entrada completa cuando el prompt de una sola lectura no supera los 3000 tokens; la segunda copia comienza con la frase `Read the same input again before answering:`. Los turnos de sistema no se repiten y las temperaturas específicas de KnowLine no se aplican a estos pesos.

## Capacidades

- Decisión tipada entre opciones: soporta preguntas de tipo `choice` con entre 2 y 255 opciones y devuelve la opción elegida junto con la distribución completa de probabilidades.
- Evaluación de verdad: soporta preguntas de tipo `noul` que devuelven la probabilidad de que la afirmación sea verdadera.
- Procesamiento por lotes: hasta 64 preguntas por petición, evaluadas de forma independiente y devueltas bajo sus claves originales.
- Modo "read twice": segunda lectura del estado, instrucciones, pregunta y opciones para prompts de hasta 3000 tokens, lo que mejora la fidelidad de la decisión en entradas cortas.
- Contexto largo: hasta 262 144 tokens por pregunta, incluyendo repeticiones y plantilla; si alguna pregunta excede el límite, la petición completa se rechaza sin truncar.
- Integración con el kit Decision Index mediante un adaptador que hereda de su clase Engine.
- Interfaz CLI (`ainvest-decision`) y API Python (`AinvestDecisionEngine`) para inferencia por lotes.
- Sin soporte de tool calling, agentes multi-paso, visión, audio ni generación de texto libre: el modelo solo puntúa opciones suministradas.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de categorías predefinidas, y devuelve la categoría más probable junto con la distribución completa, lo que permite umbrales de confianza y escalado a revisión humana.
- Enrutamiento de consultas en pipelines RAG: dado un estado conversacional y una lista de intenciones (buscar, resumir, escalar, responder), el modelo elige la acción adecuada sin generar texto, reduciendo la latencia frente a un LLM generativo.
- Moderación de contenido con criterios múltiples: se plantean preguntas `noul` independientes (¿es spam?, ¿contiene datos personales?, ¿es ofensivo?) sobre el mismo texto y se obtienen probabilidades calibradas para cada criterio.
- Evaluación automática de respuestas: dado un par pregunta-respuesta y una escala de opciones de calidad, el modelo puntúa la respuesta como juez dentro de un pipeline de evaluación, con la ventaja de que la salida es una distribución sobre etiquetas y no texto libre.
- Toma de decisiones en agentes: integrado como cabecera de decisión, el modelo selecciona entre herramientas o acciones disponibles a partir del estado actual, con soporte de hasta 64 subpreguntas por petición para descomponer una decisión compleja.
- Análisis de documentos largos: con 262 144 tokens de contexto por pregunta, puede decidir sobre contratos, informes o expedientes completos sin truncar, manteniendo todas las opciones suministradas.
- Verificación de hechos binaria: preguntas `noul` sobre afirmaciones extraídas de un texto para calcular la probabilidad de veracidad en sistemas de control de calidad documental.

## Benchmarks y rendimiento

| Metrica | Valor | Suite |
|---|---:|---|
| Public Decision Index | 71,58 | Decision Index public 0.3 (aceptado por el board 0.4) |
| Public Raw Index | 78,19 | Decision Index public 0.3 |

Los resultados corresponden a ejecuciones públicas existentes, no a una puntuación Full asignada por los mantenedores; la puntuación Full 0.4 se calcula sobre tests privados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en bfloat16 ocupa aproximadamente 62,55 GB, por lo que se necesitan al menos 64 GB de VRAM para cargarlo sin cuantización; el consumo real crece con la longitud de entrada (hasta 262 144 tokens por pregunta).
- GPU recomendadas: NVIDIA H200 (entorno validado) y NVIDIA H100 (carga y ejemplo del CLI verificados). Para contextos largos se recomienda H100/H200 de 80 GB o superiores.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) sin cuantización, y no se publican versiones cuantizadas.
- Opciones de despliegue: paquete Python propio (`ainvest_decision.engine.AinvestDecisionEngine`), CLI `ainvest-decision` y adaptador para el kit Decision Index. El entorno validado incluye Python 3.12, PyTorch 2.14.0+cu126, Transformers 5.17.0, FlashAttention 2.8.3.post2, Triton 3.8.0 y `accelerate==1.15.0` para carga con `device_map`.
- Latencia y throughput: no disponibles. El motor admite `batch_size=16`, `batch_tokens=16384` y `sort_window=128` como valores de ejemplo, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Ainvest-Decision-31b-v2.0 | 31,3 B | 262.144 tokens por pregunta | Decisión tipada sobre opciones | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it (base) | ~31 B | no disponible | Generación de texto e imagen | Términos de Gemma | Hugging Face |
| KnowLine-31B-Gen1.5 | ~31 B | no disponible | Decisión con renderizado de chat | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de decisión tipada) no está disponible en la información proporcionada. El modelo base Gemma 4 31B IT es generativo y multimodal, mientras que Ainvest-Decision-31b-v2.0 es exclusivamente textual y no genera respuestas.

## Limitaciones y advertencias

- Solo texto: no se ha entrenado ni evaluado para visión o vídeo, pese a heredar la arquitectura multimodal del modelo base.
- Solo inglés: el soporte multilingüe no está declarado.
- No genera texto libre: únicamente puntúa opciones suministradas; no sirve para tareas de generación, resumen o diálogo abierto.
- Riesgo de sesgo heredado del modelo base y de los modelos profesor que generaron las etiquetas suaves; no se documentan evaluaciones de sesgo.
- Riesgo de calibración imperfecta: las probabilidades devueltas dependen de la softmax sobre las etiquetas y pueden no estar calibradas para dominios fuera de la distribución de entrenamiento.
- Si una sola pregunta de la petición excede los 262 144 tokens o no es soportada, la petición completa se rechaza sin truncar; conviene validar longitudes antes del envío.
- El modo "read twice" solo se aplica a preguntas de hasta 3000 tokens; en entradas más largas se realiza una única lectura.
- La puntuación Public Decision Index no equivale a la puntuación Full de los mantenedores; para reproducibilidad debe fijarse el commit SHA indicado en la submission.
- Requiere un entorno de dependencias específico (PyTorch 2.14.0+cu126, Transformers 5.17.0, FlashAttention 2.8.3.post2); versiones distintas no están validadas.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Gemma 4 31B IT de Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ainvest-World/Ainvest-Decision-31b-v2.0
- Resultados públicos del Decision Index: https://huggingface.co/datasets/Ainvest-World/Ainvest-Decision-31b-v2.0-decision-index-results/tree/main/runs/gemma-b4857
- Kit Decision Index: https://github.com/apolinario/decision-index
- Submission del Decision Index: https://github.com/apolinario/decision-index/pull/431
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- KnowLine (referencia de renderizado): https://huggingface.co/PelaAI/KnowLine-31B-Gen1.5
