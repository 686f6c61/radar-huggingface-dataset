# EryriLabs/EryriLabs-cymraeg-4B

## Resumen

EryriLabs-cymraeg-4B es un ajuste fino en galés (cymraeg) de Gemma 4 E4B, un modelo multimodal de tipo "effective 4B" diseñado para ejecutarse en un portátil o un teléfono. Lo desarrolla EryriLabs y se construye como una ronda adicional de instrucción sobre `EryriLabs/gemma-4-e4b-cymraeg-v4`, centrada en las tareas en las que v4 rendía peor: respuestas de sí/no en galés (Ydw, Nac oes, Na fydd, Do, Naddo), inferencia en lenguaje natural, reconocimiento de lenguaje soez y juicio sobre si una palabra o frase es galés.

El repositorio contiene los pesos fusionados en bf16 y el adaptador LoRA en `adapters/sft-v6`, además de una versión GGUF Q8_0 en un repositorio separado. La arquitectura es la de Gemma 4 E4B (transformer multimodal con pipeline `image-text-to-text`), y el entrenamiento consistió en una época de QLoRA de 4 bits sobre los pesos fusionados de v4 con 32.094 filas, ejecutada en una única RTX 3090 en aproximadamente 1 hora y 40 minutos.

Su relevancia radica en que es uno de los pocos ajustes finos abiertos de un modelo de 4B orientado específicamente al galés, un idioma con muy pocos recursos, y publica resultados propios en el benchmark CymraegBench v0.1 con mejora sustancial en varias suites (welsh-yes-no de 19 a 76, xnli-brit-cy de 54 a 79). La licencia es CC-BY-NC-4.0, solo para uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E4B (transformer multimodal, `Gemma4ForConditionalGeneration`, pipeline `image-text-to-text`) |
| Parametros totales | No disponible (el recuento de parámetros de la metadata está sin verificar; no se infiere el tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados), LoRA (adaptador `adapters/sft-v6`), GGUF Q8_0 (repositorio separado) |
| Idiomas soportados | Galés (cy), inglés (en) |
| Licencia | CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (transformers), GGUF |
| Modelo base | EryriLabs/gemma-4-e4b-cymraeg-v4 |
| Biblioteca | transformers (requiere transformers 5.15 o superior) |
| Tamaño del repositorio | 17,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E4B, un transformer multimodal de la familia Gemma 4 con soporte de entrada de imagen y texto (`image-text-to-text`) y carga mediante `Gemma4ForConditionalGeneration`. El ajuste se realizó como una ronda de instrucción supervisada (SFT) sobre los pesos fusionados de v4: una época de QLoRA con base cuantizada a 4 bits, rango 64, alpha 64, aplicado a las proyecciones de atención y MLP del modelo de lenguaje, con tasa de aprendizaje 8e-5, decaimiento coseno, 3% de warmup, batch efectivo de 16 y pérdida calculada únicamente sobre los turnos del asistente.

El conjunto de entrenamiento tiene 32.094 filas: 6.000 de instrucciones generales (BangorAI/alpaca-cy-1), 4.500 de formas de respuesta sí/no, 2.721 de inferencia en lenguaje natural (MultiNLI traducido automáticamente, excluyendo el género de ficción), 2.651 de problemas matemáticos (GSM8K traducido más generados), 2.500 de juicio gramatical, 2.500 de mutaciones generadas, 2.000 de identificación de palabras galesas, 2.000 de vocabulario y dialecto, 1.600 de lenguaje soez, 372 de topónimos galeses y unas 5.250 de respuestas habladas, multiturno, registro, formato, identidad, modismos, cartas y respuestas basadas en contexto. Las filas de NLI y matemáticas se tradujeron con un pipeline automático y se filtraron por reglas; una revisión automatizada de una muestra de 70 filas detectó aproximadamente un 3% con respuesta rota y un 30% con defectos menores de redacción, sin revisión por parte de hablantes nativos.

## Capacidades

