# Allinsama/inworld__voice-isolator

## Resumen

Voice Isolator es un modelo de separación de voz y eliminación de ruido desarrollado por Inworld AI, publicado en el repositorio `Allinsama/inworld__voice-isolator` (espejo del modelo oficial `inworld/voice-isolator` y de la versión offline `inworld/voice-isolator-v1.5`). Su tarea es aislar la voz principal de una grabación o de un flujo en directo, eliminando ruido de fondo y música, con salida a 48 kHz de banda completa (full-band) y licencia Apache-2.0, lo que lo hace apto para uso comercial sin restricciones de atribución más allá de la propia licencia.

El sistema ofrece dos variantes: un aislador offline de 131 M de parámetros (64 M en la variante específica para voz) que conserva la reverberación natural de la sala y admite contexto de 8 s para voz o 12 s para vocales, y un aislador en tiempo real de 58 M de parámetros pensado para llamadas y emisiones en vivo, con 0, 20 o 40 ms de look-ahead. En el modo streaming con 20 ms de look-ahead la latencia algorítmica es de 63 ms.

Es relevante ahora porque cubre un hueco poco atendido en la IA de audio open source: separación de voz de alta fidelidad (48 kHz, float32) con licencia permisiva, despliegue en CPU y GPU consumer, y una API de streaming con chunks de tamaño arbitrario. La model card citada no especifica arquitectura interna, número de tokens de entrenamiento ni composición del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la arquitectura interna) |
| Parametros totales | 131 M en la variante offline; 64 M en la variante offline de voz; 58 M en la variante en tiempo real |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8 s de audio para voz y 12 s para vocales en modo offline; 0, 20 o 40 ms de look-ahead en modo streaming |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo opera sobre audio, no sobre texto; no se declara cobertura idiomática) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (los pesos se descargan y verifican através del paquete `inworld-voice-isolation`; no se detalla el formato del checkpoint) |

Otros datos del repositorio: pipeline `audio-to-audio`, librería `inworld-voice-isolation`, tamaño del repo 0,5 GB, 0 descargas y 0 likes en el momento de la consulta. Requiere Python 3.10+ y PyTorch 2.1+.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna, el régimen de entrenamiento ni los datos utilizados. La model card solo describe el comportamiento funcional en dos configuraciones: offline, con ventanas de 8 s para voz y 12 s para vocales que permiten conservar la reverberación natural de la sala, y streaming, con look-ahead configurable de 0, 20 o 40 ms por debajo del cual el modelo emite audio de forma incremental.

Sobre el proceso de entrenamiento no hay datos de número de tokens, composición del dataset ni de si se aplicó RLHF, DPO u otras técnicas de alineación; tampoco se mencionan innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención específicos. Lo que sí se documenta es el esquema de salida: en modo `foreground` por defecto se producen dos ficheros WAV float32 a 48 kHz (voz y fondo) que suman exactamente la entrada mono alineada; en modo `vocals` (política para canciones) se estiman voz y acompañamiento por separado, y la model card advierte de que ambas pistas pueden no sumar exactamente la señal de entrada.

## Capacidades

- Separación de voz principal frente a ruido de fondo y música, con salida a 48 kHz en float32.
- Preservación de la reverberación natural de la sala en modo offline, sin el artefacto típico de «secado» agresivo que producen los denoisers convencionales.
- Modos de política configurables: `foreground` (orador principal y resto del fondo), `both` (todos los oradores, útil en entrevistas con varios hablantes) y `vocals` (separación estéreo de voces y acompañamiento para música).
- Procesamiento en streaming con chunks de tamaño arbitrario y look-ahead de 0, 20 o 40 ms; flush final para cerrar el flujo.
- Interfaz de línea de comandos (`voice-isolate`) y API de Python (`voice_isolation.VoiceIsolator`, `separate`, `isolate`, `load_audio`, `save_audio`).
- Diagnóstico de entorno (`voice-isolate-doctor`) que comprueba el dispositivo sin descargar pesos.
- Selección automática de dispositivo: CUDA, Apple Silicon MPS (con PyTorch 2.6+) y CPU, en ese orden, con opción de sobrescribir con `--device`.
- Carga de checkpoints desde nombre, ruta local o especificador `hf://<org>/<repo>/<file>[@<revision>]`.
- Control de tasa de muestreo de salida (`--output-sr 0` para conservar la de entrada), nombre del fichero de fondo (`--background`) y supresión de este (`--no-background`).
- No tiene capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes multi-paso: es exclusivamente un modelo de audio a audio.

