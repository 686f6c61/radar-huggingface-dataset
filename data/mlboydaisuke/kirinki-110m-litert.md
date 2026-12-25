# mlboydaisuke/Kirinki-110M-LiteRT

## Resumen

Kirinki-110M-LiteRT es la conversion a formato LiteRT (`.tflite`) de la parte de reconocimiento de voz del modelo Kirinki-110M, un sistema de speech-to-text en ingles elaborado por Feanor Labs / Auri sobre NVIDIA Parakeet-TDT-CTC-110M. El paquete, publicado por el usuario mlboydaisuke, incluye el encoder con su cabeza CTC y el decodificador TDT (red de prediccion y joint) en pesos de 16 bits en coma flotante, junto con un script de Python que convierte un WAV de 16 kHz en texto. No se ha reentrenado nada: unicamente se han convertido los pesos y se ha dividido el encoder del resto del decodificador.

La relevancia de esta ficha radica en que permite ejecutar un ASR de ~110 millones de parametros en dispositivos moviles o en CPU sin necesidad de PyTorch ni de dependencias de NVIDIA. El autor incluye dos variantes del encoder: una para CPU y otra reescrita para que todas sus operaciones corran en la GPU de un telefono mediante el delegado GPU de LiteRT. El encoder procesa ventanas de hasta 15 segundos (mel de 80 bandas, 1501 frames) y produce 188 frames de 512 dimensiones mas los logits CTC de 1025 clases. Para audio mas largo se usa un esquema de ventanas solapadas de 15 segundos cada 13 segundos.

La publicacion es reciente (diciembre de 2026) y de nicho: 79 descargas y sin likes en el momento de redactar la ficha. Su licencia CC BY 4.0 facilita el uso comercial con atribucion, lo que la hace interesante para integraciones en aplicaciones moviles de transcripcion en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Parakeet-TDT-CTC (transformer conformer) con cabeza CTC y decodificador TDT (prediction network + joint); convertido a LiteRT |
| Parametros totales | 110M (modelo base Kirinki-110M); ~110M en los ficheros .tflite |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; ventana de audio de 15 s por paso, con solapamiento de 2 s cada 13 s para audio mas largo |
| Tipos de cuantizacion | Float16 (pesos de 16 bits en coma flotante); no se distribuyen versiones int8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY 4.0 (pesos y ficheros de datos); el script `kirinki_litert.py` bajo Apache 2.0 |
| Formato de pesos | `.tflite` (LiteRT); ficheros `kirinki_encoder_ctc_fp16.tflite` (224 MB), `kirinki_encoder_ctc_gpu_fp16.tflite` (218 MB), `kirinki_decoder_fp16.tflite` (7,9 MB), `kirinki_joint_fp16.tflite` (2,8 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Parakeet-TDT-CTC-110M, un sistema de reconocimiento de voz de extremo a extremo que combina un encoder con cabeza CTC y un decodificador TDT (Token-and-Duration Transducer). Kirinki-110M anade encima una capa de formateo de texto (Kirinki-Edit-14M) que, segun la model card, no se incluye en esta conversion. El encoder acepta caracteristicas mel de 80 bandas con forma `[1,80,1501]` (equivalentes a 15 segundos a 16 kHz) y una mascara de frames `[1,188]`, y devuelve frames `[1,188,512]` y logits CTC crudos `[1,188,1025]`. El decodificador TDT ejecuta la red de prediccion una vez por token emitido y el joint en cada paso de decodificacion.

Esta publicacion no entrena ningun modelo nuevo: convierte los pesos originales a float16 en formato LiteRT, separa el encoder de la red de prediccion y del joint, y genera una segunda variante del encoder reescrita para que todas sus operaciones (4.850 operaciones, segun las comprobaciones del autor) se ejecuten en la GPU de un telefono. Para audio mas largo que 15 segundos, el script aplica ventanas de 15 segundos desplazadas cada 13 segundos y fusiona el solapamiento de 2 segundos por tiempos de cada pieza de palabra. No se han publicado datos de tokens de entrenamiento ni de composicion del dataset en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en ingles a partir de ficheros WAV de 16 kHz.
- Decodificacion TDT (por defecto, `--decode tdt`) y decodificacion CTC alternativa usando la cabeza del encoder (`--decode ctc`).
- Procesamiento de audio de hasta 15 segundos por ventana; el script gestiona audio mas largo con solapamiento de 2 s cada 13 s.
- Ejecucion en CPU (x86-64 en Linux verificado, y CPU de telefono) y en GPU movil mediante el delegado GPU de LiteRT.
- Sin soporte de tool calling, agentes, vision, audio bidireccional ni generacion de texto libre: es un modelo puramente de ASR.
- Sin capacidades multilingues: solo ingles.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles: el encoder GPU de 218 MB cabe en un telefono y ejecuta todas las operaciones en la GPU; util para apps de notas que transcriben grabaciones de menos de 15 segundos.
- Subtitulado offline de clips cortos en ingles: integrable en una app de escritorio con Python 3.12 y `ai-edge-litert==2.4.1`, procesando WAV de 16 kHz de hasta 15 segundos por ventana.
- Dictado por voz en entornos sin acceso a red: al ser un paquete `.tflite` autocontenido, se despliega embebido y no requiere llamadas a servicios externos.
- Procesamiento por lotes de audios en servidores CPU: el encoder `kirinki_encoder_ctc_fp16.tflite` (224 MB) funciona en CPU x86-64 sin GPU y se puede usar como paso de transcripcion en pipelines de datos.
- Prototipado de ASR en investigacion: el autor documenta comparaciones contra el original en PyTorch (0 ediciones de palabra en 382 palabras para ventanas equivalentes), lo que permite usar la version LiteRT como referencia ligera.
- Transcripcion de audios largos por ventanas: el script aplica ventanas de 15 s con 2 s de solapamiento, valido para grabaciones de hasta 71 segundos segun las pruebas del autor (aunque con 10-14 ediciones de palabra respecto al original en modo ventana unica).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, WER sobre LibriSpeech completo, etc.) en la informacion disponible. Las unicas metricas publicadas son comparaciones de similitud textual entre la version LiteRT y el original en PyTorch:

