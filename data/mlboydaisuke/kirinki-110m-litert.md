# mlboydaisuke/Kirinki-110M-LiteRT

## Resumen

Kirinki-110M LiteRT es una conversión a formato LiteRT (`.tflite`) de la parte de reconocimiento de voz del modelo Kirinki-110M (inglés), desarrollado por Feanor Labs / Auri sobre NVIDIA Parakeet-TDT-CTC-110M. El autor de la conversión es el usuario de Hugging Face mlboydaisuke. El paquete incluye los pesos en precisión de 16 bits (fp16) del encoder con cabeza CTC, el decoder de predicción y el joint del decodificador TDT, junto con un script en Python (`kirinki_litert.py`) que convierte un WAV de 16 kHz en texto.

El modelo resuelve la transcripción automática de voz (ASR) en inglés en entornos donde no es viable ejecutar PyTorch, como dispositivos móviles o aplicaciones embebidas. La conversión mantiene la arquitectura original Parakeet-TDT-CTC-110M (encoder, decoder de predicción y joint) sin reentrenamiento, y ofrece dos variantes del encoder: una optimizada para CPU y otra reescrita para ejecutarse íntegramente en la GPU de un teléfono mediante el delegado GPU de LiteRT.

Es relevante porque demuestra una ruta práctica para llevar un modelo ASR de 110 millones de parámetros a producción en móvil con latencias de 0,42 s por llamada al encoder en GPU (Pixel 11 Pro) y 1,4 s en CPU, con licencia CC BY 4.0 que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT-CTC (encoder Transformer + decoder de predicción + joint TDT, con cabeza CTC adicional) |
| Parametros totales | 110M (modelo base Kirinki-110M / Parakeet-TDT-CTC-110M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (audio de hasta 15 s por ventana del encoder; ventanas de 15 s con solapamiento de 2 s para audio más largo) |
| Tipos de cuantizacion | fp16 (16-bit float) en los archivos `.tflite`; no se ofrecen otras precisiones |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC BY 4.0 para pesos y datos; Apache 2.0 para `kirinki_litert.py` |
| Formato de pesos | LiteRT / TFLite (`.tflite`), fp16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es Parakeet-TDT-CTC-110M de NVIDIA, un modelo ASR híbrido que combina un encoder Transformer con una cabeza CTC y un decodificador TDT (Token-and-Duration Transducer) compuesto por una red de predicción y una red joint. El encoder recibe características mel de 80 bandas con forma `[1, 80, 1501]` (hasta 15 segundos de audio) y una máscara de frames `[1, 188]`, y devuelve frames del encoder `[1, 188, 512]` junto con logits CTC `[1, 188, 1025]`. El decoder de predicción se ejecuta una vez por token emitido y el joint en cada paso de decodificación.

La conversión a LiteRT no incluye reentrenamiento: los pesos se convierten a almacenamiento fp16, el encoder se separa de la red de predicción y del joint, y se genera una segunda versión del encoder reescrita para ejecutarse íntegramente en GPU móvil (4.850 operaciones en GPU). No se incluye Kirinki-Edit-14M ni el formateo de texto del modelo original. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción automática de voz (ASR) en inglés a partir de audio WAV de 16 kHz.
- Decodificación TDT (transducer con duración de token) y decodificación CTC alternativa mediante la cabeza CTC del encoder.
- Procesamiento de audio de hasta 15 segundos por ventana; para audio más largo, segmentación en ventanas de 15 s con paso de 13 s y fusión por tiempo en el solapamiento de 2 s.
- Ejecución en CPU (encoder `kirinki_encoder_ctc_fp16.tflite`) y en GPU móvil (encoder `kirinki_encoder_ctc_gpu_fp16.tflite` con delegado GPU de LiteRT).
- Inferencia en dispositivos móviles y entornos embebidos mediante LiteRT (`ai-edge-litert`).
- No soporta tool calling, agentes, visión, audio de salida, ni capacidades multilingües más allá del inglés.

## Casos de uso

- Transcripción en aplicaciones móviles Android/iOS: el encoder GPU se ejecuta en 0,42 s por llamada en un Pixel 11 Pro para audio de 5,9 s, lo que permite dictado y notas de voz en tiempo casi real sin conexión.
- Subtitulado y actas de reuniones en inglés: el script `kirinki_litert.py` segmenta audio largo en ventanas de 15 s con solapamiento de 2 s y fusiona las piezas por tiempo, adecuado para grabaciones de decenas de segundos o minutos en dispositivos sin GPU dedicada.
- Asistentes de voz embebidos en dispositivos IoT o edge: el encoder CPU tarda 1,4 s por llamada en un Pixel 11 Pro, viable para comandos de voz en inglés en hardware con recursos limitados.
- Pipelines de transcripción por lotes en servidores Linux x86-64: el paquete se validó en Linux con `ai-edge-litert==2.4.1`, permitiendo integrar la transcripción en servicios backend sin dependencia de PyTorch.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: conversión de voz a texto en inglés en el propio dispositivo, con licencia CC BY 4.0 que permite distribuir la aplicación con atribución.
- Investigación y evaluación de ASR en dispositivos: la doble variante CPU/GPU del encoder permite medir latencias y comparar delegados de LiteRT en hardware móvil concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye comprobaciones de equivalencia frente al modelo original en PyTorch, no frente a transcripciones humanas:

| Prueba | Resultado |
|---|---|
| Linux x86-64 CPU, 9 grabaciones de LibriSpeech (1 a 71 s) | Texto TDT idéntico al original en PyTorch con las mismas ventanas: 0 ediciones en 382 palabras, con cada encoder |
| Pixel 11 Pro, grabación de 5,9 s, solo encoder (features y decodificación en Linux) | Texto idéntico al de Linux |
| Pixel 11 Pro, encoder CPU en CPU | 1,4 s por llamada |
| Pixel 11 Pro, encoder GPU en GPU | 0,42 s por llamada (4.850 operaciones en GPU) |
| Pixel 11 Pro, encoder GPU en CPU | 9,8 s por llamada (no recomendado; usar el encoder CPU) |
| Audio de 29 s y 71 s frente al original ejecutado sobre toda la entrada a la vez | 10 ediciones de palabra por 67 palabras y 14 por 168; posible repetición de palabra o parte en el solapamiento de ventanas |

## Requisitos de hardware

- VRAM/RAM estimada: los archivos `.tflite` ocupan 224 MB (encoder CPU), 218 MB (encoder GPU), 7,9 MB (decoder) y 2,8 MB (joint); el repo completo pesa 0,5 GB. La inferencia en CPU no requiere GPU.
- GPU recomendadas: no se especifican GPU de escritorio; la model card solo reporta pruebas en Pixel 11 Pro (GPU móvil con delegado GPU de LiteRT) y CPU Linux x86-64.
- Cabe en GPU consumer: no hay datos específicos para GPU de escritorio; el encoder GPU está pensado para GPU de teléfono.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.4.1`) con Python 3.12 en Linux x86-64; en móvil, mediante el delegado GPU de LiteRT en la propia aplicación. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR TFLite).
- Latencia y throughput: 1,4 s por llamada al encoder CPU y 0,42 s por llamada al encoder GPU en Pixel 11 Pro para audio de 5,9 s, sin contar cálculo de características, carga ni decodificación. La velocidad sigue en optimización según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Kirinki-110M LiteRT | 110M | 15 s por ventana (ventanas de 15 s con paso de 13 s) | inglés | CC BY 4.0 (pesos), Apache 2.0 (script) | LiteRT/TFLite fp16 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Kirinki-110M (original) | 110M | no disponible en la información | inglés | no disponible en la información | PyTorch (según la model card) | Hugging Face (FeanorLabs/Kirinki-110M) |
| NVIDIA Parakeet-TDT-CTC-110M | 110M | no disponible en la información | inglés | no disponible en la información | no disponible en la información | modelo base citado por el autor |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El encoder procesa como máximo 15 segundos por ventana; para audio más largo se segmenta con solapamiento de 2 s, lo que introduce ediciones de palabra (10 por 67 palabras y 14 por 168 en las pruebas del autor) y posibles repeticiones en las zonas de solapamiento.
- El encoder GPU es lento en CPU (9,8 s por llamada); debe usarse el encoder CPU en ese caso.
- No incluye Kirinki-Edit-14M ni el formateo de texto del modelo original.
- El script `kirinki_litert.py` solo acepta WAV de 16 kHz; otra frecuencia de muestreo provoca el error "Expected 16000 Hz WAV audio".
- Las comprobaciones publicadas comparan contra el modelo original en PyTorch, no contra transcripciones humanas, por lo que no hay una medida directa de precisión ASR (WER) en la información disponible.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; al ser un modelo ASR, los errores se manifiestan como sustituciones, omisiones o repeticiones de palabras.
- Licencia CC BY 4.0: permite uso comercial con atribución a Feanor Labs / Auri y a NVIDIA Parakeet-TDT-CTC-110M; el script Python es Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la velocidad de inferencia sigue en optimización, por lo que conviene validar en producción antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Kirinki-110M-LiteRT
- Modelo base: https://huggingface.co/FeanorLabs/Kirinki-110M
- Archivos del repo: https://huggingface.co/mlboydaisuke/Kirinki-110M-LiteRT/tree/main
- Licencia: https://huggingface.co/mlboydaisuke/Kirinki-110M-LiteRT/blob/main/LICENSE
- Licencia Apache del script: https://huggingface.co/mlboydaisuke/Kirinki-110M-LiteRT/blob/main/LICENSE-APACHE
- NOTICE: https://huggingface.co/mlboydaisuke/Kirinki-110M-LiteRT/blob/main/NOTICE
- Dataset de validación citado (LibriSpeech dummy): https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
