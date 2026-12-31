# ardakshalkar/narxoz-voice-mascot

## Resumen

`ardakshalkar/narxoz-voice-mascot` es un paquete listo para ejecutar que implementa una mascota de voz trilingüe (kazajo, ruso e inglés) con soporte de conversación full-duplex e interrupción a mitad de frase (barge-in), pensado para la Narxoz University de Almaty. No es un modelo de pesos único, sino un pack de 7,7 MB que agrupa cuatro voces de mascota bloqueadas como `VoiceClonePrompt`, audios de audición trilingües, una base de conocimiento curada de la universidad y una aplicación FastAPI + WebSocket + WebAudio con detección de actividad de voz (Silero VAD v5).

El pack se apoya en tres modelos externos descargados automáticamente desde Hugging Face Hub en la primera ejecución: `k2-fsa/OmniVoice` (2,35 GB) para TTS zero-shot trilingüe y clonación de voz, `eustlb/higgs-audio-v2-tokenizer` (0,77 GB) como códec neuronal de audio y `mobiuslabsgmbh/faster-whisper-large-v3-turbo` (1,55 GB) para ASR trilingüe con detección automática de idioma. El "cerebro" conversacional es un LLM local servido con Ollama (`gemma4-26b:latest` o `qwen3.5-9b:latest`), al que se le añade una capa ligera de RAG sobre la base de conocimiento de Narxoz.

Su relevancia radica en que demuestra un stack completo de asistente de voz local, sin dependencias de API en la nube, con detección de idioma automática entre kazajo, ruso e inglés, clonación de voz desde 8 segundos de audio y capacidad de interrupción en tiempo real. Todo el código del pack se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: TTS zero-shot con OmniVoice (k2-fsa) + códec neuronal Higgs Audio v2 + ASR faster-whisper-large-v3-turbo + VAD Silero v5 + LLM local vía Ollama |
| Parametros totales | No disponible (el pack no incluye pesos de un modelo único; los componentes externos pesan 2,35 GB + 0,77 GB + 1,55 GB en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del LLM configurado en Ollama, p. ej. gemma4-26b o qwen3.5-9b) |
| Tipos de cuantizacion | No disponible (el pack incluye ONNX para Silero VAD v5 de 2,1 MB; las cuantizaciones de los modelos base dependen de cada upstream) |
| Idiomas soportados | Kazajo (kk), ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (VAD), `.pt`, `.wav` y `.json` para los prompts de voz; los pesos de OmniVoice, Higgs Audio v2 y faster-whisper se descargan aparte desde Hugging Face Hub |

## Arquitectura y entrenamiento

El sistema es un pipeline de voz en cascada: el audio del micrófono pasa por Silero VAD v5 (ONNX, 2,1 MB) para detectar actividad de voz e interrupciones; faster-whisper-large-v3-turbo transcribe y detecta automáticamente el idioma entre kazajo, ruso e inglés (latencia declarada de ~220–290 ms); el texto se envía a un LLM local en Ollama con persona y RAG ligero sobre `app/narxoz_kb.json`; y la respuesta se sintetiza con OmniVoice usando un `VoiceClonePrompt` bloqueado, decodificado mediante el códec neuronal `higgs-audio-v2-tokenizer`. El RTF de OmniVoice se sitúa entre 0,10 y 0,16 en una RTX 5080.

Las voces se diseñaron con la función Voice Design de OmniVoice y se congelaron como prompts reutilizables para mantener el mismo timbre en los tres idiomas. El pack incluye cuatro voces juveniles: `mascot_young_male` (por defecto), `mascot_teen_female`, `mascot_young_female` y `mascot_teen_male`, más un `default_mascot` de reserva. No se dispone de información sobre datos de entrenamiento, número de tokens ni si los modelos base emplearon RLHF o DPO.

## Capacidades

- Text-to-speech trilingüe zero-shot en kazajo, ruso e inglés con cuatro voces de mascota bloqueadas.
- Clonación de voz a partir de un audio de 8 segundos grabado con micrófono o subido en WAV, MP3, M4A, FLAC u OGG.
- Diseño de voces nuevas (AI Voice Design) generadas al vuelo.
- Detección automática de idioma en el ASR (KK/RU/EN).
- Conversación full-duplex con interrupción a mitad de frase (barge-in) mediante VAD en tiempo real o botón manual.
- RAG ligero sobre una base de conocimiento curada de Narxoz University (eco-campus, 5 escuelas académicas, Narxoz College, ~55 programas, dobles titulaciones internacionales, admisiones).
- Integración con LLM local vía Ollama para persona y chat general.
- Interfaz web con FastAPI + WebSocket + WebAudio y streaming de respuestas.

## Casos de uso

