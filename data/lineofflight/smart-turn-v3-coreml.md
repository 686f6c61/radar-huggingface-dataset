# lineofflight/smart-turn-v3-coreml

## Resumen

`smart-turn-v3-coreml` es una conversión a Core ML del modelo Smart Turn v3.2 de Pipecat, un clasificador de audio disenado para detectar el final del turno de habla en conversaciones. El modelo original lo desarrolla Pipecat / Daily y esta pensado para sistemas de voz en tiempo real, donde saber si el usuario ha terminado de hablar (y no simplemente ha hecho una pausa) es crítico para que un asistente responda en el momento adecuado. La versión Core ML la publica el usuario lineofflight.

El artefacto se distribuye como un paquete `SmartTurn.mlmodelc` compilado para macOS 14 o superior en Apple Silicon, lo que permite ejecutar la inferencia de forma nativa y optimizada en chips M1/M2/M3/M4 sin depender de ONNX Runtime ni de frameworks de terceros. El modelo base se distribuye como `smart-turn-v3.2-gpu.onnx`, y esta conversión mantiene la licencia BSD-2-Clause del proyecto original.

Es relevante para desarrolladores que construyen asistentes de voz o agentes conversacionales en macOS o iOS y necesitan un detector de turno ligero, de baja latencia y ejecutable en local, evitando llamadas a la nube para esta tarea auxiliar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de audio (conversión Core ML del modelo Smart Turn v3.2; arquitectura interna exacta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación por ventana de audio, no de texto) |
| Tipos de cuantizacion | no disponible; artefacto distribuido como `SmartTurn.mlmodelc` (formato Core ML compilado) |
| Idiomas soportados | independiente del idioma (detección de turno acústica); idiomas específicos no disponibles |
| Licencia | BSD-2-Clause |
| Formato de pesos | Core ML (`SmartTurn.mlmodelc`); el modelo base se publica como ONNX (`smart-turn-v3.2-gpu.onnx`) |

## Arquitectura y entrenamiento

La model card de esta conversión no detalla la arquitectura interna, el numero de parametros ni el proceso de entrenamiento. Lo que sí especifica es que se trata de una conversión del checkpoints `smart-turn-v3.2-gpu.onnx` de `pipecat-ai/smart-turn-v3`, generada con el script `scripts/smart-turn.py` del repositorio `lineofflight/woofer` y compilada como `SmartTurn.mlmodelc` para macOS 14+ en Apple Silicon.

Por la naturaleza del modelo base (Smart Turn v3, orientado a detección de final de turno en audio de voz) y por los tags (`audio`, `turn-detection`, `apple-silicon`), se trata de un clasificador binario o de puntuación sobre una ventana de audio que estima si el hablante ha acabado su intervención. Los datos de entrenamiento, número de tokens/horas de audio, composición del dataset y si hubo ajuste con RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Detección de final de turno (end-of-turn detection) en audio de conversaciones de voz.
- Clasificación/puntuación sobre ventanas de audio para decidir si el usuario ha terminado de hablar.
- Ejecución nativa en Apple Silicon mediante Core ML (`SmartTurn.mlmodelc`) con macOS 14+.
- Inferencia local sin conexión de red ni servicios en la nube.
- Independencia del idioma a nivel acústico (el modelo base clasifica señal de audio, no texto en un idioma concreto).
- No es un modelo de generación de texto ni de visión; no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Asistentes de voz en macOS/iOS: integrar el modelo como detector de turno para decidir cuándo responder tras la intervención del usuario, con inferencia local en Core ML.
- Aplicaciones de dictado y transcripción: evitar cortes prematuros de la transcripción cuando el usuario hace pausas dentro de una misma frase.
- Agentes conversacionales en Apple Silicon: usar la versión Core ML para pipelines de voz en tiempo real sin depender de ONNX Runtime.
- Grabación y edición de entrevistas o podcasts: segmentar automáticamente las intervenciones de cada hablante en puntos naturales de turno.
- Sistemas de atención al cliente con voz: reducir la latencia percibida al responder solo cuando el turno del cliente ha finalizado, no durante una pausa breve.
- Evaluación de sistemas de voz: comparar el comportamiento del detector de turno original (ONNX) frente a la conversión Core ML en entornos Apple.
- Prototipado de interfaces de voz en escritorio Mac: pruebas rápidas con el formato nativo de Apple antes de portar a otros entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo explícito: Apple Silicon (chips M-series) con macOS 14 o superior, ejecutando el paquete `SmartTurn.mlmodelc`.
- VRAM estimada para inferencia: no disponible; el tamaño del repositorio figura como 0.0 GB en la información de Hugging Face, pero no se especifican pesos ni huella en memoria.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato Core ML.
- Cabe en GPU de consumidor: sí, en equipos Mac con chip Apple Silicon; no aplica a GPU NVIDIA/AMD en el formato distribuido.
- Opciones de despliegue: Core ML / frameworks nativos de Apple (macOS 14+); para el modelo base externo, ONNX (`smart-turn-v3.2-gpu.onnx`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Entorno | Contexto | Estado |
|---|---|---|---|---|---|
| lineofflight/smart-turn-v3-coreml | Core ML (`SmartTurn.mlmodelc`) | BSD-2-Clause | Apple Silicon, macOS 14+ | no disponible | conversión de terceros, 0 descargas |
| pipecat-ai/smart-turn-v3 | ONNX (`smart-turn-v3.2-gpu.onnx`) | BSD-2-Clause | Multiplataforma con ONNX Runtime | no disponible | modelo base oficial |
| Otros detectores de turno (p. ej. Silero VAD) | ONNX / PyTorch | según modelo | Multiplataforma | no disponible | alternativas no comparadas en la información disponible |

No se dispone de datos de rendimiento comparativos entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La model card es muy breve: no se documentan arquitectura interna, numero de parametros, datos de entrenamiento ni métricas de evaluación.
- Conversión de terceros (lineofflight) sin avales o contraste de calidad respecto al modelo base; el repositorio figura con 0 descargas y 0 likes en el momento de la consulta.
- Restricción de plataforma: Core ML implica macOS 14+ y Apple Silicon; no es portable directamente a Linux o Windows.
- Licencia BSD-2-Clause del proyecto original: permite uso comercial y redistribución siempre que se mantenga el aviso de copyright y la cláusula de exención de responsabilidad; revisar los términos exactos del modelo base por si existen términos adicionales.
- No es un modelo de propósito general: solo clasifica turno de habla sobre audio; no genera texto, no razona ni respeta instrucciones.
- La precisión de detección depende del modelo base (Smart Turn v3.2) y del dominio de audio; no se han publicado métricas de falsos positivos/negativos en esta ficha.
- Riesgo de alucinación: no aplica como modelo de generación de lenguaje; sí existen riesgos de clasificación errónea (cortar antes de tiempo o alargar el turno en exceso).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lineofflight/smart-turn-v3-coreml
- Modelo base (Pipecat): https://huggingface.co/pipecat-ai/smart-turn-v3
- Repositorio del script de conversión: https://github.com/lineofflight/woofer
