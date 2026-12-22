# Dancenteno/voz-eleanor-piper

## Resumen

Voz Eleanor es un modelo de síntesis de voz (text-to-speech) en inglés basado en Piper, desarrollado por el usuario Dancenteno para la aplicación DriveRead. Se trata de una voz sintética femenina madura de estilo narrador de audiolibros, con un tono cálido e íntimo, empaquetada en formato ONNX y con una frecuencia de muestreo de 22.050 Hz.

El modelo se ha construido mediante un proceso de destilación de voz: primero se diseñó la voz con Qwen3-TTS (VoiceDesign), después se generaron clips leyendo frases en inglés de Common Voice (CC0), se filtraron con Whisper large-v3 y finalmente se ajustó un checkpoint de Piper `medium` (originalmente `ljspeech`) durante 800 épocas. El repositorio ocupa aproximadamente 0,1 GB e incluye dos checkpoints: el de mejor puntuación MOS y el final.

Su relevancia radica en que ofrece una voz de narración en inglés lista para usar en pipelines TTS ligeros con Piper, con licencia Apache 2.0 y sin dependencia de servicios en la nube, lo que facilita su integración en aplicaciones de lectura o audiolibros en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper `medium` (VITS, modelo TTS de un solo hablante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; longitud de frase limitada por el pipeline) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |

Frecuencia de muestreo: 22.050 Hz. Repositorio: ~0,1 GB. Checkpoints incluidos: `en_US-eleanor-mejor_mos-medium.onnx` y `en_US-eleanor-ultimo-medium.onnx`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Piper, un sistema TTS neuronal de extremo a extremo basado en VITS, que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial para entrenamiento. El checkpoint base empleado es el modelo público `ljspeech` de `rhasspy/piper-checkpoints`, sobre el que se ha realizado un ajuste fino de 800 épocas.

El proceso de creación de datos consistió en: (1) diseño de la voz mediante Qwen3-TTS VoiceDesign a partir de una descripción textual de una narradora de audiolibros femenina madura, cálida e íntima; (2) generación de clips leyendo frases en inglés procedentes de Common Voice (CC0); (3) filtrado de los clips con Whisper large-v3 para garantizar la calidad de la transcripción; y (4) ajuste fino del checkpoint Piper `medium`. El resultado es una voz completamente sintética que no imita a ninguna persona real.

## Capacidades

- Síntesis de voz en inglés con timbre femenino maduro y estilo narrador de audiolibros.
- Generación de audio a 22.050 Hz en formato WAV mediante el CLI de Piper.
- Modelo de un solo hablante (single speaker).
- Ejecución local en CPU o GPU a través de `piper-tts` (paquete Python) o binarios de Piper.
- Integración sencilla en pipelines de lectura por voz y audiolibros.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).
- No dispone de control de emoción, velocidad o prosodia más allá de los parámetros estándar de Piper.

## Casos de uso

- Narración de audiolibros en inglés: el modelo está entrenado específicamente para lectura de frases largas con un tono de narrador, por lo que puede convertir capítulos de texto en audio mediante `piper -m en_US-eleanor-mejor_mos-medium.onnx -f out.wav`, con la ventaja de ejecutarse en local sin coste por petición.
- Lectura por voz en aplicaciones de conducción o accesibilidad: su integración en la app DriveRead demuestra su idoneidad para leer contenido en inglés en entornos donde el usuario no puede mirar la pantalla, con latencia baja al ser un modelo `medium` en ONNX.
- Generación de contenido para podcasts y vídeos: permite producir locuciones en inglés de forma reproducible y sin depender de APIs externas, útil para prototipos y producción de contenido bajo licencia Apache 2.0.
- Sistemas de notificaciones y avisos en inglés: al ser un modelo ligero (~0,1 GB), puede desplegarse en dispositivos con recursos limitados para leer mensajes cortos generados dinámicamente.
- Pruebas de integración en pipelines TTS: sirve como voz de referencia para validar flujos de conversión texto-a-voz en aplicaciones que usan Piper, con dos checkpoints disponibles para comparar calidad MOS frente a versión final.
- Educación y aprendizaje de idiomas: la voz puede leer frases en inglés de Common Voice para ejercicios de escucha, aprovechando que el modelo está entrenado sobre ese corpus y mantiene una dicción clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente indica que uno de los checkpoints es el de "mejor MOS" tras 800 épocas, pero no se aportan valores numéricos de MOS, WER ni comparativas con otras voces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo Piper `medium` en ONNX de ~0,1 GB, la inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, e incluso CPU moderna ofrece latencia aceptable.
- Cabe en cualquier GPU de consumo e incluso en Raspberry Pi o dispositivos embebidos, dado el tamaño reducido del repositorio.
- Opciones de despliegue: `piper-tts` (Python CLI), binarios de Piper, ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos TTS).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Eleanor (Piper) | TTS Piper `medium` | en | 22.050 Hz | Apache 2.0 | Hugging Face (este repo) |
| Piper `ljspeech` (base) | TTS Piper `medium` | en | 22.050 Hz | Dominio público / MIT (según checkpoint) | `rhasspy/piper-checkpoints` |
| Qwen3-TTS VoiceDesign | TTS generativo | multi | no disponible | Apache 2.0 | Usado para diseñar la voz |
| Whisper large-v3 | ASR (no TTS) | multi | 16 kHz | MIT | Usado para filtrado |

No se dispone de datos de benchmarks comparativos entre estas opciones en la información proporcionada, por lo que la comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- Es una voz sintética: no imita a ninguna persona real, pero su uso debe respetar la licencia Apache 2.0 y las políticas de la aplicación donde se integre.
- Solo soporta inglés (`en`); no hay soporte multilingüe.
- Modelo de un solo hablante: no permite cambiar de voz sin cambiar de checkpoint.
- Riesgo de alucinación en el sentido de pronunciación incorrecta de palabras poco frecuentes, siglas o nombres propios, al ser un modelo TTS entrenado sobre frases de Common Voice.
- La calidad depende del filtrado con Whisper large-v3; no se documentan métricas objetivas de MOS ni WER.
- No hay información sobre sesgos de pronunciación (acentos, dialectos) ni sobre el rango de edades o estilos que cubre la voz.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni informes de uso en producción.
- No se documentan restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-eleanor-piper
- Piper (repositorio oficial): https://github.com/OHF-voice/piper1-gpl
- Checkpoints de Piper: `rhasspy/piper-checkpoints`
- Qwen3-TTS (VoiceDesign): no se proporciona enlace en la información disponible
- Common Voice (CC0): no se proporciona enlace en la información disponible
- Whisper large-v3: no se proporciona enlace en la información disponible
