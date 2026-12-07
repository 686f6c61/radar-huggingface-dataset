# Felamity-Technologies/Minmini-1B

## Resumen

Minmini-1B (மின்மினி, "luciérnaga" en tamil) es un modelo de lenguaje de aproximadamente 1.000 millones de parámetros especializado en tamil, tanglish (tamil escrito con caracteres latinos) y conversación coloquial. Lo desarrolla Felamity-Technologies mediante fine-tuning supervisado de google/gemma-3-1b-it, y su propuesta central es ofrecer un asistente conversacional en tamil de bolsillo que funciona en hardware de consumo, incluso en un portátil, con resultados declarados que superan a modelos mucho mayores en tareas específicas de tamil.

El modelo se posiciona como un especialista, no como un asistente general: cubre inferencia de lenguaje natural, comprensión lectora extractiva, traducción inglés-tamil, transliteración entre tanglish y escritura tamil, y problemas matemáticos de primaria con razonamiento paso a paso. La versión v6 incorpora etapas adicionales de fine-tuning centradas en responder en el idioma del usuario, mantener coherencia multi-turno, interpretar escritura descuidada y eliminar auto-referencias no solicitadas.

Su relevancia actual radica en la combinación de tamaño reducido, licencia Gemma y soporte de despliegue en MLX (Apple Silicon) y transformers, lo que lo hace viable para aplicaciones locales y de baja latencia en comunidades tamilhablantes, un nicho escasamente cubierto por modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), fine-tuning de google/gemma-3-1b-it |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo incluye safetensors; se menciona soporte MLX) |
| Idiomas soportados | tamil (ta), ingles (en), tanglish |
| Licencia | gemma |
| Formato de pesos | safetensors (transformers); soporte MLX citado en tags |

## Arquitectura y entrenamiento

Minmini-1B es un transformer decoder-only basado en la familia Gemma 3 (variante de texto, `gemma3_text`), inicializado desde google/gemma-3-1b-it y ajustado mediante fine-tuning supervisado (SFT), sin que la model card mencione RLHF ni DPO. El entrenamiento se realizó íntegramente en un portátil, según declara el autor, lo que condiciona el volumen de datos y el número de etapas.

Los datos de entrenamiento combinan varios conjuntos: Divyanshu/indicxnli para inferencia de lenguaje natural, ai4bharat/indic-align y CohereForAI/aya_dataset para alineamiento y conversación, openai/gsm8k y Vishal0407/GSM8K_TAMIL para matemáticas en inglés y tamil, y suhani-sarvam/google-dakshina para transliteración. La versión v6 añade tres etapas cortas: aproximadamente 2.000 intercambios cotidianos escritos por sarvam-105b en inglés, tamil hablado y tanglish con el mismo contenido, más 1.200 chats con cambio de idioma entre turnos; unos 1.400 diálogos coherentes de 3 a 5 turnos con dependencias entre turnos; y unas 1.100 preguntas reescritas con escritura descuidada. También se incorporaron 316 palabras y expresiones coloquiales tamiles, filtradas por aparición en al menos dos generaciones independientes para evitar invenciones de slang, y se eliminaron de los datos de chat las auto-referencias a ser una IA salvo que el usuario preguntara por el asistente. En la última etapa se remezclaron a mayor tasa los datos de matemáticas, QA, transliteración, traducción y NLI para preservar las habilidades de tarea.

## Capacidades

- Generación de texto conversacional en tamil coloquial, tamil formal, inglés y tanglish.
- Inferencia de lenguaje natural (NLI) en tamil.
- Comprensión lectora extractiva (question answering) sobre pasajes en tamil.
- Traducción inglés↔tamil.
- Transliteración entre tanglish y escritura tamil.
- Resolución de problemas matemáticos de primaria con razonamiento paso a paso en inglés, tamil y tanglish.
- Respuesta en el idioma del usuario y cambio de idioma a petición, incluidas peticiones indirectas.
- Coherencia multi-turno con seguimiento de referencias ("andha kovil", "second one") y peticiones de formato ("short ah sollu").
- Interpretación de escritura descuidada o abreviada típica de mensajería.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente en tamil para empresas locales: el modelo puede gestionar conversaciones multi-turno en tamil coloquial y tanglish, respondiendo en el registro del usuario, lo que encaja con clientes que escriben como hablan.
- Asistentes de mensajería para comunidades tamilhablantes: integrado en un bot de chat, interpreta mensajes abreviados y con errores tipográficos ("wat can u do", "aprm") y mantiene el hilo de la conversación.
- Traducción y localización de contenido: traducción inglés↔tamil y conversión de tanglish a escritura tamil para normalizar textos generados por usuarios en redes sociales o formularios.
- Transliteración en pipelines de datos: conversión automática de mensajes en tanglish a tamil estándar para su posterior procesamiento o análisis, con un chrF de 51,3 en el conjunto de evaluación Dakshina.
- Educación primaria: resolución guiada de problemas matemáticos paso a paso en tamil e inglés, útil para tutores o aplicaciones de refuerzo escolar.
- Extracción de respuestas sobre documentos en tamil: QA extractiva sobre pasajes para buscadores internos o sistemas de preguntas frecuentes, con F1 de 46,8 en IndicQA.
- Clasificación de pares de frases: NLI en tamil para moderación, detección de duplicados o verificación de implicación entre textos.
- Despliegue local en portátiles Apple Silicon: al ser un modelo de 1B con soporte MLX, permite prototipos y demos sin infraestructura de GPU en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Las comparaciones con Sarvam, Gemini y Claude proceden de la model card y deben interpretarse con cautela, ya que Minmini fue fine-tuneado en los formatos de estas tareas mientras que los modelos comparados no.

