# kevinhermawan/whisper-small.en-CoreAI

## Resumen

Whisper small.en para Core AI es una conversión del modelo de reconocimiento automático de voz Whisper small.en de OpenAI al formato Core AI de Apple, pensada para inferencia en dispositivo (on-device). El autor de la conversión es Kevin Hermawan, que publica el modelo en Hugging Face con licencia MIT heredada del original. El modelo base es openai/whisper-small.en, un transformer encoder-decoder de aproximadamente 244 millones de parámetros entrenado por OpenAI con supervisión débil a gran escala y publicado en 2022.

El problema que resuelve es la ejecución de reconocimiento de voz en inglés directamente en hardware Apple sin depender de un servidor: la conversión divide el modelo en tres artefactos (`features.aimodel`, `encoder.aimodel` y `decoder.aimodel`) que operan con precisión float16 (el extractor de características calcula en float32) y procesan ventanas de 30 segundos de audio mono a 16 kHz. El repositorio ocupa 0,5 GB y solo soporta inglés.

Es relevante para desarrolladores que quieran integrar transcripción local en aplicaciones Apple con el stack Core AI, ya que evita la latencia de red y la exposición de audio a terceros. No es un modelo nuevo: es una reempaquetación del checkpoint original de OpenAI, y su valor está en el formato y en la fidelidad de la conversión (según el autor, los tokens greedy coinciden con `generate` de Transformers en la grabación de prueba `jfk.flac`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a formato Core AI |
| Parametros totales | no disponible (el modelo base whisper-small.en ronda los 244 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s a 16 kHz mono (entrada fija del extractor de caracteristicas) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el calculo del extractor de caracteristicas |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (Core AI) para features, encoder y decoder; `tokens.json` y `manifest.json` como metadatos |

## Arquitectura y entrenamiento

El modelo base es Whisper, un transformer encoder-decoder con atención completa que recibe representaciones log-mel del audio y genera tokens de texto de forma autorregresiva. La conversión a Core AI separa el pipeline en tres piezas: un extractor que transforma 30 s de audio mono a 16 kHz en características log-mel (calcula en float32 y emite float16), un encoder que produce las claves y valores de atención cruzada de cada capa del decoder, y un decoder que recibe tokens y devuelve logits junto con las puntuaciones de atención cruzada de las cabezas de alineación. El repositorio incluye `manifest.json` con las constantes de decodificación (tokens especiales, idiomas y cabezas de alineación) y `tokens.json` con los bytes de cada token codificados en base64.

No se aportan en la información proporcionada detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original de OpenAI descrito en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356), que el autor cita pero no reproduce. La innovación técnica de esta ficha es la conversión: encoder y decoder en float16 con verificación de equivalencia frente a Transformers en una grabación de prueba.

## Capacidades

- Reconocimiento automático de voz en inglés sobre ventanas de 30 segundos de audio mono a 16 kHz.
- Transcripción con marcas de tiempo mediante las cabezas de alineación, cuyas puntuaciones de atención cruzada expone el decoder.
- Inferencia en dispositivo sin conexión de red, al estar empaquetado en formato Core AI.
- Ejecución con precisión float16 en encoder y decoder, con extractor de características en float32.
- Salida de logits y tokens compatible con decodificación greedy verificada frente a Transformers en `jfk.flac`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de transcripción.
- No soporta visión, audio generativo ni modo thinking.
- Capacidad multilingüe limitada al inglés (variante `.en`).

## Casos de uso

- Transcripción local en aplicaciones macOS/iOS: se integra el pipeline Core AI en la app y se transcriben notas de voz o reuniones sin enviar el audio a un servidor, lo que reduce latencia y cumple requisitos de privacidad.
- Subtitulado de vídeo en inglés: se procesan fragmentos de 30 s y se usan las cabezas de alineación para generar marcas de tiempo por palabra o segmento.
- Dictado por voz en editores de texto: la ventana fija de 30 s y la inferencia en dispositivo permiten dictado incremental con respuesta inmediata en hardware Apple.
- Indexación y búsqueda de archivos de audio: se transcriben lotes de grabaciones en inglés para construir un índice de texto consultable, aprovechando el tamaño reducido del repositorio (0,5 GB).
- Accesibilidad: generación de subtítulos en tiempo real para contenido en inglés en dispositivos Apple, sin dependencia de conectividad.
- Análisis de llamadas de atención al cliente: transcripción por lotes de grabaciones en inglés para extraer texto que alimente análisis posteriores, con el audio permaneciendo en el dispositivo.
- Prototipado de asistentes de voz: el decoder expone logits y puntuaciones de alineación, lo que facilita experimentar con decodificación y segmentación antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, en la grabación de prueba `jfk.flac` de OpenAI, los tokens greedy del modelo convertido coinciden con `generate` de Transformers; no se aportan métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 0,5 GB y los pesos van en float16, por lo que la huella en memoria es del orden de cientos de megabytes, aunque no se confirma una cifra exacta.
- GPU recomendadas: el formato Core AI está orientado a hardware Apple (chips de la serie M y A); no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: sí, por el tamaño del repositorio y el enfoque on-device, aunque no se especifican modelos concretos de dispositivo.
- Opciones de despliegue: runtime Core AI de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato `.aimodel`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-small.en-CoreAI | no disponible (base ~244 M, no confirmado) | 30 s de audio a 16 kHz | en | MIT | `.aimodel` (Core AI) |
| openai/whisper-small.en | ~244 M (dato del modelo base, no confirmado en la informacion) | 30 s de audio a 16 kHz | en | MIT | safetensors / PyTorch |
| openai/whisper-small | ~244 M (dato del modelo base, no confirmado en la informacion) | 30 s de audio a 16 kHz | multilingue | MIT | safetensors / PyTorch |

La comparación se limita al modelo base y su variante multilingüe, ya que no se han proporcionado datos de benchmarks ni de otros modelos comparables. La diferencia principal frente a openai/whisper-small.en es el formato de pesos y el objetivo de despliegue on-device en Apple; frente a whisper-small, la restricción al inglés.

## Limitaciones y advertencias

- Solo reconoce inglés; no es adecuado para audio en otros idiomas.
- Ventana de entrada fija de 30 s: audios más largos requieren segmentación externa.
- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada, comportamiento heredado del modelo base Whisper.
- Sesgos demográficos y acústicos del dataset de entrenamiento original de OpenAI, no documentados en la información proporcionada.
- La licencia MIT permite uso comercial, pero el aviso de copyright corresponde a OpenAI y el autor declara no estar afiliado a Apple ni a OpenAI.
- Dependencia del runtime Core AI de Apple; no es portable a otros stacks de inferencia sin reconversión.
- Sin datos publicados de WER, latencia ni throughput: la validación en producción requiere medición propia.
- El repositorio tiene muy poca tracción (11 descargas, 0 likes), lo que reduce la evidencia comunitaria sobre su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-small.en-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-small.en
- Paper de Whisper: https://arxiv.org/abs/2212.04356
