# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky

## Resumen

sherpa-onnx-tiny-asr-zapformer-ky es una exportacion a ONNX del modelo de reconocimiento automatico del habla TinyASR (variante Zapformer) para el idioma kirguis (codigo `ky`), publicada por el usuario csukuangfj dentro del ecosistema sherpa-onnx. El modelo base es TelegramMessenger/TinyASR, concretamente el checkpoint conjunto kazajo-kirguis en precision float32, del que se han exportado los componentes encoder, decoder y joiner a grafos ONNX con cuantizacion dinamica a int8.

Su relevancia practica esta en que permite ejecutar ASR en kirguis en local, sin GPU dedicada, usando el runtime de ONNX Runtime a traves de sherpa-onnx, en escenarios de baja latencia y despliegue en dispositivos. El repositorio ocupa 0,3 GB, incluye ficheros FP32 e int8 y el vocabulario convertido a `tokens.txt`. No se detalla en la informacion disponible el numero de parametros ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder, decoder y joiner con cuantizacion dinamica ONNX); el modelo base TinyASR es una arquitectura tipo transducer, sin detalle publicado en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (grafos originales exportados) e int8 mediante cuantizacion dinamica de ONNX Runtime (`*.int8.onnx`) |
| Idiomas soportados | kirguis (`ky`); el checkpoint de origen es conjunto kazajo-kirguis (`kk-ky`) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.onnx` y `*.int8.onnx`), mas `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un export del checkpoint kk-ky de TelegramMessenger/TinyASR (SHA-256 `6748de2ff5ff57b2bd66dd311b00f47c011f0611f72989808fcb1d1514f58bb3`). La exportacion se realiza con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que separa encoder, decoder y joiner en grafos ONNX independientes y aplica cuantizacion dinamica de ONNX Runtime para generar las variantes int8 a partir de los grafos FP32. Ademas, convierte el fichero `tokens.json` del autor original a `tokens.txt` para su uso con sherpa-onnx.

No se dispone en la informacion proporcionada de datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas del modelo base. Tampoco se detalla la arquitectura interna de TinyASR mas alla de la nomenclatura Zapformer y de la presencia de encoder, decoder y joiner.

## Capacidades

- Reconocimiento automatico del habla en kirguis a partir de audio convertido a PCM de 16 bits.
- Inferencia local mediante ONNX Runtime y sherpa-onnx, con variantes cuantizadas int8 para reducir huella de memoria y coste computacional.
- Transcripcion de audio de un solo hablante o de conversaciones; no se especifica diarizacion.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni capacidades multimodales distintas del audio.
- El modelo base es multilingue (checkpoint kk-ky), pero esta exportacion esta etiquetada exclusivamente para `ky`.

## Casos de uso

- Transcripcion de audio en kirguis en aplicaciones de escritorio o moviles: el modelo se integra con sherpa-onnx y ONNX Runtime para transcribir ficheros WAV sin conexion, con la variante int8 para minimizar el consumo de memoria.
- Subtitulado y actas de reuniones en kirguis: el pipeline encoder-decoder-joiner permite procesar audio de forma incremental si el runtime lo soporta, adecuado para generar transcripciones de reuniones o entrevistas.
- Procesamiento por lotes de corpus de voz: para investigadores que necesitan transcribir colecciones de audio en kirguis (por ejemplo, datos tipo FLEURS) sin depender de servicios en la nube.
- Integracion en asistentes de voz locales: al ejecutarse en CPU con ONNX, puede alimentar comandos de voz o dictado en aplicaciones de escritorio y sistemas embebidos.
- Evaluacion de ASR de bajo recurso: util como linea base reproducible para comparar modelos en kirguis, dado que el repositorio incluye ficheros FP32 e int8 y el audio de prueba de FLEURS.
- Prototipado academico y docencia: facilita experimentar con modelos de reconocimiento de voz en lenguas turquicas de bajos recursos sin requerir infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta al no conocerse el numero de parametros. El repositorio ocupa 0,3 GB e incluye variantes FP32 e int8, por lo que la huella en memoria sera del orden de cientos de MB; la variante int8 reduce aproximadamente a la mitad el peso de los tensores respecto a FP32.
- GPU recomendadas: no se especifican; el modelo esta pensado para ONNX Runtime y puede ejecutarse en CPU. Cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede acelerar la inferencia, pero no hay datos publicados de rendimiento.
- Cabe en GPU de consumo: si, al tratarse de un modelo pequeno en ONNX; no se dispone de cifras exactas de VRAM por variante.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime directamente y, potencialmente, llama.cpp no aplica por no ser un modelo GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-tiny-asr-zapformer-ky | no disponible | no disponible | sin benchmarks publicados | GPL-3.0 | Hugging Face, ONNX |
| TelegramMessenger/TinyASR (checkpoint kk-ky) | no disponible | no disponible | sin datos en la informacion disponible | segun LICENSE del modelo base | Hugging Face, safetensors FP32 |
| Otros modelos ASR para kirguis | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere evaluacion legal, ya que distribuir el modelo o derivados puede obligar a liberar el codigo bajo GPL.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede producir palabras inexistentes o incorrectas, especialmente con ruido, acentos o audio de baja calidad; no hay datos publicados de WER.
- Cobertura linguistica limitada: etiquetado solo para kirguis (`ky`), aunque el checkpoint de origen es kk-ky; el rendimiento fuera de esos idiomas no esta documentado.
- Modelo base de investigacion: no se detalla el proceso de entrenamiento ni evaluaciones, por lo que la fiabilidad en produccion debe validarse con datos propios.
- Sin datos de parametros, contexto ni rendimiento: dificulta dimensionar infraestructura sin pruebas propias.
- La cuantizacion int8 puede degradar ligeramente la precision respecto a FP32; conviene comparar ambas variantes en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original kk-ky: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/kk-ky/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba FLEURS (ky_kg): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/ky_kg/audio/test.tar.gz
