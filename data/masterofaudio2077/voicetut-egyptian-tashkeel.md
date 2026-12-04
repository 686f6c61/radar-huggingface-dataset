# masterofaudio2077/voicetut-egyptian-tashkeel

## Resumen

voicetut-egyptian-tashkeel es un modelo de síntesis de voz (text-to-speech) especializado en árabe egipcio (masri) desarrollado por el usuario masterofaudio2077. Se trata de un fine-tuning del modelo VoiceTut-TTS, basado a su vez en la arquitectura OmniVoice de 0,6B de parámetros, entrenado específicamente para leer texto árabe con vocales cortas (tashkeel) escritas de forma total o parcial. El modelo acepta tanto texto plano sin vocalizar como texto con marcas diacríticas y puede emplear una voz de referencia para clonación.

La relevancia del modelo radica en un problema clásico del árabe escrito: la omisión habitual de los diacríticos vocálicos provoca ambigüedad en la pronunciación. Este fine-tuning enseña al modelo a respetar el tashkeel cuando el texto lo incluye, manteniendo el funcionamiento previo sobre texto plano. El entrenamiento se realizó sobre 17.546 clips de árabe egipcio (58,6 horas, 9 hablantes) del dataset Rabe3/egyptian-arabic-tts-diacritized, en el que aproximadamente la mitad de las palabras llevan vocales cortas.

Con 612.577.288 parámetros reales en safetensors y un repositorio de 12,3 GB, es un modelo compacto orientado a despliegue en producción de voz para el dialecto egipcio, con licencia Apache 2.0 y soporte para las 19 voces integradas de VoiceTut además de clonación desde un clip de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OmniVoice (modelo base VoiceTut-TTS, 0.6B) |
| Parametros totales | 612.577.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (árabe), arz (árabe egipcio / masri) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de VoiceTut-TTS (OmniVoice 0.6B, árabe egipcio) y se ha ajustado mediante fine-tuning sobre el dataset Rabe3/egyptian-arabic-tts-diacritized, compuesto por 17.546 clips de audio en árabe egipcio que suman 58,6 horas y cubren 9 hablantes. La particularidad del corpus es que el texto asociado a cada clip incorpora vocales cortas (tashkeel) en aproximadamente la mitad de las palabras, lo que permite al modelo aprender a mapear los diacríticos escritos a la pronunciación correspondiente.

Durante el entrenamiento se conservó el prompt de voz, de modo que el modelo mantiene tanto las 19 voces integradas de VoiceTut como la capacidad de clonar una voz a partir de un clip de referencia. La innovación principal no reside en la arquitectura, sino en el tratamiento del texto: el modelo acepta texto plano, texto con vocales en todas las palabras o texto con vocales alternas, y respeta las marcas presentes sin degradar el comportamiento sobre texto sin vocalizar. No se han publicado detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en árabe egipcio (masri) a partir de texto plano o vocalizado.
- Lectura respetuosa del tashkeel: cuando el texto incluye vocales cortas, el modelo las pronuncia según lo escrito.
- Compatibilidad con texto sin diacríticos, manteniendo el comportamiento del modelo base.
- Clonación de voz a partir de un clip de referencia.
- Uso de las 19 voces integradas heredadas de VoiceTut-TTS.
- Soporte de texto con vocalización total, parcial o alterna por palabra.
- Generación de audio en formato WAV según los ejemplos publicados.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración en árabe egipcio: el modelo permite vocalizar el texto de forma controlada para obtener una pronunciación precisa en pasajes donde la ambigüedad vocálica afecta a la comprensión.
- Asistentes de voz para atención al cliente en Egipto: puede generar respuestas habladas en dialecto masri con una voz consistente, usando las voces integradas o clonando la voz de marca.
- Aprendizaje de árabe egipcio: al respetar el tashkeel, sirve para producir material de escucha con pronunciación explícita de las vocales cortas, útil para estudiantes que necesitan apoyo auditivo.
- Doblaje y locución publicitaria: la clonación desde un clip de referencia permite mantener una voz concreta en campañas de audio en dialecto egipcio.
- Accesibilidad y lectura de pantalla: integración en lectores de texto que conviertan contenido escrito en árabe egipcio a voz, con control de la vocalización según la fuente.
- Contenido para redes y pódcast: generación rápida de locuciones en masri para vídeos cortos o episodios, con la posibilidad de alternar voces entre secciones.
- Pruebas de pronunciación y validación lingüística: comparación de variantes vocalizadas frente a texto plano para revisar cómo interpreta el modelo cada forma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones de escucha (muestras de audio) entre el modelo base sin vocales, este modelo sin vocales, con vocales en todas las palabras y con vocales alternas, pero no presenta métricas cuantitativas como MOS, WER ni tasas de error de pronunciación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 612,6 millones de parámetros, la inferencia en precisión completa requeriría del orden de 2,5 GB solo para pesos, más memoria para activaciones y el codificador de voz de referencia.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, el modelo es compatible con GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como con A100 y H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: no se documentan explícitamente; al publicarse en safetensors, requiere un runtime compatible con la arquitectura OmniVoice/VoiceTut, no disponible en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voicetut-egyptian-tashkeel | 612.577.288 | no disponible | ar, arz | apache-2.0 | Hugging Face |
| VoiceTut-TTS (base) | 0.6B (OmniVoice) | no disponible | ar (egipcio) | no disponible | Hugging Face |
| Alternativas TTS multilingües de gran escala | no disponible | no disponible | varios | variable | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La diferencia principal frente al modelo base es el tratamiento explícito del tashkeel y el fine-tuning sobre el corpus diacritizado.

## Limitaciones y advertencias

- El modelo está especializado únicamente en árabe egipcio; no cubre otros dialectos árabes ni registros formales fuera de lo visto en entrenamiento.
- El corpus de fine-tuning contiene solo 9 hablantes y 58,6 horas, lo que puede limitar la variedad de voces y estilos frente a modelos entrenados con corpus mayores.
- La vocalización solo se respeta si el texto la incluye; en texto plano el modelo mantiene el comportamiento del base y puede producir pronunciaciones ambiguas.
- Riesgo de alucinación acústica y errores de pronunciación en palabras poco frecuentes, nombres propios o préstamos no vistos en entrenamiento.
- No se han publicado métricas objetivas de calidad (MOS, WER) ni evaluaciones independientes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen deben verificarse por si imponen condiciones adicionales.
- No se documentan requisitos de hardware, formatos de cuantización ni runtimes de despliegue, lo que dificulta la planificación de producción.
- El repositorio ocupa 12,3 GB, un tamaño considerable para un modelo de 0,6B, probablemente por artefactos de audio y checkpoints intermedios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/voicetut-egyptian-tashkeel
- Modelo base VoiceTut-TTS: https://huggingface.co/mohammedaly22/VoiceTut-TTS
- Dataset de entrenamiento: https://huggingface.co/datasets/Rabe3/egyptian-arabic-tts-diacritized
