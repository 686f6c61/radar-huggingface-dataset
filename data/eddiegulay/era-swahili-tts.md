# eddiegulay/era-swahili-tts

## Resumen

Era es un modelo de texto a voz (TTS) especializado en suajili de Tanzania, desarrollado por el usuario de Hugging Face eddiegulay. Se trata de un ajuste fino de neuphonic/neutts-mini-1, un modelo compacto de la familia NeuTTS Mini orientado a síntesis de voz en dispositivos con recursos limitados. La versión actual, Era v6, incorpora cuatro voces (Basil, Lily, Aster y Sage) y mantiene la arquitectura ligera del modelo base.

Era v6 se entrena a partir de Era v5 y añade voces nuevas, con un tamaño de repositorio de 0,7 GB y una exportación recomendada en 8 bits. Según la model card, el modelo está pensado para funcionar en un ordenador convencional sin tarjeta gráfica, lo que lo hace especialmente relevante para aplicaciones de TTS en suajili en escenarios de bajos recursos, como móviles o sistemas embebidos.

La relevancia actual del modelo radica en su enfoque en un idioma y una variante regional poco cubiertos por los sistemas TTS comerciales, junto con su licencia abierta (neutts-open-license-1.1) y su disponibilidad en formato GGUF y en el ecosistema de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base NeuTTS Mini; pipeline text-to-speech) |
| Parametros totales | No disponible (la model card indica 37 millones de parámetros para Era v5; no se confirma para v6) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exportación en 8 bits (release_8bit) y exportación comprimida (release_sw); formato GGUF en los tags |
| Idiomas soportados | Suajili (sw), variante de Tanzania |
| Licencia | neutts-open-license-1.1 (licencia "other" con nombre específico) |
| Formato de pesos | GGUF (según tags); exportaciones release_8bit y release_sw |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de neuphonic/neutts-mini-1, un modelo TTS de la familia NeuTTS Mini. La model card no detalla la arquitectura interna (tipo de red, mecanismo de atención, etc.), pero sí indica que el modelo base es un TTS compacto. Era v6 se entrena a partir de Era v5 mediante ajuste fino sobre aproximadamente 4,1 horas de habla conversacional suajili de Tanzania limpia y el conjunto Mozilla Common Voice 27.0 Swahili, utilizando GPU Kaggle T4. El checkpoint seleccionado es `v6r2_v5init_lr5e-5@400`.

La model card menciona un motor neuronal opcional (`neural_engine="off"` en los ejemplos), lo que sugiere que el modelo puede ejecutarse sin aceleración neuronal dedicada. También se incluye una marca de agua opcional (`watermark=False`) y la posibilidad de clonar voces con 5-8 segundos de audio y su transcripción exacta. No se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (texto a voz) en suajili de Tanzania.
- Cuatro voces integradas en v6: Basil (masculina, por defecto), Lily (femenina), Aster (masculina) y Sage (masculina, mezcla de hablantes).
- Voces adicionales en v5: Asha, Baraka y Juma.
- Clonación de voz con 5-8 segundos de grabación y transcripción exacta.
- Ejecución sin tarjeta gráfica y con motor neuronal desactivado (`neural_engine="off"`).
- Generación de audio de hasta 30 segundos por llamada.
- Soporte de semilla (`seed`) para reproducibilidad y control de variación.
- Formato de salida WAV (PCM_16) mediante `soundfile`.
- Idiomas: únicamente suajili (sw).
- No se mencionan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- **Lectura de noticias y contenidos en suajili**: el modelo puede convertir texto de noticias o artículos en audio con voces masculinas y femeninas, útil para medios locales o aplicaciones de accesibilidad en Tanzania.
- **Narración de historias y audiolibros**: con varias voces (Lily, Basil, Aster, Sage) se pueden generar diálogos multi-voz para cuentos infantiles o material educativo, como demuestra el ejemplo de "multi-voice story" de la model card.
- **Asistentes de voz sin conexión en dispositivos móviles**: su tamaño reducido y la ejecución sin GPU permiten integrarlo en aplicaciones móviles o sistemas embebidos para leer respuestas al usuario en suajili.
- **Educación y aprendizaje de idiomas**: se puede usar para practicar pronunciación y comprensión auditiva de suajili de Tanzania con voces naturales y control de semilla.
- **Accesibilidad para personas con discapacidad visual**: lectura en voz alta de textos en suajili en ordenadores convencionales sin hardware especializado.
- **Clonación de voz para locuciones personalizadas**: con 5-8 segundos de audio propio, un usuario puede generar una voz personalizada para sus contenidos, siempre que cuente con consentimiento.
- **Prototipado de interfaces de voz**: gracias a la instalación sencilla (pip + descarga desde Hugging Face) y al formato GGUF/8 bits, es adecuado para pruebas rápidas en entornos de desarrollo.

