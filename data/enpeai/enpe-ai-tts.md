# Enpeai/enpe-ai-tts

## Resumen

Enpe AI TTS es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por Enpe AI, publicado como versión pública v1.0 bajo licencia Apache-2.0. Se trata de un modelo entrenado desde cero con 26,3 millones de parámetros que combina Flow-Matching (OT-CFM), un decoder DiT con AdaLN, un encoder Conformer y un vocoder Vocos. Su rasgo más diferencial es su ligereza extrema: los pesos ONNX ocupan entre 84 MB (INT8) y 153 MB (FP32), lo que permite ejecutarlo íntegramente en el navegador mediante ONNX Runtime Web, incluso sin conexión.

El modelo incorpora nueve voces turcas integradas (cinco masculinas y cuatro femeninas) y está diseñado para ser 100 % utilizable comercialmente, sin dependencias GPL. Frente a alternativas como Piper (GPL-3.0 por `espeak-ng`) o MMS-TTS de Meta (CC BY-NC, no comercial), Enpe AI TTS ofrece una combinación poco habitual de licencia permisiva, tamaño reducido y despliegue en cliente.

Su relevancia actual radica en que demuestra que un TTS multihablante de calidad aceptable (UTMOS22 de 3,72 en la variante Studio) puede ejecutarse en hardware modesto y en el propio navegador, lo que abre la puerta a aplicaciones de accesibilidad, lectura de contenido y asistentes locales sin depender de APIs en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow-Matching (OT-CFM) + AdaLN-DiT + Conformer + vocoder Vocos |
| Parámetros totales | 26,3 M (modelo acústico `TurkishFlowTTS26M`: 26,32 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (Studio, 153 MB) e INT8 (Turbo6, 84 MB) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32 e INT8) y checkpoints PyTorch `.pt` |
| Voces integradas | 9 (5 masculinas, 4 femeninas) |
| Frecuencia de muestreo | 24 kHz (vocoder `charactr/vocos-mel-24khz`) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo acústico, denominado `TurkishFlowTTS26M`, se compone de un encoder Conformer de 6 capas con dimensión 256, un predictor de duración desacoplado (detached duration predictor) y un decoder AdaLN-DiT de 7 capas con dimensión 384 y `head_dim` de 64, con soporte nativo de FlashAttention-2. El entrenamiento sigue un esquema de Flow-Matching con Optimal Transport Conditional Flow Matching (OT-CFM). La variante Turbo se obtiene mediante destilación reflow con muestreo Sway (`s = -0.7`) en 6 pasos y CFG destilado de 2,0 a 1,0, lo que reduce drásticamente el coste de inferencia.

El vocoder empleado es `charactr/vocos-mel-24khz` (licencia MIT), con `n_mels=100`, `n_fft=1024` y `hop_length=256` a 24 kHz. El procesamiento de texto utiliza `normalizer-tr` (Apache-2.0) junto con un diccionario de circunflejos turcos. Los datos de entrenamiento provienen de los corpus `cloud0day3/antalia-voice-corpus` y `alperiox/alania-tr-250h-24k`; la model card no detalla el número exacto de horas ni la composición completa del dataset. No se menciona el uso de RLHF ni DPO, dado que es un modelo TTS y no de lenguaje.

## Capacidades

