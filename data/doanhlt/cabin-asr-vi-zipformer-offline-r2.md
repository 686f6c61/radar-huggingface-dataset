# doanhlt/cabin-asr-vi-zipformer-offline-r2

## Resumen

cabin-asr-vi-zipformer-offline-r2 es un modelo de reconocimiento automático del habla (ASR) para vietnamita, offline y no streaming, desarrollado por el usuario doanhlt para su aplicación Cabin Offline. Se trata de un transducer zipformer2 de 68,6 M de parámetros con tokenizador BPE de 2000 unidades, exportado al formato sherpa-onnx para inferencia en dispositivo. El modelo es un candidato de publicación (release candidate rc1) que actúa como reemplazo directo del modelo vietnamita ya distribuido con la aplicación (`sherpa-onnx-zipformer-vi-int8-2025-04-20`), manteniendo la misma arquitectura y nombres de fichero.

El modelo se obtiene por destilación de conocimiento en dos rondas desde R13x, un fine-tune de Qwen3-ASR-1.7B con licencia Apache-2.0, combinado con habla leída humana. La relevancia actual radica en que demuestra una mejora medible y estadísticamente significativa frente al modelo en producción en varios conjuntos de evaluación (FLEURS-100 y YODAS2 held-out limpio), manteniendo un tamaño de paquete de 79,3 MB y un RTF en CPU de 0,022 a 4 hilos, lo que lo hace viable para ejecución en dispositivo móvil.

