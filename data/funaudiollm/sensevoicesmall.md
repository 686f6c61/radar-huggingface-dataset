# FunAudioLLM/SenseVoiceSmall

## Resumen

SenseVoiceSmall es un modelo de reconocimiento automático del habla (ASR) desarrollado por FunAudioLLM (equipo vinculado a Alibaba, con repositorio alojado bajo la organización QwenAudio en GitHub). A diferencia de los modelos ASR autorregresivos como Whisper, emplea una arquitectura no autorregresiva que predice directamente las etiquetas de transcripción, lo que reduce drásticamente la latencia de inferencia y lo hace apto para aplicaciones en tiempo real.

El modelo no se limita a transcribir: en una sola pasada identifica el idioma, detecta emociones en el habla (reconocimiento de emoción) y clasifica eventos sonoros (audio-event-detection), todo ello con soporte para cinco idiomas: chino mandarín, inglés, cantonés, japonés y coreano. Su tamaño compacto (el repositorio ocupa 0,9 GB, con pesos de aproximadamente 940 MB) permite ejecutarlo incluso en CPU, lo que lo convierte en una alternativa ligera a Whisper para despliegues con recursos limitados.

Su relevancia actual radica en ser una pieza clave para pipelines de voz en tiempo real (voice-ai), integrable con frameworks como Pipecat y FunASR, y con soporte de despliegue mediante GGUF en llama.cpp, además de un servidor HTTP local con FastAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autorregresiva (non-autoregressive), basada en encoder tipo SAN-M (según documentación de FunASR) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; procesa segmentos de audio de hasta 30 segundos (los audios más largos requieren VAD) |
| Tipos de cuantizacion | GGUF (despliegue con llama.cpp); cuantizaciones específicas no disponibles |
| Idiomas soportados | Chino mandarín (zh), inglés (en), cantonés (yue), japonés (ja), coreano (ko) |
| Licencia | model-license (licencia personalizada, ver MODEL_LICENSE en FunASR) |
| Formato de pesos | Pesos compatibles con FunASR; GGUF para llama.cpp |

## Arquitectura y entrenamiento

SenseVoiceSmall emplea una arquitectura no autorregresiva: en lugar de generar la transcripción token a token (como hacen los modelos encoder-decoder autorregresivos), predice las secuencias de salida de forma paralela. Esta decisión de diseño elimina la latencia acumulativa de la decodificación autoregresiva y permite inferencia en tiempo real con una ventana de audio de hasta 30 segundos por segmento. El modelo integra en su salida etiquetas especiales (delimitadas por los caracteres `<|` y `|>`) que codifican el idioma detectado, la emoción y los eventos sonoros, de modo que una única pasada produce transcripción, detección de idioma, reconocimiento de emoción y detección de eventos de audio.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card tampoco detalla innovaciones técnicas adicionales más allá de la naturaleza no autorregresiva y la capacidad multi-tarea. El modelo se distribuye a través de la librería FunASR, con soporte para VAD (FSMN-VAD) que segmenta audios largos en fragmentos de hasta 30 segundos.

## Capacidades

- Reconocimiento automático del habla (ASR) en cinco idiomas: chino mandarín, inglés, cantonés, japonés y coreano, con detección automática de idioma (`language="auto"`).
- Reconocimiento de emoción en el habla (emotion-recognition) integrado en la transcripción.
- Detección de eventos sonoros (audio-event-detection) en la misma pasada de inferencia.
- Normalización de texto inversa (ITN, inverse text normalization) activable mediante `use_itn=True`.
- Procesamiento por lotes de múltiples clips y de grabaciones largas mediante VAD (segmentos de hasta 30 segundos, control de duración por lote con `batch_size_s`).
- Inferencia en CPU y GPU; despliegue como servidor HTTP local con FastAPI.
- Integración con el servicio STT de Pipecat para pipelines de voz en tiempo real.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente (no es un modelo de lenguaje generativo).

## Casos de uso