- Síntesis de voz en turco a 24 kHz con calidad de estudio (variante FP32) o ultrarrápida (variante INT8 Turbo6).
- Nueve voces integradas seleccionables por identificador (5 masculinas, 4 femeninas).
- Ejecución offline en navegador mediante ONNX Runtime Web y Vocos ISTFT en JavaScript puro.
- Inferencia en CPU sin GPU: RTF de 0,358 (Studio) y 0,082 (Turbo6) con 4 hilos.
- Procesamiento de texto turco con normalización y manejo de circunflejos.
- Sin dependencias GPL, apto para integración en productos comerciales.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura por voz de artículos y contenido web en turco: el modelo puede ejecutarse en el propio navegador del usuario mediante ONNX Runtime Web, eliminando la latencia de red y los costes de servidor, y funcionando incluso sin conexión.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o extensiones de navegador que conviertan texto turco en audio local, sin enviar datos a servicios externos.
- Asistentes de voz locales en dispositivos de bajos recursos: con 84 MB en INT8, cabe en Raspberry Pi o dispositivos embebidos para dar respuestas habladas en turco sin conexión.
- Aplicaciones educativas de aprendizaje de idiomas: las nueve voces permiten generar ejercicios de escucha con distintos timbres y géneros, todo offline.
- Generación de audiolibros y pódcasts automatizados: la variante Studio (FP32) ofrece mayor calidad (UTMOS22 3,72) para contenido pregrabado, con voces múltiples para narración.
- Sistemas de anuncios o notificaciones en comercio electrónico y transporte: la variante Turbo6 (RTF 0,082 en CPU) permite generar avisos hablados en tiempo real en servidores modestos o en el cliente.
- Prototipado rápido de interfaces de voz: al no requerir GPU ni dependencias GPL, se integra fácilmente en demos web y pruebas de concepto comerciales.

## Benchmarks y rendimiento

Evaluación oficial en `freyavoice/freya-tr-eval` (495 frases turcas), con UTMOS22 (`tarepan/SpeechMOS:v1.2.0`) y Whisper large-v3 a 16 kHz para WER/CER, sobre CPU ONNX con 4 hilos:

| Variante | Voz | Tamaño | UTMOS22 ↑ | WER ↓ | CER ↓ | Frases limpias ↑ | RTF CPU |
|---|---|---|---|---|---|---|---|
| Studio (16 pasos FP32) | Femenina 1 (`id=1234`) | 153 MB | 3,7189 | 2,89 % | 0,62 % | 81,62 % | 0,358 (2,79×) |
| Turbo6 (6 pasos Sway INT8) | Masculina 4 (`id=435`) | 84 MB | 3,5842 | 3,02 % | 0,70 % | 81,62 % | 0,082 (12,19×) |

Comparativa global en Freya-TR-Eval (según la model card):

| Modelo | Parámetros / Tamaño | Voces | UTMOS22 ↑ | WER ↓ | Navegador offline | Licencia |
|---|---|---|---|---|---|---|
| Yazgı-TTS-1 (`male-01`) | 81 M (613 MB) | 8 | 4,01 | 0,90 % | No (PyTorch) | Apache-2.0 |
| Trendyol-TTS | 2,38 B | Múltiples | 3,82 | 1,16 % | No (GPU pesada) | Abierta (investigación) |
| MMS-TTS (Meta) | 36,3 M | 1 | 3,79 | 6,38 % | Sí | CC BY-NC |
| Enpe AI TTS Studio | 26,3 M (153 MB) | 9 | 3,7189 | 2,89 % | Sí | Apache-2.0 |
| Piper (turco) | ~16 M | 1 por fichero | 3,71 | 3,41 % | Sí (WASM) | GPL-3.0 |
| Alania-2 | 488 M | 11 | 3,66–3,67 | 1,15–1,51 % | No (API) | API cerrada |
| Enpe AI TTS Turbo6 | 26,3 M (84 MB INT8) | 9 | 3,5842 | 3,02 % | Sí | Apache-2.0 |
| Anka TTS | 336 M | 1 | 3,52 | 1,42 % | No | Abierta |
| Chatterbox Multilingual | 801 M | Múltiples | 3,51 | 1,91 % | Pesado | Abierta |
| EMA Lightning | 8,6 M | 1 | 3,30 | 1,04 % | Sí (ONNX) | Apache-2.0 |
| Antalia-2 Mini | 7,6 M | 1 | 3,18 | 1,09 % | Sí (ONNX) | Apache-2.0 |
| XTTS-v2 | ~470 M | Múltiples | ~2,97 | 3,67 % | No | CPML (no comercial) |
| Okur v1.0 | 9,8 M | 1 | 2,93 | 1,81 % | Sí (WASM) | Apache-2.0 / CC BY 4.0 |

