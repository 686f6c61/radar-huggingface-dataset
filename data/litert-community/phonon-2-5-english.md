# litert-community/Phonon-2.5-English

## Resumen

Phonon-2.5-English (LiteRT) es la conversion cuantizada y empaquetada del modelo de reconocimiento automatico del habla FermionResearch/Phonon-2.5-English, realizada por la comunidad litert-community. Convierte audio a texto en ingles y se distribuye en formato TFLite optimizado para ejecutarse en dispositivos Android: NPU Hexagon (Snapdragon SM8850), GPU movil y CPU. El modelo base deriva de la arquitectura Parakeet con decodificacion TDT y mantiene el tokenizer de nvidia/parakeet-tdt-0.6b-v3.

Su relevancia hoy radica en el rendimiento en dispositivos: en la NPU del Galaxy S26 transcribe 179 veces mas rapido que el tiempo real (51x en GPU, 57x en CPU del mismo telefono; 27x en la GPU de un Pixel 11 Pro), con una tasa de error de palabras del 1,647 % en LibriSpeech test-clean, frente al 1,655 % de la ejecucion de referencia en float32 con PyTorch. El repositorio ocupa 3,8 GB e incluye el encoder en tres variantes (float16 para NPU y GPU, int8 para CPU), el front end log-mel, el decoder TDT, el tokenizer y un runner de linea de comandos para Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer + decoder TDT (Token-and-Duration Transducer), arquitectura Parakeet |
| Parametros totales | No disponible (tamano del repo: 3,8 GB; encoder f16: ~1,45 GB, i8: ~0,90 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 5, 7,5, 10, 15, 20, 25 y 30 s; audio largo se segmenta en ventanas consecutivas de 30 s (479.840 muestras a 16 kHz) |
| Tipos de cuantizacion | float16 (encoder para NPU/GPU), int8 por canal en capas lineales y convoluciones 1x1 (encoder CPU), int8 en decoder (predict y joint) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite (LiteRT); tokenizer en JSON; runner en C++ |

## Arquitectura y entrenamiento

El pipeline es: audio de 16 kHz mono -> ventanas de 30 s -> front end log-mel (pre-enfasis, STFT de 512 puntos, ventana Hann de 400 muestras, hop 160, 128 bins mel de tipo Slaney, log y normalizacion por ventana sobre los frames validos) -> encoder -> decodificacion TDT voraz -> texto. El encoder tiene una firma por longitud de ventana (`enc5` ... `enc30`) y produce salidas de dimension [1, T/8, 640]; en cada grafo se procesa el audio con la ventana mas corta que lo contiene, de modo que las ventanas mas cortas solo evitan trabajo de padding. Las capas lineales y convolucionales del encoder f16 almacenan pesos en float16, con entradas de LayerNorm reescaladas para evitar desbordamientos en aritmetica float16. La variante i8 usa pesos int8 con una escala por canal de salida en las capas lineales y en las dos convoluciones 1x1 de subsampling, con activaciones int8 calculadas en tiempo de ejecucion; las convoluciones depthwise y las 24 tablas de posicion relativa permanecen en float32.

El decoder TDT (`phonon25en_decoder_i8`, 17,9 MB) consta de una red de prediccion (`predict`) y una red conjunta (`joint`) que emite 8.198 logits: 8.193 de token (8192 = blank) y 5 de duracion (0-4 frames). La decodificacion comienza con blank y estado h/c a cero, toma el argmax de token y duracion en cada paso y termina con el token 3 (endoftext) o al alcanzar el ultimo frame valido (o tras 3.750 pasos). La conversion se hizo con litert-torch 0.9.4 para LiteRT 2.3.0; el archivo NPU esta compilado a priori con QAIRT 2.50 para el Hexagon de SM8850 y reutiliza una unica copia compilada de los pesos para las siete longitudes de ventana. No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio de 16 kHz mono a texto).
- Decodificacion TDT con duraciones explicitas por token, sin modelo de lenguaje externo.
- Ejecucion acelerada en NPU Hexagon (SM8850), GPU movil y CPU de smartphones Android; tambien en CPU de escritorio desde Python.
- Ejecucion con pipeline multihilo en el runner Android (`--pipeline 2`), con hasta dos ventanas en cola y solapamiento entre front end, encoder y decoding.
- Entrada de audio de duracion arbitraria mediante segmentacion en ventanas consecutivas de 30 s.
- Sin capacidad de traduccion, vision, tool calling ni agentes: es un modelo unicamente ASR.

