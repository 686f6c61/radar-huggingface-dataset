# aoiandroid/whisper-az-large-v3-turbo-whisperkit-coreml-ios

## Resumen

`aoiandroid/whisper-az-large-v3-turbo-whisperkit-coreml-ios` es una conversión a Core ML de 6 bits con cuantización por paletas del modelo de reconocimiento automático del habla (ASR) `LocalDoc/azerbaijani-whisper-turbo`, un fine-tuning de Whisper large-v3-turbo para el idioma azerbaiyano. Está empaquetado con `argmaxinc/whisperkittools` para su ejecución en dispositivo (on-device) mediante WhisperKit en iOS y macOS sobre Apple Silicon, lo que permite transcripción de audio sin conexión y con baja latencia.

El modelo resuelve la transcripción de audio en azerbaiyano con una huella de aproximadamente 0,7 GB en el repositorio, apta para dispositivos con memoria unificada de Apple Silicon. Según la model card, alcanza un CER del 4,04 % y un WER del 12,83 % en el conjunto de test FLEURS `az_az` (40 clips) ejecutado en Apple M4 con `whisperkit-cli`, con una tasa de procesado en tiempo real (RTF) de 0,216, es decir, unas 4,6 veces más rápido que el tiempo real.

Su relevancia actual reside en que combina un fine-tuning de idioma con un formato desplegable nativo para el ecosistema Apple, algo poco común para el azerbaiyano y útil para aplicaciones móviles que requieren privacidad y funcionamiento offline. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper large-v3-turbo) convertida a Core ML |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la ventana de audio de Whisper es de 30 segundos por fragmento) |
| Tipos de cuantización | Core ML 6-bit palettized |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete WhisperKit para iOS/macOS) |

## Arquitectura y entrenamiento

El modelo deriva de `LocalDoc/azerbaijani-whisper-turbo` (commit `88bbcb59a5a37b4f73a394e431028691ab436b8a`), a su vez un fine-tuning de Whisper large-v3-turbo sobre audio en azerbaiyano. Whisper es un modelo encoder-decoder basado en Transformer con atención completa, entrenado originalmente por OpenAI para transcripción y traducción multilingüe; la variante large-v3-turbo reduce el número de capas del decoder para mejorar la velocidad de inferencia respecto a large-v3.

La versión publicada aquí no es el modelo original en PyTorch, sino su conversión a Core ML mediante `argmaxinc/whisperkittools` con cuantización de 6 bits por paletas, optimizada para Apple Neural Engine y GPU en Apple Silicon. No se dispone de información sobre hiperparámetros de entrenamiento del fine-tuning, composición de datos, número de tokens ni uso de técnicas de alineamiento como RLHF o DPO.

## Capacidades

- Transcripción de audio a texto en azerbaiyano (`automatic-speech-recognition`).
- Inferencia en dispositivo (on-device) sin conexión a internet mediante WhisperKit.
- Optimización para Apple Silicon (ANE/GPU) con cuantización de 6 bits.
- Procesado por fragmentos de audio de hasta 30 segundos por pasada, con encadenamiento para audios más largos.
- No dispone de soporte documentado de tool calling, agentes, visión ni traducción multilingüe.
- Marco de librería: `whisperkit`.

## Casos de uso

- Transcripción offline en aplicaciones iOS: integración del paquete Core ML en una app nativa para convertir notas de voz a texto sin conexión, con latencia de aproximadamente 4,6 veces en tiempo real en Apple M4.
- Aplicaciones de accesibilidad: dictado en azerbaiyano para usuarios con discapacidad motora, aprovechando el bajo CER (4,04 %) y el funcionamiento en dispositivo sin enviar audio a la nube.
- Procesamiento de reuniones y entrevistas local: transcripción por lotes de grabaciones mediante `whisperkit-cli` o integración en macOS, manteniendo la privacidad del contenido.
- Subtitulado de contenido audiovisual: generación de subtítulos en azerbaiyano con bajo WER (12,83 %) en FLEURS, adecuado para canales de vídeo en dispositivos Apple.
- Sistemas de búsqueda de voz en dispositivo: indexación local de audio transcrito en apps de notas o mensajería sin backend.
- Investigación lingüística en azerbaiyano: recogida y transcripción de corpus de habla con un modelo de código abierto y licencia permisiva.