- Subtitulado y transcripción en tiempo real de reuniones y videollamadas: el modelo procesa segmentos de hasta 30 segundos con arquitectura no autorregresiva, lo que reduce la latencia frente a alternativas autorregresivas y permite generar subtítulos casi instantáneos en cinco idiomas.
- Atención al cliente con análisis de sentimiento: al integrar reconocimiento de emoción en la misma pasada que la transcripción, permite enrutar llamadas a agentes humanos según el estado emocional detectado del cliente, sin necesidad de un segundo modelo.
- Pipelines de voz en tiempo real con Pipecat: se integra como servicio STT (`FunASRSTTService`) en pipelines de agentes de voz, con soporte de audio a 16 kHz mono PCM16 y compatibilidad con VAD de Silero.
- Transcripción de contenido audiovisual multilingüe: para plataformas que reciben audio en chino, inglés, cantonés, japonés o coreano, el modelo detecta el idioma automáticamente y transcribe sin configuración previa por idioma.
- Monitorización de audio ambiental y detección de eventos: la capacidad de audio-event-detection permite clasificar sonidos no vocales (por ejemplo, alarmas o ruido de fondo) junto con la transcripción en aplicaciones de vigilancia o accesibilidad.
- Despliegue en dispositivos con recursos limitados: con pesos de ~940 MB y ejecución en CPU, es adecuado para entornos edge o servidores sin GPU, y su formato GGUF permite ejecutarlo con llama.cpp como binario autónomo.
- Procesamiento por lotes de archivos de audio en backend: el soporte de listas de entrada con `batch_size` y `batch_size_s` facilita la transcripción masiva de grabaciones en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo (≈940 MB de pesos) puede ejecutarse en CPU, por lo que el requisito de VRAM en GPU es reducido (del orden de unos pocos GB, aunque no se especifica cifra exacta).
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está diseñado para funcionar también en CPU.
- Cabe en GPU consumer: sí, dado su tamaño compacto (≈940 MB) y la posibilidad de ejecución en CPU; no se especifican modelos concretos de GPU consumer.
- Opciones de despliegue: FunASR (`AutoModel`), servidor HTTP local con FastAPI, GGUF con llama.cpp, servicio STT de Pipecat (`pipecat-ai[funasr]`).
- Latencia y throughput estimados: no disponibles; la arquitectura no autorregresiva está orientada a baja latencia y tiempo real, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall | No disponible (repo ≈0,9 GB) | Segmentos de hasta 30 s con VAD | zh, en, yue, ja, ko | model-license (personalizada) | Hugging Face, GitHub |
| Whisper (referencia citada en tags) | No disponible en esta ficha | No disponible en esta ficha | Multilingüe amplio | No disponible en esta ficha | No disponible en esta ficha |

La model card etiqueta a SenseVoiceSmall como "whisper-alternative", pero no se proporcionan datos comparativos de parámetros, contexto ni rendimiento frente a Whisper u otros modelos ASR. No se dispone de información suficiente para una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; al ser un modelo no generativo, el riesgo de alucinación textual es estructuralmente menor que en modelos autorregresivos, aunque no se aportan datos.
- Limitaciones de contexto o idioma: solo cinco idiomas (zh, en, yue, ja, ko); las grabaciones de más de 30 segundos requieren VAD para segmentar el audio.
- Restricciones de licencia: la licencia es "model-license" personalizada (enlazada a `MODEL_LICENSE` en FunASR); deben revisarse los términos antes de uso comercial, ya que no es una licencia estándar permisiva.
- Caveats para producción: en Pipecat 1.18.0, forzar `sample_rate=16000` en un servicio que recibe frames a 48 kHz puede ralentizar el audio tres veces; la llamada directa a `run_stt` requiere PCM16 mono a 16 kHz. El ejemplo de CPU requiere `numpy<2` y `funasr==1.4.29`. La primera ejecución descarga unos 940 MB desde Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Demo en el navegador (Space): https://huggingface.co/spaces/FunAudioLLM/SenseVoice
- Repositorio GitHub: https://github.com/QwenAudio/SenseVoice
- Guía de despliegue GGUF con llama.cpp: https://www.funasr.com/en/deploy/llama-cpp.html
- Servicio STT de Pipecat (documentación): https://docs.pipecat.ai/api-reference/server/services/stt/funasr
- Ejemplo de pipeline Pipecat: https://github.com/pipecat-ai/pipecat/blob/v1.18.0/examples/transcription/transcription-funasr.py
- FunASR (librería): https://github.com/modelscope/FunASR
- Licencia del modelo: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
