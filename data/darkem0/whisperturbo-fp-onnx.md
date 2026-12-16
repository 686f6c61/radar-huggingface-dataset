# darkem0/whisperturbo-fp-onnx

## Resumen

WhisperTurbo-FP ONNX es la exportación móvil en formato ONNX Runtime del modelo de reconocimiento automático del habla (ASR) `darkem0/whisperturbo-fp`, un fine-tune de la familia Whisper especializado en turco. El autor, darkem0, publica este paquete para que los mismos dos grafos ONNX puedan ejecutarse tanto en Android como en iOS sin reexportar el modelo, reduciendo la fricción de integrar ASR en aplicaciones nativas.

El paquete contiene un encoder cuantizado dinámicamente a INT8 (661 MB) y un decoder fusionado con soporte de KV cache también en INT8 (239 MB), con un total aproximado de 864 MiB incluyendo tokenizer y configuración. Sigue el flujo estándar de Optimum Whisper: el encoder se ejecuta una vez sobre la ventana de 30 segundos y el decoder reutiliza la KV cache en cada token generado.

Su relevancia radica en que ofrece una ruta concreta y reproducible (scripts `prepare_mobile.py` y `validate_mobile.py`, manifiestos con SHA-256) para desplegar un Whisper fine-tuneado en turco en dispositivos móviles usando CPU Execution Provider, con advertencias explícitas sobre la ausencia de aceleración NNAPI/CoreML y de pruebas en dispositivos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) exportado a ONNX Runtime, decoder fusionado con KV cache |
| Parametros totales | no disponible (tamano del repo 0,9 GB; pesos cuantizados INT8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por pasada del encoder; sin contexto de texto adicional |
| Tipos de cuantizacion | INT8 dinamico (QInt8) en pesos MatMul y Gather de encoder y decoder; resto en float32 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un Whisper fine-tuneado para turco y exportado a ONNX Runtime mediante el flujo de Optimum. El encoder consume un tensor `float32 [1, 128, 3000]` (128 bins log-Mel, ventana de 30 s) y produce `last_hidden_state`. El decoder es un grafo fusionado con dos ramas: la primera invocación usa `use_cache_branch=false` con `past_key_values` vacíos y un prefijo de tokens especiales (`<|startoftranscript|>`, `<|tr|>`, `<|transcribe|>`, `<|notimestamps|>`); las siguientes reutilizan la KV cache y el último token hasta emitir `<|endoftext|>`.

La cuantización aplica QInt8 dinámico a las operaciones MatMul y Gather de ambos grafos, manteniendo el resto en float32. No se ha reentrenado ningún peso durante la conversión. El checkpoint de origen es `whisperturbo-fp-v48-mb-s0800`, con `model.safetensors` de SHA-256 `e429f4b6d87c2cd575bf2dfe93d206f307273723b5243453c8e4ca3094711b61`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en turco a partir de audio mono a 16 kHz.
- Extracción de características log-Mel de 128 bins mediante `preprocessor_config.json`.
- Decodificación autorregresiva con KV cache para reducir el coste por token.
- Flujo sin marcas de tiempo (`<|notimestamps|>`), pensado para transcripción directa.
- Ejecución en Android y iOS con ONNX Runtime Mobile usando CPU Execution Provider.
- Integración con los ficheros de tokenizer incluidos (`tokenizer.json`, `vocab.json`, `merges.txt`, `added_tokens.json`, `normalizer.json`).
- No soporta tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Transcripción en aplicaciones móviles de notas de voz: el paquete ONNX se carga en Android (Java/C++) o iOS (Objective-C/Swift) con ONNX Runtime Mobile y transcribe clips de hasta 30 s por ventana, reutilizando la KV cache del decoder para mantener la latencia por token baja.
- Subtitulado offline de contenido en turco: al no requerir red, la app puede procesar grabaciones locales y mostrar el texto generado token a token mientras el decoder avanza.
- Asistentes de voz en turco embebidos: la app captura audio, remuestrea a 16 kHz mono y llama al encoder una vez por ventana; el decoder con prefijo `<|tr|>` fuerza la salida en turco sin detección de idioma adicional.
- Indexación y búsqueda de audio grabado: transcripciones almacenadas localmente permiten búsqueda por texto en grabaciones de reuniones o entrevistas en turco.
- Accesibilidad: dictado por voz en turco para usuarios con dificultades de escritura, ejecutado íntegramente en el dispositivo con los grafos INT8.
- Pipeline de evaluación de ASR en turco: los scripts `prepare_mobile.py` y `validate_mobile.py` permiten reproducir la conversión y comparar la salida INT8 frente al checkpoint FP32 cacheado sobre el clip de validación publicado.
- Integración en apps de atención al cliente con grabaciones de llamadas: transcribir localmente llamadas en turco antes de enviar el texto a un backend, reduciendo el envío de audio bruto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta un smoke test sobre un clip turco de 6,3 s en el que la salida INT8 coincide token a token con la referencia FP32 con cache; no se mide WER ni rendimiento en teléfono.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 864 MiB de ficheros en disco; en ejecución, encoder y decoder INT8 requieren del orden de 1 GB de memoria, más buffers de activación.
- GPU recomendadas: no aplica para el flujo objetivo; el paquete está pensado para CPU en dispositivos móviles.
- Cabe en cualquier smartphone moderno con ~1 GB libre de RAM; no se ha probado en Android real ni en iPhone según la model card.
- Opciones de despliegue: ONNX Runtime Android (`com.microsoft.onnxruntime:onnxruntime-android`) y ONNX Runtime Objective-C/Swift para iOS; CPU Execution Provider como opción recomendada.
- Aceleradores: los análisis en `mobile_usability/` desaconsejan NNAPI (Android) y CoreML (iOS) para estos grafos por la cuantización dinámica y las formas variables; no hay afirmación de uso de NPU/ANE.
- Latencia y throughput: no disponibles para móvil; los tiempos registrados en la validación corresponden a CPU Linux y no deben interpretarse como rendimiento de teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darkem0/whisperturbo-fp-onnx | no disponible (INT8, ~864 MiB) | 30 s de audio | Smoke test cualitativo en turco; sin WER | Apache-2.0 | Hugging Face |
| darkem0/whisperturbo-fp | no disponible | 30 s de audio | Checkpoint FP16 de referencia | Apache-2.0 | Hugging Face |
| pdnhan/PhoWhisper-medium-mobile | no disponible | 30 s de audio | Fine-tune de Whisper medium para vietnamita | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo linaje y a un ejemplo móvil citado por el autor; no hay datos públicos de WER que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- Solo soporta turco; no se ha validado en otros idiomas.
- La validación se reduce a un único clip de 6,3 s; no hay medición de WER ni benchmark en dispositivos móviles.
- No se ha probado la carga de los grafos en un Android real, un iPhone real ni un Mac mini; el autor indica que faltó acceso a SDK/ADB y a SSH.
- La cuantización dinámica INT8 impide, según los análisis incluidos, un despliegue limpio en NNAPI y CoreML; el rendimiento en móvil puede ser peor que el esperado si se intenta usar esos aceleradores.
- La app cliente debe implementar captura de audio, remuestreo a 16 kHz mono, extracción log-Mel de 128 bins y el bucle de decodificación; el paquete no incluye código de aplicación.
- Riesgo de alucinación típico de Whisper en silencios o audio ruidoso; no se documentan mitigaciones específicas.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar los ficheros de atribución incluidos en el paquete.
- El prefijo de decoder fija `<|tr|>` y `<|notimestamps|>`; no se documenta soporte para timestamps ni para detección automática de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkem0/whisperturbo-fp-onnx
- Checkpoint principal y ficheros móviles: https://huggingface.co/darkem0/whisperturbo-fp/tree/main/formats/onnx-mobile
- Guía Android: https://huggingface.co/darkem0/whisperturbo-fp-android
- Guía iOS: https://huggingface.co/darkem0/whisperturbo-fp-ios
- Versión Apple MLX 4-bit: https://huggingface.co/darkem0/whisperturbo-fp-mlx-4bit
- Ejemplo móvil de referencia (PhoWhisper): https://huggingface.co/pdnhan/PhoWhisper-medium-mobile
- Documentación ONNX Runtime Mobile: https://onnxruntime.ai/docs/tutorials/mobile/
