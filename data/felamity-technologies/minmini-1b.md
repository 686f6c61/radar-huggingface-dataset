# Felamity-Technologies/Minmini-1B

## Resumen

Minmini-1B (மின்மினி, "luciérnaga") es un modelo de lenguaje de 1.000 millones de parámetros especializado en tamil, desarrollado por Felamity-Technologies mediante ajuste fino supervisado de Google Gemma-3-1B-IT. Su objetivo es cubrir un nicho que los modelos generalistas desatienden: conversación en tamil coloquial y en tanglish (tamil escrito con alfabeto latino), traducción y transliteración entre ambos registros, inferencia en lenguaje natural y respuesta a preguntas extractivas en tamil. Se entrenó íntegramente en un único portátil, lo que lo convierte en un caso poco habitual de especialización lingüística de bajo coste.

La versión v8 añade una etapa de calibración orientada a reducir alucinaciones: el modelo declina responder cuando no sabe, en lugar de inventar datos. Según el autor, supera a Sarvam de 105.000 millones de parámetros en inferencia en tamil (74,0 % frente a 58,2 % en IndicXNLI) y lo iguala en comprensión lectora (F1 de 44,8 frente a 44,5 en IndicQA), con un tamaño 100 veces menor. No obstante, estos resultados son supervisados y en formato de tarea, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante `gemma3_text`) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el autor menciona soporte MLX) |
| Idiomas soportados | Tamil (`ta`), ingles (`en`), tanglish (tamil en alfabeto latino) y tamil coloquial |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-3-1b-it |
| Tamano del repositorio | 16,0 GB |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |

## Arquitectura y entrenamiento

El modelo parte de Gemma-3-1B-IT, un transformer decoder-only denso de aproximadamente 1.000 millones de parámetros, y se ajusta mediante supervisión (SFT) en varias etapas sobre un conjunto de datos especializado en tamil y tanglish. Los datasets citados en la model card incluyen IndicXNLI, Indic-Align, Aya Dataset, GSM8K, GSM8K en tamil, Google Dakshina, Tanglish-Corpus-185k y un corpus de traducción de inglés a tamil coloquial.

La etapa más reciente (v8) introduce un proceso de calibración con datos generados por Sarvam-105B: 2.759 preguntas con respuesta correcta breve en el idioma del usuario, 1.373 preguntas con una respuesta honesta de "no estoy seguro" sin afirmar ningún hecho, 1.136 reformulaciones con escritura laxa y 2.066 consultas sobre significados de 773 palabras tamil cotidianas. Las respuestas de referencia se verificaron a ciegas con Sarvam-105B y se descartaron las discrepancias. Los datos de chat, matemáticas, QA, NLI, traducción y transliteración de la etapa 14 se reutilizaron con el doble de volumen que los nuevos. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en tamil coloquial ("enna panra", "saaptiya") y en tanglish.
- Respuesta en el idioma y registro del usuario (inglés, escritura tamil o tanglish), con cambio de idioma a petición.
- Traducción inglés-tamil en ambos sentidos.
- Transliteración entre tanglish y escritura tamil.
- Inferencia en lenguaje natural (NLI) y respuesta a preguntas extractivas en tamil.
- Resolución de problemas matemáticos de primaria paso a paso en inglés, tamil y tanglish.
- Calibración: declina responder cuando no tiene certeza, en lugar de inventar hechos.
- Cita de kurals famosos del Thirukkural con su significado.
- No dispone de visión, audio, tool calling ni capacidades de agente multi-paso según la información disponible.

## Casos de uso

- Atención al cliente en tamil coloquial: el modelo gestiona conversaciones cotidianas en el registro real de los usuarios tamil, tanto en escritura tamil como en tanglish, lo que reduce la fricción en canales de mensajería.
- Transliteración en pipelines de normalización: convierte mensajes escritos en tanglish a escritura tamil (chrF de 52,7 en Dakshina) para alimentar sistemas posteriores de análisis o indexación.
- Traducción inglés-tamil en soporte documental: útil para adaptar documentación técnica o avisos a tamil, siempre con revisión humana por el riesgo de alucinación.
- Clasificación de relaciones textuales en tamil: con un 74 % de precisión en IndicXNLI, sirve para tareas de detección de contradicción o implicación en contenidos tamil.
- Respuesta a preguntas extractivas sobre documentos en tamil: con F1 de 44,8 en IndicQA, puede integrarse en asistentes de lectura de contratos, formularios o normativa en tamil.
- Asistente educativo de matemáticas básicas: explica problemas de primaria paso a paso en inglés, tamil o tanglish (23 % en GSM8K inglés, 12 % en tamil), adecuado para refuerzo escolar con supervisión.
- Consulta de significados de palabras tamil cotidianas: responde preguntas del tipo "X english la enna" o "X-க்கு அர்த்தம் என்ன" con un 22,4 % de acierto en palabras no vistas, útil como apoyo léxico con verificación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Inferencia en lenguaje natural | IndicXNLI (tamil, test, 1.000 pares) | Accuracy (prompt Tamil-Bench) | 74,0 |
| Respuesta a preguntas extractivas | IndicQA (tamil, 1.000 preguntas) | F1 | 44,8 |
| Respuesta a preguntas extractivas | IndicQA (tamil, 1.000 preguntas) | Exact match | 38,9 |
| Matematicas de primaria (ingles) | GSM8K test (1.319 problemas) | Accuracy | 23,0 |
| Matematicas de primaria (tamil) | GSM8K_TAMIL (primeros 250 problemas) | Accuracy | 12,0 |
| Tanglish a escritura tamil | Dakshina Tamil (250 frases reservadas) | chrF | 52,7 |

