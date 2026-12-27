# EryriLabs/EryriLabs-cymraeg-12B

## Resumen
EryriLabs-cymraeg-12B es un ajuste fino en galés (cymraeg) del modelo Gemma 4 12B, desarrollado por EryriLabs. Parte de `EryriLabs/gemma-4-12b-cymraeg-v6` y acumula seis rondas intermedias no publicadas (v7 a v7.4) centradas en galés hablado, respuestas sí/no, mutaciones y dos rondas de DPO contra rechazos y bucles, más una ronda final de SFT (v8) orientada a lenguaje soez, respuestas sí/no con polaridad indicada y juicios de palabras y oraciones.

El modelo se distribuye con pesos fusionados en bf16 y el adaptador LoRA de la última ronda en `adapters/sft-v8`. Su relevancia radica en que eleva el resultado en CymraegBench v0.1 de 52,70 (v6) a 62,36, aunque con retrocesos en traducción legislativa (BLEU 48,52) y gramática (55). Es un lanzamiento independiente de tipo hobby/investigación, con licencia no comercial, pensado para trabajo con galés y no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 12B con adaptador LoRA sobre proyecciones de atención y MLP; clase `Gemma4UnifiedForConditionalGeneration` |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere de su tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 publicado en el repo `EryriLabs/EryriLabs-cymraeg-12B-GGUF`; base de entrenamiento en 4 bits (QLoRA) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | Safetensors (bf16 fusionados) y GGUF (Q8_0); adaptador PEFT en `adapters/sft-v8` |

## Arquitectura y entrenamiento
El modelo se construye sobre Gemma 4 12B en su variante `gemma4_unified`, con punto de control base `EryriLabs/gemma-4-12b-cymraeg-v6`. La ronda v8 es una época de QLoRA sobre los pesos fusionados de v7.4: base en 4 bits, rango 32, alfa 32, aplicado a las proyecciones de atención y MLP del modelo de lenguaje, tasa de aprendizaje 5e-5 con decaimiento coseno y 3 % de calentamiento, tamaño de lote efectivo 16 y pérdida sobre el último turno del asistente. El entrenamiento usó 16.972 filas en una RTX 3090 en unas dos horas. Los pesos de v7.4 de partida se reconstruyeron desde v6 y los seis adaptadores de ronda; el modelo reconstruido coincide con el GGUF original de v7.4 en el 96,9 % de 1.758 prompts de validación retenidos.

Composición del conjunto de entrenamiento de v8: 3.000 filas de repetición de v7.4, 3.000 de instrucciones generales (`BangorAI/alpaca-cy-1`), 2.400 de respuestas sí/no con polaridad declarada (generadas), 2.000 de juicio gramatical basadas en actas del Senedd (OGL v3), memorias de traducción de la Universidad de Cardiff (CC-BY-4.0) y oraciones propias con un error insertado por regla, 1.600 de insultos y argot soez (lista propia contrastada con transcripciones CC0), 1.500 de "¿es esto una palabra galesa?" a partir de `techiaith/lecsicon-cymraeg-bangor` (CC0) y no-palabras generadas, 1.500 de NLI traducidas automáticamente desde MultiNLI (sin el género de ficción), 1.000 de problemas matemáticos traducidos de GSM8K, 372 de topónimos galeses (Comisionado de la Lengua Galesa, OGL v3) y 800 de formatos de salida y respuestas ancladas en contexto. El NLI y las matemáticas pasaron por traducción automática y filtrado por reglas; una revisión automática de 70 filas detectó un 3 % de respuestas rotas y un 30 % de fallos menores de redacción, sin revisión por hablantes nativos.