Nota metodológica de la model card: las puntuaciones de sistemas externos se citan de sus respectivas evaluaciones publicadas en Freya-TR-Eval; algunas usan faster-whisper a 8 kHz para el WER, mientras que Enpe AI TTS se evaluó a 16 kHz con Whisper large-v3.

## Requisitos de hardware

- Inferencia en CPU: es el modo principal; la variante Turbo6 alcanza RTF 0,082 (12,19× tiempo real) con 4 hilos de CPU, y Studio RTF 0,358 (2,79×).
- VRAM estimada: no disponible; el modelo está pensado para CPU y navegador, sin requisitos de GPU publicados.
- GPU recomendadas: no disponibles; cualquier GPU compatible con ONNX Runtime puede acelerar la inferencia, pero no se documentan cifras.
- Cabe en GPU de consumo: sí, con 84–153 MB de pesos, cualquier GPU moderna (RTX 3060 o superior) lo ejecuta sobradamente, aunque no se publican latencias.
- Despliegue: ONNX Runtime Web (navegador), ONNX Runtime en servidor/escritorio, checkpoints PyTorch `.pt` para integración en pipelines propios. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: RTF 0,082 (Turbo6) y 0,358 (Studio) en CPU ONNX con 4 hilos; sin datos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Voces | UTMOS22 | WER | Licencia | Ejecución |
|---|---|---|---|---|---|---|
| Enpe AI TTS Studio | 26,3 M | 9 | 3,72 | 2,89 % | Apache-2.0 | Navegador/CPU |
| Piper (turco) | ~16 M | 1 por fichero | 3,71 | 3,41 % | GPL-3.0 | WASM |
| MMS-TTS (Meta) | 36,3 M | 1 | 3,79 | 6,38 % | CC BY-NC | Navegador |
| EMA Lightning | 8,6 M | 1 | 3,30 | 1,04 % | Apache-2.0 | ONNX |
| Yazgı-TTS-1 | 81 M | 8 | 4,01 | 0,90 % | Apache-2.0 | PyTorch |

Enpe AI TTS se sitúa en un punto intermedio: supera a Piper y MMS-TTS en WER y número de voces, y ofrece licencia comercial permisiva frente a MMS-TTS (no comercial) y Piper (GPL-3.0). Yazgı-TTS-1 obtiene mejores métricas de calidad pero requiere PyTorch y no se ejecuta en navegador.

## Limitaciones y advertencias

- Solo soporta turco; no hay capacidades multilingües.
- El modelo es TTS puro: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o nombres propios; la model card no documenta tasas específicas.
- Sesgos de voz: las nueve voces provienen de corpus concretos (`antalia-voice-corpus` y `alania-tr-250h-24k`); no se documenta diversidad dialectal ni de edad.
- Las métricas comparativas de terceros en la model card pueden no ser directamente comparables por diferencias metodológicas (faster-whisper a 8 kHz frente a Whisper large-v3 a 16 kHz).
- Licencia Apache-2.0 permite uso comercial, pero el vocoder `charactr/vocos-mel-24khz` es MIT y `normalizer-tr` Apache-2.0; conviene verificar el cumplimiento de atribuciones.
- El repositorio tiene 0 descargas y fue creado en noviembre de 2026; es un lanzamiento muy reciente sin validación independiente de la comunidad.
- No se documentan límites de longitud de texto de entrada ni comportamiento con textos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enpeai/enpe-ai-tts
- Demo en vivo (Space): https://huggingface.co/spaces/Enpeai/enpe-ai-tts-demo
- Dataset `cloud0day3/antalia-voice-corpus`: https://huggingface.co/datasets/cloud0day3/antalia-voice-corpus
- Dataset `alperiox/alania-tr-250h-24k`: https://huggingface.co/datasets/alperiox/alania-tr-250h-24k
- Dataset de evaluación `freyavoice/freya-tr-eval`: https://huggingface.co/datasets/freyavoice/freya-tr-eval
- Vocoder `charactr/vocos-mel-24khz`: https://huggingface.co/charactr/vocos-mel-24khz
- Métrica `tarepan/SpeechMOS:v1.2.0`: https://huggingface.co/tarepan/SpeechMOS
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
