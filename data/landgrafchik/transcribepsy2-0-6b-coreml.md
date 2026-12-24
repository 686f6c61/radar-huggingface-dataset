# Landgrafchik/transcribepsy2-0.6b-coreml

## Resumen

TranscribePsy2-0.6B Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla TranscribePsy2-0.6B de Tether, pensada para ejecutarse en el Neural Engine de iPhone y Mac. El modelo base es un reentrenamiento de NVIDIA Parakeet TDT 0.6B v3, con la misma arquitectura y el mismo soporte de 25 idiomas, y se distribuye como un conjunto de piezas Core ML (preprocesador, encoder, decoder y joint) acompañadas del vocabulario y del script de conversión.

La relevancia de esta ficha radica en que no es una conversión trivial: el autor ha reescrito el front end en fp32 para evitar la pérdida de bandas mel en voces silenciosas, ha fijado el grafo del encoder al de parakeet-ultra-coreml para garantizar la ejecución en el Neural Engine (0,05 s por ventana frente a 1,7 s en CPU) y ha ampliado el vocabulario en diez piezas con remapeo interno en decoder y joint. El resultado es un ASR local, sin conexión, de 0,6 GB, con una precisión muy cercana a la del checkpoint NeMo original.

El modelo está pensado para desarrolladores que necesitan transcripción multilingüe en dispositivos Apple con latencia baja y sin depender de la nube. Requiere iOS 17 / macOS 14 o superior y se integra mediante FluidAudio 0.18.8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), encoder + prediction network + joint |
| Parametros totales | 0,6 B (aproximado, según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana fija de 15 s de audio (mel [1,128,1501] a encoder [1,1024,188]) |
| Tipos de cuantizacion | Encoder int8 por canal; decoder y joint fp16; preprocesador fp32 |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | Apache 2.0 (pesos de Tether); grafo del encoder CC BY 4.0 (FluidInference / Moondream) |
| Formato de pesos | Core ML (.mlmodelc), con `parakeet_vocab.json` y `convert.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT de NVIDIA: un encoder que transforma 15 s de audio a 16 kHz en 128 bandas mel y las proyecta a una representación de 1024 dimensiones y 188 frames, una prediction network (decoder) y un módulo joint que en cada paso emite el token y la duración. La conversión a Core ML divide el modelo en cuatro piezas: `Preprocessor.mlmodelc` (2 MB, fp32, CPU), `Encoder.mlmodelc` (594 MB, int8 por canal), `Decoder.mlmodelc` (fp16) y `JointDecisionv3.mlmodelc` (fp16, con su top-64). El vocabulario tiene diez piezas más que Parakeet v3: el silencio se codifica como 8202 y las diez piezas nuevas como 8193 a 8202, con remapeo interno en decoder y joint para mantener compatibilidad con FluidAudio, que espera 8192 para el silencio.

El entrenamiento proviene de Tether, que reentrenó Parakeet TDT 0.6B v3 (CC BY 4.0) y publicó TranscribePsy2-0.6B el 10 de diciembre de 2026. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica de esta conversión es doble: el front end en 32 bits evita que las bandas de voz silenciosa caigan a cero (3,9 palabras erróneas de 100 a -60 dB frente a 5,5 con el front end en 16 bits) y el grafo del encoder se alinea con el de parakeet-ultra-coreml para que Core ML lo mantenga en el Neural Engine.

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 idiomas europeos, incluido español.
- Decodificación greedy sin indicar idioma; el modelo detecta el idioma de forma implícita.
- Transcripción de audio en ventanas fijas de 15 s a 16 kHz, con salida de tokens y duraciones (TDT).
- Ejecución local en el Neural Engine de iPhone y Mac (iOS 17 / macOS 14 o superior).
- Integración con FluidAudio 0.18.8 mediante `AsrModels.loadLocal(from:version:)` con la versión `.ultra`.
- Modo limpio opcional excluido en esta conversión (no disponible).
- No incluye tool calling, agentes, visión ni audio de salida; es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en iPhone: el modelo procesa ventanas de 15 s en el Neural Engine con latencia de 0,05 s por ventana, lo que permite transcripción casi en tiempo real sin conexión.
- Subtitulado de vídeo en Mac: integrado en una app de edición, transcribe pistas de audio en cualquiera de los 25 idiomas soportados y genera subtítulos locales sin enviar datos a la nube.
- Dictado multilingüe en apps de productividad: al detectar el idioma de forma implícita, el usuario puede dictar en español, inglés o alemán sin configurar el idioma manualmente.
- Atención al cliente con grabaciones: transcripción por lotes de llamadas grabadas en dispositivos Apple para análisis de calidad, con precisión cercana a la del checkpoint NeMo (2,5 palabras erróneas de 100 en español).
- Accesibilidad: transcripción en directo de conversaciones para personas con discapacidad auditiva, ejecutada íntegramente en el dispositivo por privacidad.
- Investigación lingüística de campo: recogida y transcripción de corpus en 25 idiomas europeos en zonas sin cobertura, con el modelo empaquetado en la app.
- Pipelines de voz en macOS: combinado con un LLM local, permite construir asistentes de voz que transcriben primero y razonan después, sin salir del dispositivo.

## Benchmarks y rendimiento

Palabras erróneas de 100 sobre 1.544 frases del conjunto de desarrollo de FLEURS (sin dígitos en el texto ni en las respuestas), decodificación greedy y sin indicar idioma:

| Modelo | ru | uk | es | en | de |
|---|---|---|---|---|---|
| Checkpoint NeMo | 3,1 | 4,9 | 2,5 | 4,3 | 3,9 |
| Estas piezas vía FluidAudio | 3,2 | 5,1 | 2,5 | 4,4 | 3,8 |

Además, sobre 300 frases de FLEURS a -60 dB de escala completa, el front end en 32 bits produce 3,9 palabras erróneas de 100 frente a 5,5 del front end en 16 bits; a volumen normal, 3,7.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 0,6 GB; el encoder int8 pesa 594 MB y el preprocesador 2 MB. En inferencia, la memoria residente es del orden del tamaño del modelo más los buffers de activación de una ventana de 15 s.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para el Neural Engine de Apple.
- Compatibilidad consumer: iPhone y Mac con iOS 17 / macOS 14 o superior y Neural Engine. No está pensado para GPU NVIDIA ni para CPU x86.
- Opciones de despliegue: Core ML nativo y FluidAudio 0.18.8 (Swift). No hay builds para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,05 s por ventana de 15 s en el Neural Engine; 1,7 s por ventana si Core ML lo expulsa a CPU (motivo por el que se fijó el grafo del encoder al de parakeet-ultra-coreml).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TranscribePsy2-0.6B Core ML (esta ficha) | 0,6 B | 15 s por ventana | 25 | Apache 2.0 (encoder CC BY 4.0) | Core ML |
| qvac/TranscribePsy2-0.6B | 0,6 B | 15 s por ventana | 25 | Apache 2.0 | no disponible |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6 B | 15 s por ventana | 25 | CC BY 4.0 | NeMo / safetensors |
| FluidInference/parakeet-ultra-coreml | 0,6 B | 15 s por ventana | 25 | CC BY 4.0 | Core ML |

La diferencia principal frente a Parakeet TDT 0.6B v3 es el formato (Core ML frente a NeMo) y el front end en fp32; frente a parakeet-ultra-coreml, el vocabulario ampliado en diez piezas y el remapeo interno. La precisión en FLEURS es prácticamente idéntica entre el checkpoint NeMo y estas piezas (diferencias de 0,1 a 0,2 palabras erróneas de 100).

## Limitaciones y advertencias

- Ventana fija de 15 s: los audios más largos deben segmentarse; no hay contexto más allá de una ventana.
- Solo para plataformas Apple con Neural Engine; no hay soporte para GPU NVIDIA, CPU x86 ni servidores Linux.
- El modo limpio opcional del modelo base no está incluido en esta conversión.
- El vocabulario difiere del de Parakeet v3 (8202 para silencio frente a 8192 en FluidAudio); usar herramientas que no apliquen el remapeo puede producir tokens incorrectos.
- Riesgo de alucinación en audio muy ruidoso o silencioso: aunque el front end en fp32 mejora el comportamiento a -60 dB, siguen apareciendo 3,9 palabras erróneas de 100 en esas condiciones.
- Licencia Apache 2.0 para los pesos, pero el grafo del encoder es CC BY 4.0 (FluidInference / Moondream): es necesario atribuir ambas fuentes en uso comercial.
- No se han publicado datos de sesgo por idioma ni de rendimiento fuera de los cinco idiomas evaluados (ru, uk, es, en, de).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Landgrafchik/transcribepsy2-0.6b-coreml
- Modelo base: https://huggingface.co/qvac/TranscribePsy2-0.6B
- Parakeet TDT 0.6B v3 (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- parakeet-ultra-coreml (FluidInference): https://huggingface.co/FluidInference/parakeet-ultra-coreml
- FluidAudio: https://github.com/FluidInference/FluidAudio
- Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
