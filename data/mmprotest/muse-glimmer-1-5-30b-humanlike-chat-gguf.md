# mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF es una cuantización en formato GGUF de un fine-tuning conversacional del modelo Muse-Glimmer 1.5 30B. Lo publica el usuario mmprotest y deriva de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez parte de la arquitectura Muse-Glimmer 1.5 30B de Meta. El objetivo del ajuste es reducir el "tono de asistente" y producir respuestas casuales, breves y con registro de mensajería, orientadas a charla informal, roleplay y conversaciones de personaje.

El modelo tiene 27.854.794.240 parámetros de pesos completos según los metadatos del Hub, se distribuye únicamente en cuantización IQ4_XS (15,22 GB) y está etiquetado como modelo de generación de texto en inglés. La model card indica que el fine-tuning se destiló a partir de las respuestas de LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0, enseñando un registro conversacional más relajado sobre la base Uncensored.

Su relevancia práctica es acotada pero clara: ofrece un modelo de ~28B parámetros ejecutable en una GPU de consumo (la model card cita unos 13,8 GiB de VRAM para modelo y contexto de 4.096 tokens en una RTX 5090) con un comportamiento conversacional medido y documentado, y con integración directa en llama.cpp y SillyTavern. La licencia es no comercial para investigación, lo que limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Muse-Glimmer 1.5 30B de Meta; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como maximo declarado; la prueba de carga documentada usa 4.096 tokens |
| Tipos de cuantizacion | IQ4_XS (unica publicada en este repo) |
| Idiomas soportados | ingles (en) |
| Licencia | other / see-license-and-notice; uso no comercial para investigacion |
| Formato de pesos | GGUF (llama.cpp); existe BF16 safetensors en el repo hermano Muse-Glimmer-1.5-30B-Humanlike-Chat |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Se sabe que la arquitectura procede de Meta (Muse-Glimmer 1.5 30B) y que el punto de partida del ajuste es OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una variante sin censura de ese modelo. El fine-tuning se realizó por destilación: se usaron las respuestas de LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0 como referencia para enseñar un registro conversacional más casual.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La cuantización IQ4_XS se generó con una matriz de importancia (imatrix) incluida en el repositorio, lo que suele mejorar la fidelidad de la cuantización de 4 bits frente a una cuantización sin calibración. La model card menciona "reasoning effort" configurable (bajo en las pruebas), lo que sugiere soporte de un modo de razonamiento ajustable, aunque no se describe su mecanismo.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas deliberadamente breves (media de 7,56 palabras por turno en la evaluación del autor).
- Charla informal, banter y small talk con registro de mensajería (minúsculas, respuestas cortas, ausencia de fórmulas de asistente).
- Roleplay y conversaciones de personaje, con integración documentada en SillyTavern.
- Escritura creativa (etiqueta creative-writing en el Hub).
- Modo de razonamiento con "reasoning effort" ajustable; el autor recomienda nivel bajo para chat ordinario.
- Plantilla de chat incluida; el autor recomienda dejar el system prompt vacío para evitar que reaparezca el tono de asistente.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni soporte multilingüe más allá del inglés.

## Casos de uso

- Chat de personaje y roleplay en local: el modelo está ajustado para responder en pocas palabras y sin fórmulas de asistente, y la model card documenta su uso con SillyTavern mediante conexión OpenAI-compatible a llama-server. Es adecuado porque el ajuste se midió precisamente sobre estilo conversacional.
- Small talk y compañía conversacional: conversaciones multi-turno informales donde se busca un registro humano y breve; la evaluación del autor sobre 412 turnos muestra respuestas de 7,56 palabras de media, lo que encaja con este escenario.
- Escritura creativa de diálogos: generación de intercambios cortos y naturales para guiones, ficción o narrativa interactiva, aprovechando el registro casual aprendido por destilación.
- Prototipado de interfaces conversacionales: pruebas de UX de chat en local con una sola GPU de consumo (unos 13,8 GiB de VRAM con contexto de 4.096 tokens en RTX 5090), antes de invertir en modelos mayores.
- Investigación sobre destilación de estilo: el modelo sirve como caso de estudio de destilación de registro conversacional desde un modelo de referencia (Qwen3.8-27B-Humanlike-Chat-2.0) sobre una base distinta, con métricas de estilo publicadas.
- Evaluación de cuantización IQ4_XS con imatrix: el repo incluye la matriz de importancia y un manifiesto de artefactos con tamaños y checksums, útil para reproducir y comparar la fidelidad de la cuantización de 4 bits.
- Despliegue en entornos sin conexión: al ser GGUF y ejecutarse con llama.cpp, puede correr en estaciones de trabajo aisladas para experimentos de conversación sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente métricas de estilo conversacional sobre turnos retenidos:

