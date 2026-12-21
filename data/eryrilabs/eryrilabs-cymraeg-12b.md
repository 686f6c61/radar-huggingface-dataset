# EryriLabs/EryriLabs-cymraeg-12B

## Resumen

EryriLabs-cymraeg-12B es un ajuste fino en galés de Gemma 4 12B desarrollado por EryriLabs, un proyecto personal de investigación abierta de Dwain Barnes. Continúa la línea iniciada con EryriLabs/gemma-4-12b-cymraeg-v6 y consolida seis rondas intermedias no publicadas (v7 a v7.4: galés hablado, respuestas sí/no, mutaciones, dos rondas DPO contra rechazos y bucles) más una ronda final de SFT (v8) centrada en lenguaje soez, respuestas sí/no con polaridad indicada y juicios sobre palabras y frases.

El modelo emplea la arquitectura Gemma 4 en su variante `gemma4_unified`, con capacidades de entrada imagen-texto, y se distribuye en pesos bf16 fusionados junto al adaptador LoRA de la última ronda (`adapters/sft-v8`). El repositorio ocupa 24,5 GB y también existe una versión cuantizada Q8_0 en GGUF. Su relevancia radica en ser uno de los pocos ajustes finos abiertos de un modelo grande orientado específicamente al galés, un idioma de bajos recursos, con evaluación propia (CymraegBench v0.1) y documentación transparente de sus limitaciones.

