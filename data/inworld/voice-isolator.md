# inworld/voice-isolator

## Resumen

Voice Isolator es un modelo de separación y mejora de voz desarrollado por Inworld AI, distribuido bajo licencia Apache 2.0 y publicado en Hugging Face con el identificador `inworld/voice-isolator`. Su tarea es aislar la voz principal (o todas las voces, o las voces de una canción en estéreo) eliminando ruido de fondo y música, trabajando a 48 kHz en banda completa tanto en modo offline como en streaming en tiempo real. El repositorio ocupa 0,5 GB y acumula más de 105.000 descargas y 925 likes, lo que lo sitúa entre los modelos de audio más populares de la plataforma.

El modelo se ofrece en dos variantes con arquitecturas y tamaños distintos: un aislador offline de 131 millones de parámetros (64 millones en la variante específica para voz) pensado para grabaciones y canciones, y un aislador en tiempo real de 58 millones de parámetros orientado a llamadas y retransmisiones en directo. La variante offline emplea ventanas de contexto de 8 segundos para voz y 12 segundos para vocales, mientras que la de tiempo real trabaja con 0, 20 o 40 ms de look-ahead.

Su relevancia actual radica en que cubre un hueco poco servido: separación de voz de alta fidelidad (48 kHz, float32) con licencia permisiva y soporte de streaming de baja latencia, algo que la mayoría de alternativas resuelven solo en modo offline o con licencias más restrictivas. La librería asociada, `inworld-voice-isolation`, se instala con pip y expone tanto CLI como API de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de audio-to-audio para separación de fuentes; no se detalla la topología interna) |
| Parametros totales | 131M (aislador offline); 64M (variante offline para voz); 58M (aislador en tiempo real) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8 s de audio para voz y 12 s para vocales (offline); 0, 20 o 40 ms de look-ahead (tiempo real) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en el formato propio de la librería `inworld-voice-isolation`) |
| Idiomas soportados | No disponible (la tarea es independiente del idioma; no se enumeran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente; el repositorio pesa 0,5 GB y se carga mediante la librería `inworld-voice-isolation` |
| Frecuencia de muestreo | 48 kHz, banda completa, salida en float32 WAV |
| Pipeline | audio-to-audio |
| Modos de ejecución | Offline (ventanas de contexto) y streaming (chunks de cualquier tamaño con flush final) |
| Politicas de salida | `foreground` (voz principal), `both` (todas las voces), `vocals` (voces y acompañamiento en estéreo) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (no se especifica si es un transformer, una red convolucional, un modelo híbrido o un sistema basado en máscaras espectrales). Sí se conocen los parámetros de diseño operativos: el aislador offline procesa ventanas de 8 segundos para voz y 12 segundos para vocales, con 131 millones de parámetros en la versión completa y 64 millones en la variante específica de voz. El aislador en tiempo real reduce el tamaño a 58 millones de parámetros y trabaja con look-ahead configurable de 0, 20 o 40 ms; con 20 ms de look-ahead la latencia algorítmica es de 63 ms.

En cuanto al entrenamiento, la información disponible no incluye el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (términos que, por otra parte, no aplican de forma directa a un modelo de separación de audio). La model card menciona que el modelo se evaluó con el benchmark propio Inworld VIBE (Voice Isolation Benchmark and Evals), que clasifica aisladores de voz a 48 kHz en dos tablas, una de ellas centrada en denoising. Tampoco se documenta ninguna innovación técnica concreta más allá del soporte de streaming con look-ahead configurable y la preservación de la reverberación natural de la sala en modo offline.

## Capacidades

- Separación de voz principal en grabaciones y retransmisiones en directo a 48 kHz en banda completa.
- Eliminación de ruido de fondo y música, con preservación de la reverberación natural de la sala en modo offline.
- Modo `both` para mantener a todos los hablantes en conversaciones y entrevistas.
- Modo `vocals` para separar voces y acompañamiento en pistas estéreo (la estimación del acompañamiento puede no sumar exactamente con la entrada).
- Streaming en tiempo real con chunks de cualquier tamaño, look-ahead configurable (0, 20 o 40 ms) y flush final.
- Salida en WAV float32 a 48 kHz; opción de conservar la frecuencia de muestreo de entrada (`--output-sr 0`).
- Generación opcional de pista de fondo separada (`--background`) o supresión total del fondo (`--no-background`).
- Procesamiento por chunks con solapamiento (`--chunk-seconds`, `--overlap-seconds`) para reducir el uso de memoria en CPU.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo exclusivamente de audio.

## Casos de uso

- Limpieza de grabaciones de podcast y entrevistas: el modo `both` conserva a todos los hablantes mientras elimina ruido ambiental y música de fondo, con ventanas de 8 s de contexto que permiten mantener la coherencia de la voz a lo largo de la conversación.
- Producción musical y karaoke: el modo `vocals` separa voces y acompañamiento en pistas estéreo a 48 kHz, útil para remezclas, extracción de stems o generación de versiones instrumentales.
- Llamadas y videoconferencias en tiempo real: el aislador en tiempo real de 58M parámetros con 20 ms de look-ahead (63 ms de latencia algorítmica) puede integrarse en pipelines de VoIP o WebRTC para suprimir ruido de fondo sin introducir retardos perceptibles.
- Retransmisiones en directo: el modo streaming procesa chunks de audio a medida que llegan y permite reproducir cada resultado inmediatamente, lo que encaja en plataformas de streaming o sistemas de captura en vivo.
- Preprocesado para ASR y diarización: aislar la voz principal antes de pasar el audio a un sistema de reconocimiento de habla reduce la tasa de error en entornos ruidosos; la salida float32 a 48 kHz evita pérdidas por remuestreo.
- Restauración de archivos históricos: el modo offline con preservación de reverberación permite limpiar grabaciones antiguas o de campo sin eliminar la acústica original de la sala.
- Pipelines de accesibilidad: supresión de ruido en tiempo real para personas con dificultades auditivas o para sistemas de subtitulado automático en entornos ruidosos.

## Benchmarks y rendimiento

La model card menciona el benchmark Inworld VIBE (Voice Isolation Benchmark and Evals), que clasifica aisladores de voz a 48 kHz en dos tablas (una de ellas, la de denoising, con una restricción sobre sistemas que añaden más de 10 dB de energía por encima de la banda de una entrada limitada en banda). Sin embargo, no se proporcionan cifras numéricas concretas de los resultados del modelo en la información disponible.

No se han publicado resultados de benchmarks numéricos (tipo MMLU, HumanEval, GSM8K o métricas de audio como SI-SDR, PESQ o DNSMOS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 131M parámetros en float32 el peso ronda los 0,5 GB, y en float16 aproximadamente 0,26 GB, a lo que hay que sumar el estado de las ventanas de audio en memoria.
- GPU recomendadas: el autor indica que la versión v1.5 se probó en NVIDIA A100 y en CPU. La librería selecciona automáticamente CUDA, Apple silicon (MPS con PyTorch 2.6+) o CPU, en ese orden, y permite forzar el dispositivo con `--device`.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (131M) es viable en tarjetas consumer con suficiente VRAM para el modelo y los buffers de audio; no se especifican modelos concretos de GPU consumer probados.
- Opciones de despliegue: la librería oficial `inworld-voice-isolation` (CLI `voice-isolate` y API de Python), con soporte de checkpoints locales, nombres de checkpoint o referencias `hf://<org>/<repo>/<file>[@<revision>]`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio-to-audio).
- Latencia y throughput: en streaming, con 20 ms de look-ahead la latencia algorítmica es de 63 ms. No se publican cifras de throughput (factor de tiempo real) ni de latencia en modo offline.
- Requisitos de software: Python 3.10+ y PyTorch 2.1+.
- Memoria en CPU: el aislador mantiene la entrada y la salida completas en memoria, por lo que grabaciones largas requieren más RAM; se recomienda `--chunk-seconds 4 --overlap-seconds 1` si la memoria es ajustada, con la advertencia de que ventanas más cortas reducen el contexto y pueden afectar a la calidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural, el propio autor distingue dos variantes dentro de la misma familia:

| Modelo | Parametros | Contexto | Uso previsto | Licencia |
|---|---|---|---|---|
| voice-isolator (offline, v1.5) | 131M (64M en variante de voz) | 8 s voz / 12 s vocales | Grabaciones y canciones | Apache 2.0 |
| voice-isolator (realtime) | 58M | 0, 20 o 40 ms de look-ahead | Llamadas y streaming en directo | Apache 2.0 |

No se identifican en la información disponible alternativas externas concretas (nombre, parámetros, contexto y licencia) con las que comparar.

## Limitaciones y advertencias

- Las vocales pueden perder brillo bajo baterías muy fuertes o desaparecer en notas sostenidas o procesadas.
- Ninguno de los dos modelos reconstruye lo que una grabación ha perdido, como frecuencias altas ausentes.
- En modo `vocals`, el modelo estima el acompañamiento, por lo que las dos pistas pueden no sumar exactamente con la entrada.
- Ventanas de contexto más cortas (por ejemplo, con `--chunk-seconds` reducido) dan menos contexto al modelo y pueden degradar la calidad.
- El aislador mantiene la entrada y la salida completas en memoria, de modo que grabaciones largas exigen más RAM.
- No se enumeran idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero sí existe riesgo de artefactos o supresión indebida de voz en pasajes musicales complejos, según las limitaciones declaradas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se declaran restricciones adicionales en la información disponible.
- En producción, conviene validar el rendimiento en el dominio concreto de audio (ruido industrial, música densa, voces procesadas) antes de desplegar, dado que el autor solo documenta pruebas en A100 y CPU y no publica métricas numéricas.

## Enlaces

- Hugging Face (modelo en tiempo real): https://huggingface.co/inworld/voice-isolator
- Hugging Face (modelo offline v1.5): https://huggingface.co/inworld/voice-isolator-v1.5
- Repositorio GitHub: https://github.com/inworld-ai/voice-isolator
- Demo interactiva: https://github.com/inworld-ai/voice-isolator/blob/main/demo/README.md
- Notebook de limpieza de audio: https://github.com/inworld-ai/voice-isolator/blob/main/examples/audio_cleanup.ipynb
- Guía de configuración para agentes: https://github.com/inworld-ai/voice-isolator/blob/main/AGENTS.md#setting-up-the-voice-isolator-for-a-user
- Registro y verificación de pesos: https://github.com/inworld-ai/voice-isolator/blob/main/src/inworld/voice_isolation/registry.py
- PyTorch con CUDA: https://pytorch.org/get-started/locally/
