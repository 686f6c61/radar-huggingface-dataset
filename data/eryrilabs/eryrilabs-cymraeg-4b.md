# EryriLabs/EryriLabs-cymraeg-4B

## Resumen

EryriLabs-cymraeg-4B es un ajuste fino en galés del modelo Gemma 4 E4B, desarrollado por EryriLabs. Se trata de una ronda adicional de instruction-tuning sobre `EryriLabs/gemma-4-e4b-cymraeg-v4`, orientada a corregir las debilidades de esa versión: respuestas de sí/no en galés (Ydw, Nac oes, Na fydd, Do, Naddo), inferencia en lenguaje natural, reconocimiento de lenguaje soez y clasificación de si una palabra o frase es galesa.

El modelo se distribuye con los pesos fusionados en bf16 y el adaptador LoRA en `adapters/sft-v6`, además de una cuantización Q8_0 GGUF en un repositorio separado. Según el recuento de safetensors, los pesos suman 8.612.189.472 parámetros, aunque el autor lo comercializa como "4B efectivos", lo que sugiere una arquitectura con cómputo efectivo reducido respecto al total almacenado.

Es relevante para quienes trabajan con lenguas de bajos recursos: demuestra que un ajuste QLoRA de una sola época sobre una RTX 3090 (1 h 40 min, 32.094 filas) puede mejorar de forma medible tareas concretas de galés, aunque con sacrificios en otras (TruthfulQA, juicio gramatical, traducción legislativa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B, `Gemma4ForConditionalGeneration`); ajuste LoRA sobre proyecciones de atención y MLP del modelo de lenguaje |
| Parametros totales | 8.612.189.472 (según safetensors); denominado "4B efectivos" por el autor |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados); Q8_0 GGUF (repositorio separado); base entrenada en 4-bit (QLoRA) |
| Idiomas soportados | galés (cy), inglés (en) |
| Licencia | CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (transformers); GGUF en `EryriLabs/EryriLabs-cymraeg-4B-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B, un transformer multimodal (image-text-to-text) con un tamaño efectivo de 4B según el autor. Sobre los pesos fusionados de la versión v4 se aplicó una época de QLoRA: base en 4 bits, rango 64, alpha 64, sobre las proyecciones de atención y MLP del modelo de lenguaje, con learning rate 8e-5, decaimiento coseno, 3 % de warmup, batch efectivo 16 y pérdida calculada solo en los turnos del asistente. El entrenamiento se completó en una RTX 3090 en aproximadamente 1 hora y 40 minutos con 32.094 filas.

La composición del dataset es específica por tarea: 6.000 instrucciones generales (BangorAI/alpaca-cy-1), 4.500 formas de respuesta sí/no generadas, 2.721 pares de NLI traducidos automáticamente desde MultiNLI (excluyendo el género de ficción), 2.651 problemas matemáticos traducidos de GSM8K más ejemplos generados, 2.500 pares gramaticales/no gramaticales con un error insertado por regla, 2.500 ejemplos de mutaciones, 2.000 de identificación de palabras galesas, 2.000 de vocabulario y dialecto, 1.600 de lenguaje soez compilados a mano, 372 de topónimos galeses y unas 5.250 de respuestas habladas, multiturno, registro, formato, identidad, modismos, cartas y respuestas ancladas en contexto. Las filas de NLI y matemáticas fueron traducidas por un pipeline automático y filtradas por reglas; una revisión automatizada de 70 filas detectó un 3 % con respuesta rota y un 30 % con fallos menores de redacción. Ningún hablante nativo ha revisado esos datos ni la lista de palabras soeces.

## Capacidades

- Generación de texto conversacional en galés e inglés, con soporte de plantilla de chat (`apply_chat_template`) y modo thinking desactivable (`enable_thinking=False`).
- Respuestas de sí/no en galés con formas nativas (Ydw, Nac oes, Na fydd, Do, Naddo), incluyendo polaridad explícita o implícita.
- Inferencia en lenguaje natural (NLI) en galés, entrenada sobre MultiNLI traducido.
- Problemas matemáticos de enunciado (GSM8K traducido y ejemplos generados).
- Juicio de gramaticalidad y corrección de mutaciones galesas.
- Identificación de si una palabra o frase es galesa; vocabulario y variación dialectal.
- Reconocimiento de lenguaje soez y argot vulgar.
- Topónimos galeses estándar (rendimiento limitado, puntuación 13).
- Capacidad multimodal heredada del base Gemma 4 (image-text-to-text), aunque el ajuste se centra en texto.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo thinking está disponible pero desactivado en las evaluaciones publicadas.

## Casos de uso

- Atención al cliente en galés: el modelo gestiona conversaciones multiturno y respuestas de sí/no con formas nativas correctas, adecuado para servicios públicos bilingües de Gales que necesiten respuestas breves y naturales.
- Moderación de contenido en comunidades galesas: la mejora en reconocimiento de lenguaje soez (de 5 a 53 en la suite correspondiente) permite filtrar o marcar mensajes vulgares en foros y redes.
- Verificación de textos administrativos: la capacidad de juzgar gramaticalidad (aunque limitada) y detectar mutaciones sirve como primera pasada en la revisión de documentos oficiales antes de la revisión humana.
- Clasificación de idioma a nivel de palabra o frase: útil para pipelines de normalización de corpus que mezclan galés e inglés y necesitan etiquetar segmentos.
- Resolución de problemas matemáticos escolares en galés: los ejemplos de GSM8K traducidos permiten usarlo en herramientas educativas de refuerzo para estudiantes galeses, con supervisión por la tasa de error de traducción.
- Asistente de vocabulario y dialecto: consultas sobre variantes dialectales y léxico galés apoyadas en el lexicon de Bangor, útil en aplicaciones de aprendizaje de lengua.
- Generación de respuestas ancladas en contexto (RAG ligero): las filas de respuestas basadas en contexto permiten construir asistentes documentales en galés, siempre que se validen los hechos por la tendencia a la alucinación señalada por el autor.

## Benchmarks y rendimiento

Resultados en CymraegBench v0.1, ejecutados localmente sobre el GGUF Q8_0 con llama.cpp, hasta 100 casos por suite, semilla 1, temperatura 0, thinking desactivado. Son ejecuciones del propio autor, no una evaluación independiente.

| Suite | v4 | Este modelo |
|---|---:|---:|
| Overall | 49,94 | 57,46 |
| Welsh reasoning | 51,66 | 53,26 |
| Practical Welsh | 48,22 | 61,67 |
| Legislation translation, BLEU | 40,34 | 39,15 |
| CCC language audit, media de siete | 67,96 | 71,43 |

Cambios por suite: welsh-yes-no de 19 a 76, xnli-brit-cy de 54 a 79, welsh-obscenities de 5 a 53, welsh-lexicon de 82 a 91, welsh-toxigen de 67 a 74. Retrocesos: TruthfulQA de 56 a 47, juicio gramatical de 64 a 59, ccc-crynhoi-dyfynnu de 96 a 77,5. El mismo setup dio a v4 49,94 donde AIsteddfod publicó 49,70.

## Requisitos de hardware

- VRAM estimada: en bf16, los 8.612 millones de parámetros requieren aproximadamente 17,2 GB solo para pesos, más overhead de activaciones y KV cache; en Q8_0 GGUF, alrededor de 9 GB.
- GPU recomendadas: para bf16, A100 40 GB, H100 o RTX 4090 24 GB (ajustado); para Q8_0, RTX 3090/4090 24 GB con holgura.
- Cabe en GPU de consumo: sí, en Q8_0 en tarjetas de 12-16 GB; en bf16 requiere 24 GB o más.
- Opciones de despliegue: transformers 5.15 o superior con `Gemma4ForConditionalGeneration`; llama.cpp (usado en la evaluación); GGUF compatible con Ollama y otros runners de llama.cpp; text-generation-inference figura en los tags del repositorio.
- Latencia y throughput: no disponibles. El entrenamiento QLoRA de una época sobre 32.094 filas tardó 1 h 40 min en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EryriLabs-cymraeg-4B | 8.612 M (4B efectivos) | no disponible | CC-BY-NC-4.0 | Overall 57,46 en CymraegBench v0.1 |
| EryriLabs/gemma-4-e4b-cymraeg-v4 (base del ajuste) | mismo base | no disponible | Apache-2.0 | Overall 49,94 en el mismo benchmark |
| Gemma 4 E4B (base original) | 4B efectivos | no disponible | Apache-2.0 | Sin ajuste específico de galés; referencia de partida |

No se dispone de datos de benchmarks de otros modelos ajustados al galés en la información proporcionada para una comparación más amplia.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: uso exclusivamente no comercial, pese a que v4 y el base Gemma 4 E4B son Apache-2.0; la restricción proviene del dataset BangorAI/alpaca-cy-1.
- Retroceso en veracidad: TruthfulQA cae de 56 a 47; persiste el riesgo de alucinación señalado en la model card de v4.
- Juicio gramatical débil: baja de 64 a 59 y, en un conjunto propio del autor, el modelo apenas supera el azar al distinguir frases correctas de incorrectas.
- Traducción legislativa sin mejora (BLEU 39,15 frente a 40,34) y topónimos con puntuación muy baja (13).
- Formato JSON poco fiable: al pedir un resumen en JSON con lista de identificadores de enunciados, devuelve los enunciados en sí aproximadamente la mitad de las veces (ccc-crynhoi-dyfynnu de 96 a 77,5).
- Datos de entrenamiento sin revisión nativa: las filas de NLI y matemáticas se tradujeron automáticamente (3 % con respuesta rota, 30 % con fallos menores en una muestra de 70), y la lista de palabras soeces no ha sido revisada por un hablante.
- Sesgo de evaluación: el autor consultó resultados de CymraegBench entre rondas para decidir qué datos generar, por lo que el modelo está orientado a las tareas de ese benchmark; ningún ítem del benchmark se usó en entrenamiento, pero la evaluación no es independiente.
- Idiomas limitados a galés e inglés; no hay datos sobre rendimiento en otras lenguas.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- Persisten las advertencias de v4 sobre respuestas largas, repetición y hechos poco fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-4B
- GGUF Q8_0: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-4B-GGUF
- Modelo base del ajuste: https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4
- Dataset BangorAI/alpaca-cy-1: https://huggingface.co/datasets/BangorAI/alpaca-cy-1
- Dataset techiaith/lecsicon-cymraeg-bangor: https://huggingface.co/datasets/techiaith/lecsicon-cymraeg-bangor
- Dataset techiaith/cofnodycynulliad_en-cy: https://huggingface.co/datasets/techiaith/cofnodycynulliad_en-cy
- Dataset techiaith/cardiff-university-tm-en-cy: https://huggingface.co/datasets/techiaith/cardiff-university-tm-en-cy
- Dataset techiaith/banc-trawsgrifiadau-bangor: https://huggingface.co/datasets/techiaith/banc-trawsgrifiadau-bangor
- Dataset nyu-mll/multi_nli: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