## Casos de uso

- Limpieza de pódcast y entrevistas: con la política `both` el modelo aísla a todos los interlocutores de una conversación grabada y separa el ruido de sala en una pista de fondo, manteniendo la reverberación natural; es adecuado porque el modo offline admite 8 s de contexto y evita el artefacto de voz artificialmente seca.
- Llamadas y videoconferencias en tiempo real: la variante realtime de 58 M de parámetros con 20 ms de look-ahead y 63 ms de latencia algorítmica permite insertar el aislador en un pipeline de VoIP o WebRTC para eliminar ruido ambiental sin retardo perceptible.
- Streaming en directo (creadores, radios online, gaming): el modo streaming acepta chunks de cualquier tamaño y puede consumirse de forma incremental, de modo que basta con reproducir cada bloque de audio a medida que llega y hacer un único flush al final.
- Producción musical y karaoke: la política `vocals` con entrada estéreo separa voces y acompañamiento, útil para generar pistas instrumentales o voces limpias a partir de una mezcla; la model card advierte de que las dos pistas pueden no sumar exactamente la entrada.
- Limpieza de archivos de audio forense o periodístico: en modo offline, con ventanas de 4 s y solapamiento de 1 s (`--chunk-seconds 4 --overlap-seconds 1`), se puede procesar material en CPU con memoria limitada y obtener la voz principal y el fondo como dos ficheros float32 alineados.
- Preprocesado para sistemas de ASR y diarización: al aislar la voz de la música y el ruido antes de pasar el audio a un reconocedor o a un motor de diarización, se reduce la tasa de error en entornos ruidosos; el modelo encaja como etapa previa en pipelines existentes sin necesidad de GPU.
- Herramienta de escritorio para usuarios finales: la CLI `voice-isolate` con el paquete `inworld-voice-isolation` permite ofrecer una utilidad local de limpieza de grabaciones sin dependencias en la nube, dado que el modelo corre en CPU, CUDA o MPS.

## Benchmarks y rendimiento

La model card menciona el benchmark Inworld VIBE (Voice Isolation Benchmark and Evals), que clasifica aisladores de voz a 48 kHz en dos tableros, uno de denoising y otro que la información proporcionada deja incompleto. Sin embargo, no se incluyen cifras numéricas de resultados ni la tabla completa de comparación, y la búsqueda web no aporta datos adicionales.

No se han publicado resultados de benchmarks en la información disponible. Tampoco se detallan latencias medidas ni throughput en unidades concretas, salvo la latencia algorítmica de 63 ms declarada para el modo streaming con 20 ms de look-ahead.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación proporcionada. Como referencia orientativa por tamaño de checkpoint, un modelo de 131 M de parámetros en punto flotante ocuparía del orden de 0,5 GB en pesos y, de forma aproximada, 1-2 GB de VRAM durante la inferencia; estas cifras son estimaciones del editor, no datos de la model card.
- GPU recomendadas: NVIDIA A100 es la GPU documentada como entorno de pruebas para v1.5; también se ha validado en CPU. No se mencionan otras GPU concretas (H100, RTX 4090 u otras).
- GPU consumer: la model card no confirma ni descarta la ejecución en GPU consumer; sí confirma ejecución en CPU y en Apple Silicon con PyTorch 2.6+ (MPS). Para GPU NVIDIA consumer se requiere una instalación de PyTorch con CUDA en el mismo entorno, según `voice-isolate-doctor`.
- Opciones de despliegue: paquete Python `inworld-voice-isolation` con CLI `voice-isolate`, API de Python y modo streaming; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no tienen sentido para un modelo de audio a audio).
- Memoria y latencia: el aislador mantiene la entrada y la salida completas en memoria, por lo que las grabaciones largas aumentan el consumo de RAM; para modo offline en CPU con memoria ajustada se recomienda `--chunk-seconds 4 --overlap-seconds 1`, a costa de menos contexto y posible impacto en calidad. Latencia algorítmica en streaming: 63 ms con 20 ms de look-ahead. Throughput no disponible.
- Despliegue de pesos: requiere Python 3.10+ y PyTorch 2.1+; los pesos por defecto se descargan y verifican en el primer uso.