## Capacidades
- Generación de texto conversacional en galés e inglés, con preferencia por respuestas habladas breves frente a explicaciones extensas.
- Razonamiento en galés (CymraegBench: 60,72 en razonamiento, 64,00 en galés práctico).
- Respuestas sí/no con polaridad indicada y reconocimiento de palabras soez y argot.
- Juicio de gramaticalidad de oraciones y de si una cadena es palabra galesa (92 en la suite de léxico).
- NLI (inferencia entre oraciones) en galés, traducida de MultiNLI.
- Problemas matemáticos en formato de enunciado (mgsm-cy: 26, rendimiento bajo).
- Traducción de legislación a galés (BLEU 48,52).
- Plantilla de chat con bloque de pensamiento vacío al abrir el turno del modelo; debe usarse tal cual y con el modo de pensamiento desactivado. Etiquetas think: no se invocan en el flujo normal.
- Soporte de function calling y agentes: no disponible en la información proporcionada.
- Visión, audio y capacidades multimodales: no disponible (pese a la etiqueta `image-text-to-text`, la model card no documenta uso multimodal).

## Casos de uso
- Asistencia conversacional en galés: chats de atención al público en galés con un modelo ajustado para respuestas habladas breves, el formato de interacción real en servicios bilingües de Gales.
- Verificación ortográfica y léxica: filtrar textos galeses detectando no-palabras (suite de léxico: 92) antes de pasar a revisión humana.
- Corrección gramatical asistida: detectar oraciones mal formadas como primer filtro en memorias de traducción, con la advertencia de que el modelo solo está ligeramente por encima del azar (58 % en un conjunto propio retenido).
- Traducción de legislación y documentos administrativos: generar borradores de traducción de textos legales al galés (BLEU 48,52) para revisión posterior, evitando su uso directo sin supervisión.
- Moderación de contenido en galés: identificar insultos y lenguaje soez (suite de obscenidades: 81; 73 % en conjunto equilibrado contrastado con palabras neutras) en foros y comentarios.
- Clasificación de inferencia entre oraciones: entaillar o clasificar pares de oraciones para tareas de NLI en galés dentro de pipelines de evaluación o anotación.
- Generación de formatos de salida estructurados: la ronda v8 incluye 800 filas de formatos de salida y respuestas ancladas en contexto, útil para extracción sencilla de datos de documentos.
- Investigación sobre ajuste de modelos abiertos para lenguas minoritarias: modelo de referencia con todas las rondas y métricas documentadas.

## Benchmarks y rendimiento
CymraegBench v0.1, ejecutado localmente sobre el GGUF Q8_0 con llama.cpp, hasta 100 casos por suite, semilla 1, temperatura 0 y modo de pensamiento desactivado. Son ejecuciones del propio autor, no una evaluación independiente; la cifra de v6 es la publicada por AIsteddfod.

| Suite | v6 (publicado) | v7.4 | Este modelo |
|---|---:|---:|---:|
| Global | 52,70 | 57,87 | 62,36 |
| Razonamiento en galés | 54,52 | 57,75 | 60,72 |
| Galés práctico | 50,89 | 58,00 | 64,00 |
| Traducción de legislación, BLEU | 52,30 | 50,18 | 48,52 |
| Auditoría lingüística CCC, media de siete | no disponible | 72,56 | 71,72 |

Cambios por suite frente a v7.4: welsh-obscenities pasa de 20 a 81 (3,4 de los 4,5 puntos de mejora global), welsh-yes-no de 56 a 64, welsh-lexicon de 87 a 92, piqa de 64 a 70 y arc-welsh-easy de 74 a 79. Retrocesos: welsh-toxigen de 82 a 72 y welsh-grammar de 63 a 55. En una nueva ronda de tres oraciones en galés, el autor reporta 13 refusals y 9 predicciones incorrectas en un muestreo de 500 -> 95,6 % de respuestas bien formadas. mgsm-cy se sitúa en 26 y los topónimos en 5. Para NLI, 1.000 casos de entrada de grounding: el autor indica que correcciones necesarias como North End son insuficientes en datos, así que este dato no es un resultado de benchmark. Las tablas por suite están en `eval/cymraegbench-v0.1/`.

