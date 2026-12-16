# moonbox-dev/voice-isolator-ONNX

## Resumen

Voice Isolator ONNX es una conversión a formato ONNX del modelo Inworld Voice Isolator v1, un sistema de aislamiento de voz y eliminación de ruido para audio mono a 48 kHz desarrollado originalmente por Inworld. La conversión la mantiene moonbox-dev y está pensada para inferencia en dispositivo mediante ONNX Runtime con proveedores CPU, CUDA y DirectML. El modelo base tiene 64 millones de parámetros y una arquitectura de red dual-path con separación de bandas, transformers y Mamba bidireccional a lo largo del tiempo y entre bandas.

El modelo recibe el espectro STFT de una señal ruidosa y devuelve una corrección compleja sobre ese espectro, de modo que la salida final es la entrada más la iSTFT de dicha corrección. Está orientado a eliminar ruido, música y reverberación conservando la voz, con una ventana de proceso de 8 segundos y solapamiento de 2 segundos para audios más largos. Se publican dos precisiones: fp16 (pesos en fp16 con aritmética fp32) e int8 (cuantización weight-only por canal de salida).

Su relevancia actual radica en que ofrece una alternativa ligera (67-129 MB) y portable para pipelines de limpieza de voz en producción, con calidad prácticamente idéntica al modelo PyTorch original según las métricas publicadas en la model card (PESQ, STOI y SI-SDR sobre VoiceBank-DEMAND). No es un modelo de streaming: para tiempo real el autor remite a una variante separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red dual-path con separación de bandas, transformers y Mamba bidireccional (tiempo y bandas); entrada/salida espectral STFT |
| Parametros totales | 64 millones (modelo base Inworld Voice Isolator v1) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; ventana de proceso de 8 s con solapamiento de 2 s (100 frames por segundo) |
| Tipos de cuantizacion | fp16 (pesos fp16, aritmética fp32) e int8 weight-only por canal; existe un build 4-bit no publicado |
| Idiomas soportados | no disponible (procesamiento de audio independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) más `pipeline.py` en numpy/onnxruntime |

## Arquitectura y entrenamiento

El modelo base es Inworld Voice Isolator v1, una red de 64 millones de parámetros con arquitectura band-split dual-path que combina bloques transformer y Mamba bidireccional tanto en el eje temporal como entre bandas de frecuencia. La entrada del grafo ONNX es `spec` con forma `[1, 1025, T, 2]`, correspondiente a las partes real e imaginaria de una STFT con `n_fft` 2048, hop 480 y ventana Hann periódica centrada. La salida es `change`, la corrección compleja que la red aplica al espectro (máscara delta multiplicada por el espectro más un residuo acotado). La señal final se obtiene sumando a la entrada la iSTFT de esa corrección.

La conversión a ONNX se realizó a partir de un grafo ONNX fp32 derivado del modelo original en la revisión `9b0285b3fe`. La precisión fp16 almacena los pesos en fp16 y los convierte a fp32 en la lectura, porque las activaciones en fp16 desbordan en esta red; la precisión int8 aplica cuantización weight-only por canal de salida detrás de `DequantizeLinear` en multiplicaciones de matrices y convoluciones, manteniendo las activaciones en fp32. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o pasos, ni sobre si se empleó RLHF o DPO en el modelo original.

## Capacidades

- Aislamiento de voz y eliminación de ruido, música y reverberación en audio mono a 48 kHz (full-band).
- Procesamiento offline por ventanas de 8 segundos con solapamiento de 2 segundos y crossfades lineales para audios más largos.
- Inferencia en dispositivo mediante ONNX Runtime con proveedores CPU, CUDA y DirectML.
- Ejecución en CPU y GPU con dos niveles de precisión (fp16 e int8) para ajustar tamaño y memoria.
- No es un modelo de streaming: cada frame ve su ventana completa de 8 s.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Limpieza de grabaciones de voz para podcasts y entrevistas: el modelo procesa audio mono a 48 kHz en ventanas de 8 s con solapamiento de 2 s, eliminando ruido de fondo y reverberación antes de la publicación o del transcripción.
- Preprocesado para sistemas de reconocimiento automático de voz (ASR): al mejorar la relación señal-ruido (SI-SDR de 19,9 dB en VoiceBank-DEMAND), reduce errores de transcripción en entornos ruidosos.
- Atención al cliente y centros de llamadas: limpieza de grabaciones de llamadas para análisis de calidad, minería de conversaciones y cumplimiento normativo, ejecutándose en CPU con ONNX Runtime sin depender de GPU.
- Edición de vídeo y doblaje: aislamiento de la voz del locutor frente a música de fondo y ruido ambiental en material grabado a 48 kHz, integrándolo en pipelines de postproducción.
- Aplicaciones de escritorio y móviles con procesamiento local: el build int8 de 66,8 MB y el fp16 de 129,1 MB permiten despliegue en dispositivo con ONNX Runtime (DirectML en Windows o CPU), sin enviar audio a la nube.
- Reuniones y videoconferencia grabadas: mejora de la inteligibilidad de grabaciones multiusuario antes de generar actas o resúmenes automáticos, aprovechando el procesamiento por ventanas para audios de cualquier duración.
- Archivado y restauración de audio histórico: recuperación de voz en grabaciones degradadas con ruido estacionario o reverberación, con control de calidad medible mediante PESQ y STOI.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test VoiceBank-DEMAND (824 utterances de dos hablantes no vistos, 48 kHz). PESQ wide-band (ITU-T P.862.2 a 16 kHz), STOI a 48 kHz, SI-SDR frente a la voz limpia. La columna "vs original" es el SI-SDR de cada salida frente a la salida del modelo PyTorch (media / peor archivo). El factor de tiempo real (RTF) se midió en una RTX 3080 Laptop GPU con el pipeline completo.

