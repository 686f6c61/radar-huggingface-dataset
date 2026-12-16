# Dancenteno/voz-bruno-piper

## Resumen

Voz Bruno es un modelo de síntesis de voz (text-to-speech) en español, de una sola voz masculina, distribuido en formato Piper/ONNX para la aplicación DriveRead. Lo publica el usuario Dancenteno en Hugging Face con licencia Apache 2.0 y está pensado para la sección Narrativa de esa aplicación, con un tono conversacional y cálido orientado a ensayo, divulgación y no ficción.

Técnicamente es un modelo Piper `medium` a 22 050 Hz, afinado a partir del checkpoint en español `davefx` de `rhasspy/piper-checkpoints`. La voz se generó de forma sintética con Qwen3-TTS (VoiceDesign), y los clips de entrenamiento se produjeron leyendo frases en español de Common Voice (CC0), filtrándose posteriormente con Whisper large-v3.

Es relevante porque Piper es un motor TTS ligero y de código abierto que permite inferencia local en CPU con latencias bajas, y este modelo ofrece una voz en español lista para usar en aplicaciones de lectura de texto a voz sin depender de servicios en la nube. El repo ocupa aproximadamente 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (modelo `medium`), formato ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español (`es`, variante `es_ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`es_ES-bruno-ultimo-medium.onnx` y `.onnx.json`) |
| Frecuencia de muestreo | 22 050 Hz |
| Voces | una sola voz (masculina) |
| Tamano del repo | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Piper, un sistema TTS neuronal basado en VITS (variational inference with adversarial learning for end-to-end text-to-speech) y exportado a ONNX para inferencia eficiente. El tamaño `medium` corresponde a la variante intermedia de la familia Piper, con una sola voz y salida a 22 050 Hz. No se detallan en la información disponible el número de parámetros ni la composición exacta de la red.

El proceso de creación consta de cuatro pasos documentados por el autor: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) describiendo un narrador cálido y conversacional; después se generaron clips leyendo frases en español de Common Voice (CC0); a continuación se filtraron los clips con Whisper large-v3; y finalmente se afinó un modelo Piper `medium` a partir del checkpoint en español `davefx` de `rhasspy/piper-checkpoints`. El punto final corresponde a 800 épocas de entrenamiento. El autor indica que se trata de una voz sintética que no imita a ninguna persona real. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Síntesis de voz (text-to-speech) en español a partir de texto plano.
- Voz masculina única, con tono conversacional y relajado, orientada a narración.
- Salida de audio a 22 050 Hz en formato WAV.
- Ejecución local mediante Piper (`piper-tts`), sin dependencia de API externa.
- Inferencia en CPU y en GPU mediante el runtime ONNX.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es exclusivamente un modelo TTS).
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Lectura de libros y artículos en la app DriveRead: el modelo se integra en la sección Narrativa para leer en voz alta textos de no ficción y divulgación, aprovechando su tono conversacional y su licencia permisiva.
- Audiolibros y pódcast automatizados: permite convertir capítulos o guiones en audio WAV de forma local, sin costes por carácter ni envío de contenido a terceros.
- Accesibilidad web y de aplicaciones: se puede usar para leer en voz alta noticias, documentación o correos a usuarios con discapacidad visual, ejecutándose en el propio dispositivo.
- Asistentes de voz embebidos y dispositivos de bajo consumo: al ser un modelo Piper `medium` en ONNX, cabe en dispositivos con recursos limitados y se ejecuta en CPU con latencia baja.
- Generación de avisos y locuciones dinámicas: anuncios de transporte, avisos de sistemas o mensajes de atención al cliente generados en tiempo real a partir de plantillas de texto.
- Prototipado de interfaces conversacionales: permite probar flujos de voz en español en entornos de desarrollo sin contratar servicios TTS comerciales, gracias a la licencia Apache 2.0.
- Contenido educativo y divulgativo: narración de materiales de estudio o vídeos explicativos con una voz uniforme y consistente a lo largo de todo el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa ~0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se especifican; al ser un modelo Piper `medium` en ONNX, funciona en CPU y en cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido del checkpoint.
- Opciones de despliegue: `piper-tts` (comando `python -m piper`), ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Bruno (Piper medium) | TTS Piper/ONNX, 22 050 Hz | español (`es_ES`) | 1 (masculina) | Apache 2.0 | Hugging Face (Dancenteno/voz-bruno-piper) |
| Piper `es_ES` `davefx` (checkpoint base) | TTS Piper | español | no disponible | no disponible en la información | `rhasspy/piper-checkpoints` |
| Qwen3-TTS (VoiceDesign) | TTS generativo | multilingüe | diseño de voz por descripción | Apache 2.0 | no disponible en la información |

El modelo se apoya directamente en el checkpoint en español `davefx` de `rhasspy/piper-checkpoints`, que actúa como base del afinado. Frente a Qwen3-TTS, que se usó para diseñar la voz, Voz Bruno es un modelo Piper ligero y de inferencia local, mientras que Qwen3-TTS es un sistema generativo de mayor complejidad. No se dispone de datos de benchmarks que permitan comparar calidad objetiva entre alternativas.

## Limitaciones y advertencias

- Es una voz sintética generada con Qwen3-TTS y entrenada con clips sintéticos filtrados por Whisper; puede presentar artefactos propios de datos sintéticos.
- Una sola voz y un solo idioma (español `es_ES`): no admite cambio de voz ni otros idiomas.
- No hay benchmarks publicados que acrediten calidad subjetiva (MOS) ni inteligibilidad medida.
- Riesgo de pronunciación incorrecta en nombres propios, siglas, extranjerismos o números no normalizados, habitual en modelos TTS.
- El modelo no imita a ninguna persona real, según el autor; debe evitarse su uso para suplantación de identidad.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- El repo no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso o validación externa.
- No se documentan requisitos de hardware ni latencias medidos, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-bruno-piper
- Piper (OHF-voice/piper1-gpl): https://github.com/OHF-voice/piper1-gpl
- Checkpoints de Piper (`rhasspy/piper-checkpoints`): https://huggingface.co/rhasspy/piper-checkpoints
