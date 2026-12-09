# Dancenteno/voz-mateo-piper

## Resumen

Voz Mateo es un modelo de síntesis de voz (text-to-speech) en español de España construido sobre la arquitectura Piper, en su variante `medium` y con una frecuencia de muestreo de 22 050 Hz. Lo publica el usuario Dancenteno en Hugging Face y está pensado específicamente para la narración de cuentos dentro de la aplicación DriveRead, con un timbre masculino suave, amable y algo juguetón, estilo narrador. Es un modelo de una sola voz, orientado a un caso de uso muy concreto y no a un TTS generalista multilingüe.

El modelo se distribuye en formato ONNX junto con su fichero de configuración `.onnx.json`, e incluye dos puntos de control: el que obtuvo mejor puntuación automática de calidad (MOS) y el estado final tras 800 épocas de entrenamiento. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace muy ligero para despliegue en local o en servidores modestos.

Su relevancia actual es la de un ejemplo de pipeline de destilación de voz sintética: se generó una voz de referencia con Qwen3-TTS (VoiceDesign), se sintetizaron clips leyendo frases de Common Voice en español, se filtraron con Whisper large-v3 y se afinó un checkpoint Piper en español. La licencia Apache 2.0 facilita su reutilización comercial, aunque el modelo no cuenta con descargas ni validación externa en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS, modelo `medium`), inferencia en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | es (español, variante es_ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |

## Arquitectura y entrenamiento

El modelo es un Piper `medium`, es decir, un TTS neuronal de la familia VITS exportado a ONNX, con salida a 22 050 Hz y una única voz. Piper está optimizado para inferencia ligera y de baja latencia en CPU, lo que explica el tamaño reducido del repositorio (0,1 GB) y su idoneidad para integrarse en aplicaciones de escritorio o móviles.

El proceso de creación, según la model card, fue el siguiente: primero se diseñó la voz con Qwen3-TTS en modo VoiceDesign, describiendo el estilo del narrador; con esa voz se generaron clips leyendo frases en español de Common Voice (CC0); los clips se filtraron con Whisper large-v3; y finalmente se afinó un modelo Piper `medium` a partir del checkpoint en español `davefx` de `rhasspy/piper-checkpoints`. Se documentan dos artefactos: el mejor punto según la puntuación automática de calidad (MOS) y el punto final tras 800 épocas. No se detallan hiperparámetros, número de tokens de audio, composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables de forma habitual en TTS).

## Capacidades

- Síntesis de voz en español de España a partir de texto, con voz masculina única de estilo narrador.
- Salida de audio a 22 050 Hz en formato WAV mediante la CLI de Piper.
- Inferencia ligera en ONNX, apta para CPU y para entornos con recursos limitados.
- Integración sencilla mediante `piper-tts` (Python) y el binario `python -m piper`.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para agentes.
- No dispone de modo thinking, visión ni audio de entrada.
- Multilingüismo limitado al español; no se documentan otras lenguas.
- No se documentan capacidades de control de emoción, velocidad o prosodia más allá del estilo fijado en el entrenamiento.

## Casos de uso

- Narración de cuentos en DriveRead: es el caso de uso original; el modelo produce una lectura pausada y amable adecuada para contenido infantil y narrativo, con un timbre consistente en frases largas.
- Audiolibros y ficción serializada: al ser una voz única y estable, permite generar capítulos completos por lotes con la CLI de Piper y concatenar los WAV resultantes.
- Contenido educativo accesible: lectura en voz alta de materiales de texto para usuarios con dificultades visuales o de lectura, ejecutándose en local sin depender de servicios en la nube.
- Asistentes de voz embebidos: al ser ONNX de 0,1 GB, puede desplegarse en dispositivos de borde o en aplicaciones de escritorio con requisitos de latencia bajos.
- Prototipado rápido de TTS en español: sirve como base para experimentar con el pipeline de Piper y comparar el punto `mejor_mos` frente al `ultimo` en tareas de narración.
- Generación de avisos y locuciones cortas: mensajes de sistema, notificaciones o introducciones de pódcast donde se requiere una voz masculina neutra en español de España.
- Pruebas de integración en pipelines de audio: conversión de texto a WAV dentro de flujos automatizados de generación de contenido, dado el formato ONNX y la CLI simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona una puntuación automática de calidad (MOS) usada para seleccionar el checkpoint `mejor_mos`, sin aportar el valor numérico ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; Piper está optimizado para CPU y el modelo ocupa aproximadamente 0,1 GB en disco.
- GPU recomendadas: no se documentan; el modelo puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, por su tamaño reducido, aunque no es necesario; también funciona en CPU.
- Opciones de despliegue: `piper-tts` (CLI de Python), runtime ONNX y cualquier entorno que cargue modelos ONNX. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que no son adecuados para este tipo de modelo TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Mateo (Piper medium) | TTS VITS/ONNX, voz única | es_ES | 22 050 Hz | Apache 2.0 | Hugging Face, 0 descargas |
| Piper es_ES davefx (checkpoint base) | TTS VITS/ONNX, voz única | es_ES | no disponible | no disponible | rhasspy/piper-checkpoints |
| Qwen3-TTS (VoiceDesign) | TTS generativo con diseño de voz | multilingüe | no disponible | Apache 2.0 | Disponible públicamente |

La comparación se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento comparables entre ellos.

## Limitaciones y advertencias

- Es una voz sintética: no imita a ninguna persona real, según declara el autor.
- No se han publicado métricas objetivas de calidad (MOS, WER, similitud de voz) más allá de la selección interna del checkpoint.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación por parte de la comunidad.
- Una sola voz y un solo idioma (español de España); no cubre otras variantes del español ni otras lenguas.
- Riesgo de alucinación acústica y de errores de pronunciación en nombres propios, siglas y números, habitual en modelos TTS pequeños.
- No se documentan sesgos específicos, pero al entrenarse con frases de Common Voice y una voz generada por Qwen3-TTS, puede heredar sesgos prosódicos o de estilo de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de las fuentes de datos (Common Voice CC0 y el checkpoint base `davefx`) antes de un despliegue en producción.
- El repositorio no incluye información sobre cuantización ni sobre latencia, lo que dificulta planificar un despliegue a gran escala.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Dancenteno/voz-mateo-piper)
- [Piper (OHF-voice/piper1-gpl)](https://github.com/OHF-voice/piper1-gpl)
- [Checkpoints de Piper (rhasspy/piper-checkpoints)](https://huggingface.co/rhasspy/piper-checkpoints)
- [Common Voice (Mozilla)](https://commonvoice.mozilla.org/)
- [Qwen3-TTS](https://huggingface.co/Qwen)
- [Whisper large-v3](https://huggingface.co/openai/whisper-large-v3)