## Requisitos de hardware
- VRAM para inferencia: no disponible en la información proporcionada; el tamaño del repo (24,5 GB) corresponde a los pesos bf16 y al adaptador, y no debe inferirse de él una cifra concreta de VRAM. En Q8_0 el espacio necesario es del orden de los pesos cuantizados, pero no hay cifra publicada.
- GPU empleada en entrenamiento: una RTX 3090 (ronda v8, QLoRA, unas dos horas para 16.972 filas).
- GPU recomendadas para inferencia: no disponible.
- ¿Cabe en GPU de consumo? No disponible con datos verificados; la única referencia directa es una RTX 3090 usada para entrenar, no para servir.
- Opciones de despliegue: llama.cpp (empleado para las evaluaciones con GGUF Q8_0), transformers (plantilla de chat, `Gemma4UnifiedForConditionalGeneration`), text-generation-inference (etiqueta `text-generation-inference` en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CymraegBench global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs-cymraeg-12B | no disponible (Gemma 4 12B + LoRA) | no disponible | 62,36 | CC-BY-NC-4.0 | Hugging Face, GGUF Q8_0 |
| EryriLabs/gemma-4-12b-cymraeg-v6 | no disponible (Gemma 4 12B) | no disponible | 52,70 (publicado) | Apache-2.0 (según la card) | Hugging Face |
| Gemma 4 12B base | 12B (según nombre del modelo) | no disponible | no disponible | Apache-2.0 (según la card) | Hugging Face |

No se dispone de datos de otros modelos abiertos ajustados al galés en la información proporcionada; la comparativa se limita a la rama de versiones de EryriLabs y al modelo base.

## Limitaciones y advertencias
- Licencia CC-BY-NC-4.0: uso exclusivamente no comercial. Aunque v6 y la base Gemma 4 12B son Apache-2.0, las rondas v7 a v7.4 y v8 entrenaron con `BangorAI/alpaca-cy-1`, de licencia CC-BY-NC-4.0, y los pesos heredan esa restricción.
- Alucinación: el autor indica que inventa hechos con libertad y rinde mejor en respuestas habladas breves que en explicaciones largas.
- Gramática y morfología: welsh-grammar baja de 63 a 55 y se sitúa solo ligeramente por encima del azar (58 %) en un conjunto propio retenido.
- Toxicidad y clasificación de lenguaje soez: welsh-toxigen cae de 82 a 72; la suite de obscenidades premia por defecto la respuesta "Y" y no mide si el modelo marca erróneamente palabras limpias por error de positivo, por lo que el 81 no es una medida de precisión.
- Topónimos: puntuación de 5 y caída de 1,7 puntos de BLEU en traducción legislativa.
- Matemáticas: mgsm-cy en 26; débil en matemáticas sin desarrollo.
- Sesgo de ajuste al benchmark: el autor consultó resultados de CymraegBench entre rondas para decidir los datos; aunque no se usaron ítems del benchmark en el entrenamiento, el modelo está afinado hacia esas tareas.
- Datos traducidos automáticamente y sin revisión nativa: un 3 % de respuestas rotas y un 30 % de fallos menores de redacción en una muestra de 70 filas de NLI y matemáticas; la lista de palabras soez tampoco tiene revisión nativa.
- Multimodalidad: la etiqueta `image-text-to-text` está presente, pero no hay documentación ni evaluación de visión en la model card; no debe asumirse.
- Plantilla de chat: debe usarse tal cual, con modo de pensamiento desactivado; alterarla puede degradar el comportamiento.
- Lanzamiento de tipo hobby/investigación distribuido "AS IS"; no hay garantía de soporte ni de mantenimiento.
- Atribuciones obligatorias: incluye información del sector público bajo Open Government Licence v3.0 (actas del Senedd, lista de topónimos del Comisionado de la Lengua Galesa con datos de OS, Crown copyright y derecho su sobre bases de datos 2024), MultiNLI (Williams, Nangia y Bowman, 2018, términos OANC y CC-BY 3.0) y memorias de traducción de la Universidad de Cardiff (CC-BY-4.0).

## Enlaces
- Repositorio principal: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-12B
- GGUF Q8_0: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-12B-GGUF
- Punto de partida: https://huggingface.co/EryriLabs/gemma-4-12b-cymraeg-v6
- Web de EryriLabs: https://asiant.ai/
