# athaze/maya2-native

## Resumen

Maya 2 Native es un modelo abierto de texto a voz (TTS) multilingüe desarrollado por Maya Research / athaze, centrado en 11 idiomas de la India más inglés. Genera audio a 24 kHz mono con emisión en streaming de 80 ms por trama, soporta 20 voces integradas, clonación de voz zero-shot y síntesis entre idiomas. Está publicado en Hugging Face bajo licencia Apache-2.0 y parte del modelo base Qwen/Qwen3-1.7B-Base.

El modelo resuelve el cuello de botella de la generación de voz para agentes conversacionales e IVR en lenguas indias, donde las alternativas suelen ser API cerradas o modelos de menor calidad en idiomas distintos del inglés. A diferencia de TTS parametrizado clásico, usa una arquitectura basada en LLM con códigoc de audio Mimi, lo que le permite reutilizar las capacidades lingüísticas y de normalización de texto de Qwen3.

Es relevante ahora porque combina pesos autocontenidos (2,50B parámetros, ~5 GB en BF16), una interfaz compatible con OpenAI y WebSocket, y un rank #2 en el leaderboard de VoiceArena Hindi (vista real-time) con Elo 1047 ±11, compitiendo con sistemáticas propietarios como Sonic-3.6 de Cartesia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-1.7B-Base (LLM) con decodificador de audio vocal Mimi; TTS autorregresivo en streaming |
| Parametros totales | 2.502.398.656 (~2,50B) |
| Parametros activos | No disponible (no indicado que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Asamés, bengalí, inglés, guyaratí, hindi, kannada, malayalam, maratí, odia, panyabí, tamil y telugu |
| Licencia | Apache-2.0 (ver licencias de componentes) |
| Formato de pesos | safetensors (~5,1 GB repo, ~5,0 GB en BF16) |

## Arquitectura y entrenamiento

Maya 2 Native se apoya en el backbone Qwen/Qwen3-1.7B-Base y añade un componente de audio tipo Mimi que codifica y decodifica la señal vocal, produciendo audio a 24 kHz en mono. El modelo funciona como un sistema TTS autorregresivo con emisión en streaming por tramas de 80 ms, lo que permite iniciar la reproducción mientras sigue generando. Incluye asimismo normalización de texto (números, fechas, divisas y otras formas escritas) integrada en el motor de inferencia.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF/DPO específicas para TTS. Sí se documenta que el paquete de inferencia expone una API en Python, un endpoint de voz compatible con OpenAI y streaming por WebSocket, con batching continuo y cancelación de contextos.

## Capacidades

- Generación de voz a 24 kHz mono para 11 lenguas indias y inglés, con 20 voces integradas.
- Clonación de voz zero-shot y clonación entre idiomas a partir de una referencia permitida.
- Streaming de audio en tramas de 80 ms, con cancelación de petición en curso.
- Normalización de texto para formas escritas (números, fechas, divisas).
- Selección de voz y persona lingüística mediante API.
- Integración con motores de inferencia y clientes HTTP/WebSocket (Python, endpoint compatible con OpenAI).
- Batching continuo en el servidor de inferencia.
- No se documentan capacidades de visión, audio de entrada ni tool calling.

## Casos de uso

- **Agentes conversacionales en hindi y tamil:** el modelo puede actuar como etapa final de generación de voz tras un LLM, emitiendo audio en streaming de 80 ms para reducir la latencia percibida y permitir respuestas multi-turno con una de las 20 voces integradas.
- **IVR y telefonía para mercados indios:** el soporte de 11 lenguas indias y de WebSocket con cancelación de contexto permite construir flujos de atención telefónica y triaje automatizado sin depender de TTS externos.
- **Narración de contenidos y accesibilidad:** generación de audiolibros, noticias habladas y material accesible para usuarios hispanohablantes de lenguas regionales, aprovechando la normalización de números, fechas y divisas.
- **Clonación de voz para personas con discapacidad del habla:** con consentimiento y referencia de voz autorizada, el modelo permite restaurar una identidad vocal concreta y reutilizarla en varios idiomas.
- **Publicidad y demos multicanal:** producción de variantes de un mismo guion en hindi, bengalí, tamil y telugu manteniendo consistencia de voz mediante cross-lingual cloning.
- **Prototipado local en investigación:** al ser pesos abiertos bajo Apache-2.0 y caber en una GPU de consumo en BF16 (~5 GB), sirve para iterar en pipelines de TTS sin coste por llamada a API.
- **Moderación y generación de datos sintéticos de voz:** utilizable para crear corpus etiquetados en lenguas poco representadas, controlando la voz y el idioma de salida.

## Benchmarks y rendimiento

| Ranking | Creador | Modelo | Elo Bradley-Terry | IC 95% | Muestras |
|---|---|---|---|---:|---:|
| 1 | Cartesia | Sonic-3.6 | 1094 | ±13 | 1.289 |
| 2 (2–4) | Maya Research | Maya-2-Native | 1047 | ±11 | 2.268 |
| 3 (2–5) | Cartesia | Sonic-3.5 | 1035 | ±12 | 1.802 |
| 4 (2–5) | Smallest AI | Lightning 3.1 Pro | 1024 | ±12 | 1.870 |
| 5 (3–5) | Murf AI | Falcon 2 | 1021 | ±14 | 1.352 |
| 6 (6–7) | Cartesia | Sonic-3 | 961 | ±9 | 4.256 |
| 7 (6–7) | Sarvam AI | Bulbul-V3 | 957 | ±9 | 3.882 |
| 8 | xAI | Grok TTS | 890 | ±9 | 3.689 |
| 9 | Microsoft Azure | Dragon HD Omni | 855 | ±9 | 3.611 |

Fuente: leaderboard Hindi de VoiceArena, filtros Hindi / All / Real-time only comprobado el 3 de noviembre de 2026. En la vista completa de hindi (todos los modelos) Maya-2-Native ocupa el puesto #7 con intervalo 5–10, según la model card. No hay cifras adicionales de MMLU, HumanEval o GSM8K, por no tratarse de un modelo de texto; no se publican métricas MOS, WER de inteligibilidad ni latencias en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: alrededor de 5 GB en BF16 para los 2,50B parámetros, más buffers de KV y de audio; la model card no publica la cifra exacta.
- GPU recomendadas: cualquier NVIDIA con 8 GB o más; encaja en RTX 3060/4060 Ti de 8 GB, RTX 4070/4080, A100, H100 y L40S.
- En GPU de consumo: sí, cabe en tarjetas NVIDIA con 8 GB o más en BF16; en cuantizaciones no documentadas el autor no ofrece cifras.
- Opciones de despliegue: motor propietario del autor (`Maya3TTS`, `maya3_config.json`) con API Python, endpoint compatible con OpenAI y WebSocket; no consta soporte en vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; se indica únicamente streaming en tramas de 80 ms y batching continuo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponible | Elo Hindi (VoiceArena, real-time) |
|---|---|---|---|---|---|
| Maya-2-Native | 2,50B | 11 indios + inglés | Apache-2.0 | Pesos abiertos en Hugging Face | 1047 ±11 (#2) |
| Cartesia Sonic-3.6 | No disponible | No disponible | Propietaria (API) | Cerrado | 1094 ±13 (#1) |
| Smallest AI Lightning 3.1 Pro | No disponible | No disponible | Propietaria (API) | Cerrado | 1024 ±12 (#4) |
| Sarvam AI Bulbul-V3 | No disponible | No disponible | Propietaria (API) | Cerrado | 957 ±9 (#7) |

## Limitaciones y advertencias

- La model card no documenta sesgos específicos; la calidad de acento e identidad vocal varía según la combinación voz-idioma, por lo que se recomienda consultar la tabla de cobertura de voces.
- Como en todo TTS generativo, existe riesgo de mala pronunciación en nombres propios, números u ortografías no normalizadas; el motor integra normalización, pero la model card no publica tasas de error.
- No se han publicado métricas objetivas (MOS, WER, CER) ni cifras de latencia o throughput en la información disponible.
- La clonación de voz exige consentimiento y referencias permitidas; el autor lo menciona explícitamente, pero no detalla mecanismos de control ni de detección de uso indebido.
- Aunque la licencia del paquete es Apache-2.0, la model card remite a las licencias de los componentes (por ejemplo Qwen3-1.7B-Base y Mimi); conviene revisarlas antes de uso comercial.
- La vista "all-model" de hindi sitúa a Maya-2-Native en el puesto #7 (intervalo 5–10), no en el #2; este último corresponde solo a la vista real-time y a una fecha concreta.
- El identificador del paquete sigue siendo `maya3`/`Maya3TTS` a pesar del nombre comercial Maya 2 Native, lo que puede inducir a errores en integraciones.
- El checkpoint de la model card remite a la release 1.0 (25 de octubre de 2026); VoiceArena data la entrada en julio de 2026 sin revisión concreta, por lo que las comparativas pueden no referirse al mismo checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/athaze/maya2-native
- Repositorio de inferencia: https://github.com/MayaResearch/maya2-native
- Leaderboard VoiceArena (hindi): https://voicearena.com/tts-leaderboard/hindi
- Metodología VoiceArena: https://voicearena.com/tts-methodology
- Vídeo de demostración: https://huggingface.co/maya-research/maya2-native/resolve/main/Maya%20Final%20with%20Changes.mp4
- Vídeo en Google Drive: https://drive.google.com/file/d/1WRd_e8TztpvX1n-DbOBlDj-zP89WE4oX/view
- Snapshot del leaderboard: https://huggingface.co/maya-research/maya2-native/resolve/main/voicearena-hindi-realtime-snapshot.png
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