- Generación de texto conversacional en galés e inglés, con soporte de plantilla de chat (`apply_chat_template`) y modo de razonamiento desactivable (`enable_thinking=False`).
- Respuestas de sí/no en galés con formas morfológicas correctas (Ydw, Nac oes, Na fydd, Do, Naddo), con y sin polaridad declarada.
- Inferencia en lenguaje natural (NLI) en galés, con mejora notable en xnli-brit-cy (de 54 a 79).
- Juicio sobre si una palabra o frase es galés, y vocabulario y variantes dialectales.
- Reconocimiento de lenguaje soez y argot vulgar en galés (mejora de 5 a 53 en welsh-obscenities).
- Resolución de problemas matemáticos planteados en texto (GSM8K traducido).
- Capacidad multimodal de entrada imagen-texto heredada de Gemma 4 E4B (pipeline `image-text-to-text`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`, `text-generation-inference`).
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistentes conversacionales en galés: el modelo gestiona diálogos multiturno en galés con formas de respuesta naturales (sí/no, registro, modismos), adecuado para interfaces de atención al ciudadano en Gales donde la corrección morfológica de las respuestas afirmativas y negativas es crítica.
- Moderación de contenido en galés: la mejora en detección de lenguaje soez (de 5 a 53 en welsh-obscenities) permite usarlo como clasificador previo en foros, chats o comentarios en galés, combinado con reglas para reducir falsos positivos.
- Verificación de textos en galés: la capacidad de juzgar si una palabra o frase es galés y la suite welsh-lexicon (de 82 a 91) lo hacen útil para validación de campos, detección de palabras inventadas o control de calidad en formularios y catálogos.
- Clasificación de inferencia en lenguaje natural: para tareas de entailment/contradiction sobre pares de frases en galés, con rendimiento medido en xnli-brit-cy de 79, aplicable a sistemas de preguntas y respuestas o extracción de relaciones.
- Tutoría de matemáticas básicas en galés: los problemas de tipo GSM8K traducidos permiten asistir a estudiantes en la resolución paso a paso de problemas aritméticos planteados en texto.
- Evaluación lingüística automática: la suite de juicio gramatical (aunque con caída de 64 a 59) y la detección de mutaciones permiten construir herramientas de corrección ortográfica y morfológica para aprendices de galés.
- Investigación sobre modelos de bajo recurso: como base reproducible (adaptador LoRA incluido, receta completa y datos listados) para estudiar el efecto del ajuste fino en idiomas con pocos datos.

## Benchmarks y rendimiento

Resultados en CymraegBench v0.1, ejecutados localmente por el autor sobre el GGUF Q8_0 con llama.cpp, hasta 100 casos por suite, semilla 1, temperatura 0, razonamiento desactivado. Son ejecuciones propias, no una evaluación independiente; el mismo montaje dio 49,94 a v4 frente al 49,70 publicado por AIsteddfod.

| Suite | v4 | Este modelo |
|---|---:|---:|
| Overall | 49,94 | 57,46 |
| Welsh reasoning | 51,66 | 53,26 |
| Practical Welsh | 48,22 | 61,67 |
| Legislation translation, BLEU | 40,34 | 39,15 |
| CCC language audit (media de siete) | 67,96 | 71,43 |

Mayores cambios por suite: welsh-yes-no de 19 a 76, xnli-brit-cy de 54 a 79, welsh-obscenities de 5 a 53, welsh-lexicon de 82 a 91, welsh-toxigen de 67 a 74. Caídas: TruthfulQA de 56 a 47, juicio gramatical de 64 a 59, ccc-crynhoi-dyfynnu de 96 a 77,5 y topónimos galeses en 13.

## Requisitos de hardware

- Al ser un modelo de tipo "effective 4B", está pensado para ejecutarse en un portátil o un teléfono; el autor lo describe explícitamente así.
- El repositorio pesa 17,8 GB, lo que corresponde a los pesos bf16 fusionados más el adaptador LoRA; la VRAM exacta de inferencia no está indicada en la información disponible.
- Existe una versión GGUF Q8_0 en `EryriLabs/EryriLabs-cymraeg-4B-GGUF`, pensada para llama.cpp y despliegue en hardware con menos memoria.
- Entrenamiento: una única RTX 3090, aproximadamente 1 hora y 40 minutos para una época de QLoRA.
- Opciones de despliegue documentadas: transformers 5.15 o superior con `Gemma4ForConditionalGeneration`, llama.cpp (usado en la evaluación con GGUF Q8_0), y compatibilidad con text-generation-inference y endpoints de inferencia.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EryriLabs-cymraeg-4B | No disponible (tipo E4B) | No disponible | CC-BY-NC-4.0 | Hugging Face, GGUF Q8_0 | Overall 57,46 en CymraegBench v0.1 |
| EryriLabs/gemma-4-e4b-cymraeg-v4 | No disponible (tipo E4B) | No disponible | Apache-2.0 (según la model card de este modelo) | Hugging Face | Overall 49,94 en CymraegBench v0.1; mejor en traducción legislativa y formato JSON |
| Gemma 4 E4B (base) | No disponible (tipo E4B) | No disponible | Apache-2.0 | Hugging Face | Base multimodal sin ajuste específico en galés |

No se dispone de datos de benchmarks de otros modelos de 4B ajustados al galés en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: uso exclusivamente no comercial. Aunque v4 y la base Gemma 4 E4B son Apache-2.0, esta ronda entrenó con BangorAI/alpaca-cy-1 (CC-BY-NC-4.0), lo que impone la restricción a los pesos resultantes.
- TruthfulQA empeoró de 56 a 47 y el juicio gramatical de 64 a 59; en un conjunto de retención propio el modelo está solo ligeramente por encima del azar al distinguir una frase correcta de una defectuosa.
- La traducción legislativa no mejoró (BLEU 39,15 frente a 40,34) y los topónimos galeses siguen siendo muy débiles (13).
- Cuando se le pide un resumen en JSON con una lista de identificadores de afirmaciones, devuelve las propias afirmaciones aproximadamente la mitad de las veces (ccc-crynhoi-dyfynnu de 96 a 77,5); v4 seguía ese formato con más fiabilidad.
- Siguen aplicando todas las advertencias de la model card de v4 sobre respuestas largas, repetición y hechos poco fiables.
- El modelo está ajustado hacia los tipos de tarea que evalúa CymraegBench, ya que el autor consultó resultados entre rondas para decidir qué datos construir; no se usaron ítems del benchmark en el entrenamiento, pero existe sesgo de selección de datos.
- Las filas de NLI y matemáticas se tradujeron automáticamente y se filtraron por reglas: una revisión automatizada de 70 filas encontró un 3% con respuesta rota y un 30% con defectos menores de redacción. Ningún hablante nativo ha revisado esos datos ni la lista de palabras soeces.
- Publicación independiente de tipo hobby/investigación, proporcionada "tal cual" y sin garantías; las evaluaciones son propias del autor, no independientes.
- Solo se documentan galés e inglés; no hay datos sobre otros idiomas.
- Atribuciones y datos de terceros: información del sector público bajo Open Government Licence v3.0 (actas de Senedd Cymru y lista de topónimos de la Welsh Language Commissioner, con datos de Ordnance Survey, Crown copyright y database right 2024), MultiNLI de Williams, Nangia y Bowman (2018) bajo términos OANC y CC-BY 3.0, y memorias de traducción de Cardiff University bajo CC-BY-4.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-4B
- Modelo base v4: https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4
- Versión GGUF Q8_0: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-4B-GGUF
- Datasets citados: techiaith/lecsicon-cymraeg-bangor, techiaith/cofnodycynulliad_en-cy, techiaith/cardiff-university-tm-en-cy, techiaith/banc-trawsgrifiadau-bangor, BangorAI/alpaca-cy-1, nyu-mll/multi_nli, openai/gsm8k
- Metadatos de evaluación: carpeta `eval/cymraegbench-v0.1/` del repositorio
