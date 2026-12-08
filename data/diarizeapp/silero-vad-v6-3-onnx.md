# diarizeapp/silero-vad-v6.3-onnx

## Resumen

Silero VAD v6.3 en formato ONNX es una exportación del detector de actividad de voz (VAD) de Silero, empaquetada por el usuario `diarizeapp` para su uso en la herramienta de diarización `diarize`. El modelo original lo desarrolla Silero (equipo vinculado a la empresa de reconocimiento de voz del mismo nombre) y está pensado para detectar de forma fiable los límites de habla en audio a 16 kHz, una tarea previa imprescindible en cualquier pipeline de reconocimiento de voz, diarización de hablantes o transcripción.

Esta variante concreta no es un modelo nuevo, sino un reempaquetado optimizado para inferencia con ONNX Runtime. Incluye grafos con lotes estáticos de tamaño 1, 16 y 64 (ventanas de 512 muestras), una versión cuantizada W8A16 para lote 1 y un grafo recurrente con estado para procesamiento en streaming. La motivación es permitir una resolución de modelo consciente del hardware dentro de `diarize`, de modo que el runtime elija el grafo adecuado según el dispositivo.

El modelo se publica bajo licencia MIT, es extremadamente ligero (el repositorio ocupa 0,0 GB) y no está pensado para generación de texto ni para tareas lingüísticas: es un clasificador binario de voz/no voz por fotograma. Por su tamaño reducido y su formato ONNX, es desplegable en CPU, GPU y aceleradores NPU, lo que lo hace relevante para procesamiento de audio en tiempo real y en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (RNN) para detección de voz por fotograma, exportada a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 512 muestras a 16 kHz por fotograma; grafo con estado para streaming continuo |
| Tipos de cuantización | W8A16 (solo en el grafo de lote 1); grafos sin cuantizar en b1, b16, b64 |
| Idiomas soportados | no disponible (independiente del idioma: detecta voz, no contenido lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos estáticos y recurrentes con estado) |

## Arquitectura y entrenamiento

El modelo subyacente, Silero VAD, es una red neuronal recurrente de muy baja latencia que clasifica cada fotograma de audio de 512 muestras (32 ms a 16 kHz) como voz o no voz. Esta exportación mantiene la arquitectura original pero ofrece varias formas de grafo: grafos estáticos con lotes de 1, 16 y 64 para procesamiento por bloques, y un grafo `silero_vad_16k_sequence.onnx` con estado recurrente que permite procesar un flujo de audio de forma continua manteniendo el estado interno entre llamadas.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO; estos detalles pertenecen al modelo original de Silero y no se reproducen en esta model card. La innovación de este reempaquetado es la exportación a ONNX Runtime con lotes estáticos y una variante cuantizada W8A16, además de un repositorio complementario para NPU (`diarizeapp/silero-vad-v6.3-onnx-qnn`), lo que facilita el despliegue en hardware heterogéneo.

## Capacidades

- Detección de actividad de voz (VAD) por fotograma a 16 kHz, con ventanas de 512 muestras.
- Procesamiento por lotes con grafos estáticos de tamaño 1, 16 y 64.
- Procesamiento en streaming mediante grafo recurrente con estado.
- Cuantización W8A16 en el grafo de lote 1 para reducir huella y acelerar inferencia.
- Ejecución con ONNX Runtime en CPU, GPU y NPU (variante QNN aparte).
- Independiente del idioma: detecta presencia de voz, no transcribe ni identifica hablantes.
- No soporta tool calling, agentes, generación de texto, visión ni audio más allá de la clasificación VAD.

## Casos de uso

- Diarización de hablantes: el VAD segmenta el audio en regiones de habla antes de aplicar el modelo de diarización, reduciendo el cómputo y mejorando la precisión de los límites de turno.
- Reconocimiento de voz (ASR) en producción: se usa como etapa previa para recortar silencios y evitar que el ASR procese audio no hablado, lo que reduce coste y latencia.
- Detección de inicio y fin de locución en asistentes de voz: el grafo con estado permite detectar cuándo empieza y termina el habla en tiempo real para activar el reconocimiento.
- Procesamiento por lotes de archivos de audio: los grafos b16 y b64 permiten clasificar varios fotogramas simultáneamente, adecuado para transcripción masiva de archivos.
- Filtrado de audio en pipelines de reuniones: eliminar segmentos sin voz antes de la transcripción o del resumen automático de reuniones.
- Despliegue en el borde y dispositivos embebidos: el tamaño reducido y la variante cuantizada W8A16 permiten ejecutarlo en CPU o NPU de bajo consumo para aplicaciones de voz en tiempo real.
- Telefonía y centros de contacto: detección de actividad de voz para segmentar llamadas y calcular métricas de tiempo de habla y silencio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,0 GB) y la naturaleza del modelo, la huella es mínima y cabe en memoria de CPU.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (por ejemplo, A100, H100, RTX 4090) puede ejecutarlo, aunque el modelo no requiere GPU.
- GPU de consumo: sí, cabe en cualquier GPU de consumo e incluso en CPU; el cuello de botella no es la memoria sino la latencia de ejecución por fotograma.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, QNN para NPU); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| diarizeapp/silero-vad-v6.3-onnx | VAD (RNN) | 512 muestras a 16 kHz | MIT | ONNX | Hugging Face |
| snakers4/silero-vad (original) | VAD (RNN) | 512 muestras a 16 kHz | MIT | PyTorch / ONNX / JIT | Hugging Face, GitHub |
| WebRTC VAD | VAD clásico (GMM) | tramas de 10-30 ms | BSD | C/C++ | WebRTC |
| Silero VAD v5 (versiones previas) | VAD (RNN) | 512 muestras a 16 kHz | MIT | PyTorch / ONNX | Hugging Face |

La comparativa se limita a características estructurales; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni procesa instrucciones.
- No identifica hablantes ni transcribe contenido; solo detecta presencia de voz.
- No se dispone de información sobre sesgos, tasas de falsos positivos o robustez frente a ruido, música o acentos.
- El rendimiento puede degradarse en audio con ruido de fondo intenso, reverberación o voces superpuestas; no se documentan métricas al respecto.
- La cuantización W8A16 solo está disponible en el grafo de lote 1; los grafos b16 y b64 no cuantizados pueden requerir más memoria.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente y poco validado por la comunidad.
- La fecha de creación indicada (2026-12-07) es futura respecto a la fecha habitual de consulta; verificar la vigencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/silero-vad-v6.3-onnx
- Repositorio NPU complementario: https://huggingface.co/diarizeapp/silero-vad-v6.3-onnx-qnn
- Modelo base: https://huggingface.co/snakers4/silero-vad
- Perfil del autor: https://huggingface.co/diarizeapp