| Tarea | Conjunto de evaluación | Métrica | Minmini-1B |
|---|---|---|---|
| Inferencia de lenguaje natural | IndicXNLI (tamil, test, 1.000 pares) | Accuracy (prompt Tamil-Bench) | 73,3 |
| Question answering extractiva | IndicQA (tamil, 1.000 preguntas) | F1 | 46,8 |
| Question answering extractiva | IndicQA (tamil, 1.000 preguntas) | Exact match | 39,3 |
| Matemáticas de primaria | GSM8K test (inglés, primeros 250 problemas) | Accuracy | 28,4 |
| Matemáticas de primaria (tamil) | GSM8K test en tamil (primeros 250 problemas) | Accuracy | 12,4 |
| Transliteración tanglish a tamil | Dakshina Tamil (250 frases reservadas) | chrF | 51,3 |

La model card declara además, con prompts de Tamil-Bench, un 79,0% en inferencia de lenguaje natural y un F1 de 54,3 en IndicQA, y afirma superar a Sarvam de 105.000 millones de parámetros (73,3% frente a 58,2% en IndicXNLI; F1 46,8 frente a 44,5 en IndicQA) con las mismas prompts. También incluye evaluaciones cualitativas de chat puntuadas por sarvam-105b: en la prueba coloquial de 140 prompts, v6 obtiene 4,46 en coloquialidad, 4,54 en relevancia y 4,72 en fluidez sobre 5, con un 1,4% de respuestas atascadas repitiendo una frase; en la prueba de chat real de 62 prompts, 3,90 en comprensión de mensajes descuidados y 3,50 en chats que dependen de turnos anteriores, con un 0% de auto-referencias a ser una IA no solicitadas.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16, aproximadamente 2 GB solo para parámetros, más overhead de activaciones y caché KV; en cuantización de 8 bits alrededor de 1 GB y en 4 bits alrededor de 0,6-0,8 GB, aunque la model card no detalla esquemas de cuantización concretos.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar el modelo en precisión reducida; A100 y H100 no son necesarias y solo aportarían throughput elevado en serving por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores; también en Apple Silicon mediante MLX, que es el entorno en el que se entrenó según el autor.
- Opciones de despliegue: transformers y text-generation-inference (tags del repo), endpoints compatibles, MLX para Apple Silicon; llama.cpp, Ollama o vLLM no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minmini-1B | ~1.000 M | no disponible | Tamil coloquial, tanglish, QA, NLI, matemáticas | gemma | Hugging Face |
| google/gemma-3-1b-it (base) | ~1.000 M | no disponible | Asistente general multilingüe | gemma | Hugging Face |
| Sarvam (modelo de 105.000 M citado en la model card) | 105.000 M | no disponible | Modelo indio de gran escala | no disponible en la información | no disponible en la información |
| Gemini 3.8 Flash / Claude Sonnet 5.5 (citados en la model card) | no disponible | no disponible | Asistentes generales propietarios | propietaria | API |

La comparación con Sarvam, Gemini y Claude procede exclusivamente de la model card del autor y se basa en prompts de Tamil-Bench; no se dispone de evaluaciones independientes que la confirmen.

## Limitaciones y advertencias

- Es un especialista, no un asistente general: su rendimiento fuera de las tareas de tamil, tanglish, traducción, transliteración, QA, NLI y matemáticas básicas no está documentado y probablemente sea limitado.
- Los benchmarks son supervisados y en formato: el modelo fue fine-tuneado en los formatos exactos de las tareas evaluadas, mientras que los modelos comparados no, lo que infla la comparación.
- Los resultados del model-index están marcados como no verificados; no hay evaluación independiente.
- Riesgo de alucinación en matemáticas y QA, especialmente en tamil: la precisión en GSM8K en tamil es del 12,4%, muy inferior al 28,4% en inglés.
- La ventana de contexto no está documentada, lo que dificulta planificar conversaciones o documentos largos.
- El vocabulario coloquial se construyó con generaciones de sarvam-105b y un filtro de repetición; puede contener expresiones inventadas o poco naturales pese al filtrado.
- El modelo se entrenó en un portátil, lo que limita el volumen y la diversidad de datos frente a modelos entrenados a mayor escala.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google, que imponen restricciones y obligaciones de atribución; conviene revisarlos antes de desplegar en producción.
- No se documentan sesgos específicos, pero al derivar de Gemma 3 y de datos generados por sarvam-105b puede heredar sesgos de ambos.
- No se menciona soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran invocación de funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Felamity-Technologies/Minmini-1B
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset IndicXNLI: https://huggingface.co/datasets/Divyanshu/indicxnli
- Dataset IndicAlign: https://huggingface.co/datasets/ai4bharat/indic-align
- Dataset Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset GSM8K en tamil: https://huggingface.co/datasets/Vishal0407/GSM8K_TAMIL
- Dataset Dakshina: https://huggingface.co/datasets/suhani-sarvam/google-dakshina
- Dataset IndicQA: https://huggingface.co/datasets/ai4bharat/IndicQA
