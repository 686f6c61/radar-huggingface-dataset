# moonbox-dev/sava-ONNX

## Resumen

SAVA (voice activity + end of turn) ONNX es una conversión a formato ONNX del modelo SAVA desarrollado por Inworld, publicada por Moonbox. El modelo original resuelve un problema doble en el procesamiento de voz en tiempo real: detectar actividad de voz (VAD) y predecir el fin de turno (end-of-turn) en una única pasada. Esta build ONNX permite ejecutar el modelo en dispositivos locales mediante ONNX Runtime (CPU, CUDA, DirectML) sin depender de PyTorch, reduciendo la huella de dependencias y facilitando el despliegue en entornos embebidos o de borde.

La arquitectura es un modelo de 25,5 millones de parámetros que combina bloques Mamba-2 (modelos de espacio de estados) con bloques de atención. Recibe audio mono a 16 kHz y emite una probabilidad de habla y cuatro logits de fin de turno (horizontes de 0, 200, 400 y 800 ms) cada 40 ms de audio. El grafo ONNX encapsula un único paso de streaming con estado explícito (19 tensores de estado), lo que permite procesar audio de longitud arbitraria alimentando las salidas de estado de vuelta a la entrada.

La relevancia de esta publicación radica en que ofrece una alternativa práctica para integrar detección de voz y fin de turno en pipelines de agentes conversacionales en tiempo real, con una precisión numérica muy cercana al original (diferencias máximas de 0,0016 en probabilidad de habla y 0,0015 en fin de turno, con 1 de 45.334 decisiones alteradas) y un factor de tiempo real de 0,18 en un solo hilo de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: bloques Mamba-2 (SSM) y bloques de atención, con front-end mel y mezclador de frames |
| Parametros totales | 25,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de atención de 512 frames; estado de streaming persistente (sin límite de duración de audio) |
| Tipos de cuantizacion | fp16 (pesos en fp16, cómputo en fp32); build int8 no publicada |
| Idiomas soportados | No disponible (depende del modelo base; el audio de evaluación es LibriSpeech, inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`step.onnx`), 51,5 MB en fp16; pipeline auxiliar en Python (`pipeline.py`) |

## Arquitectura y entrenamiento

El modelo original SAVA, del que esta build es una conversión, es una red de 25,5 millones de parámetros que combina bloques Mamba-2 con bloques de atención. El front-end calcula características mel a partir de audio mono a 16 kHz; un mezclador de frames y los bloques Mamba-2 gestionan el estado temporal, mientras que los bloques de atención operan sobre ventanas de 512 frames con contadores de posición. La salida incluye una probabilidad de habla con 120 ms de lookahead (la decisión del frame t juzga el frame t-3) y logits de fin de turno en cuatro horizontes temporales.

La build ONNX replica el paso de streaming como un único grafo con 19 tensores de estado explícitos (contexto de muestras del front-end mel, frame previo del mezclador, colas de convolución y estados SSM de los tres bloques Mamba-2, ventanas clave/valor y contadores de posición de los cuatro bloques de atención, probabilidad de habla previa y contador de frames). El autor no proporciona detalles sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO; esa información correspondería a la model card de Inworld. La conversión se validó con 20 conversaciones sintéticas (904 s) construidas a partir de LibriSpeech test-clean, con pausas de 0,3 a 2,5 s y ruido blanco ligero.

## Capacidades

- Detección de actividad de voz (VAD) en streaming con resolución de 40 ms y 120 ms de lookahead.
- Predicción de fin de turno en tiempo real con cuatro horizontes: 0, 200, 400 y 800 ms.
- Procesamiento de audio de longitud arbitraria mediante estado persistente entre pasos (interfaz push/flush).
- Ejecución en CPU, CUDA y DirectML a través de ONNX Runtime.
- Pipeline auxiliar en Python que solo requiere numpy y onnxruntime (soundfile y soxr para ficheros).
- No incluye tool calling, agentes, visión ni audio generation; es un modelo discriminativo de voz.
- La política de segmentación (`sava.segment`) no está portada; debe aplicarse sobre las curvas de salida con el paquete original o una implementación propia.

## Casos de uso

