# Maximilian228/Geode-STT-whisper-turbo-uk

## Resumen

Geode-STT-whisper-turbo-uk es un paquete de reconocimiento automático del habla (ASR) derivado del fine-tune ucraniano de Whisper large-v3-turbo de OpenAI, publicado por el usuario Maximilian228 para la aplicación Android Geode. El modelo original (ihnatov-yuri/whisper-large-v3-turbo-uk) ha sido convertido al formato de sherpa-onnx y cuantizado a int8 para permitir inferencia totalmente offline en dispositivos móviles.

El paquete resuelve un problema concreto: ofrecer transcripción de voz en ucraniano e inglés dentro de una app Android sin depender de la nube ni de conectividad. La conversión a ONNX int8 reduce el peso del repositorio a 1,0 GB y permite ejecutar el modelo en CPU de teléfonos de gama media, con un pico de memoria de 1384 MB medido en un Redmi Note 9 Pro.

Es relevante porque demuestra un flujo completo de despliegue edge de un modelo Whisper grande: fine-tune específico de idioma, exportación a ONNX con sherpa-onnx y cuantización int8, con métricas de error y de rendimiento publicadas. La licencia MIT facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3-turbo usa ventanas de 30 s de audio) |
| Tipos de cuantizacion | int8 (MatMul, QInt8) |
| Idiomas soportados | ucraniano (uk), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (sherpa-onnx): `turbo-encoder.int8.onnx`, `turbo-decoder.int8.onnx`, `turbo-tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un Whisper large-v3-turbo, arquitectura encoder-decoder de tipo transformer diseñada para reconocimiento de voz. El modelo base es el fine-tune ucraniano de ihnatov-yuri sobre Whisper large-v3-turbo de OpenAI (revisión `9e9c80a41b2996c7386ce76e015f128186079655`), que a su vez parte del modelo original de OpenAI bajo licencia MIT.

La conversión realizada por el proyecto Geode mapea los pesos de Hugging Face de vuelta al layout de openai-whisper y los exporta con los scripts propios de sherpa-onnx (`scripts/whisper/export-onnx.py`, con la opción `--model turbo`). Posteriormente se aplica cuantización int8 sobre las operaciones MatMul (QInt8). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el fine-tune original.

## Capacidades

- Reconocimiento automático del habla (ASR) en ucraniano e inglés.
- Transcripción offline en dispositivo, sin conexión a red.
- Inferencia en CPU mediante sherpa-onnx (no requiere GPU).
- Ejecución en Android a través de la app Geode (entrada de voz en el chat, conversación manos libres y lectura de respuestas en voz alta).
- Empaquetado ligero en tres ficheros ONNX más el vocabulario de tokens.
- No se documentan capacidades de traducción, diarización de hablantes, timestamps por palabra ni tool calling.

## Casos de uso

- Dictado de voz en apps Android: integrar el paquete sherpa-onnx en una aplicación móvil para transcribir la entrada de voz del usuario en ucraniano o inglés sin enviar audio a servidores, aprovechando el bajo consumo de memoria medido (1384 MB de pico).
- Asistentes conversacionales manos libres: usar el reconocedor como primera etapa de un pipeline de voz a texto en un asistente local, combinándolo con un LLM on-device o remoto para conversación multi-turno.
- Accesibilidad para personas con discapacidad motriz: permitir la escritura por voz en aplicaciones de mensajería o formularios en dispositivos de gama media, dado que el modelo corre en CPU con 4 hilos.
- Transcripción de notas de voz y reuniones en ucraniano: procesar grabaciones de audio en local para generar texto sin depender de servicios cloud, útil en contextos de privacidad o conectividad limitada.
- Subtitulado y lectura en voz alta: combinar la transcripción con un motor TTS para leer respuestas o generar subtítulos en aplicaciones de contenido en ucraniano.
- Procesamiento por lotes en servidores con CPU: desplegar el paquete ONNX en entornos sin GPU para transcribir archivos de audio en ucraniano e inglés con sherpa-onnx.
- Evaluación de calidad ASR en ucraniano: usar las métricas publicadas (WER 5,29 % en FLEURS) como referencia para comparar otros reconocedores en ese idioma.

## Benchmarks y rendimiento

| Idioma | Metrica | Error % | Enunciados | Medicion |
|---|---|---|---|---|
| uk | WER | 5,29 | 30 | sherpa-onnx, ficheros del paquete, CPU de portatil |
| en | WER | 6,9 | 30 | sherpa-onnx, ficheros del paquete, CPU de portatil |

Las métricas se midieron sobre el conjunto de test de FLEURS con normalización (sin distinguir mayúsculas ni puntuación).

Rendimiento en dispositivo (Redmi Note 9 Pro, Snapdragon 720G, sherpa-onnx v2.0.1 CLI, 4 hilos):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 4,4 s |
| RTF (clip de 10 s) | 2,05 |
| Pico de memoria (VmHWM) | 1384 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para inferencia en CPU con ONNX int8.
- GPU recomendadas: no se documentan; el paquete está orientado a CPU.
- Cabe en dispositivos móviles de gama media: medido en Redmi Note 9 Pro (Snapdragon 720G) con 1384 MB de pico de memoria y RTF de 2,05.
- Opciones de despliegue: sherpa-onnx (CLI v2.0.1 y librería), integración en la app Android Geode; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 2,05 en el dispositivo citado (un clip de 10 s tarda aproximadamente el doble de su duración en procesarse).
- Tamaño del repositorio: 1,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-STT-whisper-turbo-uk | no disponible | ventanas de 30 s (Whisper turbo) | uk, en | MIT | ONNX sherpa-onnx |
| ihnatov-yuri/whisper-large-v3-turbo-uk | no disponible | ventanas de 30 s | uk, en | MIT | pesos Hugging Face |
| Whisper large-v3-turbo (OpenAI) | no disponible | ventanas de 30 s | multilingue | MIT | pesos originales |

No se dispone de datos comparativos de rendimiento con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre ucraniano e inglés; no se garantiza calidad en otros idiomas.
- Las métricas WER publicadas se calcularon sobre solo 30 enunciados por idioma, por lo que la estimación tiene alta varianza.
- El RTF de 2,05 en el dispositivo de referencia implica que la transcripción es más lenta que el tiempo real en ese hardware; para clips largos la latencia puede ser notable.
- Riesgo de alucinación típico de Whisper en segmentos de silencio o audio ruidoso; no se documentan mecanismos de mitigación.
- El pico de memoria de 1384 MB puede ser problemático en dispositivos con poca RAM o con límites estrictos de memoria de aplicación.
- No se documentan sesgos específicos del fine-tune ucraniano.
- La licencia MIT permite uso comercial, pero se recomienda revisar la atribución requerida a OpenAI y a ihnatov-yuri.
- No se dispone de información sobre el proceso de entrenamiento del fine-tune ni sobre su composición de datos.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-STT-whisper-turbo-uk
- Modelo base: https://huggingface.co/ihnatov-yuri/whisper-large-v3-turbo-uk
- App Geode: https://geode.tifu.xyz
- Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