| Modelo | PESQ | STOI | SI-SDR (dB) | vs original (dB) | RTF |
|---|---|---|---|---|---|
| Original PyTorch fp32 (CUDA) | 3,259 | 0,9553 | 19,91 | - | 0,22 |
| Original, bf16 autocast (por defecto en CUDA) | 3,276 | 0,9552 | 19,90 | 59,2 / 45,0 | 0,19 |
| `fp16/` (CUDA) | 3,261 | 0,9553 | 19,91 | 81,8 / 69,3 | 0,26 |
| `int8/` (CUDA) | 3,272 | 0,9554 | 19,90 | 52,8 / 43,1 | 0,29 |

Un build 4-bit (MatMulNBits, 44 MB) obtuvo PESQ 3,292 y SI-SDR 19,82 dB, pero 8 archivos quedaron más de 0,5 dB por debajo del original (peor caso 1,44 dB; 35,4 dB de distancia media), por lo que no se publicó.

## Requisitos de hardware

- Una ventana de 8 s consume aproximadamente 5,4 GB de memoria GPU con el proveedor CUDA de ONNX Runtime (5,2 GB para `int8/`); una ventana de 4 s requiere unos 2,4 GB. En el proveedor CPU la necesidad de RAM es similar.
- La mayor parte del consumo se debe a la atención sobre 800 frames.
- Con muchos archivos de longitudes distintas el arena de CUDA se fragmenta; el benchmark se ejecutó con `gpu_mem_limit` de 7 GB para `fp16/` y 9 GB para `int8/`, con `arena_extend_strategy` en `kSameAsRequested`.
- No cabe en GPU de consumo con poca VRAM para ventanas de 8 s; con ventanas de 4 s (2,4 GB) podría ejecutarse en GPUs de consumo de gama media-alta, aunque la model card no lo confirma explícitamente.
- Despliegue mediante ONNX Runtime (CPU, CUDA, DirectML); requiere numpy y onnxruntime (o onnxruntime-gpu), y soundfile para leer archivos.
- RTF medido en RTX 3080 Laptop GPU: 0,26 para `fp16/` y 0,29 para `int8/` (el original PyTorch fp32 obtiene 0,22).
- El modelo no es de streaming; para tiempo real el autor remite a `moonbox-dev/voice-isolator-realtime-ONNX`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| moonbox-dev/voice-isolator-ONNX (fp16) | 64 M | Ventana de 8 s, solapamiento 2 s | Apache 2.0 | ONNX | PESQ 3,261, SI-SDR 19,91 dB, RTF 0,26 |
| moonbox-dev/voice-isolator-ONNX (int8) | 64 M | Ventana de 8 s, solapamiento 2 s | Apache 2.0 | ONNX | PESQ 3,272, SI-SDR 19,90 dB, RTF 0,29 |
| inworld/voice-isolator (original) | 64 M | Ventana de 8 s | no disponible en la información proporcionada | PyTorch | PESQ 3,259, SI-SDR 19,91 dB, RTF 0,22 |
| moonbox-dev/voice-isolator-realtime-ONNX | no disponible | Streaming | no disponible | ONNX | Variante en tiempo real citada en la model card |

No se dispone de datos de otros modelos comparables de eliminación de ruido en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de streaming: cada frame ve su ventana completa de 8 s, lo que impide su uso en aplicaciones de baja latencia en tiempo real.
- Consumo de memoria elevado para el tamaño del modelo: unos 5,4 GB de VRAM para una ventana de 8 s, debido a la atención sobre 800 frames.
- Fragmentación del arena de CUDA al procesar muchos archivos de longitudes distintas; requiere configurar `gpu_mem_limit` y `arena_extend_strategy`.
- Solo acepta audio mono a 48 kHz; las demás frecuencias de muestreo deben remuestrearse antes.
- Las activaciones en fp16 desbordan en esta red, por lo que el build fp16 usa aritmética fp32; no debe asumirse aceleración fp16 completa.
- El build 4-bit no se publicó por degradación de calidad en algunos archivos (hasta 1,44 dB de SI-SDR por debajo del original).
- No se dispone de información sobre sesgos, idiomas o comportamiento fuera de las condiciones de VoiceBank-DEMAND.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `inworld/voice-isolator`, cuya licencia no consta en la información proporcionada.

## Enlaces

- Hugging Face (repo ONNX): https://huggingface.co/moonbox-dev/voice-isolator-ONNX
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Variante en tiempo real: https://huggingface.co/moonbox-dev/voice-isolator-realtime-ONNX
- Archivo fp16: https://huggingface.co/moonbox-dev/voice-isolator-ONNX/blob/main/fp16/model.onnx
- Archivo int8: https://huggingface.co/moonbox-dev/voice-isolator-ONNX/blob/main/int8/model.onnx
- Pipeline fp16: https://huggingface.co/moonbox-dev/voice-isolator-ONNX/blob/main/fp16/pipeline.py
- Pipeline int8: https://huggingface.co/moonbox-dev/voice-isolator-ONNX/blob/main/int8/pipeline.py