- Agentes conversacionales por voz: el modelo permite detectar cuándo el usuario ha terminado de hablar para que el agente responda sin esperas artificiales, usando los cuatro horizontes de fin de turno para ajustar la latencia de respuesta.
- Atención al cliente telefónica: integrado en un pipeline de ASR y TTS, el VAD filtra silencios y ruido y el end-of-turn reduce el tiempo de espera percibido en conversaciones multi-turno.
- Asistentes en dispositivos de borde: al ejecutarse con ONNX Runtime en CPU (RTF 0,18 en un hilo) y ocupar 51,5 MB, cabe en dispositivos con recursos limitados sin GPU dedicada.
- Transcripción de reuniones: el VAD segmenta el audio en intervenciones y el end-of-turn marca los cambios de hablante para diarización o resumen automático.
- Sistemas de subtitulado en directo: la resolución de 40 ms y la salida por frame permiten alinear subtítulos con el habla y cortar frases en pausas naturales.
- Moderación de audio en tiempo real: la probabilidad de habla por frame permite detectar actividad sospechosa o silencios prolongados en streams.
- Integración en pipelines de CI/CD de voz: al ser un grafo ONNX sin dependencia de PyTorch, se puede versionar y desplegar junto con el resto de modelos en un servicio de inferencia basado en ONNX Runtime.

## Benchmarks y rendimiento

| Modelo | Frames | Diferencia máxima habla | Decisiones de habla cambiadas | Diferencia máxima fin de turno | Decisiones de fin de turno cambiadas | RTF (CPU, 1 hilo) |
|---|---|---|---|---|---|---|
| Original (PyTorch fp32) | 22.667 | - | - | - | - | 0,090 |
| ONNX fp16 (pesos fp16, cómputo fp32) | 22.667 | 0,0016 | 1 de 45.334 | 0,0015 | 1 de 45.334 | 0,18 |

El benchmark se realizó sobre 20 conversaciones sintéticas (904 s) con audio de LibriSpeech test-clean, pausas de 0,3 a 2,5 s y ruido blanco ligero, comparando cada frame de 40 ms contra el paquete original `inworld-sava` 1.0.0. La build int8 (solo pesos, MatMuls en int8) no se publicó porque desplazaba las probabilidades hasta 0,11, cambiaba 46 de 45.334 decisiones y era 7 veces más lenta en CPU.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el grafo fp16 ocupa 51,5 MB de pesos, por lo que la VRAM necesaria es mínima (menos de 1 GB incluyendo buffers de estado).
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime CUDA o DirectML; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con soporte CUDA o DirectML (por ejemplo, RTX 3080 Laptop, según el benchmark del autor).
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML), con `pipeline.py` como envoltorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 7 ms por frame de 40 ms en un hilo de CPU (RTF 0,18); el original en PyTorch fp32 tarda 0,09 de RTF, es decir, aproximadamente el doble de rápido en ese mismo hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAVA ONNX (esta build) | 25,5 M | Estado de streaming persistente | VAD + end-of-turn | Apache 2.0 | ONNX en Hugging Face |
| SAVA original (Inworld) | 25,5 M | Estado de streaming persistente | VAD + end-of-turn | No disponible en la información | PyTorch en Hugging Face |
| Silero VAD | No disponible | Ventanas cortas | VAD únicamente | No disponible en la información | Disponible |
| Modelos de turn detection propietarios | No disponible | No disponible | End-of-turn | Propietaria | APIs comerciales |

La comparación con Silero VAD y soluciones comerciales es orientativa: la información proporcionada no incluye sus especificaciones detalladas, por lo que los datos de esas filas deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Solo se publica la precisión fp16; la build int8 se descartó por pérdida de precisión y mayor latencia en CPU.
- El modelo no incluye la política de segmentación (`sava.segment`); es necesario implementar la lógica de conversión de curvas a segmentos y fines de turno.
- La evaluación se hizo con audio sintético en inglés (LibriSpeech); no hay datos sobre rendimiento en otros idiomas ni en audio real con ruido intenso.
- La probabilidad de habla tiene 120 ms de lookahead: los tres primeros valores de un stream son el suelo de no-habla y es necesario llamar a `flush()` para obtener el veredicto de los últimos frames.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento con acentos, edades o géneros diversos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `inworld/sava` y los términos de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El paquete original `inworld-sava` se referencia en una versión concreta (1.0.0, commit b4221a5); cambios futuros en el original pueden no estar reflejados en esta build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/sava-ONNX
- Modelo base: https://huggingface.co/inworld/sava
- Repositorio del paquete original: https://github.com/inworld-ai/sava
- Fichero `step.onnx`: https://huggingface.co/moonbox-dev/sava-ONNX/blob/main/fp16/step.onnx
- Fichero `pipeline.py`: https://huggingface.co/moonbox-dev/sava-ONNX/blob/main/fp16/pipeline.py
- Fichero `config.json`: https://huggingface.co/moonbox-dev/sava-ONNX/blob/main/fp16/config.json
