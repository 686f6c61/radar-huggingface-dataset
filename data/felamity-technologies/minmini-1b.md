# Felamity-Technologies/Minmini-1B

## Resumen

Minmini-1B es un modelo de lenguaje de 1.000 millones de parámetros (999.885.952 exactos según safetensors) especializado en tamil, desarrollado por Felamity-Technologies. Se construye como un ajuste fino (fine-tuning) supervisado de google/gemma-3-1b-it, el modelo instructivo de la familia Gemma 3 de Google, y está orientado a conversación en tamil coloquial, tanglish (tamil escrito con caracteres latinos), traducción, transliteración, inferencia de lenguaje natural, comprensión lectora y problemas matemáticos sencillos.

El modelo resuelve el problema de la falta de asistentes conversacionales de tamano reducido que funcionen en tamil hablado real y en tanglish, un registro que los modelos generalistas suelen tratar de forma rígida o formal. Su propuesta es un especialista pequeno que puede desplegarse en hardware modesto (el autor indica que el ajuste se hizo en un portátil) y que mantiene un registro coloquial natural sin renunciar a tareas estructuradas.

Es relevante ahora porque demuestra que un modelo de 1B ajustado con datos cuidadosamente filtrados puede competir en tareas concretas de tamil con modelos cien veces mayores como sarvam-105b, aunque con limitaciones claras de conocimiento general y comprensión. La versión v7 incorpora una etapa de ajuste centrada en mensajes reales de tanglish y conversaciones multi-turno.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text, base google/gemma-3-1b-it) |
| Parámetros totales | 999.885.952 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada (soporte MLX mencionado en tags) |
| Idiomas soportados | Tamil (ta), inglés (en); tanglish como registro |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (librería transformers); tag mlx |
| Tamano del repo | 14.0 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 con aproximadamente 1.000 millones de parámetros. El ajuste fino es supervisado (SFT) en formato de tarea, no se menciona RLHF ni DPO en la información disponible. El entrenamiento se realizó íntegramente en un portátil según el autor, lo que sugiere un coste computacional reducido.

Los datos de entrenamiento combinan varios conjuntos: Divyanshu/indicxnli para inferencia de lenguaje natural, ai4bharat/indic-align y CohereForAI/aya_dataset para alineamiento multilingüe, openai/gsm8k y Vishal0407/GSM8K_TAMIL para matemáticas, suhani-sarvam/google-dakshina para transliteración, vishnu-n/Tanglish-Corpus-185k para tanglish real y jarvisvasu/english-to-colloquial-tamil para traducción inglés-tamil coloquial. La versión v7 anade una etapa específica con unas 8.600 conversaciones de un turno construidas a partir de comentarios reales de tanglish (12.342 de 13.878 mensajes pasaron el filtro de calidad), unas 4.300 conversaciones de dos y tres turnos, y unas 3.800 parejas de traducción inglés-tamil coloquial. Se mezclaron de nuevo los datos de matemáticas, QA, transliteración, traducción y NLI (con 3.000 ejemplos extra de NLI y 1.500 de QA) para evitar el olvido catastrófico; sin esa mezcla, un intento anterior bajó IndicXNLI a 66,5%. También se eliminaron hábitos no deseados como "da"/"bro" no solicitados (unos 5.700 respuestas), consejos de descanso no pedidos y cierres del tipo "anything else?".

## Capacidades

- Generación de texto conversacional en tamil coloquial, tanto en escritura tamil como en tanglish.
- Respuesta en el mismo idioma y registro en que se escribe (inglés, tamil o tanglish) y cambio de idioma a petición.
- Traducción inglés ↔ tamil hablado.
- Transliteración entre tanglish y escritura tamil.
- Inferencia de lenguaje natural (NLI) en tamil.
- Comprensión lectora extractiva (question answering) en tamil.
- Resolución de problemas matemáticos de primaria paso a paso en inglés, tamil y tanglish.
- Conversación multi-turno (hasta dos y tres turnos en los datos de entrenamiento).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada (el base gemma-3-1b-it es multimodal, pero la ficha del ajuste no lo menciona).

## Casos de uso

