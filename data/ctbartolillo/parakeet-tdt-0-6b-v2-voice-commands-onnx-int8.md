# Ctbartolillo/parakeet-tdt-0.6b-v2-voice-commands-onnx-int8

## Resumen

Parakeet TDT 0.6B v2 para comandos de voz es un ajuste fino del modelo de reconocimiento de voz NVIDIA Parakeet TDT 0.6B v2, publicado por el usuario Ctbartolillo en formato ONNX cuantizado a int8 y empaquetado para la librería sherpa-onnx. Su objetivo es la transcripción de comandos cortos de hogar inteligente, del estilo de "turn on the kitchen light" o "set a timer for ten minutes", ejecutándose íntegramente en CPU sin necesidad de GPU.

El modelo parte de la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, de aproximadamente 600 millones de parámetros, y se ha ajustado con solo 2.000 pasos sobre datos mayoritariamente sintéticos generados por TTS. El resultado es un artefacto de 691 MB de descarga que ocupa alrededor de 1 GB en memoria y que, según el autor, responde en 0,2 a 0,45 segundos por comando en dos núcleos de un Intel Core i5-12450H.

Su relevancia radica en el nicho concreto al que apunta: asistentes de voz domésticos autoalojados, como Home Assistant, donde no hay GPU y la latencia importa. El autor reporta una tasa de error de palabra del 2,65% sobre 217 grabaciones propias con detección de actividad de voz activada, frente al 9,42% de Deepgram nova-3 y el 10,79% del Parakeet original en las mismas pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), basada en nvidia/parakeet-tdt-0.6b-v2 |
| Parametros totales | No disponible (modelo base de 0,6B; el ajuste entrena aproximadamente 405M parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; entrada de 16 kHz mono) |
| Tipos de cuantizacion | int8 para el encoder (capas iniciales no cuantizadas, convoluciones depthwise y partes pequeñas en precisión completa); existe también una versión en precisión completa del mismo autor que no está publicada en este repo |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (empaquetado para sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA Parakeet TDT 0.6B v2, un modelo transducer que predice simultáneamente tokens de texto y duraciones de emisión. El ajuste congeló las 8 primeras capas del encoder y el decoder, entrenando el resto (aproximadamente 405 millones de parámetros) durante 2.000 pasos.

Los datos de entrenamiento, todos con licencias abiertas, se compusieron de 60.000 comandos de voz sintéticos generados con TTS (Kokoro-82M y Qwen3-TTS), 1.100 clips de voces reales del Smart Speaker Command Dataset de la Universidad de Rochester, LibriSpeech train-other-500 para preservar inglés general, y ruido de sala de OpenSLR-28 mezclado, además de voz de fondo de televisión al final de algunos clips. La mezcla fue 70% comandos sintéticos, 5% clips reales de Rochester y 25% LibriSpeech.

La cuantización se aplicó selectivamente: la mayor parte del encoder se comprimió a 8 bits, pero las primeras capas del encoder, las convoluciones depthwise y las dos partes pequeñas del modelo se mantuvieron en precisión completa por su sensibilidad a la compresión. Esto reduce la descarga a 691 MB y la memoria en ejecución a unos 1 GB, frente a los aproximadamente 2,8 GB de la versión en precisión completa.

## Capacidades

- Reconocimiento automático de voz en inglés sobre comandos cortos de hogar inteligente.
- Transcripción palabra a palabra con puntuación y mayúsculas ignoradas en la evaluación.
- Funcionamiento íntegro en CPU sin GPU, con audio de 16 kHz mono.
- Compatibilidad nativa con Home Assistant mediante el add-on de Whisper con `custom_model_type: sherpa`.
- Integración con la librería sherpa-onnx como ruta alternativa de despliegue.
- Soporte recomendado de recorte por VAD (voice activity detection) para eliminar silencios al inicio y al final de cada clip.
- No se han documentado capacidades de tool calling, agentes, visión, audio bidireccional ni modos de razonamiento.

## Casos de uso

- Control de domótica en Home Assistant: el modelo se carga como modelo personalizado en el add-on de Whisper y transcribe comandos como "turn off the living room lights" en menos de medio segundo en CPU, por lo que es adecuado para integraciones Wyoming en mini PCs sin GPU.
- Aplicaciones de asistente de voz autoalojado: al ejecutarse en sherpa-onnx con audio de 16 kHz mono, puede incrustarse en un servicio local que escucha un micrófono y despacha intents sin depender de servicios en la nube.
- Automatización de tareas temporizadas por voz: comandos del tipo "set a timer for ten minutes" se transcriben con alta exactitud en el conjunto de evaluación del autor, lo que permite mapear directamente la transcripción a temporizadores o recordatorios.
- Prototipado de interfaces de voz en dispositivos de bajo consumo: el artefacto de 691 MB y 1 GB de memoria en ejecución cabe en mini PCs y dispositivos embebidos con CPU de dos núcleos, como el Beelink con Intel Core i5-12450H citado por el autor.
- Evaluación comparativa de pipelines de ASR en hardware modesto: sirve como referencia para medir latencia y tasa de error de un modelo transducer cuantizado a int8 frente a alternativas en la nube o modelos de mayor tamaño.
- Filtrado y normalización de comandos antes de un NLU: al estar ajustado específicamente a frases de comando y tolerar ruido de sala y voz de fondo, reduce las inserciones y errores que el modelo base produce con silencios largos.
- Transcripción de clips cortos de voz en inglés en aplicaciones de accesibilidad o kioscos: el ajuste con LibriSpeech conserva inglés general suficiente para frases cortas, aunque degradado respecto al original.

## Benchmarks y rendimiento

Evaluación del autor sobre 217 grabaciones propias de comandos en un hogar privado (clip correcto solo si coincide toda la frase, ignorando puntuación y mayúsculas):

| Modelo | Clips totalmente correctos | Tasa de error de palabra |
|---|---:|---:|
| Deepgram nova-3 (servicio en la nube) | 82,9% | 9,42% |
| NVIDIA Parakeet v2 original (silencio recortado con script propio) | 78,8% | 10,79% |
| Este modelo, VAD clip desactivado | 90,8% | 3,60% |
| Este modelo, VAD clip activado | 91,7% | 2,65% |

Evaluación sobre el Smart Speaker Command Dataset (Universidad de Rochester, DiPassio et al., CC-BY-4.0), 587 clips de test de dos hablantes no vistos en entrenamiento, con wake word recortada previamente:

| Subconjunto | NVIDIA Parakeet v2 original | Este modelo |
|---|---:|---:|
| Todos los 587 clips | 90,8% | 95,4% |
| Los 144 clips con frases nuevas | 96,5% | 98,6% |

Evaluación de inglés general sobre 150 clips de LibriSpeech test-other: 5,03% de tasa de error de palabra en este modelo frente a 4,20% en el original.

Notas del autor: los resultados oscilan alrededor de un 1% entre ejecuciones y equipos; la cuantización se eligió en parte según estas mismas grabaciones, por lo que la puntuación puede estar algo favorecida. El original se evaluó en precisión completa sobre GPU y este modelo en int8 sobre CPU.

## Requisitos de hardware

- Memoria en ejecución: aproximadamente 1 GB para esta versión int8; aproximadamente 2,8 GB para la versión en precisión completa del mismo autor.
- Descarga: 691 MB (tamaño del repositorio informado: 0,7 GB).
- GPU: no requiere GPU; está diseñado para CPU. No se dispone de datos de rendimiento en GPU.
- CPU de referencia: 2 núcleos de Intel Core i5-12450H (mini PC Beelink), con 0,2 a 0,45 segundos por comando en las primeras pruebas en vivo del autor.
- Cabe en hardware de consumo: sí, en mini PCs y CPUs de consumo; no se informan requisitos de VRAM porque no se usa GPU.
- Despliegue: sherpa-onnx (biblioteca nativa) y el add-on de Whisper de Home Assistant con `custom_model_type: sherpa`, `stt_library: auto` y `vad_clip: true`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI (son modelos de texto, no de este tipo).
- Latencia y throughput: latencia de 0,2 a 0,45 s por comando en el hardware citado; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Licencia | Formato / librería | Rendimiento en comandos (datos del autor) |
|---|---|---|---|---|---|
| Este modelo (Parakeet TDT 0.6B v2 voice commands int8) | No disponible (base de 0,6B) | Inglés | CC-BY-4.0 | ONNX int8 / sherpa-onnx | 91,7% clips correctos con VAD; 2,65% WER; 95,4% en Smart Speaker Command Dataset |
| NVIDIA Parakeet TDT 0.6B v2 original | 0,6B | Inglés | CC-BY-4.0 | No disponible en la información | 78,8% clips correctos (silencio recortado); 10,79% WER; 90,8% en Smart Speaker Command Dataset |
| Deepgram nova-3 | No disponible (servicio en la nube) | Inglés | Servicio propietario | API en la nube | 82,9% clips correctos; 9,42% WER |
| Versión en precisión completa del mismo ajuste | No disponible | Inglés | CC-BY-4.0 | No disponible (no publicada aquí) | 91,7% clips correctos con VAD desactivado y 90,8% con VAD activado; unos 2,8 GB de memoria |

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas.
- Ajustado para comandos cortos, no para discurso largo o transcripción de reuniones.
- Degrada el inglés general respecto al original: 5,03% frente a 4,20% de WER en LibriSpeech test-other; para transcripción general conviene usar el modelo base.
- Las pruebas propias proceden mayoritariamente de un solo hogar, con sus voces, acentos y salas; la generalización a otros hablantes y entornos está menos validada, aunque hay una evaluación parcial con el Smart Speaker Command Dataset de dos hablantes no vistos.
- Riesgo de errores por silencios largos alrededor del comando si no se activa el recorte por VAD; el autor recomienda activar "VAD clip".
- La cuantización se seleccionó en parte evaluando sobre las mismas grabaciones de test, por lo que las cifras pueden estar algo sesgadas a favor del modelo.
- Los resultados varían alrededor de un 1% entre ejecuciones y equipos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; mantenimiento y soporte no garantizados.
- Licencia CC-BY-4.0: permite uso comercial con atribución a NVIDIA y al autor del ajuste, y obliga a mantener la misma licencia en obras derivadas.
- Los nombres de las opciones del add-on de Whisper corresponden a la versión 3.10.0; versiones anteriores pueden no tenerlas todas.
- Entrenado con ayuda de asistentes de programación con IA (Claude Code y Google Antigravity), según declara el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Ctbartolillo/parakeet-tdt-0.6b-v2-voice-commands-onnx-int8
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Smart Speaker Command Dataset (Universidad de Rochester, DiPassio et al., CC-BY-4.0): https://doi.org/10.60593/ur.d.26417548
