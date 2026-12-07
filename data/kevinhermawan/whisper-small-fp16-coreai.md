# kevinhermawan/whisper-small-fp16-CoreAI

## Resumen

Whisper small en formato Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) `openai/whisper-small` al formato nativo de Apple Core AI, pensada para inferencia totalmente en dispositivo (on-device) en el ecosistema Apple. El modelo original fue desarrollado por OpenAI y publicado en 2022 junto con el artículo "Robust Speech Recognition via Large-Scale Weak Supervision"; esta conversión la firma Kevin Hermawan y no está afiliada ni respaldada por Apple ni por OpenAI.

El objetivo de esta variante no es mejorar la precisión del modelo base, sino empaquetar el mismo modelo en artefactos (`.aimodel`) que puedan ejecutarse localmente con el runtime Core AI de Apple, evitando el envío de audio a servidores externos. Se trata de un transformer encoder-decoder de tipo seq2seq con unos 244 millones de parámetros (el tamaño "small" de la familia Whisper), convertido a float16 para el encoder y el decoder, mientras que el extractor de características log-mel se computa en float32.

La relevancia actual es doble: por un lado, permite transcripción multilingüe (más de 90 idiomas) en dispositivos Apple sin conexión; por otro, sirve como ejemplo reproducible de conversión de un modelo de Hugging Face a Core AI, con verificación de que los tokens greedy coinciden con los de `generate` de Transformers sobre el fichero de prueba `jfk.flac`. El repositorio ocupa aproximadamente 0,5 GB y se distribuye bajo licencia MIT heredada de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (Whisper), convertido a formato Core AI |
| Parametros totales | ~244 millones (whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio de entrada (ventana fija de Whisper); contexto textual no aplica |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de features (log-mel) |
| Idiomas soportados | más de 90 idiomas, entre ellos es, en, fr, de, it, pt, zh, ja, ko, ar, hi, ru y muchos de bajos recursos |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (Core AI), más `tokens.json`, `manifest.json` y `LICENSE` |

## Arquitectura y entrenamiento

El modelo base es Whisper small, un transformer encoder-decoder entrenado por OpenAI sobre aproximadamente 680 000 horas de audio débilmente supervisado y multilingüe, extraídas de internet. La entrada es audio mono a 16 kHz convertido a espectrogramas log-mel; el encoder procesa ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para detección de idioma, transcripción y traducción. Whisper no emplea RLHF; su entrenamiento es fundamentalmente supervisado a gran escala.

Esta conversión concreta descompone el modelo en tres artefactos: `features.aimodel` (audio de 30 s a 16 kHz entra, features log-mel en float16 salen, computando internamente en float32), `encoder.aimodel` (features log-mel entran, salen las claves y valores de cross-attention de cada capa del decoder) y `decoder.aimodel` (tokens entran, salen logits y las puntuaciones de cross-attention de las cabezas de alineamiento). El fichero `manifest.json` recoge la versión de formato y las constantes de decodificación (tokens especiales, idiomas y cabezas de alineamiento), y `tokens.json` contiene los bytes de cada token codificados en base64 e indexados por ID. La verificación de equivalencia se hizo comparando los tokens greedy con los de `generate` de Transformers sobre `jfk.flac`.

## Capacidades

- Reconocimiento automático del habla (transcripción) sobre audio de hasta 30 segundos por ventana, en más de 90 idiomas.
- Traducción de voz a texto en inglés (capacidad heredada de Whisper: transcripción o traducción al inglés).
- Detección automática de idioma mediante tokens especiales definidos en `manifest.json`.
- Alineamiento temporal palabra a palabra mediante las puntuaciones de cross-attention de las cabezas de alineamiento expuestas por el decoder.
- Inferencia totalmente en dispositivo con el runtime Core AI de Apple, sin llamadas de red.
- Ejecución con precisión float16 en encoder y decoder, con extracción de features en float32.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones en local: dividir el audio en ventanas de 30 s y encadenar el encoder y el decoder para generar actas sin enviar grabaciones a la nube, lo que resulta adecuado por la ventana fija de Whisper y su soporte multilingüe.
- Subtitulado de vídeo con marcas de tiempo: usar las puntuaciones de las cabezas de alineamiento para obtener timestamps por palabra o segmento y generar ficheros SRT en aplicaciones de edición en macOS o iOS.
- Dictado por voz en aplicaciones Apple: integrar `features.aimodel`, `encoder.aimodel` y `decoder.aimodel` en una app nativa para convertir voz en texto en tiempo real sin conexión.
- Notas de voz multilingües: transcribir grabaciones en español, inglés, francés o alemán con detección automática de idioma, útil para usuarios que alternan idiomas.
- Traducción de audio a inglés: usar el token de tarea de traducción para convertir discursos en otros idiomas a texto en inglés, por ejemplo para revisar contenido extranjero.
- Procesamiento por lotes en servidores Apple Silicon: ejecutar la conversión sobre grandes volúmenes de audio en hardware Apple con el runtime Core AI, aprovechando el tamaño reducido del repo (0,5 GB) y el formato float16.
- Prototipado de pipelines ASR on-device: servir como referencia para convertir otros modelos de Hugging Face a Core AI y validar equivalencia de tokens frente a Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, sobre el fichero de prueba `jfk.flac`, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers; no se aportan métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 0,5 GB; en float16 el modelo requiere del orden de 0,5 GB de memoria para pesos, más overhead del runtime y de las activaciones. Cifra exacta no disponible.
- GPU recomendadas: hardware Apple con soporte Core AI (chips de la familia M y A recientes). No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño, aunque el formato `.aimodel` está orientado al runtime Core AI de Apple y no a CUDA; para GPUs NVIDIA habría que usar el modelo original en PyTorch o una conversión a GGUF.
- Opciones de despliegue: runtime Core AI de Apple para estos artefactos; para el modelo base, Transformers, faster-whisper, whisper.cpp, vLLM (con soporte ASR) o llama.cpp en el caso de conversiones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small-fp16-CoreAI (esta ficha) | ~244 M | 30 s | >90 | MIT | `.aimodel` (Core AI) |
| openai/whisper-small | ~244 M | 30 s | >90 | MIT | PyTorch/safetensors |
| openai/whisper-base | ~74 M | 30 s | >90 | MIT | PyTorch/safetensors |
| openai/whisper-medium | ~769 M | 30 s | >90 | MIT | PyTorch/safetensors |

La comparación relevante es frente al modelo base: misma arquitectura, mismos parámetros y misma licencia, con la diferencia de formato (Core AI frente a PyTorch) y de precisión (float16). Frente a whisper-base y whisper-medium, esta variante se sitúa en el punto medio de la familia en tamaño y precisión potencial. No hay datos de rendimiento comparado disponibles.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todos los sesgos y errores de whisper-small, incluida la tendencia a alucinar texto en silencios o audio ruidoso.
- Ventana de audio fija de 30 segundos: audios más largos requieren segmentación y gestión manual del contexto entre ventanas.
- Riesgo de alucinación en idiomas de bajos recursos y en audio con acento marcado o ruido de fondo.
- El formato `.aimodel` está atado al runtime Core AI de Apple; no es portable a CUDA, ROCm ni a motores de inferencia estándar sin reconversión.
- No soporta tool calling ni razonamiento; no debe usarse como modelo de propósito general.
- Licencia MIT permite uso comercial, pero se mantiene el copyright de OpenAI (2022); el repositorio no está afiliado ni respaldado por Apple u OpenAI.
- Solo 2 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria muy limitados.
- No se documentan métricas de calidad (WER) ni latencia para esta conversión concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kevinhermawan/whisper-small-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio oficial de OpenAI Whisper (GitHub): https://github.com/openai/whisper
