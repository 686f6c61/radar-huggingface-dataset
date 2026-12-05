# Dancenteno/voz-creador-piper

## Resumen

Voz del Creador es un modelo de síntesis de voz (text-to-speech) en español para el motor Piper, desarrollado por el usuario Dancenteno y publicado en Hugging Face con licencia Apache 2.0. Se trata de un modelo `medium` de Piper que opera a 22 050 Hz y produce una única voz masculina grave, cálida y solemne, concebida específicamente para narrar la Biblia en la aplicación *Biblia con Voces*. No es un modelo de lenguaje generativo, sino un checkpoint acústico de TTS que convierte texto en audio.

El modelo se creó mediante un pipeline sintético: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0), después se generaron unos 30 minutos de audio leyendo el texto bíblico Reina-Valera 1909 (de dominio público), se filtraron los clips con Whisper large-v3 (conservando 247 de 249) y finalmente se afinó un modelo Piper `medium` a partir del checkpoint en español `davefx` de `rhasspy/piper-checkpoints`. El repositorio ocupa aproximadamente 0,1 GB e incluye dos checkpoints: el de mejor puntuación automática de calidad y el final del entrenamiento tras 800 épocas.

Su relevancia es acotada y muy específica: cubre una necesidad concreta de narración bíblica en español con una voz estable y de licencia permisiva, lo que permite integrarla en aplicaciones propias sin restricciones de uso comercial. Al ser un modelo Piper, se ejecuta en CPU con requisitos mínimos, lo que facilita el despliegue en dispositivos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (modelo `medium`), TTS acústico basado en VITS, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por fragmentos de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precisión nativa del checkpoint) |
| Idiomas soportados | español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |
| Frecuencia de muestreo | 22 050 Hz |
| Voces | una sola voz masculina |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Piper, un sistema de TTS neuronal basado en VITS que combina un codificador de texto, un predictor de duración y un decodificador acústico, exportado a ONNX para inferencia ligera. Se trata de un modelo `medium` de la familia Piper, lo que implica un compromiso entre calidad y velocidad adecuado para síntesis en tiempo real en CPU.

El entrenamiento partió del checkpoint en español `davefx` de `rhasspy/piper-checkpoints` y se afinó durante 800 épocas con aproximadamente 30 minutos de audio sintético generado por Qwen3-TTS a partir del texto bíblico Reina-Valera 1909. Los clips se filtraron con Whisper large-v3, conservando 247 de 249 muestras. No se documentan detalles sobre hiperparámetros, función de pérdida ni composición exacta del dataset más allá de lo indicado. La voz es enteramente sintética y no imita a ninguna persona real.

## Capacidades

- Síntesis de voz en español a partir de texto, con salida de audio a 22 050 Hz.
- Voz masculina grave, cálida y solemne, adecuada para narración formal.
- Generación de audio en formato WAV mediante la CLI de Piper (`python -m piper`).
- Inferencia en CPU sin necesidad de GPU, gracias a la exportación ONNX.
- Integración sencilla en aplicaciones Python mediante `piper-tts`.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al español.

## Casos de uso

- Narración bíblica en aplicaciones móviles o de escritorio: el modelo fue diseñado exactamente para leer el texto Reina-Valera 1909 en la app *Biblia con Voces*, con una voz solemne adecuada al registro.
- Audiolibros y contenido devocional: permite generar capítulos completos en audio de forma automatizada, con una voz consistente y de licencia permisiva para distribución.
- Lectura de textos largos en español en asistentes de accesibilidad: al ejecutarse en CPU con ONNX, puede integrarse en herramientas de lectura por voz para personas con discapacidad visual.
- Generación de audio para aplicaciones de meditación o contenido espiritual: la voz grave y pausada encaja en guiones de relajación o reflexión.
- Prototipado rápido de TTS en español en entornos con recursos limitados: su tamaño reducido (~0,1 GB) y su formato ONNX permiten desplegarlo en Raspberry Pi o contenedores ligeros.
- Integración en pipelines de generación de contenido editorial: conversión de artículos o textos doctrinales a audio para podcasts o boletines, con control total sobre la licencia Apache 2.0.
- Pruebas de concepto de narración personalizada: sirve como base para afinar variantes de voz a partir de un checkpoint Piper en español.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. En caso de usar GPU, no se documentan requisitos específicos.
- Cabe en GPU consumer: sí, aunque no es necesario; el tamaño del repositorio (~0,1 GB) permite cargarlo en cualquier dispositivo.
- Opciones de despliegue: CLI de Piper (`piper-tts`), integración Python mediante `python -m piper`, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la longitud del texto.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz del Creador (Piper medium) | TTS Piper/VITS | Español | 22 050 Hz | Apache 2.0 | Hugging Face |
| Piper `davefx` (checkpoint base) | TTS Piper/VITS | Español | no disponible | no disponible | rhasspy/piper-checkpoints |
| Qwen3-TTS (VoiceDesign) | TTS generativo | Multilingüe | no disponible | Apache 2.0 | Hugging Face |

La comparación directa con otros modelos TTS en español es limitada porque no se han publicado métricas de calidad (MOS, WER) para este checkpoint. Frente al checkpoint base `davefx`, la diferencia principal es el afinado con la voz sintética y el registro bíblico; frente a Qwen3-TTS, este modelo es mucho más ligero y apto para CPU, aunque con menor flexibilidad y una única voz.

## Limitaciones y advertencias

- Modelo de una sola voz y un solo idioma (español); no permite cambiar de hablante ni de registro.
- Entrenado con audio sintético generado por otro modelo TTS, lo que puede introducir artefactos o una prosodia menos natural que un corpus humano.
- Dataset de entrenamiento muy reducido (~30 minutos, 247 clips), lo que limita la cobertura fonética y la robustez ante textos atípicos.
- Riesgo de pronunciación incorrecta en nombres propios, neologismos o términos técnicos no presentes en el corpus bíblico.
- No es un modelo de lenguaje: no razona, no responde preguntas ni mantiene conversaciones; solo convierte texto en audio.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que la voz es sintética y no imita a personas reales; conviene verificar que el uso previsto cumpla con la normativa aplicable en materia de voces sintéticas.
- No se documentan métricas objetivas de calidad (MOS, WER) ni benchmarks, por lo que la evaluación cualitativa queda a cargo del usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dancenteno/voz-creador-piper
- Repositorio Piper (OHF-voice): https://github.com/OHF-voice/piper1-gpl
- Checkpoints Piper de rhasspy: https://huggingface.co/rhasspy/piper-checkpoints
- Qwen3-TTS (VoiceDesign): no disponible en la informacion proporcionada
- Whisper large-v3: no disponible en la informacion proporcionada