## Comparativa con modelos similares

La información proporcionada no incluye comparativa con aisladores de voz alternativos; la model card únicamente cita el benchmark VIBE y compara internamente las variantes offline y realtime del propio modelo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voice Isolator offline v1.5 | 131 M (64 M en variante de voz) | 8 s voz / 12 s vocales | Apache-2.0 | Hugging Face y GitHub |
| Voice Isolator realtime | 58 M | 0, 20 o 40 ms look-ahead | Apache-2.0 | Hugging Face y GitHub |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento frente a otros sistemas de separación de voz o denoising (por ejemplo, los habituales de la categoría) en la información recopilada.

## Limitaciones y advertencias

- En contenido musical, las vocales pueden perder brillo cuando hay batería muy alta y pueden desaparecer en notas sostenidas o procesadas.
- Ninguno de los dos modelos reconstruye información perdida en la grabación, como frecuencias altas ausentes; la eliminación de ruido no supone restauración de banda.
- En política `vocals` las dos pistas estimadas (voz y acompañamiento) pueden no sumar exactamente la señal de entrada, a diferencia de la política `foreground`.
- El modelo conserva la reverberación natural de la sala en modo offline, lo que puede ser indeseable si se busca una señal completamente seca para ciertos pipelines de ASR.
- Ventanas más cortas para ahorrar memoria implican menos contexto y pueden degradar la calidad.
- Entrada y salida se mantienen íntegras en memoria; grabaciones largas requieren RAM proporcional (el modo streaming no está sujeto a esta limitación de la misma manera).
- No se declaran sesgos ni riesgos de alucinación en el sentido habitual de los modelos de lenguaje, pero no hay evaluación publicada de comportamiento con voces infantiles, acentos, audios comprimidos con artefactos severos ni muestras a tasas distintas de 48 kHz.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con las obligaciones de la propia licencia; no se indican restricciones adicionales de uso.
- El repositorio `Allinsama/inworld__voice-isolator` es una copia con 0 descargas; para producción conviene usar las fuentes oficiales `inworld/voice-isolator` y `inworld/voice-isolator-v1.5`, que la propia model card identifica como los checkpoints de referencia.
- La model card de este repositorio parece truncada en su descripción del benchmark VIBE, por lo que no se pueden verificar los resultados de forma independiente a partir de la información aquí disponible.

## Enlaces

- Hugging Face (repositorio espejo): https://huggingface.co/Allinsama/inworld__voice-isolator
- Hugging Face (modelo oficial realtime): https://huggingface.co/inworld/voice-isolator
- Hugging Face (modelo offline v1.5): https://huggingface.co/inworld/voice-isolator-v1.5
- Repositorio GitHub: https://github.com/inworld-ai/voice-isolator
- Demo interactiva: https://github.com/inworld-ai/voice-isolator/blob/main/demo/README.md
- Notebook de limpieza de audio: https://github.com/inworld-ai/voice-isolator/blob/main/examples/audio_cleanup.ipynb
- Configuración como agente: https://github.com/inworld-ai/voice-isolator/blob/main/AGENTS.md#setting-up-the-voice-isolator-for-a-user
- Registro y verificación de pesos: https://github.com/inworld-ai/voice-isolator/blob/main/src/inworld/voice_isolation/registry.py
- Muestra de audio de ejemplo: https://raw.githubusercontent.com/inworld-ai/voice-isolator/main/demo/examples/sample_14.wav
- PyTorch con CUDA: https://pytorch.org/get-started/locally/
