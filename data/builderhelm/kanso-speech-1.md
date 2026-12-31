# BuilderHelm/Kanso-Speech-1

## Resumen
Kanso-Speech-1 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por BuilderHelm, obtenido mediante ajuste fino de CohereLabs/cohere-transcribe-2.0-nano y convertido a Core ML en cuantización INT8 para ejecutarse íntegramente en Apple Silicon (Apple Neural Engine). Su propósito es la dictado privado en Mac, con dos modos de salida: Verbatim (transcripción literal, incluyendo muletillas y correcciones) y Clean (texto limpio con muletillas y reinicios eliminados). El repo ocupa 0,5 GB (508 MiB en disco) y la inferencia es local, sin envío de audio a servidores. Es relevante ahora porque demuestra que un modelo ASR ajustado por tarea y compilado para Neural Engine puede igualar o superar al modelo base en WER con latencias de ~117 ms por clip de 9 s en Apple M5, manteniendo carga en memoria de 163 MB. Es un lanzamiento en beta pública (build V11.1), disponible bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Cohere Transcribe 2.0 Nano, convertido a Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (Core ML) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (INT8); tamaño on-disk 508 MiB; repo 0,5 GB |

## Arquitectura y entrenamiento
La arquitectura interna no se detalla en la información disponible; el modelo es un ajuste fino de `CohereLabs/cohere-transcribe-2.0-nano` reconstruido y compilado para Apple Neural Engine mediante Core ML, con cuantización INT8. La librería de publicación es `coreml` y el modelo no es compatible con carga genérica mediante Transformers; se consume a través de la clase `KansoSpeech` del SDK BuilderHelmAudio (≥ 0.9.0). El modelo utiliza dos ficheros de decodificador (Clean y Verbatim) que deben mantenerse juntos; versiones antiguas del SDK pueden usar los pesos de Verbatim para Clean sin avisar.

El ajuste fino se realizó sobre voz en inglés procedente de AMI, Common Voice y el split de entrenamiento de FLEURS, más voz sintética generada con Kokoro. No se emplearon grabaciones de test en entrenamiento. No hay información disponible sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades
- Reconocimiento automático del habla en inglés con dos modos de salida: Verbatim (literal, conserva muletillas y autocorrecciones) y Clean (elimina muletillas e reinicios y produce el texto pretendido).
- Limpieza de disfluencias y correcciones habladas en modo Clean, con mejora medida sobre el modelo base.
- Entrada desde fichero de audio o muestras de 16 kHz mono en `Float` (`samples:mode:`).
- Ejecución 100% en dispositivo en Apple Silicon mediante Apple Neural Engine, sin llamadas de red.
- Compatible con dictado local y flujos de privacidad estricta.
- No soporta tool calling ni agentes; no es un modelo multimodal ni de razonamiento.
- Solo inglés; el resto de idiomas no han sido verificados.

## Casos de uso
- Dictado personal en Mac: integrar `KansoSpeech` en una app de escritorio para transcribir notas de voz o reuniones sin enviar audio a la nube, con la ventaja de privacidad y latencia de ~117 ms por clip de 9 s.
- Limpieza de transcripciones de reuniones: usar el modo Clean para eliminar muletillas y reinicios en actas automáticas; el modelo reduce el WER en reuniones de 19,80% a 16,29% frente al base.
- Entrada de voz en editores de código o documentos: emplear el modo Verbatim cuando se necesite fidelidad literal o Clean cuando se busque el texto final; usar `transcribe(samples:mode:)` con muestras de 16 kHz mono.
- Procesamiento de audio con ruido: el modelo mantiene el WER en condiciones de relación señal-ruido de 10 dB (18,68% en reuniones con ruido frente al base), adecuado para entornos de oficina o grabaciones imperfectas.
- Aplicaciones de accesibilidad: dictado en dispositivo para usuarios que prefieren no usar servicios en la nube; el consumo de memoria pico de 163 MB y 508 MiB en disco es asequible en Mac con Neural Engine.
- Pipelines de transcripción por lotes en Mac: procesar clips de FLEURS o grabaciones largas en local usando `BuilderHelmAudio` y el SDK Swift, con tiempos en el orden de 100–120 ms por clip de ~9 s en M5.
- Transcripción de llamadas o atención al cliente en dispositivo: escenarios sensibles con datos personales donde se quiera evitar exportar audio, aceptando la limitación de que solo se ha validado inglés y un solo M5.

## Benchmarks y rendimiento

### WER modo Clean (menor es mejor, mismo hardware Apple M5)

| Test | Clips | Original Nano | Kanso-Speech-1 |
|---|---:|---:|---:|
| FLEURS English (Google) | 647 | 5,73% | 5,58% |
| Speech with many fillers and restarts | 249 | 14,15% | 12,19% (significativo) |
| Meetings | 48 | 19,80% | 16,29% (significativo) |
| Meetings with added noise | 48 | 21,35% | 18,68% (significativo) |
| Accented reading | 24 | 4,85% | 4,85% |
| Accented reading with added noise | 24 | 6,61% | 6,17% |

### WER modo Verbatim (menor es mejor)

