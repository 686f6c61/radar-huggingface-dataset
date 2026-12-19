# gimghoon/smart-turn-ko-v4

## Resumen

Smart Turn KO v4 es un modelo de detección de fin de turno (end-of-turn) para conversaciones habladas en coreano, desarrollado por el usuario gimghoon como un fine-tuning de pipecat-ai/smart-turn-v3.2. Su funcion es recibir 8 segundos de audio a 16 kHz representados como características Whisper de 80x800 y devolver la probabilidad de que el hablante haya terminado su intervención, lo que permite a los sistemas de voz conversacionales decidir cuando tomar el turno de palabra sin cortar al usuario.

El modelo se presenta como un reemplazo directo (drop-in) de smart-turn-v3.2, con la misma interfaz de entrada y salida, y se distribuye en formato ONNX con un tamaño de repositorio de 0,1 GB. Se entrenó íntegramente con datos sintéticos: 1.465 guiones de llamadas telefónicas en coreano generados por Gemini y leídos con clonación de voz de Qwen3-TTS-12Hz-1.7B-Base, lo que da lugar a 2.268 turnos de entrenamiento tras control de calidad con Whisper.

Su relevancia radica en que aborda un problema específico de los asistentes de voz en coreano: distinguir pausas internas de una intervención de pausas que marcan su final. Los resultados son mixtos: mejora a Smart Turn v3.2 en validación (691 ms frente a 734 ms en Lat@5%), pero la mejora no se demuestra en el conjunto de test (2.170 ms frente a 2.356 ms, AUC 0.569 frente a 0.589).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Whisper (caracteristicas de entrada 80x800) con cabeza de clasificacion binaria; arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8 segundos de audio a 16 kHz (entrada fija de 80x800 caracteristicas Whisper) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | coreano (ko) |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX (dos ficheros: smart-turn-ko-v4.onnx y smart-turn-ko-v4-step690.onnx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de pipecat-ai/smart-turn-v3.2, orientada a la detección de fin de turno a partir de características de audio tipo Whisper. La entrada es una ventana de 8 segundos de audio a 16 kHz convertida en una matriz de 80x800 características, y la salida es una probabilidad escalar de que el hablante haya terminado. No se dispone de detalles adicionales sobre el número de capas, dimensiones internas o parámetros totales.

El entrenamiento se realizó durante 3 épocas con una tasa de aprendizaje de 2e-5 y un peso de destilación de 0.3 hacia el Smart Turn original. Las etiquetas se tomaron a 0,1, 0,2 y 0,3 segundos dentro de cada pausa. Los datos son completamente sintéticos: 1.465 guiones de llamadas telefónicas en coreano escritos por Gemini, sembrados con diálogos KLUE-WoS (CC BY-SA 4.0) y leídos mediante clonación de voz con Qwen3-TTS-12Hz-1.7B-Base. Tras el control de calidad con Whisper quedaron 2.268 turnos de entrenamiento. Las pausas internas (hold) y las pausas de fin de turno (eot) se rellenaron con ruido de sala, y algunos turnos se limitaron en banda para simular calidad telefónica. El audio no se publica porque clona voces reales.

## Capacidades

- Detección de fin de turno (end-of-turn) en conversaciones habladas en coreano: devuelve la probabilidad de que el hablante haya terminado su intervención.
- Detección de actividad de voz (voice-activity-detection), según el pipeline declarado en Hugging Face.
- Entrada de audio de 8 segundos a 16 kHz en formato de características Whisper (80x800).
- Reemplazo directo de smart-turn-v3.2: misma interfaz de entrada y salida, sin cambios en la integración.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al coreano; no se declaran otros idiomas.
- No dispone de modo de pensamiento (thinking mode) ni capacidades de audio generativo.

## Casos de uso

- Asistentes de voz en coreano: el modelo se integra en el bucle de diálogo para decidir cuándo el usuario ha terminado de hablar, evitando que el asistente interrumpa durante pausas internas de la frase.
- Atención al cliente telefónica automatizada: con 8 segundos de ventana de audio, permite gestionar conversaciones multi-turno en coreano y detectar el final de cada intervención del cliente antes de responder.
- Integración en pipelines de voz con Pipecat: al ser un reemplazo directo de smart-turn-v3.2 en formato ONNX, se puede sustituir el modelo sin modificar el código de integración.
- Sistemas de transcripción con segmentación de hablantes: el modelo ayuda a segmentar el audio en turnos antes de enviar cada fragmento a un motor de reconocimiento de voz.
- Evaluación de calidad de agentes de voz: sirve como componente de referencia en el leaderboard coreano de end-of-turn (github.com/gimghoon/speech_leaderboard) para comparar sistemas de voz.
- Filtrado de pausas en grabaciones de llamadas: permite distinguir pausas internas de pausas de fin de turno en audio telefónico de calidad limitada, gracias al entrenamiento con turnos limitados en banda.
- Detección de actividad de voz en aplicaciones de transcripción en tiempo real: el pipeline declarado (voice-activity-detection) lo hace adecuado para activar o desactivar la captura de audio según la presencia de voz.

## Benchmarks y rendimiento

| Modelo | Validation Lat@5% | Test Lat@5% | Test AUC |
|---|---|---|---|
| Smart Turn v3.2 | 734 ms | 2.356 ms | 0.589 |
| Smart Turn KO v4 (step 345, smart-turn-ko-v4.onnx) | 691 ms | 2.170 ms | 0.569 |
| Smart Turn KO v4 (step 690, smart-turn-ko-v4-step690.onnx) | 700 ms | 2.292 ms | 0.575 |

| Modelo | Validation Lat@5% / Lat@10% | Test Lat@5% | Test AUC | Por delante de Smart Turn (val / test) |
|---|---|---|---|---|
| step 345 (smart-turn-ko-v4.onnx) | 691 / 534 ms | 2.170 ms | 0.569 | 96,9% / 75,9% |
| step 690 (smart-turn-ko-v4-step690.onnx) | 700 / 486 ms | 2.292 ms | 0.575 | 99,3% / 76,4% |

El conjunto de validación (377 turnos de LiveKit eot-bench Korean) sirvió para seleccionar el checkpoint, por lo que sus cifras son optimistas. En el conjunto de test (gimghoon/ko-eot-bench-test, 400 turnos de conversaciones de YouTube en coreano), el modelo fine-tuneado está por delante de Smart Turn en el 75,9% de las muestras bootstrap emparejadas, por debajo del 95% fijado de antemano por el leaderboard, por lo que la mejora no queda demostrada en test. Todos los modelos evaluados en ese test (Smart Turn, este modelo, LiveKit v1.1-mini y Gemini Live) se mantienen cerca de la línea base de VAD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB en formato ONNX, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; al ser un modelo ONNX de pequeño tamaño, es adecuado para CPU y para GPU de gama baja, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer, dado el tamaño del repositorio (0,1 GB), aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato de pesos ONNX); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; los benchmarks publicados miden Lat@5% y Lat@10% en milisegundos de pausa, no latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Test Lat@5% / AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smart Turn KO v4 | no disponible | 8 s de audio a 16 kHz | 2.170 ms / 0.569 (step 345); 2.292 ms / 0.575 (step 690) | BSD-2-Clause | Hugging Face (gimghoon/smart-turn-ko-v4) |
| Smart Turn v3.2 (pipecat-ai) | no disponible | 8 s de audio a 16 kHz | 2.356 ms / 0.589 | BSD-2-Clause (según la model card) | Hugging Face (pipecat-ai/smart-turn-v3) |
| LiveKit v1.1-mini | no disponible | no disponible | Cerca de la línea base de VAD en el test coreano | no disponible | no disponible |
| Gemini Live | no disponible | no disponible | Cerca de la línea base de VAD en el test coreano | no disponible | no disponible |

