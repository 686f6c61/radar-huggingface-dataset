# Dancenteno/voz-finn-piper

## Resumen

Voz Finn es un modelo de síntesis de voz (text-to-speech) en inglés para Piper, orientado a un personaje infantil: un niño de unos 8 años, alegre y curioso, pensado para la lectura de cuentos infantiles en la aplicación DriveRead. Lo desarrolla el usuario Dancenteno y se publica en formato ONNX con licencia Apache 2.0.

El modelo es un checkpoint `medium` de Piper a 22.050 Hz con un único hablante, afinado a partir del checkpoint de dominio público `ljspeech` de `rhasspy/piper-checkpoints`. La voz es completamente sintética: se diseñó con Qwen3-TTS (VoiceDesign, Apache 2.0) a partir de una descripción textual y no imita a ninguna persona real.

Su relevancia es acotada y práctica: ofrece una voz infantil en inglés lista para integrarse en pipelines de TTS locales con Piper, sin dependencias de servicios en la nube, aunque el repositorio no incluye métricas objetivas publicadas ni un volumen de uso relevante (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS, modelo `medium` de un solo hablante, salida a 22.050 Hz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-voz; longitud de entrada limitada por la segmentacion del texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el modelo card no detalla variantes cuantizadas) |
| Idiomas soportados | ingles (`en`, variante `en_US`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`en_US-finn-mejor_mos-medium.onnx` y `en_US-finn-ultimo-medium.onnx`), cada uno con su `.onnx.json` |

## Arquitectura y entrenamiento

Se trata de un modelo Piper `medium`, la familia de TTS neuronal de OHF-voice, distribuido en ONNX y ejecutable con `piper-tts`. El checkpoint final se afinó durante 800 épocas partiendo del modelo `ljspeech` de dominio público disponible en `rhasspy/piper-checkpoints`. Se publican dos checkpoints: `en_US-finn-mejor_mos-medium.onnx`, correspondiente a la mejor puntuación MOS, y `en_US-finn-ultimo-medium.onnx`, correspondiente al estado final del entrenamiento.

El proceso de creación fue sintético en dos etapas: primero se diseñó la voz con Qwen3-TTS (modo VoiceDesign, Apache 2.0) a partir de una descripción textual (niño de unos 8 años, alegre, curioso y juguetón); después se generaron clips leyendo frases en inglés procedentes de Common Voice (CC0), que se filtraron con Whisper large-v3 antes de usarse para el ajuste fino. El modelo card no indica el número de tokens, horas de audio ni la composición final del dataset tras el filtrado.

## Capacidades

- Síntesis de voz (TTS) en inglés estadounidense con una voz infantil sintética de un solo hablante.
- Salida de audio a 22.050 Hz en formato WAV mediante la CLI de `piper-tts`.
- Ejecución local y sin conexión: los pesos ONNX permiten inferencia en CPU.
- Integración sencilla por línea de comandos (`python -m piper -m <modelo>.onnx -f out.wav`) o como librería.
- No dispone de clonación de voz, control de emociones por etiquetas, tool calling, razonamiento ni capacidades multimodales.

## Casos de uso

- Audiolibros y cuentos infantiles: el timbre de niño de 8 años encaja con narraciones para público infantil; se puede trocear el texto por párrafos y sintetizar cada fragmento con Piper para generar un WAV por capítulo.
- Aplicaciones de lectura asistida (como DriveRead, caso declarado por el autor): lectura en voz alta de textos en inglés en secciones infantiles, con ejecución local en el dispositivo para evitar costes de API y latencia de red.
- Aprendizaje de inglés para niños: reproducción de frases y vocabulario con una voz cercana a la edad del usuario, útil en apps educativas.
- Prototipado de asistentes conversacionales infantiles: generación rápida de respuestas habladas en demos y pruebas de concepto sin contratar un servicio de TTS.
- Generación de contenido para vídeo y audio bajo demanda: narración de guiones cortos en pipelines de producción por lotes, dado que el modelo es ligero y se ejecuta en CPU.
- Accesibilidad en contenidos web o aplicaciones: conversión de texto a audio para usuarios con dificultades de lectura, limitado a contenido en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El nombre del checkpoint `en_US-finn-mejor_mos-medium.onnx` sugiere que se seleccionó por puntuación MOS, pero el valor numérico no se incluye en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un modelo Piper `medium` en ONNX, el consumo de memoria es reducido y suele ejecutarse en CPU sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime sería suficiente, aunque no es necesaria.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna e incluso en CPU; el modelo card no aporta cifras de memoria.
- Opciones de despliegue: `piper-tts` (CLI y librería Python) sobre ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Hablantes | Formato | Licencia |
|---|---|---|---|---|---|
| Voz Finn (Dancenteno) | Piper medium, 22.050 Hz | en (en_US) | 1 (sintetica infantil) | ONNX | Apache 2.0 |
| Piper LJSpeech (`en_US-ljspeech-medium`) | Piper medium | en (en_US) | 1 (femenina) | ONNX | Dominio publico segun rhasspy |
| Qwen3-TTS VoiceDesign | TTS generativo | Multilingue | Diseno por descripcion | no disponible | Apache 2.0 |

La comparativa se limita a estos modelos porque no se dispone de datos de rendimiento objetivos del modelo evaluado ni de alternativas con voz infantil equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en_US`); no hay cobertura multilingue.
- Voz infantil sintetica: puede presentar artefactos propios de un ajuste fino corto (800 épocas sobre un checkpoint base) y no se han publicado evaluaciones MOS ni pruebas de naturalidad.
- Riesgo de alucinacion o pronunciacion incorrecta en nombres propios, siglas y números; no hay datos sobre manejo de fonemas especiales.
- Al ser una voz sintetica generada con otro modelo, conviene verificar que el uso final cumple las condiciones de Apache 2.0 y las politicas de la plataforma de destino.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de estabilidad ni mantenimiento.
- No apta para clonacion de voz ni para imitar a personas reales; el autor indica explicitamente que no imita a ninguna persona.
- La calidad puede degradarse con textos largos si el consumidor no segmenta correctamente la entrada.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-finn-piper
- Piper (repositorio): https://github.com/OHF-voice/piper1-gpl
- Checkpoints base de Piper: rhasspy/piper-checkpoints (referenciado en la model card, sin URL completa en la informacion proporcionada)
