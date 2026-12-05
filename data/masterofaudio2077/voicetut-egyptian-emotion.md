# masterofaudio2077/voicetut-egyptian-emotion

## Resumen

VoiceTut Egyptian Emotion es un modelo de síntesis de voz (text-to-speech) especializado en árabe egipcio (masri) con control explícito de emoción. Lo desarrolla el usuario masterofaudio2077 como un fine-tune del modelo base mohammedaly22/VoiceTut-TTS, que a su vez se apoya en la arquitectura OmniVoice de 0.6B parámetros. El modelo resuelve un problema concreto: generar habla expresiva en un dialecto árabe concreto con 20 emociones etiquetables, algo poco cubierto por los TTS multilingües genéricos, que suelen degradar el dialecto hacia el árabe estándar y carecen de control emocional fino.

Técnicamente es un modelo de 612,5 millones de parámetros (safetensors), entrenado sobre un corpus de 19.480 clips de árabe egipcio (46,4 horas) en una única voz y 20 emociones. El control se ejerce mediante una etiqueta de emoción antepuesta al texto, que el modelo interpreta para modular prosodia, ritmo y expresividad. No soporta clonación de voz por referencia: la voz es fija.

Es relevante ahora porque demuestra que un fine-tune acotado sobre una arquitectura TTS abierta puede cubrir un nicho dialectal y emocional con recursos modestos (un tutorial público lo reproduce en GPU T4 gratuitas de Kaggle), y porque publica pesos, dataset y receta bajo licencia Apache 2.0, lo que facilita su evaluación y adaptación por parte de desarrolladores que necesitan TTS egipcio expresivo sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OmniVoice (modelo base VoiceTut-TTS), TTS neuronal |
| Parametros totales | 612.577.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (ar), árabe egipcio / masri (arz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de VoiceTut-TTS (OmniVoice 0.6B, árabe egipcio) y se obtiene por fine-tuning sobre el dataset masterofaudio2077/egyptian-emotion-tts, compuesto por 19.480 clips de árabe egipcio que suman 46,4 horas, grabados en una única voz y anotados con 20 emociones. La arquitectura subyacente es la de OmniVoice, un sistema TTS neuronal; la model card no detalla la composición interna de capas ni el mecanismo exacto de condicionamiento emocional más allá de la etiqueta antepuesta al texto.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset más allá del recuento de clips y horas, ni si se aplicaron etapas de RLHF o DPO. La innovación destacable es el condicionamiento por etiqueta de emoción (incluyendo variantes compuestas como "calm + sighs" o "happy + laughs"), que permite seleccionar la expresividad sin cambiar de voz ni de referencia de audio.

## Capacidades

- Síntesis de voz en árabe egipcio (masri) con una voz fija.
- Control de emoción mediante etiqueta antepuesta al texto, con 20 emociones disponibles (tired, calm, happy, surprised, urgent, excited, playful, sarcastic, tender, sad, shouting, entre otras).
- Soporte de etiquetas compuestas que añaden eventos paralingüísticos (suspiros, risas, jadeos) junto a la emoción base.
- Generación de habla expresiva orientada a diálogo y narración conversacional.
- No soporta clonación de voz por referencia de audio.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada; es un modelo exclusivamente texto-a-voz.
- Cobertura multilingüe limitada al árabe y al dialecto egipcio.

## Casos de uso

- Doblaje y localización de contenido al árabe egipcio: el modelo genera líneas de diálogo con emoción etiquetada, lo que permite adaptar guiones sin un actor de voz para cada matiz y manteniendo una única voz consistente a lo largo de la serie.
- Audiolibros y narración expresiva: al poder alternar entre "calm", "sad", "excited" o "tender" por fragmento, se puede construir una narración con curvas emocionales sin regrabar, usando la misma voz en todo el título.
- Asistentes de voz y atención al cliente en Egipto: un TTS en dialecto masri con tono "calm" o "urgent" según el contexto mejora la naturalidad frente a voces de árabe estándar, y la voz fija simplifica la identidad de marca.
- Contenido para redes sociales y publicidad: generación rápida de locuciones con emoción "playful", "sarcastic" o "excited" para vídeos cortos, apropiado por la velocidad de iteración sobre el texto y la etiqueta.
- Accesibilidad y lectura de pantalla en árabe egipcio: lectura de textos con matices emocionales para usuarios que prefieren el dialecto, manteniendo una voz estable y predecible.
- Prototipado de videojuegos y experiencias interactivas: NPCs con líneas etiquetadas por emoción ("shouting", "surprised") sin necesidad de un pipeline de clonación ni de múltiples actores, gracias a la voz única del modelo.
- Investigación en habla expresiva: el dataset y la receta publicados permiten reproducir el fine-tune y estudiar el efecto de etiquetas emocionales en prosodia sobre una arquitectura TTS abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 612,5 millones de parámetros y pesos en safetensors, la inferencia en precisión completa requiere del orden de unos pocos GB, pero la cifra exacta no está documentada.
- GPU recomendadas: no disponible. El tutorial asociado se ejecuta en GPU T4 gratuitas de Kaggle, lo que sugiere que el modelo cabe en GPUs de gama media con memoria moderada.
- GPU de consumo: probablemente viable en tarjetas consumer con suficiente VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo TTS, requeriría el runtime específico de OmniVoice/VoiceTut, no detallado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| VoiceTut Egyptian Emotion | 612,5 M | no disponible | ar, arz | Apache 2.0 | Fine-tune con 20 emociones y voz única |
| VoiceTut-TTS (base) | no disponible (OmniVoice 0.6B) | no disponible | ar, arz | no disponible | Modelo base sin el fine-tune emocional |
| TTS multilingües genéricos | variable | no disponible | múltiples | variable | No especializados en dialecto egipcio ni en etiquetas de emoción |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Una sola voz: no hay clonación por referencia, lo que limita la variedad de hablantes en producciones con múltiples personajes.
- Cobertura restringida al árabe egipcio; el rendimiento en árabe estándar u otros dialectos no está documentado y probablemente sea inferior.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones erróneas, prosodia antinatural o artefactos en textos fuera de distribución, especialmente con emoción mal etiquetada.
- Sesgos del dataset: al derivar de 19.480 clips en una única voz y 20 emociones, el modelo hereda las características del hablante y del corpus; no se documentan análisis de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base VoiceTut-TTS y del dataset, no detalladas aquí.
- Falta de documentación técnica: no se especifican cuantizaciones, contexto, latencia ni opciones de despliegue, lo que complica la planificación de producción.
- El modelo es reciente (creado en octubre de 2026, actualizado en diciembre de 2026) y con pocas descargas (122) y un único like, por lo que su validación por la comunidad es aún escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/voicetut-egyptian-emotion
- Modelo base VoiceTut-TTS: https://huggingface.co/mohammedaly22/VoiceTut-TTS
- Dataset de fine-tune: https://huggingface.co/datasets/masterofaudio2077/egyptian-emotion-tts
- Tutorial en Kaggle: https://www.kaggle.com/code/yassienwasfy/one-tag-any-emotion-egyptian-arabic-tts-that-act
