# ArifiLabs/VoxLock-GGUF

## Resumen

VoxLock-GGUF es la conversión a formato GGUF del modelo VoxLock (target-speaker extraction), desarrollado originalmente por arbazsiddiqui y empaquetado por ArifiLabs para su motor de inferencia nativo en C++20, llama-voice.cpp. El modelo resuelve un problema concreto de procesado de audio: aislar la voz de un hablante concreto (previamente enrolado mediante una huella de voz de 30 ms) cuando hay solapamiento de voces o ruido de fondo como una televisión o un pódcast junto al micrófono. Los denoisers convencionales conservan todas las voces; VoxLock extrae estrictamente la del hablante objetivo.

La arquitectura subyacente es TSE_BSRNN_SPK (target-speaker extraction basada en BSRNN, band-split recurrent neural network), orientada a audio-to-audio y no a generación de texto. El paquete GGUF incluye dos cuantizaciones: q8_0 (27,0 MiB) y f16 (46,9 MiB), con un total de 23.482.650 parámetros según los metadatos del Hub. Su relevancia práctica radica en que funciona íntegramente en CPU con instrucciones AVX-512/AVX2/NEON, sin consumo de VRAM (0 MiB), procesando chunks causales de 24 ms a velocidades de 3,5x a 4,13x tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TSE_BSRNN_SPK (band-split recurrent neural network para extracción de hablante objetivo) |
| Parametros totales | 23.482.650 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa chunks causales de 24 ms; el enrolamiento usa 30 ms) |
| Tipos de cuantizacion | q8_0 (27,0 MiB) y f16 (46,9 MiB) |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (formato nativo de llama-voice.cpp, con empaquetado Pack16) |

## Arquitectura y entrenamiento

El modelo base es `arbazsiddiqui/voxlock`, identificado en la model card como `TSE_BSRNN_SPK`. Se trata de una red neuronal recurrente con división en bandas (BSRNN) diseñada específicamente para target-speaker extraction: dado un audio mezcla y una referencia de voz del hablante objetivo (enrolamiento de 30 ms), la red estima la máscara o señal correspondiente a ese hablante en chunks causales de 24 ms. La conversión a GGUF realizada por ArifiLabs aplica un empaquetado Pack16 optimizado para AVX-512, AVX2 y NEON, con paridad numérica verificada frente al modelo ONNX original (correlación r = 0,999993 para q8_0 y r = 0,999998 para f16).

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o horas de audio utilizadas, ni sobre si se aplicaron técnicas de ajuste fino como RLHF o DPO. Tampoco se documentan innovaciones adicionales más allá del empaquetado Pack16 y la inferencia causal por chunks.

## Capacidades

- Extracción de hablante objetivo (target-speaker extraction) a partir de una huella de voz enrolada en 30 ms.
- Separación de voces solapadas en grabaciones con múltiples hablantes simultáneos.
- Mejora de audio (audio enhancement) eliminando voces no objetivo y ruido de fondo tipo televisión o pódcast.
- Procesamiento causal en chunks de 24 ms, apto para streaming en tiempo real.
- Enrolamiento rápido de hablante (30 ms de audio de referencia).
- Inferencia pura en CPU (AVX-512/AVX2/NEON) con 0 MiB de VRAM.
- Integración con llama-voice.cpp v0.7.0+, incluyendo perfiles como smart-home con activación automática de VoxLock.
- No es un modelo de generación de texto: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Asistentes de voz en el hogar (smart-home): el modelo permite aislar al propietario de la casa cuando hay varias personas hablando o la televisión encendida, usando el perfil `smart-home` de llama-voice-server con activación automática y 0 ms de sobrecarga cuando solo habla una persona.
- Transcripción de reuniones con solapamiento: en grabaciones donde varios participantes hablan a la vez, VoxLock aísla la voz de un participante concreto antes de pasarla a un sistema ASR, reduciendo errores de transcripción (la model card reporta 0,00% Cohere WER en solapamiento a 0 dB).
- Limpieza de pódcasts y entrevistas: si se dispone de una muestra de 30 ms del locutor principal, el modelo elimina voces de fondo y ruido ambiental del audio grabado antes de la edición final.
- Videollamadas y grabación de voz en entornos ruidosos: aislamiento del hablante en tiempo real en equipos sin GPU, aprovechando la inferencia en CPU a 3,63x-4,13x tiempo real.
- Sistemas de identificación y verificación de hablante en pipelines de audio: como etapa previa de separación antes de un modelo de reconocimiento de locutor, mejorando la relación señal-ruido (la model card reporta +9,3 a +10,8 dB SI-SDR en solapamiento).
- Dispositivos embebidos y edge computing: con 27 MiB en q8_0 y 0 MiB de VRAM, es viable en Raspberry Pi, mini-PCs o portátiles sin GPU para aplicaciones de captura de voz en campo.
- Preprocesado para pipelines ASR en producción: integrado como etapa de separación antes de un modelo de reconocimiento de voz, especialmente en escenarios con múltiples hablantes donde el ASR convencional falla.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor (mediciones en un SER7, CPU pura con AVX-512, 0 MiB de VRAM):