## Casos de uso

- Dictado offline en Android: el modelo corre en NPU/GPU del propio telefono con 179x/51x respecto al tiempo real, lo que permite transcripcion en streaming de notas de voz sin conexion, usando la ventana de 5 s para minimizar latencia y la de 30 s para grabaciones largas.
- Subtitulado de videos en ingles: procesado por lotes con el runner `--pipeline 2` sobre archivos completos, aprovechando el solapamiento de ventanas para transcripciones de varias horas en una sola pasada.
- Asistentes de voz on-device: dictado de comandos y entrada de texto en aplicaciones Android sin enviar audio a la nube, empotrando los TFLite directamente en la app via LiteRT C API.
- Transcripcion de reuniones: archivos de audio en ingles entregados en ventanas de 30 s y unidas con un espacio; el WER de 1,647 % en LibriSpeech test-clean lo hace util para actas con post-edicion ligera.
- Pipelines de analisis de audio en servidor: ejecucion en CPU de escritorio desde Python con las variantes i8, adecuada para transcripcion por lotes donde no hay GPU disponible.
- Prototipado de ASR en movil: como referencia reproducible en Android, ya que el repo incluye runner C++ (`ultra_asr_runner_p7.cc`), script de compilacion (`build_android.sh`) y `tdt_text.py` para convertir token ids a texto.
- Benchmarking de aceleradores: la comparativa NPU/GPU/CPU por dispositivo (S26, Pixel 11 Pro) sirve para medir el comportamiento de QAIRT y LiteRT en nuevos SoCs.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER (LibriSpeech test-clean) | 1,647 % | NPU del Galaxy S26 |
| WER (LibriSpeech test-clean) | 1,655 % | Referencia float32 en PyTorch |
| Velocidad respecto al tiempo real | 179x | NPU del Galaxy S26 (SM8850) |
| Velocidad respecto al tiempo real | 51x | GPU del Galaxy S26 |
| Velocidad respecto al tiempo real | 57x | CPU del Galaxy S26 |
| Velocidad respecto al tiempo real | 27x | GPU del Pixel 11 Pro |
| Consumo pico de memoria | 1,63 GB | Runner en NPU, Galaxy S26 (12 GB) |
| Consumo pico de memoria | 3,63 GB | Runner en GPU, Galaxy S26 |
| Consumo pico de memoria | 6,09 GB | Runner en CPU, Galaxy S26 (Android cerro 20 apps en segundo plano) |
| Consumo pico de memoria | 2,40 GB / 6,16 GB | GPU / CPU, Pixel 11 Pro (16 GB), sin apps cerradas |
| Equivalencia de tokens | 658 ventanas, 655 enunciados | Mismos tokens, frames y duraciones con `--pipeline 2` y `--pipeline 0` (variante i8 en CPU de Mac) |