La versión rc1 se publica como siguiente candidato pese a no superar de forma significativa a su predecesor pilot1 en ningún conjunto (la puerta de la ronda 2 falló), porque nunca es peor que pilot1, añade entrenamiento en cambio de código y habla leída humana, y sirve como punto de partida para la siguiente ronda de destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 transducer (encoder, decoder, joiner) sobre icefall |
| Parametros totales | 68,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo offline no streaming; ventana de inferencia por utterance) |
| Tipos de cuantizacion | int8 (encoder y joiner), fp32 (decoder); export fp32 completo disponible como referencia |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (paquete sherpa-onnx); checkpoint icefall en `icefall/pretrained.pt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura zipformer2 en configuración transducer, implementada en el framework icefall y exportada a ONNX para su uso con sherpa-onnx. La inferencia se realiza con `OfflineRecognizer.from_transducer`, búsqueda greedy, entrada de 16 kHz y características fbank de 80 dimensiones. El tokenizador es BPE con vocabulario de 2000 unidades. El paquete desplegable incluye encoder y joiner cuantizados a int8 y decoder en fp32; existe además una exportación fp32 completa de los mismos pesos como referencia de verificación.

El entrenamiento parte de pilot1 (`doanhlt/cabin-sherpa-vi-distill-pilot1`) y se realiza por destilación de conocimiento desde R13x, un fine-tune de Qwen3-ASR-1.7B (Apache-2.0), sobre transcripciones generadas por este más habla leída humana. Los datos de entrenamiento provienen de YODAS2, YODAS, FLEURS y Common Voice 13.0, e incluyen filas de entrenamiento para cambio de código (code-switch) registradas en `data/r2_cs_train.jsonl`. El checkpoint publicado corresponde a la época 3 con promedio 2, y se ofrece como punto de partida para el siguiente fine-tune mediante `--finetune-ckpt`. La innovación principal es la cadena de destilación en dos rondas desde un modelo de mayor tamaño hacia un transducer compacto ejecutable en dispositivo, con verificación de integridad mediante SHA256 de todos los ficheros.

## Capacidades

- Reconocimiento de voz offline (no streaming) para vietnamita, con salida de transcripción por utterance.
- Manejo de habla conversacional y habla leída, según la composición del dataset de entrenamiento.
- Soporte de cambio de código (code-switch) dentro del habla vietnamita, incorporado en la ronda 2.
- Inferencia en dispositivo (on-device) mediante sherpa-onnx, sin dependencia de red.
- Ejecución en CPU con bajo coste computacional (RTF 0,022 a 4 hilos).
- Cuantización int8 del encoder y joiner para reducir el tamaño del paquete a 79,3 MB.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido; es un modelo puramente ASR.

## Casos de uso

- Transcripción de voz en aplicaciones móviles sin conexión: el paquete de 79,3 MB y el RTF de 0,022 en CPU permiten dictado y notas de voz locales en vietnamita sin enviar audio a servidores.
- Subtitulado y transcripción de reuniones grabadas: al ser offline y no streaming, procesa ficheros de audio completos con búsqueda greedy, adecuado para post-procesado por lotes en equipos sin GPU.
- Asistentes de voz integrados en el dispositivo: la inferencia en CPU con sherpa-onnx permite integrar el reconocedor en asistentes locales que requieren privacidad del audio.
- Transcripción de contenido conversacional vietnamita: el entrenamiento con YODAS2 y habla leída humana lo hace adecuado para entrevistas y pódcasts en vietnamita, con WER de 5,61 en el conjunto YODAS2 held-out limpio (referencia R13x ∩ caption).
- Evaluación comparativa de pipelines ASR: la inclusión de exportaciones int8 y fp32, checkpoints icefall y scripts de evaluación con bootstrap pareado facilita la verificación de calidad antes de desplegar variantes.
- Punto de partida para fine-tuning específico de dominio: el checkpoint `icefall/pretrained.pt` (época 3, promedio 2) está pensado para continuar el entrenamiento con `--finetune-ckpt` sobre datos propios.
- Procesamiento de audio con cambio de código vietnamita-inglés: las filas de code-switch de la ronda 2 permiten abordar habla mixta en contextos técnicos o bilingües.

## Benchmarks y rendimiento

Resultados de WER (%) con bootstrap pareado al 95 % sobre utterances, 10.000 remuestreos; el asterisco indica que el intervalo de confianza excluye el 0.

| Conjunto (n) | Shipped | pilot1 | Este (int8) | Este − shipped |
|---|---|---|---|---|
| FLEURS-100 vi (100) | 10,19 | 7,91 | 7,44 | -2,75 [-4,62, -1,39] * |
| CV13-vi test200 (200) | 9,58 | 9,11 | 8,37 | -1,21 [-2,46, +0,00] n.s. |
| YODAS2 held-out clean, ref = R13x ∩ caption (463) | 7,43 | 5,73 | 5,61 | -1,82 [-2,21, -1,46] * |
| YODAS2 held-out clean, ref = caption (899) | 52,59 | 51,74 | 51,78 | -0,81 [-1,12, -0,51] * |

Verificación de release (rc1, 2026-10-29, 2 hilos):

| Conjunto (n) | Shipped int8 | r2 fp32 | r2 int8 | int8 − fp32 |
|---|---|---|---|---|
| FLEURS-100 vi (100) | 10,19 | 7,47 | 7,98 | +0,51 [-0,10, +1,60] n.s. |
| CV13-vi test200 (200) | 9,58 | 8,43 | 8,37 | -0,07 [-0,32, +0,14] n.s. |
| YODAS2 held-out clean, ref = R13x ∩ caption (463) | 7,43 | 5,66 | 5,61 | -0,04 [-0,15, +0,07] n.s. |
| YODAS2 held-out clean, ref = caption (899) | 52,58 | 51,77 | 51,76 | -0,01 [-0,09, +0,08] n.s. |

Frente a pilot1, todas las diferencias quedan dentro del ruido (FLEURS -0,48 y CV13 -0,74, ambos intervalos incluyen 0). El paquete ocupa 79,3 MB frente a 77,4 MB del shipped (+2,5 % por recuantización del encoder int8) y el RTF en CPU a 4 hilos es 0,022 frente a 0,024.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para inferencia en CPU. En GPU, el consumo sería mínimo (menos de 1 GB) dado el tamaño de 68,6 M de parámetros.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU consumer (por ejemplo RTX 4090) podría ejecutarlo, pero el objetivo es CPU y ARM.
- Cabe en cualquier dispositivo consumer: el paquete int8 de 79,3 MB es apto para teléfonos móviles y sistemas embebidos.
- Opciones de despliegue: sherpa-onnx (librería oficial del paquete) mediante `OfflineRecognizer.from_transducer`; también es posible usar el checkpoint icefall con el framework icefall para fine-tuning.
- Latencia y throughput: RTF en CPU de 0,022 a 4 hilos y 0,024 para el modelo shipped; el RTF en dispositivo ARM está pendiente de medición según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER FLEURS-100 vi | Licencia | Formato |
|---|---|---|---|---|---|
| cabin-asr-vi-zipformer-offline-r2 | 68,6 M | no disponible | 7,44 | Apache-2.0 | ONNX (sherpa-onnx) |
| sherpa-onnx-zipformer-vi-int8-2025-04-20 (shipped) | no disponible | no disponible | 10,19 | no disponible | ONNX (sherpa-onnx) |
| doanhlt/cabin-sherpa-vi-distill-pilot1 | no disponible | no disponible | 7,91 | no disponible | ONNX / icefall |
| R13x (Qwen3-ASR-1.7B fine-tune) | 1.700 M | no disponible | no disponible | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- Estado de release candidate: la versión rc1 no ha superado las pruebas que la convertirían en versión distribuida; quedan sin medir las capturas reales de teléfono, la suite de tarjetas inventadas de la aplicación y el RTF en dispositivo ARM.
- La puerta de la ronda 2 falló: no supera de forma estadísticamente significativa a pilot1 en ningún conjunto, por lo que la mejora frente a pilot1 no está demostrada.
- El WER en el conjunto YODAS2 held-out con referencia solo por caption es de 51,78 %, lo que indica un rendimiento muy degradado cuando la referencia no está alineada con la salida del modelo; conviene interpretar ese número con cautela.
- Solo soporta vietnamita; no hay soporte multilingüe más allá del cambio de código presente en los datos de entrenamiento.
- Riesgo de alucinación y errores en habla ruidosa o con acentos no representados en el dataset; no se han publicado evaluaciones de sesgo.
- El repositorio de código (`thinkprompt/cabin-offline-asr`) es privado, lo que limita la reproducibilidad completa del pipeline de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets subyacentes tienen sus propias condiciones (YODAS con CC BY 3.0 y atribución de vídeos de YouTube en `attribution/`); conviene revisarlas antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doanhlt/cabin-asr-vi-zipformer-offline-r2
- Modelo base pilot1: https://huggingface.co/doanhlt/cabin-sherpa-vi-distill-pilot1
- Colección Cabin offline ASR: https://huggingface.co/collections/doanhlt/cabin-offline-asr-on-device-distilled-from-r13x-6ade0b05eb1f2ac4e49d7cf8
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- icefall: https://github.com/k2-fsa/icefall
- Dataset YODAS2: https://huggingface.co/datasets/espnet/yodas2
- Dataset YODAS: https://huggingface.co/datasets/espnet/yodas
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 13.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_13_0