| Test | Clips | Original Nano | Kanso-Speech-1 |
|---|---:|---:|---:|
| FLEURS English (Google) | 647 | 5,82% | 5,68% (significativo) |
| Speech with many fillers and restarts | 249 | 3,89% | 3,73% (significativo) |
| Meetings | 48 | 9,10% | 8,53% |
| Meetings with added noise | 48 | 12,06% | 11,04% (significativo) |
| Accented reading | 24 | 4,85% | 4,85% |
| Accented reading with added noise | 24 | 6,61% | 6,61% |

### Fresh test (modo Clean)

| Test | Original Nano | Kanso-Speech-1 |
|---|---:|---:|
| Indian-accent reading, 225 clips reales, WER | 5,32% | 5,36% |
| Correcciones habladas, totalmente correctas (sintético) | 0 / 250 | 116 / 250 |
| Importes monetarios correctos (sintético) | 65 / 180 | 118 / 180 |
| Códigos repetidos, totalmente correctos (sintético) | 68 / 70 | 68 / 70 |
| Pasajes que deben permanecer sin cambios (sintético) | 137 / 200 | 142 / 200 |

### Velocidad y tamaño (Apple M5)

| Métrica | Original Nano | Kanso-Speech-1 |
|---|---:|---:|
| Clip FLEURS (~9 s), Clean | 116 ms | 117 ms |
| Clip FLEURS (~9 s), Verbatim | 115 ms | 117 ms |
| Memoria pico de la app | 138 MB | 163 MB |
| Tamaño en disco | 427 MiB | 508 MiB |

Las diferencias marcadas como significativas tienen un intervalo de confianza al 95% que excluye cero; el resto se consideran empates.

## Requisitos de hardware
- Ejecución en Apple Silicon mediante Apple Neural Engine (modelo Core ML INT8); no se ha verificado en GPU NVIDIA ni en otros aceleradores.
- Memoria pico reportada: 163 MB en Apple M5 (puede no incluir algunas asignaciones del Neural Engine).
- Tamaño en disco: 508 MiB; el repo ocupa 0,5 GB.
- Latencia: ~117 ms por clip FLEURS de ~9 s (Clean y Verbatim) en M5; mediana sobre 60 clips aleatorios ejecutados dos veces.
- Despliegue mediante SDK Swift `BuilderHelmAudio` ≥ 0.9.0 (clase `KansoSpeech`); descarga con `hf download`. No soporta carga con Transformers ni despliegues estándar como vLLM, llama.cpp, Ollama o TGI.
- Solo validado en un Apple M5; no hay datos de latencia ni memoria en otros chips Apple.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Kanso-Speech-1 | ASR en inglés, Core ML INT8 | no disponible | no disponible | Apache 2.0 | HF, beta pública (V11.1) | WER FLEURS Clean 5,58%; Verbatim 5,68% |
| CohereLabs/cohere-transcribe-2.0-nano | ASR, modelo base | no disponible | no disponible | no disponible en la información | HF | WER FLEURS Clean 5,73%; Verbatim 5,82% en pruebas de BuilderHelm |
| Whisper (OpenAI) | ASR multilingüe | no disponible en la información | no disponible | no disponible en la información | no disponible en la información | no disponible |
| Otros modelos ASR locales en Mac | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos concretos es frente al modelo base Cohere Transcribe 2.0 Nano, del que Kanso-Speech-1 mejora en limpieza, correcciones y manejo de importes monetarios, con resultados iguales en lectura con acento y un pequeño coste en tamaño y memoria.

## Limitaciones y advertencias
- Solo inglés; no se han verificado otros idiomas.
- Validado únicamente en un Apple M5; el comportamiento en otros dispositivos Apple Silicon es desconocido.
- Riesgo en cifras: en modo Clean puede confundir importes (por ejemplo, escribir 17,50 $ por 1.750 $). Revisar números importantes.
- Las correcciones habladas no siempre se resuelven; Clean puede conservar tanto el valor antiguo como el nuevo.
- Clean puede eliminar detalles relevantes, como elementos de una lista o citas entre corchetes.
- Riesgo de alucinación no cuantificado en la información disponible; se recomienda validación en producción para dominios críticos.
- Es una beta pública (build V11.1); la API puede cambiar y requiere BuilderHelmAudio ≥ 0.9.0.
- Hay que conservar ambos ficheros de decodificador; `KansoSpeech` no carga sin ellos y versiones antiguas del SDK pueden usar Verbatim para Clean sin avisar.
- No compatible con carga genérica de Transformers, lo que limita portabilidad a otros runtimes.
- Licencia Apache 2.0, permisiva para uso comercial; respetar atribución a BuilderHelm y a Cohere Labs por el modelo base.
- Los benchmarks de desarrollo pueden estar sesgados favorablemente (los propios autores lo indican); el fresh test se añadió tras finalizar el build.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Kanso-Speech-1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repo relacionado: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-Nano-CoreML
- SDK BuilderHelmAudio 0.9.0: https://github.com/BuilderHelm/BuilderHelmAudio/releases/tag/0.9.0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Nyra disfluency speech: https://huggingface.co/datasets/nyralabs/disfluency_speech_english
- Dataset Voice Arena Dictation: https://huggingface.co/datasets/VoiceArena/Dictation_Dataset
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