No se han publicado otros resultados de benchmarks (como MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: encoder f16 ~1,45 GB en disco, i8 ~0,90 GB, NPU compilado ~1,40 GB; con mel, decoder y tokenizer el total es 1,44 GB (NPU), 1,48 GB (GPU) y 0,94 GB (CPU). En ejecucion, el pico del runner fue de 1,63 GB (NPU), 3,63 GB (GPU) y 6,09 GB (CPU) en el Galaxy S26, y de 2,40 GB (GPU) y 6,16 GB (CPU) en el Pixel 11 Pro.
- GPU recomendadas: GPU moviles Adreno de Snapdragon SM8850 (Galaxy S26) y Tensor/PowerVR del Pixel 11 Pro, ambas con la variante f16; computacion en CPU de escritorio desde Python con la variante i8.
- Compatibilidad con GPU de consumo: el modelo no esta pensado para GPU de escritorio como las RTX; la model card solo documenta ejecucion en telefono (NPU/GPU/CPU) y en CPU de escritorio/Mac desde Python.
- Opciones de despliegue: LiteRT 2.3.0 con QAIRT 2.50 en Android (runner C++ incluido: `ultra_asr_runner_p7.cc` y `build_android.sh`), conversacion desde litert-torch 0.9.4, Python en escritorio para CPU, y `tokenizer.json` en el host con `tdt_text.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 179x / 51x / 57x respecto al tiempo real en NPU/GPU/CPU del Galaxy S26, y 27x en GPU del Pixel 11 Pro; no se da latencia absoluta ni throughput en tokens por segundo.
- Carga de memoria: la variante menor en disco no es la mas ligera en ejecucion; la CPU requirio 6,09 GB y que Android cerrase apps en segundo plano.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Idioma | Licencia | Ejecucion en dispositivo |
|---|---|---|---|---|---|---|
| litert-community/Phonon-2.5-English | ASR TDT (Parakeet) en TFLite | No disponible (repo 3,8 GB) | Ventanas de 5-30 s, audio largo por segmentos | Ingles | CC-BY-4.0 | Si: NPU, GPU y CPU Android; Python en CPU |
| FermionResearch/Phonon-2.5-English | ASR TDT (modelo base) | No disponible | No disponible | Ingles | No disponible | No disponible |
| nvidia/parakeet-tdt-0.6b-v3 | ASR TDT | ~600 M (por nombre de modelo) | No disponible | Ingles | No disponible | No disponible (referencia por tokenizer compartido) |

No se ha proporcionado informacion de otros modelos comparables; la comparativa se limita a los modelos citados en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue ni traduccion.
- Corte a 30 s: el audio largo se corta en puntos fijos, no en pausas; en un clip de 38 s de VoxPopuli la referencia PyTorch, la NPU y la GPU pierden las 13 palabras alrededor del corte. Las ventanas de menos de 320 muestras (dos frames mel) se descartan.
- Concatenacion simple: los textos de ventana se unen con un espacio, sin realineamiento ni puntuacion entre ventanas.
- La salida del encoder en filas posteriores a los frames validos es indefinida; los consumidores deben respetar `mel_mask` y `frame_mask`.
- El token 3 (endoftext) no se marca como flag (la model card se interrumpe en ese punto); hay que tener cuidado al interpretar tokens especiales al decodificar.
- Consumo de memoria en CPU movil elevado (6,09 GB en un Galaxy S26 de 12 GB, con cierre de apps en segundo plano): la variante int8 en disco no implica menor uso de memoria en ejecucion.
- Riesgo de alucinacion y errores en audio ruidoso o con acentos no ingleses: no se proporcionan datos fuera de LibriSpeech test-clean.
- El archivo NPU esta compilado especificamente para el Hexagon de SM8850 con QAIRT 2.50; no es portable a otros SoCs.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no se indican restricciones adicionales del modelo base.
- No hay datos sobre sesgos del modelo ni sobre conjuntos de evaluacion mas alla de LibriSpeech test-clean.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Phonon-2.5-English
- Modelo base: https://huggingface.co/FermionResearch/Phonon-2.5-English
- Tokenizer de referencia: nvidia/parakeet-tdt-0.6b-v3 (sin URL en la informacion proporcionada)
- Librerias y herramientas citadas: litert-torch 0.9.4, LiteRT 2.3.0, QAIRT 2.50, `transformers` (ParakeetFeatureExtractor)
- No se proporcionan enlaces adicionales a papers, blogs, repositorios de codigo ni demos en la informacion disponible.
