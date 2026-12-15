# Maximilian228/Geode-STT-whisper-turbo-fa

## Resumen

Geode-STT-whisper-turbo-fa es un paquete de reconocimiento automatico del habla (ASR) en formato sherpa-onnx, derivado del fine-tune persa de Whisper large-v3-turbo publicado por givia. Lo distribuye Maximilian228 como componente de la aplicacion Android Geode, que lo utiliza como uno de sus reconocedores de voz en local y sin conexion. El modelo convierte audio en texto para persa (fa) e ingles (en) y esta pensado para ejecutarse en el propio dispositivo, no en servidores.

Tecnicamente es un Whisper large-v3-turbo (arquitectura encoder-decoder transformer de OpenAI) cuyos pesos se han convertido de vuelta al formato de openai-whisper y exportado con los scripts de sherpa-onnx en modo turbo, con cuantizacion int8 (MatMul QInt8) para los ficheros ONNX. El repositorio ocupa aproximadamente 1,0 GB e incluye `turbo-encoder.int8.onnx`, `turbo-decoder.int8.onnx` y `turbo-tokens.txt`.

Su relevancia es practica: demuestra un flujo completo de fine-tune comunitario en persa, conversion a ONNX y despliegue en movil con sherpa-onnx, con metricas medidas de WER y de consumo de memoria en un telefono de gama media (Redmi Note 9 Pro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) |
| Parametros totales | no disponible (no se indica el recuento exacto en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no se explicita en la ficha) |
| Tipos de cuantizacion | int8 (MatMul QInt8) en los ficheros ONNX; pesos fp16 de referencia en el modelo base |
| Idiomas soportados | persa (fa), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (sherpa-onnx): `turbo-encoder.int8.onnx`, `turbo-decoder.int8.onnx`, `turbo-tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un Whisper large-v3-turbo, es decir, la variante turbo del encoder-decoder de OpenAI, con un decoder reducido respecto a large-v3. Sobre esa base, givia realizo un fine-tune para persa (`givia/whisper-large-v3-turbo-persian`, revision `9626d38558`), que es el punto de partida de este paquete. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La conversion la realiza el proyecto Geode: los pesos de Hugging Face se mapean de vuelta al layout de openai-whisper y se exportan con `scripts/whisper/export-onnx.py` en modo `--model turbo`, generando ficheros ONNX con cuantizacion int8. El autor indica que el pack fp16 no es viable en el runtime CPU de sherpa-onnx porque ONNX Runtime lo promociona a mayor precision (medido en Parakeet: 3,5 veces mas lento y 3,3 GB de pico), por lo que se distribuye la version int8. Los pesos exactos en fp16 se usan dentro del motor propio de Geode.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en persa e ingles.
- Ejecucion en local y sin conexion en Android mediante sherpa-onnx.
- Inferencia en CPU con cuantizacion int8, apta para dispositivos moviles.
- Integracion en la app Geode para entrada de voz en el chat, conversacion manos libres y lectura de respuestas en voz alta (esta ultima via TTS, no parte de este pack).
- No se documentan capacidades de traduccion, diarizacion de hablantes, marcas de tiempo ni tool calling en la informacion disponible.

## Casos de uso

- Dictado por voz en aplicaciones Android: el pack se carga en memoria solo mientras se usa y transcribe en el dispositivo, lo que permite dictar texto en persa o ingles sin enviar audio a la nube.
- Asistentes conversacionales offline: integrado en Geode, alimenta la entrada de voz del chat y la conversacion manos libres, manteniendo la privacidad al no salir el audio del telefono.
- Subtitulado o transcripcion de notas de voz: con un RTF medido de 2,05 en un Redmi Note 9 Pro, un clip de 10 s se transcribe en unos 20 s, adecuado para notas cortas en movilidad.
- Aplicaciones de accesibilidad: permite dictar mensajes o comandos a usuarios con dificultades para escribir en persa o ingles.
- Prototipado de ASR en persa con sherpa-onnx: el formato ONNX y los ficheros de tokens permiten desplegar el modelo en escritorio o servidor con el runtime de sherpa-onnx sin reentrenar.
- Evaluacion de fine-tunes comunitarios: sirve como referencia reproducible (WER 8,38 en FLEURS fa con int8) para comparar variantes de Whisper turbo en persa.

## Benchmarks y rendimiento

| Idioma | Metrica | Error % | Enunciados | Medido como |
|---|---|---|---|---|
| fa | WER | 8,38 | 30 | sherpa-onnx int8, ficheros del pack, CPU |

El autor indica que la cuantizacion int8 cuesta 2,3 puntos de WER frente a los pesos fp16 (fa 6,08 en GPU). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de ASR.

Rendimiento en movil (Redmi Note 9 Pro, sherpa-onnx v2.0.1 CLI, 4 hilos; misma grafica y tamano que whisper-turbo-uk):

| Carga (s) | RTF (clip de 10 s) | RSS pico (VmHWM) MB |
|---|---|---|
| 4,4 | 2,05 | 1384 |

## Requisitos de hardware

- VRAM/RAM estimada: pico de 1384 MB de RSS en CPU movil con int8 (medido en Redmi Note 9 Pro); en escritorio o servidor el consumo dependera del runtime y del lote.
- GPU recomendadas: no se especifican; el pack esta orientado a CPU. El modelo base fp16 se midio en GPU (WER 6,08 en fa) sin detallar el hardware.
- Cabe en GPU de consumo: no disponible como dato medido; al ser un Whisper turbo int8 de ~1 GB de repo, es plausible en GPUs consumer, pero no hay cifras en la informacion proporcionada.
- Opciones de despliegue: sherpa-onnx (CLI y runtime movil), con ficheros ONNX y `turbo-tokens.txt`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput: RTF 2,05 en CPU movil de gama media (4 hilos), carga de 4,4 s. No hay datos de throughput en servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-STT-whisper-turbo-fa (este) | no disponible (Whisper large-v3-turbo) | no disponible | WER fa 8,38 (int8, FLEURS, 30 enunciados) | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| givia/whisper-large-v3-turbo-persian | no disponible (Whisper large-v3-turbo) | no disponible | WER fa 6,08 en fp16 GPU (segun el autor) | CC-BY-4.0 | Hugging Face |
| Whisper large-v3-turbo (OpenAI) | no disponible en la informacion | no disponible | no disponible | MIT | OpenAI / Hugging Face |
| whisper-turbo-uk (pack Geode) | no disponible | no disponible | no disponible (misma grafica y tamano) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion int8 degrada el WER en persa en 2,3 puntos frente a fp16 (8,38 frente a 6,08), lo que puede afectar a transcripciones con ruido o acentos.
- La evaluacion se hizo con solo 30 enunciados de FLEURS en fa; la muestra es pequena y no hay datos publicados para ingles.
- El pack esta disenado para el runtime CPU de sherpa-onnx; la version fp16 no es viable en ese runtime segun el autor.
- El consumo pico de memoria (1384 MB) cuenta dentro del limite de memoria de la app en Android, lo que puede ser restrictivo en dispositivos con poca RAM.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribucion a OpenAI (Whisper, MIT), a givia (fine-tune persa) y al proyecto Geode (conversion).
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de persa e ingles; el modelo no debe asumirse valido para otros idiomas.
- Al ser un modelo de ASR, no realiza razonamiento ni generacion de texto libre; su salida es la transcripcion del audio.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-STT-whisper-turbo-fa
- Modelo base: https://huggingface.co/givia/whisper-large-v3-turbo-persian
- Geode: https://geode.tifu.xyz
- Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