| Prueba | Resultado |
|---|---|
| Linux x86-64 CPU, 9 audios de LibriSpeech (1-71 s), ambas cabezas | 0 ediciones de palabra en 382 palabras frente al original con las mismas ventanas |
| Ventana unica vs. procesamiento completo del original | 10 ediciones de palabra de 67 palabras (audio de 29 s); 14 de 168 (audio de 71 s) |
| Pixel 11 Pro, audio de 5,9 s, encoder CPU (decodificador en Linux) | Texto identico al de Linux |
| Pixel 11 Pro, audio de 5,9 s, encoder GPU (4.850 operaciones en GPU) | Texto identico al de Linux |

## Requisitos de hardware

- VRAM/RAM de inferencia: el encoder ocupa ~224 MB (CPU) o ~218 MB (GPU) en float16; decoder y joint suman ~10,7 MB. El pico en ejecucion incluye los tensores intermedios de 188 frames x 512 dimensiones, del orden de unos pocos MB.
- GPU recomendadas: no se especifican GPU de servidor; el autor verifica Pixel 11 Pro (GPU movil con delegado LiteRT). En CPU x86-64 funciona sin GPU.
- Cabe en GPU de consumo: si, por consumo de memoria; no hay mediciones publicadas en RTX 4090, A100, H100 ni similares. La ejecucion GPU esta orientada a moviles y no se ha documentado para CUDA.
- Opciones de despliegue: `ai-edge-litert==2.4.1` con Python 3.12 y `huggingface_hub`; `kirinki_litert.py` ejecuta el flujo CPU + decodificador; para GPU movil hay que cargar `kirinki_encoder_ctc_gpu_fp16.tflite` con el delegado GPU en la app propia (el script no lo usa).
- Latencia y throughput: no disponibles; la model card indica que la velocidad sigue en optimizacion. Advertencia del autor: el encoder GPU es lento si se ejecuta en CPU, por lo que en CPU debe usarse `kirinki_encoder_ctc_fp16.tflite`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Kirinki-110M-LiteRT | 110M | Ventanas de 15 s, solapamiento 2 s | Ingles | CC BY 4.0 (Apache 2.0 el script) | `.tflite` fp16 | Hugging Face, 79 descargas |
| FeanorLabs/Kirinki-110M (original) | 110M | Igual, mas formateo Kirinki-Edit-14M | Ingles | No disponible en esta ficha | PyTorch (inferido de la model card) | Hugging Face (base) |
| NVIDIA Parakeet-TDT-CTC-110M | 110M | No disponible en la ficha | Ingles | No disponible en esta ficha | No disponible | Modelo de referencia de NVIDIA |
| Whisper (variantes pequenas) | ~39M a ~244M | 30 s por ventana | Multilingue | MIT (no verificado en esta ficha) | Diversos | Amplia |

Comparacion orientativa: frente al original Kirinki-110M, esta version pierde el modulo de formateo (Kirinki-Edit-14M) pero reduce el peso y habilita despliegue en movil. Frente a Parakeet-TDT-CTC-110M, no hay cambios de arquitectura ni reentrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser solo ingles y basado en datos de entrenamiento no publicados, el rendimiento en acentos no estandar no esta verificado.
- Riesgo de alucinacion: el autor advierte que al unir ventanas puede repetirse una palabra o parte de ella en la zona de solapamiento; frente al original procesado sin ventanas hay 10 ediciones de palabra cada 67 palabras y 14 cada 168.
- Limitacion de idioma: solo ingles (`en`); un audio en otro idioma no esta soportado.
- Limitacion de contexto de audio: el encoder procesa como maximo 15 segundos; audios mas largos dependen del esquema de ventanas del script y de su heuristica de fusion.
- Requisito estricto de entrada: solo WAV a 16 kHz; otro sample rate aborta con "Expected 16000 Hz WAV audio".
- Licencia: CC BY 4.0 obliga a atribuir a Feanor Labs / Auri y a NVIDIA (Parakeet); el script `kirinki_litert.py` es Apache 2.0. Uso comercial permitido con atribucion, pero conviene revisar los ficheros LICENSE, LICENSE-APACHE y NOTICE del repositorio.
- Advertencia de rendimiento: el encoder GPU es lento en CPU; usar siempre `kirinki_encoder_ctc_fp16.tflite` en CPU.
- No se incluye Kirinki-Edit-14M ni el formateo de texto original; la salida es texto ASR sin esa capa.
- El paquete no esta pensado para tool calling, generacion de texto ni agentes: es exclusivamente ASR.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Kirinki-110M-LiteRT
- Modelo base: https://huggingface.co/FeanorLabs/Kirinki-110M
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Ficheros del repositorio: `kirinki_encoder_ctc_fp16.tflite`, `kirinki_encoder_ctc_gpu_fp16.tflite`, `kirinki_decoder_fp16.tflite`, `kirinki_joint_fp16.tflite`, `kirinki_litert.py`, `preprocessor.json`, `mel_filterbank.npy`, `window.npy`, `pieces.json`, `LICENSE`, `LICENSE-APACHE`, `NOTICE`
- Dataset de evaluacion citado: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