La licencia es CC-BY-NC-4.0, restringida a uso no comercial, debido a que las rondas v7 a v8 se entrenaron con el dataset BangorAI/alpaca-cy-1, también CC-BY-NC-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 (variante `gemma4_unified`), transformer multimodal imagen-texto |
| Parámetros totales | 12B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos fusionados), Q8_0 (GGUF), QLoRA 4-bit para entrenamiento |
| Idiomas soportados | galés (cy), inglés (en) |
| Licencia | CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (transformers), GGUF (Q8_0 en repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B (`Gemma4UnifiedForConditionalGeneration`, requiere transformers 5.15 o superior) y se construye en dos fases. Primero se reconstruyó v7.4 a partir de v6 más seis adaptadores de ronda; el modelo reconstruido coincide con el GGUF original de v7.4 en el 96,9 % de 1.758 prompts reservados. Después se aplicó una ronda de SFT (v8) con QLoRA de una época sobre los pesos fusionados de v7.4: base en 4 bits, rango 32, alpha 32, sobre las proyecciones de atención y MLP del modelo de lenguaje, tasa de aprendizaje 5e-5 con decaimiento coseno y 3 % de warmup, batch efectivo 16 y pérdida sobre el último turno del asistente. El entrenamiento usó 16.972 filas en una sola RTX 3090 durante aproximadamente dos horas.

La composición de datos de v8 incluye 3.000 filas de repetición de la ronda v7.4, 3.000 de instrucciones generales (BangorAI/alpaca-cy-1), 2.400 de respuestas sí/no con polaridad declarada, 2.000 de juicios gramaticales (actas del Senedd, memorias de traducción de Cardiff University y frases propias con un error insertado por regla), 1.600 de palabrotas y argot soez, 1.500 de juicios léxicos (techiaith/lecsicon-cymraeg-bangor y no-palabras generadas), 1.500 de NLI (multi_nli traducido automáticamente), 1.000 de problemas matemáticos (gsm8k traducido), 372 de topónimos galeses y 800 de formatos de salida y respuestas ancladas en contexto. Las filas de NLI y matemáticas se tradujeron con un pipeline automático y se filtraron por regla; una revisión automática de una muestra de 70 filas detectó aproximadamente un 3 % con respuesta rota y un 30 % con fallos menores de redacción, sin revisión por hablantes nativos.

## Capacidades

- Generación de texto conversacional en galés e inglés, con especial énfasis en respuestas cortas de estilo hablado.
- Razonamiento en galés (suite Welsh reasoning de CymraegBench: 60,72).
- Juicios léxicos: determinar si una palabra es galesa (suite welsh-lexicon: 92).
- Juicios gramaticales: decidir si una frase es gramatical o no.
- Detección de lenguaje soez y argot (suite welsh-obscenities: 81; 73 % en conjunto equilibrado propio).
- Respuestas sí/no con polaridad indicada (suite welsh-yes-no: 64).
- Inferencia de lenguaje natural (NLI) en galés, traducida desde MultiNLI.
- Problemas matemáticos verbales en galés, aunque débiles sin desarrollo (mgsm-cy: 26).
- Traducción de legislación (BLEU 48,52 en CymraegBench).
- Entrada de imagen y texto según la arquitectura `gemma4_unified` y el pipeline `image-text-to-text` declarado.
- Plantilla de chat con bloque de pensamiento vacío; debe usarse tal cual, con el modo de pensamiento desactivado (etiquetas think desactivadas).
- Compatible con text-generation-inference y endpoints.

## Casos de uso

- Evaluación y corrección de textos en galés: el modelo puede emitir juicios gramaticales y léxicos sobre frases y palabras, útil en herramientas de asistencia editorial o revisión para hablantes y aprendices, aunque su precisión en gramática propia es solo ligeramente superior al azar (58 %).
- Moderación de contenido en galés: la detección de lenguaje soez (81 en la suite específica, 73 % en conjunto equilibrado) permite filtrar comentarios o transcribir actas con marcado de lenguaje soez, siempre con revisión humana por la tasa de falsos positivos no medida.
- Generación de respuestas conversacionales breves en galés: adecuado para asistentes de voz o chat con turnos cortos, donde el modelo rinde mejor que en explicaciones largas.
- Clasificación de pares de frases (NLI) en galés: para tareas de implicación, contradicción y neutralidad en pipelines de procesamiento de documentos galeses, con la advertencia de que los datos de entrenamiento proceden de traducción automática.
- Traducción de textos legislativos o administrativos: con BLEU de 48,52 en la suite de legislación, puede servir como borrador inicial en flujos de traducción asistida, nunca como salida final sin revisión.
- Experimentación en investigación sobre idiomas de bajos recursos: el modelo y su evaluación CymraegBench documentada permiten reproducir y comparar técnicas de ajuste (SFT, DPO, QLoRA) en galés.
- Procesamiento de documentos con imágenes: gracias a la arquitectura `gemma4_unified` imagen-texto, puede aplicarse a extracción o descripción de contenido visual con texto en galés, aunque no hay evaluación publicada de esta capacidad.

## Benchmarks y rendimiento

Resultados de CymraegBench v0.1, ejecutados localmente sobre el GGUF Q8_0 con llama.cpp (hasta 100 casos por suite, semilla 1, temperatura 0, pensamiento desactivado). Son ejecuciones propias del autor, no una evaluación independiente; la cifra de v6 es la publicada por AIsteddfod.

| Suite | v6 (publicado) | v7.4 | Este modelo |
|---|---:|---:|---:|
| Overall | 52,70 | 57,87 | 62,36 |
| Welsh reasoning | 54,52 | 57,75 | 60,72 |
| Practical Welsh | 50,89 | 58,00 | 64,00 |
| Legislation translation, BLEU | 52,30 | 50,18 | 48,52 |
| CCC language audit, media de siete | no disponible | 72,56 | 71,72 |

Cambios por suite respecto a v7.4: welsh-obscenities de 20 a 81 (aporta 3,4 de los 4,5 puntos de mejora global), welsh-yes-no de 56 a 64, welsh-lexicon de 87 a 92, piqa de 64 a 70, arc-welsh-easy de 74 a 79. Retrocesos: welsh-toxigen de 82 a 72, welsh-grammar de 63 a 55, BLEU de legislación menos 1,7 y topónimos en 5. En un conjunto reservado equilibrado propio (palabras soeces frente a imitaciones y palabras neutras) el modelo obtiene 73 %, frente al 60 % anterior. mgsm-cy se sitúa en 26.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir del nombre. El repositorio ocupa 24,5 GB en bf16.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento de la ronda v8 se realizó en una RTX 3090 con QLoRA de 4 bits.
- Cabe en GPU de consumo: no confirmado; la cuantización Q8_0 en GGUF permite inferencia con llama.cpp, pero no se publican requisitos de VRAM.
- Opciones de despliegue: transformers 5.15 o superior con `Gemma4UnifiedForConditionalGeneration`; llama.cpp con el GGUF Q8_0; text-generation-inference y endpoints (etiquetas declaradas); Ollama y vLLM no están mencionados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CymraegBench Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs-cymraeg-12B (este) | 12B (no verificado) | no disponible | 62,36 | CC-BY-NC-4.0 | Hugging Face, GGUF Q8_0 |
| EryriLabs/gemma-4-12b-cymraeg-v6 | 12B (no verificado) | no disponible | 52,70 (publicado) | Apache-2.0 | Hugging Face |
| v7.4 (no publicado como repo propio) | 12B (no verificado) | no disponible | 57,87 | no disponible | reconstruible desde v6 y adaptadores |

No se dispone de datos de otros modelos comparables de la misma categoría (ajustes en galés de 12B) en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: uso exclusivamente no comercial. Aunque v6 y la base Gemma 4 12B son Apache-2.0, las rondas v7 a v8 entrenaron con BangorAI/alpaca-cy-1 (CC-BY-NC-4.0) y arrastran esa restricción.
- El modelo inventa hechos con facilidad y rinde mejor en respuestas cortas habladas que en explicaciones largas.
- Retrocesos respecto a v7.4: welsh-toxigen (82 a 72), welsh-grammar (63 a 55), BLEU de legislación (menos 1,7) y topónimos (5). En gramática propia solo supera ligeramente el azar (58 %).
- Matemáticas sin desarrollo muy débiles (mgsm-cy 26).
- La suite welsh-obscenities espera "Y" en todos los ítems, por lo que premia reconocer palabras soeces pero no mide falsos positivos sobre palabras limpias; el 73 % en conjunto equilibrado propio es la única medida de ese aspecto.
- El ajuste está orientado a las tareas de CymraegBench: el autor consultó resultados entre rondas para decidir qué datos construir, aunque ningún ítem del benchmark se usó en entrenamiento (los generadores descartan coincidencias y las traducciones provienen de splits de entrenamiento).
- Las filas de NLI y matemáticas proceden de traducción automática sin revisión por hablantes nativos: aproximadamente un 3 % con respuesta rota y un 30 % con fallos menores de redacción en la muestra auditada. La lista de palabras soeces tampoco tuvo revisión nativa.
- La plantilla de chat abre el turno del modelo con un bloque de pensamiento vacío; debe usarse tal cual y con el modo de pensamiento desactivado (etiquetas think desactivadas).
- Publicación independiente de afición y investigación: se ofrece "tal cual", sin garantías.
- Contiene información del sector público bajo Open Government Licence v3.0 (actas del Senedd Cymru; lista de topónimos del Comisario de la Lengua Galesa con datos de OS, Crown copyright y derecho de bases de datos 2024), MultiNLI (Williams, Nangia y Bowman, 2018; términos OANC y CC-BY 3.0) y memorias de traducción de Cardiff University (CC-BY-4.0).

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-12B
- Modelo base: https://huggingface.co/EryriLabs/gemma-4-12b-cymraeg-v6
- GGUF Q8_0: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-12B-GGUF