## Limitaciones y advertencias

- La mejora sobre Smart Turn v3.2 no se demuestra en el conjunto de test: el modelo está por delante en el 75,9% de las muestras bootstrap emparejadas, por debajo del 95% exigido por el leaderboard.
- Las cifras de validación son optimistas porque el mismo conjunto se usó para seleccionar el checkpoint.
- En conversaciones informales, las pausas tras terminar una frase y continuar hablando se parecen a fin de turno, lo que dificulta la tarea; todos los modelos evaluados quedan cerca de la línea base de VAD en el test.
- El modelo está entrenado únicamente con datos sintéticos en coreano; no se ha validado con audio real de hablantes coreanos ni con otros idiomas.
- El audio de entrenamiento no se publica porque clona voces reales, lo que limita la reproducibilidad del entrenamiento.
- El modelo solo realiza detección de fin de turno y actividad de voz; no genera texto ni tiene capacidades de razonamiento.
- Licencia BSD-2-Clause: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia antes de integrarlo en producción.
- No se dispone de información sobre sesgos, latencia de inferencia ni throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gimghoon/smart-turn-ko-v4
- Modelo base: https://huggingface.co/pipecat-ai/smart-turn-v3
- Leaderboard coreano de end-of-turn: https://github.com/gimghoon/speech_leaderboard
- Conjunto de test: https://huggingface.co/gimghoon/ko-eot-bench-test