## Benchmarks y rendimiento

Datos publicados en la model card sobre FLEURS `az_az` test (40 clips, `whisperkit-cli` en Apple M4):

| Métrica | Este modelo | Whisper large-v3-turbo stock |
|---|---|---|
| CER | 4,04 % (IC 95 %: 3,03 %–5,09 %) | 10,92 % |
| WER | 12,83 % | no disponible |
| Clips descartados | 0,0 % | no disponible |
| RTF | 0,216 (~4,6x tiempo real) | no disponible |

La comparación pareada con bootstrap al 95 % entre este modelo y el stock indica una diferencia de CER de [-9,79 %, -4,09 %] a favor del fine-tuning. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia dirigida a Apple Silicon: Apple Neural Engine y GPU en chips M1, M2, M3, M4, Apple A-series compatibles con Core ML.
- Repositorio de 0,7 GB en disco; el modelo 6-bit palettized cabe cómodamente en memoria unificada de dispositivos con 8 GB o más.
- No está diseñado para GPU NVIDIA (A100, H100, RTX 4090); para inferencia en CUDA habría que usar el modelo base `LocalDoc/azerbaijani-whisper-turbo` en PyTorch.
- Despliegue: WhisperKit (iOS/macOS), `whisperkit-cli` para macOS.
- Rendimiento medido: RTF 0,216 en Apple M4 (aproximadamente 4,6x más rápido que el tiempo real) con 0,0 % de clips descartados.
- Latencia y throughput no disponibles más allá del dato de RTF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Whisper az large-v3-turbo Core ML 6-bit) | no disponible | fragmentos de 30 s | CER 4,04 %, WER 12,83 % en FLEURS az_az | Apache-2.0 | Hugging Face, Core ML/WhisperKit |
| LocalDoc/azerbaijani-whisper-turbo | no disponible | fragmentos de 30 s | no disponible en la información facilitada | Apache-2.0 | Hugging Face, PyTorch |
| Whisper large-v3-turbo (stock OpenAI) | no disponible | fragmentos de 30 s | CER 10,92 % en la misma prueba | MIT | Hugging Face, PyTorch, Core ML |
| Whisper large-v3 (stock OpenAI) | no disponible | fragmentos de 30 s | no disponible en la información facilitada | MIT | Hugging Face, PyTorch |

## Limitaciones y advertencias

- Modelo de un solo idioma: solo reconoce azerbaiyano (`az`); no se documentan capacidades de traducción ni de otros idiomas.
- Riesgo de alucinación en audio con ruido o en silencios, como es habitual en modelos de la familia Whisper; el benchmark se midió sobre 40 clips de FLEURS, muestra reducida.
- Evaluación limitada a un único conjunto de 40 clips, sin resultados detallados de latencia, memoria ni desglose por diarización o dominio.
- Formato ligado a Core ML y WhisperKit; no se proporcionan pesos en safetensors ni GGUF para uso en llama.cpp, vLLM o TGI.
- Licencia Apache-2.0 permite uso comercial sin restricciones relevantes; no obstante, no se han documentado términos específicos del dataset de entrenamiento.
- Descargas y likes actuales en Hugging Face próximos a cero (0 descargas, 0 likes en la información facilitada), lo que implica comunidad limitada y soporte no contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aoiandroid/whisper-az-large-v3-turbo-whisperkit-coreml-ios
- Modelo base: https://huggingface.co/LocalDoc/azerbaijani-whisper-turbo
- Herramienta de conversión: https://github.com/argmaxinc/whisperkittools
- WhisperKit (librería): https://github.com/argmaxinc/WhisperKit