- Asistente conversacional en tamil coloquial: el modelo puede gestionar chats de atención al cliente o acompañamiento en tamil hablado real y tanglish, respondiendo en el registro del usuario y manteniendo coherencia en conversaciones de varios turnos.
- Traducción inglés-tamil para contenidos locales: útil para localizar documentación, mensajes de producto o comunicaciones internas hacia tamil coloquial, no solo tamil formal.
- Transliteración para entradas de usuario: normalizar mensajes escritos en tanglish a escritura tamil (o al revés) en formularios, chats o sistemas de moderación.
- Comprensión lectora y extracción de respuestas: responder preguntas sobre documentos en tamil en asistentes de FAQ o bases de conocimiento, con un F1 de 45,2 en IndicQA.
- Clasificación e inferencia textual en tamil: tareas de NLI para detección de contradicciones o verificación de afirmaciones en pipelines de moderación o análisis de contenido.
- Tutor de matemáticas básicas: resolver problemas de primaria paso a paso en inglés, tamil o tanglish para aplicaciones educativas de bajo coste.
- Despliegue en hardware modesto: al ser un modelo de 1B, puede ejecutarse en portátiles o GPUs de consumo para prototipos y demos locales, incluyendo el soporte MLX mencionado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Inferencia de lenguaje natural | IndicXNLI (tamil, test, 1.000 pares) | Accuracy (prompt Tamil-Bench) | 73,5 |
| Comprensión lectora extractiva | IndicQA (tamil, 1.000 preguntas) | F1 | 45,2 |
| Comprensión lectora extractiva | IndicQA (tamil, 1.000 preguntas) | Exact match | 39,5 |
| Matemáticas de primaria | GSM8K test (inglés, 1.319 problemas) | Accuracy | 23,7 |
| Matemáticas de primaria (tamil) | GSM8K test en tamil (primeros 250 problemas) | Accuracy | 14,8 |
| Transliteración tanglish a tamil | Dakshina Tamil (250 frases reservadas) | chrF | 51,6 |

El autor compara con sarvam-105b en IndicXNLI (73,5% frente a 58,2%) e IndicQA F1 (45,2 frente a 44,5) con los mismos prompts, y reporta una prueba ciega de naturalidad del tamil hablado (4,95 frente a 4,82 sobre 5). Estos resultados son en formato supervisado y no son directamente comparables con evaluaciones zero-shot de modelos generalistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1B en FP16 se estiman en torno a 2-3 GB de pesos, y menos con cuantización de 8 o 4 bits (no confirmado por el autor).
- GPU recomendadas: no disponible en la información proporcionada; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, por el tamano de 1B parámetros, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: transformers (librería indicada), text-generation-inference (tag), endpoints compatible, MLX (tag); vLLM, llama.cpp u Ollama no se mencionan explícitamente.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Minmini-1B | ~1.000 M | No disponible | gemma | Especialista en tamil coloquial y tanglish |
| sarvam-105b | ~105.000 M | No disponible | No disponible | Modelo generalista indio de gran tamano |
| google/gemma-3-1b-it | ~1.000 M | No disponible | gemma | Modelo base instructivo multilingüe |

El autor compara directamente con sarvam-105b en IndicXNLI e IndicQA y en una prueba ciega de naturalidad, con ventaja de Minmini en NLI y naturalidad y ventaja de sarvam-105b en comprensión y victorias en chats. Frente a su base gemma-3-1b-it, Minmini está especializado en tamil y tanglish, pero no se publican comparaciones directas con el base en la información disponible.

## Limitaciones y advertencias

- Los resultados son supervisados y en formato de tarea: el modelo fue ajustado en esos formatos, mientras que los modelos comparados no, por lo que la comparación no es equivalente a una evaluación zero-shot.
- Es un especialista pequeno, no un asistente general: el autor lo indica explícitamente y reconoce que sarvam-105b entiende más y gana más chats, sobre todo en conocimiento y detalle.
- Riesgo de alucinación y de respuestas genéricas: en la versión v6 el modelo a menudo repetía el mensaje o daba consejos genéricos; v7 lo mejora pero no lo elimina.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: solo tamil e inglés; la longitud de contexto no se especifica.
- Restricciones de licencia: licencia gemma (Gemma Terms of Use), con condiciones de uso comercial que deben revisarse antes de producción.
- Hábitos no deseados parcialmente corregidos: se eliminaron "da"/"bro" no solicitados, consejos de descanso y cierres del tipo "anything else?", pero pueden persistir en casos no cubiertos.
- Datos de entrenamiento generados en parte por sarvam-105b (selección y redacción de respuestas), lo que introduce dependencia de las políticas y sesgos de ese modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Felamity-Technologies/Minmini-1B
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset IndicXNLI: https://huggingface.co/datasets/Divyanshu/indicxnli
- Dataset IndicAlign: https://huggingface.co/datasets/ai4bharat/indic-align
- Dataset Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset GSM8K Tamil: https://huggingface.co/datasets/Vishal0407/GSM8K_TAMIL
- Dataset Dakshina: https://huggingface.co/datasets/suhani-sarvam/google-dakshina
- Dataset Tanglish-Corpus-185k: https://huggingface.co/datasets/vishnu-n/Tanglish-Corpus-185k
- Dataset english-to-colloquial-tamil: https://huggingface.co/datasets/jarvisvasu/english-to-colloquial-tamil