## Benchmarks y rendimiento

La model card proporciona una evaluación en un conjunto de 36 clips reservados:

| Modelo | MMS CER | UTMOS | F0 std (semitonos) |
|---|---:|---:|---:|
| Era v6, 8-bit | 1,70% | 4,041 | 2,459 |
| Era v5, 8-bit | 1,81% | 4,039 | 2,332 |

La model card señala que la mejora respecto a v5 es pequeña. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; la model card indica que funciona en un ordenador convencional sin tarjeta gráfica y que el modelo v5 ocupa 79 MB en archivos de síntesis y 49 MB para copiar una voz nueva. El repositorio completo ocupa 0,7 GB.
- **GPU recomendadas**: no se especifican; el entrenamiento se realizó en Kaggle T4, pero la inferencia está diseñada para CPU.
- **Consumer GPU**: cabe en cualquier GPU consumer e incluso en CPU, según la model card.
- **Opciones de despliegue**: paquete Python `neutts` (instalación con `pip install era/wheels/neutts-*.whl`) y descarga mediante `huggingface_hub`. Se menciona formato GGUF en los tags, aunque la model card no detalla el uso con llama.cpp u Ollama.
- **Latencia y throughput**: no disponibles. La model card indica que cada llamada genera como máximo 30 segundos de habla y recomienda dividir textos largos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el propio modelo base neuphonic/neutts-mini-1 es el punto de partida, pero no se incluyen sus especificaciones ni resultados de benchmarks en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Era v6 | No disponible (v5: 37 M) | No disponible | MMS CER 1,70%; UTMOS 4,041 | neutts-open-license-1.1 | Hugging Face, GGUF |
| neuphonic/neutts-mini-1 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otros modelos TTS en suajili | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Idioma único**: solo soporta suajili (sw) de Tanzania; no está entrenado para otros idiomas ni variantes dialectales.
- **Riesgo de alucinación en TTS**: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas o artefactos; la model card recomienda escribir los números como palabras (por ejemplo, "ishirini na tano").
- **Límite de duración**: cada llamada genera como máximo 30 segundos de habla; es necesario dividir textos largos.
- **Clips silenciosos**: la model card advierte que si un clip sale en silencio, se pruebe otra semilla (`seed`).
- **Voces de referencia privadas**: las grabaciones de referencia de las voces incluidas provienen de fuentes privadas y no se distribuyen; solo se incluyen las codificaciones cacheadas y las transcripciones.
- **Licencia**: neutts-open-license-1.1 es una licencia "other"; es necesario revisar sus términos para uso comercial.
- **Clonación de voz**: solo debe usarse la voz de otra persona con su consentimiento explícito.
- **Documentación incompleta**: no se detallan la arquitectura interna, el contexto, la latencia ni el rendimiento en producción.
- **Sesgos**: no se documentan sesgos conocidos, pero el entrenamiento con Common Voice y datos privados puede reflejar sesgos de los hablantes de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/eddiegulay/era-swahili-tts
- Demo (Space): https://huggingface.co/spaces/eddiegulay/era-swahili-tts-demo
- Código y notebooks: https://github.com/eddiegulay/era
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Dataset: https://huggingface.co/datasets/sartifyllc/kiswahili-asr-challenge-eval
- Dataset: https://huggingface.co/datasets/geraldamasi/common-voice-27-swahili
