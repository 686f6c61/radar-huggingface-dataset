# FunAudioLLM/SenseVoiceSmall

## Resumen
SenseVoiceSmall es un modelo de reconocimiento automático del habla (ASR) desarrollado por FunAudioLLM que transcribe audio en cinco idiomas (chino mandarín, inglés, cantonés, japonés y coreano) e incorpora detección de emoción y eventos sonoros en la misma pasada. Está diseñado como alternativa no autorregresiva a Whisper, priorizando baja latencia para aplicaciones en tiempo real.

El modelo se distribuye a través de la librería FunASR, con pesos de aproximadamente 0,9 GB en el repositorio y un tamaño de checkpoint que permite ejecución en CPU. Su relevancia radica en la combinación, en un único modelo ligero, de transcripción multilingüe, etiquetado emocional y detección de eventos acústicos con licencia que permite explícitamente el uso comercial (FunASR Model License v1.1 con aclaración específica para SenseVoiceSmall).

El modelo acumula más de 76.000 descargas y 524 likes en Hugging Face, con actualizaciones activas de la model card y publicación paralela de una variante GGUF para despliegue en CPU y transcripción en tiempo real mediante servidor llama.cpp.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No autorregresiva (encoder tipo transformer, sin decodificador autorregresivo) |
| Parámetros totales | No disponible (el repositorio ocupa 0,9 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la demo procesa clips de hasta 30 s en CPU y hasta 5 minutos en la demo web |
| Tipos de cuantización | No disponible en la model card; existe variante GGUF publicada en `FunAudioLLM/SenseVoiceSmall-GGUF` |
| Idiomas soportados | chino mandarín (`zh`), inglés (`en`), cantonés (`yue`), japonés (`ja`), coreano (`ko`); detección automática de idioma |
| Licencia | FunASR Model License v1.1 (`funasr-model-license-v1.1`), con aclaración para SenseVoiceSmall |
| Formato de pesos | Pesos nativos FunASR/PyTorch; existe conversión a GGUF |

## Arquitectura y entrenamiento
SenseVoiceSmall emplea una arquitectura ASR no autorregresiva que evita la generación token a token del decodificador, lo que se traduce en una latencia notablemente inferior a la de modelos autorregresivos como Whisper. El modelo emite etiquetas de idioma, emoción y evento sonoro inline junto con la transcripción, de modo que el consumo posterior requiere un paso de postprocesado (`rich_transcription_postprocess`) para separar los tokens especiales del texto final.

La model card no detalla el volumen de datos de entrenamiento, la composición del corpus ni si hubo etapas de ajuste con preferencias o RLHF; esa información debe considerarse no disponible. Sí se documenta la existencia de ITN (inverse text normalization) configurable mediante el parámetro `use_itn=True`, la posibilidad de suprimir la etiqueta `EMO_UNKNOWN` con `ban_emo_unk=True`, y un procedimiento de fine-tuning documentado en el repositorio de GitHub.

## Capacidades
- Transcripción de audio a texto en cinco idiomas, con detección automática de idioma (`language="auto"`).
- Reconocimiento automático del habla de baja latencia por su naturaleza no autorregresiva.
- Detección de emoción a nivel de segmento con etiquetas inline.
- Detección de eventos sonoros no verbales a nivel de segmento.
- Normalización de texto inversa (ITN) configurable para números, fechas y similares.
- Entrada tanto por ruta de fichero de audio como por array NumPy (waveform float32 normalizado con su frecuencia de muestreo).
- Ejecución realizable en CPU; servidor HTTP local con FastAPI y servidor de subtitulado en vivo sobre llama.cpp documentados.
- No es un LLM conversacional: no dispone de tool calling, razonamiento multi-paso ni generación de texto libre.

## Casos de uso
- Subtitulado y transcripción de vídeo a SRT/WebVTT: la documentación oficial incluye una demo web que genera y permite editar subtítulos por tramos, con exportación a TXT, SRT y WebVTT, lo que facilita la generación de subtítulos para archivos de hasta 5 minutos y 32 MB.
- Atención al cliente en tiempo real: al combinar ASR de baja latencia con etiquetado emocional inline, el modelo permite detectar el tono del usuario durante la llamada y activar reglas de escalado cuando el segmento se etiqueta con una emoción negativa.
- Analítica de calidad en call centers: la transcripción multilingüe junto con etiquetas de emoción y eventos sonoros habilita el cálculo de indicadores agregados (proporción de llamadas enfadadas, interlocución simultánea, silencios) sin necesidad de modelos adicionales.
- Transcripción de reuniones y notas de voz en entornos sin GPU: la ejecución en CPU con el binario GGUF y el servidor llama.cpp permite desplegar el modelo en portátiles o servidores sin acelerador, con un modelo de 940 MB de descarga inicial.
- Pipelines de automatización con n8n: la guía oficial proporciona un flujo importable que ejecuta el servidor FunASR en CPU con el preset `sensevoice` (que descarga SenseVoiceSmall y FSMN-VAD) y descarga un fichero `transcript.txt` como salida.
- Indexación de archivos de audio archivados para búsqueda: la transcripción con marca temporal y detección de idioma permite construir un índice de texto a partir de grabaciones heterogéneas multilingües sin seleccionar el idioma a priori.
- Transcripción de audio estéreo con separación de canales: la demo oficial incluye un ejemplo estéreo con etiquetas de canal izquierdo y derecho, aplicable a entrevistas o llamadas grabadas por separado.
- Moderación de audio cubriendo eventos acústicos: la detección de eventos sonoros (risas, aplausos, música, entre otros) complementa la transcripción para identificar contenido de riesgo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no publicada; el checkpoint ocupa aproximadamente 0,9 GB en el repositorio y la primera ejecución descarga unos 940 MB. La tarea se ejecuta con éxito en CPU (`device="cpu"`), por lo que la memoria requerida es baja y no exige GPU.
- GPU recomendadas: no se especifican en la model card; al haberse diseñado para CPU y tiempo real, cualquier GPU moderna (RTX 4090, A100, H100) resulta sobredimensionada para el modelo base.
- Cabe en GPU de consumo y en CPU sin GPU: el ejemplo oficial de la Space de AWS/Hugging Face funciona para clips de hasta 30 segundos "sin cuota de GPU".
- Opciones de despliegue:
  - FunASR (`AutoModel` con PyTorch) mediante `pip install funasr torch torchaudio`.
  - Binario standalone CPU en la variante GGUF (`FunAudioLLM/SenseVoiceSmall-GGUF`).
  - Servidor llama.cpp para subtitulado en vivo con micrófono (`runtime/llama.cpp/sensevoice-server`).
  - Servidor HTTP local con FastAPI documentado en el README del repositorio.
  - Servidor FunASR con preset `sensevoice`, compatible con nodos HTTP Request de n8n.
- Latencia y throughput: no se publican cifras numéricas; la model card destaca la latencia inferior a los modelos autorregresivos como motivación de la arquitectura no autorregresiva, y permite clips de hasta 5 minutos en la demo web.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Emoción / eventos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall | ASR no autorregresivo | zh, en, ja, ko, yue + detección | Sí (etiquetas inline) | FunASR Model License v1.1 (uso comercial permitido) | HF (FunAudioLLM), GGUF, demo CPU |
| Whisper (familia) | ASR autorregresivo | Amplio multilingüe | No | MIT (según la familia) | HF, llama.cpp, Whisper de OpenAI |
| FSMN-VAD (FunASR) | Detección de actividad de voz | No aplica | No | FunASR | ModelScope, FunASR |
| Fun-ASR / FunASR ocupado por modelos de mayor tamaño | ASR | No disponible | No disponible | FunASR | ModelScope |
| Otros ASR ligeros (por ejemplo, modelos tipo "whisper-small") | ASR autorregresivo | Multilingüe | No | Licencia del proyecto correspondiente | HF |

Nota: la comparativa se limita a lo que aparece en la información proporcionada; no se dispone de resultados de benchmarks comparativos verificados.

## Limitaciones y advertencias
- Solo cubre cinco idiomas (zh, en, ja, ko, yue). No está entrenado ni documentado para otros idiomas, incluido el español, por lo que su uso en aplicaciones en castellano requeriría evaluación previa.
- La model card no documenta sesgos, tasas de alucinación ni comportamiento en audio ruidoso o con superposición de locutores; cualquier uso en producción debería incluir una evaluación propia sobre el dominio objetivo.
- Las etiquetas de emoción y de eventos sonoros son adicionales al texto; si el consumidor no las espera debe aplicar `rich_transcription_postprocess` para separarlas. Cuando el modelo devuelve `EMO_UNKNOWN`, existe un parámetro `ban_emo_unk` para suprimirla.
- La licencia FunASR Model License v1.1 no es una licencia OSI estándar; aunque permite explícitamente uso comercial, ejecución en dispositivos o servidores, redistribución de los pesos originales o convertidos y mantener privados los pesos afinados, obliga a acreditar a los autores y conservar el nombre "SenseVoiceSmall". Debe revisarse el texto completo antes de redistribuir.
- La ejecución en CPU y en tiempo real se ha documentado para clips y flujos específicos (por ejemplo, 6 segundos para el binario GGUF, 30 segundos en la Space, 5 minutos en la demo web); los límites exactos de throughput y latencia por segundo de audio no se publican.
- El modelo no es un asistente conversacional ni admite tool calling; su uso previsto es exclusivamente ASR y etiquetado de audio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Variante GGUF: https://huggingface.co/FunAudioLLM/SenseVoiceSmall-GGUF
- Demo en CPU (Hugging Face Space): https://huggingface.co/spaces/FunAudioLLM/SenseVoice
- Demo de subtítulos en el navegador: https://funaudiollm-sensevoice-web.static.hf.space/
- Repositorio en GitHub: https://github.com/QwenAudio/SenseVoice
- Licencia del modelo: https://github.com/QwenAudio/SenseVoice/blob/995f3f014d60436dd3f0272b1cad4daa6a46d35c/MODEL_LICENSE.md
- Guía de fine-tuning: https://github.com/QwenAudio/SenseVoice/blob/main/README.md#finetune
- Despliegue con FastAPI: https://github.com/QwenAudio/SenseVoice/blob/main/README.md#deployment-with-fastapi
- Servidor llama.cpp de subtitulado en vivo: https://github.com/QwenAudio/SenseVoice/tree/main/runtime/llama.cpp/sensevoice-server#try-live-captions-on-cpu
- Descargas de llama.cpp por plataforma: https://www.funasr.com/en/deploy/llama-cpp.html
- Guía de transcripción con n8n: https://modelscope.github.io/FunASR/workflows.html#n8n-http-request-node
- Formato de la demo web y autoalojamiento: https://github.com/QwenAudio/SenseVoice/blob/main/web/README.md