Prueba de hechos v8 frente a v7 (684 preguntas reservadas, 228 en cada idioma, evaluadas por Sarvam-105B):

| Metrica | v8 | v7 |
|---|---|---|
| Correctas | 20,2 % | 19,4 % |
| Responde "no estoy seguro" | 39,8 % | 1,3 % |
| Incorrectas | 40,1 % | 79,2 % |
| Significados de palabras cotidianas correctos (228 preguntas, 81 palabras reservadas) | 22,4 % | 12,7 % |

El autor compara con Sarvam-105B: IndicXNLI 58,2 % y IndicQA F1 44,5 con los mismos prompts. También cita puntuaciones en ítems del leaderboard Tamil-Bench de 81,0 % en NLI y F1 45,1 en comprensión lectora, por encima de Gemini 3.8 Flash y Claude Sonnet 5.5 en esos ítems. Todos estos resultados son supervisados y en formato de tarea, por lo que no son directamente comparables con evaluaciones zero-shot.

## Requisitos de hardware

- VRAM estimada: alrededor de 2 GB en FP16/BF16 para los 1.000 millones de parámetros, más la memoria del contexto y del runtime; en cuantización de 4 bits cabría en torno a 1 GB. El repositorio ocupa 16,0 GB, lo que sugiere la presencia de múltiples revisiones o artefactos adicionales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o GPU de datacenter como A100 o H100 funcionan sin problema, aunque estas últimas están sobredimensionadas para un modelo de 1B.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más, e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles del Hub y MLX (citado en las etiquetas). No se confirma disponibilidad de GGUF ni de Ollama en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IndicXNLI (tamil) | IndicQA F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Minmini-1B | ~1B | No disponible | 74,0 % | 44,8 | Gemma | Hugging Face |
| Sarvam-105B | 105B | No disponible | 58,2 % | 44,5 | No disponible | No disponible |
| Gemma-3-1B-IT (base) | ~1B | No disponible | No disponible | No disponible | Gemma | Hugging Face |

La comparación con Sarvam-105B procede del propio autor y emplea prompts idénticos, pero Minmini está ajustado en formato mientras que Sarvam no. Frente a su modelo base Gemma-3-1B-IT, Minmini añade especialización en tamil coloquial, tanglish y calibración, a costa de un rendimiento generalista inferior.

## Limitaciones y advertencias

- No es una fuente de hechos: en la prueba de hechos v8 solo acierta el 20,2 % de las preguntas reservadas y falla el 40,1 %.
- Los benchmarks son supervisados y en formato de tarea; no reflejan rendimiento zero-shot ni generalista.
- El modelo está especializado en tamil y tanglish; su rendimiento en otras lenguas no está documentado.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución según los Gemma Terms of Use; es necesario revisarlos antes de desplegar en producción.
- La longitud de contexto no está documentada en la información disponible.
- Los datos de calibración se generaron con Sarvam-105B como profesor, lo que puede introducir sesgos y errores heredados del modelo docente.
- El autor advierte explícitamente de que es un especialista pequeño, no un asistente general.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Felamity-Technologies/Minmini-1B
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Colección Thirukkural citada: https://github.com/tk120404/thirukkural
- Dataset IndicXNLI: https://huggingface.co/datasets/Divyanshu/indicxnli
- Dataset Indic-Align: https://huggingface.co/datasets/ai4bharat/indic-align
- Dataset Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset GSM8K_TAMIL: https://huggingface.co/datasets/Vishal0407/GSM8K_TAMIL
- Dataset Google Dakshina: https://huggingface.co/datasets/suhani-sarvam/google-dakshina
- Dataset Tanglish-Corpus-185k: https://huggingface.co/datasets/vishnu-n/Tanglish-Corpus-185k
- Dataset english-to-colloquial-tamil: https://huggingface.co/datasets/jarvisvasu/english-to-colloquial-tamil
