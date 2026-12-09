# Dancenteno/voz-atlas-piper

## Resumen

Voz Atlas es un modelo de síntesis de voz (text-to-speech) en español de España, desarrollado por Dancenteno para la sección Narrativa de la aplicación DriveRead. Se distribuye en formato Piper (`medium`, 22 050 Hz, una sola voz) y está pensado para narrar documentales de naturaleza e historia con un timbre masculino grave y pausado.

El modelo no es un LLM ni un sistema de razonamiento: es un modelo acústico de TTS basado en la arquitectura Piper, un sistema de síntesis neuronal ligero orientado a inferencia en CPU y dispositivos de bajos recursos. Se ha obtenido mediante fine-tuning del checkpoint en español `davefx` del repositorio `rhasspy/piper-checkpoints`, partiendo de una voz diseñada sintéticamente con Qwen3-TTS y entrenada con clips filtrados de Common Voice.

Su relevancia es acotada pero concreta: ofrece una voz española con estilo documental, licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB, lo que facilita su integración en aplicaciones de narración sin dependencias de servicios en la nube. No dispone de descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Piper (modelo `medium`), síntesis neuronal TTS |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de texto libre por frase) |
| Tipos de cuantización | no disponible (pesos ONNX; el modelo card no detalla variantes) |
| Idiomas soportados | español (es, es_ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper, un sistema de TTS neuronal diseñado para inferencia eficiente, con salida de audio a 22 050 Hz y una única voz. Se distribuyen dos checkpoints: `es_ES-atlas-mejor_mos-medium.onnx`, correspondiente al punto del entrenamiento con mejor puntuación de calidad automática, y `es_ES-atlas-ultimo-medium.onnx`, el punto final tras 800 épocas.

El proceso de creación descrito en la model card consta de cuatro pasos: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) describiendo el estilo del narrador; con esa voz se generaron clips leyendo frases en español de Common Voice (CC0); los clips se filtraron con Whisper large-v3; y finalmente se afinó un modelo Piper `medium` a partir del checkpoint en español `davefx` de `rhasspy/piper-checkpoints`. La model card indica explícitamente que es una voz sintética que no imita a ninguna persona real. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset más allá de Common Voice.

## Capacidades

- Síntesis de voz en español a partir de texto, con salida en formato WAV a 22 050 Hz.
- Voz masculina grave y pausada, con estilo documental de naturaleza e historia.
- Una sola voz; no hay selección de hablante ni clonación.
- Entrada de texto libre por frase mediante la CLI de Piper (`python -m piper`).
- Integración sencilla vía `piper-tts` y pesos ONNX.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.
- Capacidad multilingüe limitada al español.

## Casos de uso

- Narración de documentales en DriveRead: el modelo está entrenado específicamente para este estilo, con timbre grave y ritmo pausado, adecuado para contenido de naturaleza e historia.
- Audiolibros y contenido largo: al ser un modelo ligero en ONNX, permite generar narración por lotes sin depender de servicios externos.
- Accesibilidad en aplicaciones móviles o de escritorio: la inferencia local con Piper facilita la lectura en voz alta de textos en español sin conexión.
- Contenido educativo: narración de materiales didácticos con una voz neutra y sintética, sin problemas de derechos de imagen de personas reales.
- Prototipado rápido de interfaces de voz: la CLI de Piper permite generar muestras en segundos para validar experiencias de audio.
- Generación de audio para vídeos o pódcast internos: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una puntuación de calidad automática ("mejor MOS") usada para seleccionar el checkpoint, pero no se proporciona el valor numérico ni la metodología.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo Piper `medium` en ONNX, está pensado para ejecución en CPU.
- GPU recomendadas: no disponible; no requiere GPU para funcionar.
- Cabe en GPU de consumo: sí, en la práctica cualquier GPU moderna, aunque el diseño apunta a CPU.
- Opciones de despliegue: `piper-tts` (CLI y librería Python), con pesos ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Atlas (Piper) | Piper `medium` | es | no aplica | Apache 2.0 | Hugging Face, ONNX |
| Piper `davefx` (checkpoint base) | Piper | es | no aplica | no disponible | `rhasspy/piper-checkpoints` |
| Qwen3-TTS (VoiceDesign) | TTS neuronal | multilingüe | no aplica | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una voz sintética; no imita a ninguna persona real, pero puede reproducir sesgos prosódicos del corpus de entrenamiento (Common Voice).
- Al ser un modelo TTS, no genera texto ni razona; no debe evaluarse como LLM.
- Limitado al español; no soporta otros idiomas.
- Una sola voz y un solo estilo (documental); no hay control de emoción ni de hablante.
- Riesgo de artefactos de pronunciación en palabras poco frecuentes o nombres propios.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del checkpoint base `davefx` y de Common Voice (CC0).
- Sin descargas ni validación comunitaria en el momento de la consulta; el rendimiento real en producción no está verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-atlas-piper
- Repositorio Piper: https://github.com/OHF-voice/piper1-gpl
- Checkpoints Piper: `rhasspy/piper-checkpoints`
- Common Voice (CC0): https://commonvoice.mozilla.org
- Qwen3-TTS (VoiceDesign): no disponible en la información proporcionada
