# csukuangfj/sherpa-onnx-tiny-asr-zipformer-de

## Resumen

TinyASR Zipformer (de) es un paquete de modelos ONNX para reconocimiento automático del habla (ASR) en alemán, exportado por csukuangfj a partir del checkpoint desquantizado francés-alemán de TelegramMessenger/TinyASR. La arquitectura subyacente es Zipformer, una variante de conformer pensada para eficiencia computacional en streaming y transcripción offline, y el modelo deriva de un checkpoint bilingüe (fr-de) del que este repositorio distribuye únicamente la parte alemana.

El paquete contiene los tres grafos habituales de un sistema transducer: encoder, decoder y joiner, en versiones FP32 y cuantizadas a INT8 mediante cuantización dinámica de ONNX Runtime. El tamaño del repositorio es de 0,3 GB y la licencia es GPL-3.0, heredada del modelo original. Es relevante para desarrolladores que despliegan ASR en local con sherpa-onnx sobre alemán y necesitan un modelo pequeño con soporte nativo de cuantización.

El modelo base es TelegramMessenger/TinyASR, accesible como checkpoint de referencia, y este export es útil porque permite ejecutar inferencia sin PyTorch, usando el runtime ONNX dentro del ecosistema sherpa-onnx, incluido el soporte experimental descrito en el PR 4641 de k2-fsa/sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer: encoder, decoder y joiner) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (grafos originales) e INT8 (cuantizacion dinamica con ONNX Runtime); el decoder recurrente se mantiene en FP32 |
| Idiomas soportados | aleman (de) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un transducer ASR basado en Zipformer, la arquitectura desarrollada por el proyecto k2-fsa para tareas de reconocimiento de voz. El sistema separa el procesamiento acústico (encoder), la predicción de historial de tokens (decoder) y la combinación de ambos (joiner). Esta separación permite decodificación en streaming o por lotes y hace posible cargar cada componente por separado.

El checkpoint original proviene de TelegramMessenger/TinyASR, en concreto la variante fr-de desquantizada, con SHA-256 `19893e6e4377780f2636779680c6eedee512498f2fb7038c7a78d9e093e5c70b`. La exportación a ONNX se realizó con el script `scripts/tiny_asr/export_onnx.py` del repositorio sherpa-onnx, y la cuantización INT8 se aplicó con cuantización dinámica de ONNX Runtime sobre los grafos FP32. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Transcripción automática de voz en alemán (speech-to-text).
- Soporte de inferencia offline y streaming mediante el transducer encoder/decoder/joiner.
- Ejecución con ONNX Runtime y sherpa-onnx, con builds específicos que incluyen soporte para TinyASR Zipformer.
- Uso con modelos cuantizados INT8 junto con decoder FP32.
- Compatibilidad con archivos de audio convertidos a PCM de 16 bits.
- No se documentan capacidades de traducción, visión, tool calling ni agentes.

## Casos de uso

- Transcripción de audio de producción en alemán: integrar el paquete en un pipeline de sherpa-onnx que consume PCM 16-bit y genera texto; la exportación ONNX evita dependencias de PyTorch y facilita el despliegue.
- Subtitulado y actas de reuniones en alemán: usar decodificación en streaming del transducer para transcribir sesiones en local con baja huella de memoria.
- Asistentes de voz embebidos en dispositivos sin GPU: el tamaño de 0,3 GB y la cuantización INT8 permiten ejecutar el modelo en CPU con ONNX Runtime.
- Procesamiento por lotes de archivos de audio en servidores modestos: utilizar `encoder.int8.onnx`, `joiner.int8.onnx` y `decoder.onnx` con ONNX Runtime para maximizar el rendimiento en CPU.
- Investigación y evaluación de ASR en alemán: usar el modelo como línea base pequeña para comparar con checkpoints más grandes de Zipformer o conformer.
- Enriquecimiento de archivos de audio en aplicaciones de accesibilidad: transcripción local para generar descripciones textuales en alemán sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, tasas de error ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo transducer basado en ONNX, es compatible con ejecución en CPU.
- GPU recomendadas: no disponible; el despliegue típico mediante sherpa-onnx y ONNX Runtime permite usar CPU o GPU compatible con los proveedores de ejecución de ONNX Runtime.
- Cabe en hardware de consumo: previsiblemente sí dado el tamaño del paquete (0,3 GB) y la cuantización INT8, aunque no se documentan modelos concretos.
- Opciones de despliegue: sherpa-onnx (con soporte TinyASR Zipformer), ONNX Runtime; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-de | no disponible | no disponible | GPL-3.0 | ONNX | Hugging Face |
| TelegramMessenger/TinyASR (fr-de) | no disponible | no disponible | no disponible | safetensors | Hugging Face |
| Otros modelos Zipformer de k2-fsa para alemán | no disponible | no disponible | no disponible | ONNX | repositorio k2-fsa |

La comparativa detallada con otros modelos ASR alemanes (por ejemplo, Whisper o wav2vec2) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta análisis de sesgos.
- Riesgo de alucinación: propio de los sistemas ASR transducer, puede generar transcripciones incorrectas en audio ruidoso o ininteligible; no hay evaluación publicada.
- Limitaciones de idioma: soporta únicamente alemán; el checkpoint upstream es bilingüe fr-de pero este paquete se distribuye para `de`.
- Restricción de licencia: GPL-3.0 impone obligaciones de copyleft en el uso y redistribución, lo que puede ser incompatible con productos comerciales cerrados.
- El soporte nativo de TinyASR Zipformer en sherpa-onnx depende de un build concreto (PR 4641); sin él, la inferencia nativa no está garantizada.
- El paquete INT8 mantiene el decoder en FP32; usar `decoder.onnx` con `encoder.int8.onnx` y `joiner.int8.onnx`.
- No se publican benchmarks, por lo que no se debe asumir precisión comparable a otros modelos sin evaluación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; validar el estado de mantenimiento antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-de
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint fr-de desquantizado: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/fr-de/model.dequantized.safetensors
- Directorio de checkpoints: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/de_de/audio/test.tar.gz
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