| Metrica | voxlock-q8_0.gguf | voxlock-f16.gguf |
|---|---|---|
| Tamano | 27,0 MiB | 46,9 MiB |
| Velocidad en tiempo real (CPU) | 3,63x a 4,13x RT (6,6 ms por chunk de 24 ms) | 3,5x RT |
| Paridad con referencia ONNX | r = 0,999993 | r = 0,999998 |
| Calidad en solapamiento (SI-SDR) | +9,3 a +10,8 dB | No disponible |
| WER Cohere en solapamiento a 0 dB | 0,00% | No disponible |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (inferencia pura en CPU).
- GPU recomendadas: no requiere GPU; funciona en CPU con AVX-512, AVX2 o NEON.
- Cabe en cualquier equipo consumer: portátiles, mini-PCs, Raspberry Pi y dispositivos embebidos, dado que el modelo q8_0 ocupa 27,0 MiB.
- Opciones de despliegue: llama-voice.cpp v0.7.0+ (llama-voice-cli y llama-voice-server), con descarga integrada mediante `llama-voice-cli --download voxlock`.
- Latencia y throughput: 6,6 ms por chunk de 24 ms en CPU AVX-512 (3,63x-4,13x tiempo real); 3,5x tiempo real en f16.
- Perfil de servidor: `smart-home` con `--wake-voxlock auto --aux-cpu`, con 0 ms de sobrecarga cuando solo habla un hablante.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de separación de fuentes y extracción de hablante objetivo (como SepFormer, ConvTasNet o SpeakerBeam) no aparecen referenciados en la model card, por lo que no se puede establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- Modelo de audio especializado: no es un LLM y no sirve para generación de texto, código ni razonamiento.
- Requiere enrolamiento previo del hablante (30 ms de audio de referencia); sin esa referencia no puede aislar a la persona objetivo.
- Procesamiento causal por chunks de 24 ms: puede introducir artefactos en transiciones bruscas o en cambios rápidos de hablante.
- Los benchmarks reportados (SI-SDR, WER) provienen únicamente del autor y de un único equipo (SER7); no hay validación independiente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el estado de la licencia del modelo base `arbazsiddiqui/voxlock`.
- Dependencia de llama-voice.cpp v0.7.0+ para la inferencia; no es compatible con llama.cpp estándar ni con otros runtimes GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la madurez y el soporte de la comunidad son limitados.
- No se documentan sesgos, idiomas soportados ni comportamiento en condiciones acústicas extremas (reverberación, ruido no estacionario).

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/VoxLock-GGUF
- Modelo base (GitHub): https://github.com/arbazsiddiqui/voxlock
- Motor de inferencia (GitHub): https://github.com/ArifiLabs/llama-voice.cpp
- Colección completa: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