- Recepción virtual de la universidad: la mascota responde en kazajo, ruso o inglés según el idioma detectado por el ASR, con RAG sobre admisiones, programas y contactos, y permite interrumpir para reformular la pregunta.
- Orientación a estudiantes internacionales: con detección automática de idioma y dobles titulaciones en la base de conocimiento, el asistente puede atender consultas en inglés a visitantes y en ruso o kazajo a estudiantes locales en la misma sesión.
- Demostración de admisiones en ferias y eventos: el pack se despliega en un portátil con GPU consumer y ofrece una mascota con voz consistente entre idiomas, sin conexión a la nube.
- Formación y pruebas de voz para personal: el modo de clonación desde 8 segundos permite generar voces de presentadores o personal docente para guiones internos.
- Prototipado de asistentes full-duplex: el código de FastAPI + WebSocket + Silero VAD sirve como base reutilizable para otros dominios con barge-in y detección de idioma.
- Evaluación de TTS trilingüe: los audios de audición y `auditions/audition_report.json` permiten comparar inteligibilidad por idioma (puntuaciones Whisper entre 0,65 y 1,00) antes de integrar el modelo en producción.
- Integración en portal web institucional: el frontend WebAudio se sirve tras HTTPS/wss:// y puede conectarse a un LLM externo si no hay GPU local suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente comprobaciones de inteligibilidad con Whisper sobre los audios de audición:

| Voz | KK | RU | EN |
|---|---|---|---|
| `mascot_young_male` (por defecto) | 0,97 | 1,00 | 0,91 |
| `mascot_teen_female` | 0,95 | 1,00 | 0,70 |
| `mascot_young_female` | 0,82 | 1,00 | 0,65 |
| `mascot_teen_male` | 0,83 | 1,00 | 0,82 |

## Requisitos de hardware

- VRAM total estimada: ~27,5 GB repartidos en 2× RTX 5080 (16 GB cada una), con Whisper en `cuda:1`, OmniVoice en `cuda:0` y Ollama `gemma4-26b` en paralelo.
- Configuración de referencia probada por el autor: 2× RTX 5080 de 16 GB.
- En una sola GPU de 8–16 GB: emparejar Whisper + OmniVoice con un LLM más pequeño en Ollama (`qwen3.5-9b:latest`, 5,6 GB en disco) o con una API de LLM externa.
- Componentes en disco: pack 7,7 MB, OmniVoice 2,35 GB, Higgs Audio v2 tokenizer 0,77 GB, faster-whisper-large-v3-turbo 1,55 GB, LLM Ollama 17 GB (gemma4-26b) o 5,6 GB (qwen3.5-9b).
- Despliegue: FastAPI + Uvicorn (`python -m uvicorn server:app --host 127.0.0.1 --port 8766`), Ollama como servidor de LLM local, Silero VAD v5 en ONNX.
- Latencia declarada: ASR ~220–290 ms; RTF de OmniVoice ~0,10–0,16 en RTX 5080.
- No se indica compatibilidad con llama.cpp, vLLM ni TGI para los componentes de voz.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (asistentes de voz full-duplex trilingües empaquetados como pack listo para ejecutar).

## Limitaciones y advertencias

- La inteligibilidad en inglés de las voces `mascot_teen_female` (0,70) y `mascot_young_female` (0,65) es notablemente inferior a la de ruso (1,00) y kazajo (0,82–0,97), según las comprobaciones con Whisper.
- El pack no incluye los pesos de OmniVoice, Higgs Audio v2 ni faster-whisper; requieren descarga desde Hugging Face Hub en la primera ejecución, lo que implica conectividad y espacio en disco adicional.
- El despliegue público requiere HTTPS/`wss://` por la restricción de `getUserMedia` en navegadores.
- Los endpoints `/api/voices/upload`, `/api/voices/design`, `DELETE /api/voices/{id}` y `POST /api/mascot` deben deshabilitarse o protegerse con contraseña en entornos públicos.
- La clonación de voz implica riesgos de suplantación; no se documentan salvaguardas específicas en la model card.
- El rendimiento conversacional depende del LLM configurado en Ollama; no se aportan métricas de calidad de respuesta.
- Licencia Apache-2.0 para el pack, pero deben respetarse las licencias de los modelos upstream (OmniVoice, Higgs Audio v2, faster-whisper, Silero VAD v5 bajo MIT).
- No se documentan sesgos conocidos ni tasas de alucinación del LLM subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/ardakshalkar/narxoz-voice-mascot
- Modelo base TTS: https://huggingface.co/k2-fsa/OmniVoice
- Códec de audio: https://huggingface.co/eustlb/higgs-audio-v2-tokenizer
- Modelo base ASR: https://huggingface.co/mobiuslabsgmbh/faster-whisper-large-v3-turbo
