# litert-community/LFM2.5-Audio-1.5B

## Resumen

LFM2.5-Audio-1.5B es un modelo multimodal de audio y lenguaje desarrollado originalmente por Liquid AI, que combina un backbone de texto híbrido con un encoder de audio y un decodificador TTS en una única pila de inferencia. Esta ficha concreta corresponde a la versión empaquetada por la comunidad litert-community para el runtime LiteRT-LM de Google, con artefactos precompilados en formato `.litertlm` y subgrafos `.tflite` optimizados para ejecución en dispositivos de borde (móviles, NPUs y TPUs integradas).

El modelo resuelve el problema de la conversación de voz a voz (speech-to-speech) y la síntesis de voz en local, sin depender de la nube. Su arquitectura integra un transformer de texto de 16 capas (1.200 millones de parámetros, con convoluciones cortas con compuerta y atención GQA global), un encoder NeMo FastConformer de 17 capas que procesa PCM a 16 kHz, y un decodificador TTS RQ-Transformer de 6 capas con vocoder ISTFT a 24 kHz. Todo ello cabe en un paquete de entre 1,45 GB y 2,57 GB según el backend.

La relevancia de esta versión radica en su offload completo a NPU: cada subgrafo dirigido a NPU compila en una sola partición `DISPATCH_OP` sin operaciones de fallback a CPU, verificado en Qualcomm Snapdragon SM8850 (Hexagon HTP v81), Google Tensor G6 TPU y CPU Samsung Exynos 2600. Esto permite inferencia de audio de baja latencia en hardware móvil de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal audio-lenguaje: backbone de texto híbrido LFM2.5-1.2B (16 capas: 10 convoluciones cortas con compuerta + 6 capas GQA globales), encoder NeMo FastConformer (17 capas) + adaptador MLP fp16, decodificador TTS RQ-Transformer Depthformer (6 capas, 8 codebooks) + vocoder ISTFT 24 kHz |
| Parámetros totales | No disponible de forma agregada; el backbone de texto es de 1.200 millones y el modelo se comercializa como 1.5B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de caché KV; ventana de audio de 20,48 s por procesamiento del encoder |
| Tipos de cuantización | int8 (pesos externalizados `dynamic_wi8_afp32`), fp16 y bfloat16 según backend |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM) y `.tflite` (LiteRT) |

## Arquitectura y entrenamiento

El modelo combina tres componentes en una pila única. El backbone de texto es un transformer híbrido de 16 capas con dimensión oculta 2048 y vocabulario de 65.536 tokens: 10 capas usan convoluciones cortas con compuerta y 6 capas usan atención global con GQA (grouped-query attention). El encoder de audio es un NeMo FastConformer de 17 capas que convierte PCM a 16 kHz en 256 tokens de audio por ventana de 20,48 s, con pre-énfasis 2D, matmul de validez triangular superior estática y log-mel de doble ganancia. Un adaptador MLP en fp16 conecta el encoder con el backbone de texto.

La parte de síntesis de voz consta de un decodificador RQ-Transformer Depthformer de 6 capas con 8 codebooks que opera en 8 pasos (`step_idx` de 0 a 7) y genera logits de codebook de forma `[1, 1, 2049]`, seguido de un vocoder neuronal ISTFT a 24 kHz que transforma códigos RVQ `[1, 8, 64]` en una forma de onda PCM `[1, 122880]` mediante overlap-add de medio salto en 8 vías, sin operaciones `TRANSPOSE_CONV`.