| Metrica | Humanlike Chat (este modelo) | Referencia Humanlike Chat 2.0 | Base |
|---|---|---|---|
| Longitud media de respuesta (palabras) | 7,56 | 7,94 | no disponible |
| Turnos con signo de interrogacion | 14,8 % | 11,2 % | no disponible |
| Distancia de estilo superficial a la referencia | reduccion del 87,0 % respecto a la base | — | linea base |

Las mediciones se hicieron sobre 412 turnos retenidos con reasoning effort bajo; la comparación de distancia de estilo usa los 404 turnos con respuestas válidas de los tres modelos. Son mediciones nativas del modelo, no de la versión GGUF cuantizada.

## Requisitos de hardware

- VRAM estimada: unos 13,8 GiB para modelo y contexto de 4.096 tokens con la cuantización IQ4_XS, según la prueba de carga del autor en una RTX 5090.
- GPU recomendadas: RTX 5090 (probado); en general, cualquier GPU con 16 GB de VRAM o más para contexto de 4.096 tokens. Con contextos mayores la VRAM necesaria crece y no se documenta el máximo.
- GPU de consumo: sí cabe en GPU de consumo de gama alta; con 12 GB o menos no hay datos publicados y el margen sería insuficiente para el modelo completo más contexto.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`, build b13468 o posterior con soporte de Muse Glimmer 1.5), SillyTavern como frontend vía API OpenAI-compatible. No se documentan vLLM, Ollama ni TGI para esta cuantización.
- Parámetros de muestreo recomendados por el autor: `--temp 1 --top-p 0.95 --top-k 20 --min-p 0 -c 4096 -ngl 99`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF (este) | 27,85 B | no disponible (prueba a 4.096) | GGUF IQ4_XS | no comercial, investigacion | Destilado de Humanlike Chat 2.0 sobre base Uncensored |
| Muse-Glimmer-1.5-30B-Humanlike-Chat (BF16) | 27,85 B | no disponible | safetensors BF16 | no comercial, investigacion | Version sin cuantizar del mismo ajuste |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~30 B (no confirmado) | no disponible | no disponible | no disponible | Modelo base del fine-tuning |
| LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0 | ~27 B (no confirmado) | no disponible | no disponible | no disponible | Modelo de referencia usado para la destilacion |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la model card indica que la release es para investigación no comercial, aunque los componentes upstream sean Apache 2.0. Cualquier uso en producción requiere revisar LICENSE, NOTICE y USAGE_POLICY.md.
- Solo inglés: el modelo está etiquetado únicamente para inglés; no hay garantías de calidad en castellano ni en otros idiomas.
- Base "uncensored": el ajuste parte de una variante sin censura, por lo que puede producir contenido sensible o inapropiado sin las salvaguardas habituales; requiere moderación propia en cualquier despliegue.
- Riesgo de alucinación: no hay evaluación de fidelidad factual; el ajuste prioriza estilo conversacional sobre precisión, y el autor recomienda no usar prompts de asistente orientados a exactitud.
- Estilo dependiente de la configuración: un system prompt genérico de asistente hace reaparecer el tono formal (el autor documenta el caso "I'm good, thanks. How's your day going?"); el comportamiento esperado exige system prompt vacío y reasoning effort bajo.
- Contexto máximo no documentado: solo se valida una carga de 4.096 tokens; no hay datos sobre el límite real de contexto ni sobre su degradación.
- Una sola cuantización: solo se publica IQ4_XS, sin alternativas de mayor o menor precisión en este repo.
- Sin benchmarks estándar: no hay MMLU, HumanEval ni similares, por lo que no se puede comparar en tareas de razonamiento, código o matemáticas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF
- Repo BF16 safetensors: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat
- Modelo base del fine-tuning: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo de referencia de la destilacion: https://huggingface.co/LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0
- Arquitectura original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF/blob/main/NOTICE
- Politica de uso: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat-GGUF/blob/main/USAGE_POLICY.md
- Documentacion de SillyTavern: https://docs.sillytavern.app/usage/api-connections/openai/
- Contacto del autor: simon@latentport.com