La innovación técnica principal de este empaquetado es el offload completo a NPU: cada subgrafo dirigido a NPU compila en una sola partición `DISPATCH_OP` con cero operaciones de fallback a CPU, tanto en Qualcomm SM8850 HTP v81 como en Google Tensor G6 TPU. Para garantizar la fidelidad numérica en int8, todos los productos escalares prescala se acotan a un máximo de 65.504 (máximo de fp16) mediante reescalados de pesos y activaciones en potencias de dos exactas, se emplean `PlainRMSNorm` y `PlainLayerNorm`, y se aplican suelos de log-mel de doble ganancia de al menos 2^-14 (6,103515625e-5) para evitar `NaN` por flush-to-zero de fp16 en Hexagon HTP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Conversión de voz a voz (speech-to-speech) en inglés, con entrada PCM a 16 kHz y salida de audio a 24 kHz.
- Reconocimiento y comprensión de audio mediante el encoder FastConformer.
- Generación de voz (TTS) con vocoder neuronal integrado.
- Procesamiento multimodal audio-lenguaje en una sola pila de inferencia.
- Ejecución en dispositivo (on-device) con offload a NPU y TPU.
- Soporte de cuantización int8 con fidelidad numérica verificada en silicio.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Asistentes de voz en móvil sin conexión: el paquete `.litertlm` para Qualcomm SM8850 o Tensor G6 permite conversación de voz a voz local con offload completo a NPU, eliminando la latencia de red y la dependencia de la nube.
- Lectura de textos en voz alta en aplicaciones de accesibilidad: el decodificador TTS y el vocoder ISTFT a 24 kHz generan audio de forma local en el dispositivo, adecuado para lectores de pantalla y aplicaciones para personas con discapacidad visual.
- Transcripción y respuesta hablada en asistentes de conducción: la ventana de audio de 20,48 s y el procesamiento en NPU permiten interacciones de voz manos libres con baja latencia en el vehículo.
- Traducción y doblaje de voz en tiempo real en inglés: el pipeline audio-a-audio puede recibir voz y devolver voz sintetizada, útil en aplicaciones de comunicación.
- Pruebas de concepto de investigación en modelos de audio de borde: los subgrafos `.tflite` independientes (projector, decoder, vocoder) permiten experimentar con cada etapa del pipeline TTS por separado en CPU o NPU.
- Integración en dispositivos IoT y wearables: el paquete CPU/XNNPACK de 1,45 GB y los subgrafos de 50-100 MB permiten desplegar componentes de audio en hardware con recursos limitados.
- Evaluación de fidelidad numérica en cuantización int8: los artefactos incluyen reescalados y suelos documentados, útiles para estudiar el comportamiento de NPUs Hexagon y TPUs Tensor en modelos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete CPU/XNNPACK ocupa 1,45 GB; el paquete Qualcomm SM8850, 1,60 GB; el paquete Google Tensor G6, 2,57 GB. Los subgrafos TTS individuales van de 49,3 MB a 269,3 MB.
- GPUs y aceleradores recomendados: Qualcomm Snapdragon SM8850 (Hexagon HTP v81), Google Tensor G6 TPU, Samsung Exynos 2600 (CPU), y CPU arm64 en Android, Linux y macOS mediante XNNPACK.
- Cabe en hardware de consumo: sí, está diseñado para dispositivos móviles y de borde; no se especifican requisitos para GPUs de escritorio.
- Opciones de despliegue: runtime LiteRT-LM (`.litertlm`) y LiteRT (`.tflite`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de audio de la misma categoría.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha documentado cobertura multilingüe.
- La ventana de audio está limitada a 20,48 s por procesamiento del encoder y la caché KV a 2.048 tokens.
- No se han publicado datos de sesgos, alucinación ni evaluación de calidad del audio generado.
- La licencia lfm1.0 ("other") puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Los artefactos están optimizados para silicios concretos (SM8850, Tensor G6, Exynos 2600); su uso en otros hardware requerirá recompilación o el paquete CPU genérico.
- El offload completo a NPU depende de la versión del runtime LiteRT-LM y del firmware del dispositivo; no se garantiza en todas las configuraciones.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso como agente conversacional complejo.

## Enlaces

- [Hugging Face: litert-community/LFM2.5-Audio-1.5B](https://huggingface.co/litert-community/LFM2.5-Audio-1.5B)
- [Modelo base: LiquidAI/LFM2.5-Audio-1.5B](https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B)
- [Repositorio LiteRT-LM (Google AI Edge)](https://github.com/google-ai-edge/LiteRT-LM)
- [Repositorio LiteRT (Google AI Edge)](https://github.com/google-ai-edge/LiteRT)
