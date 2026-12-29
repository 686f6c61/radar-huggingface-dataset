# Danka1978/whisper-large-v3-turbo-he-ggml-q8

## Resumen

`Danka1978/whisper-large-v3-turbo-he-ggml-q8` es una version cuantizada a 8 bits del modelo de reconocimiento automatico del habla (ASR) Whisper large-v3-turbo afinado para hebreo por ivrit.ai, distribuida en formato GGML para su uso con whisper.cpp. No es un entrenamiento nuevo: es una conversion de pesos del fichero GGML de 16 bits publicado por ivrit.ai (`ggml-model.bin`, 1.624.555.275 bytes) a cuantizacion `q8_0` mediante la herramienta `quantize` de whisper.cpp 1.9.6.

La relevancia de esta ficha es practica: reduce el peso del fichero de 1,62 GB a 874.188.075 bytes (0,87 GB) con un unico fichero, manteniendo la arquitectura y los pesos originales de Whisper large-v3-turbo orientados a transcripcion en hebreo. Al estar en GGML, se puede ejecutar en CPU con whisper.cpp, lo que permite desplegar transcripcion en hebreo sin GPU y con un binario ligero.

El modelo base es una variante turbo de Whisper large-v3 (arquitectura encoder-decoder tipo transformer con decodificador reducido respecto a large-v3), afinada por ivrit.ai sobre datos de hebreo. La licencia es Apache-2.0 y el repositorio apenas ocupa 0,9 GB. Los datos concretos de parametros, tokens de entrenamiento y composicion del dataset no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s tipica en Whisper) |
| Tipos de cuantizacion | q8_0 (8 bits), convertido con whisper.cpp 1.9.6 |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGML (`ggml-model-q8_0.bin`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante large-v3-turbo: un encoder y un decoder de tipo transformer entrenados para transcripcion de audio a texto, con la reduccion de capas del decoder caracteristica de las variantes turbo. El afinado para hebreo corresponde a ivrit.ai sobre el checkpoint large-v3-turbo; esta ficha no aporta ese entrenamiento, solo realiza la cuantizacion.

La unica transformacion documentada es el paso a `q8_0` del fichero GGML de 16 bits de ivrit.ai con la herramienta `quantize` de whisper.cpp 1.9.6. El autor indica explicitamente que "nada mas fue cambiado" y que no hubo entrenamiento adicional. El fichero resultante es `ggml-model-q8_0.bin`, de 874.188.075 bytes, con SHA-256 `123a936e686b06d45b52dc1790251a1418841352ca94079ae643d57893ffc9a6`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni circuitos de RLHF/DPO empleados por ivrit.ai.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hebreo con Whisper large-v3-turbo.
- Soporte de decodificacion en whisper.cpp mediante la CLI `whisper-cli`.
- Ejecucion en CPU sin GPU por el formato GGML cuantizado a 8 bits.
- Transcripcion de audio de ventana de 30 segundos, con opciones de idioma (`-l he`).
- No se documentan capacidades de tool calling, agentes, vision ni audio-vision en la informacion disponible.
- Capacidad multilingue limitada al idioma declarado: hebreo (`he`).

## Casos de uso

- Transcripcion de podcasts y entrevistas en hebreo: ejecucion local con `whisper-cli -m ggml-model-q8_0.bin -l he -f audio.wav` sobre ficheros de audio, sin depender de servicios externos.
- Subtitulado offline en hebreo: integracion en scripts que segmentan audio y generan subtitulos SRT/VTT de forma local con el fichero de 0,87 GB.
- Investigacion lingüistica y corpus de habla: generacion de transcripciones en hebreo en entornos de CPU sin GPU, gracias a la cuantizacion q8_0.
- Pipelines de transcripcion en servidores sin acelerador grafico: despliegue en CPUs Xeon/ARM usando whisper.cpp y el formato GGML.
- Prototipado de asistentes de voz en hebreo: pruebas locales de ASR en entornos de desarrollo sin infraestructura GPU.
- Archivado de contenido audiovisual en hebreo a bajo coste: transcripcion batch en una sola maquina, con un modelo de menos de 1 GB y licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Con 8 bits (`q8_0`), el fichero ocupa 874.188.075 bytes; la VRAM estimada para inferencia depende del encoder/decoder y de la ventana de audio, pero no se proporciona una cifra concreta en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Ejecucion en GPU de consumo: no disponible; el uso documentado es con whisper.cpp, que permite ejecucion en CPU.
- Opciones de despliegue: whisper.cpp (documentado con `whisper-cli`); otras opciones como vLLM, Ollama o TGI no estan indicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponible |
|---|---|---|---|---|---|
| Danka1978/whisper-large-v3-turbo-he-ggml-q8 | no disponible | no disponible | Apache-2.0 | GGML q8_0 | Si |
| ivrit-ai/whisper-large-v3-turbo-ggml (base, 16 bits) | no disponible | no disponible | no disponible en esta ficha | GGML 16 bits | Si |
| Whisper large-v3-turbo (multilingue general) | no disponible | no disponible | no disponible en esta ficha | no disponible | Si |

No se dispone de datos de rendimiento comparados en la informacion proporcionada, por lo que la comparativa se limita a disponibilidad, licencia y formato.

## Limitaciones y advertencias

- Solo declara soporte para hebreo (`he`); no se documenta rendimiento en otros idiomas.
- La cuantizacion q8_0 introduce una perdida de precision frente al fichero de 16 bits original, no cuantificada en la informacion disponible.
- No se ha realizado entrenamiento adicional; la calidad depende del checkpoint de ivrit.ai.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente en audio con ruido o hablantes no nativos.
- Licencia Apache-2.0: permite uso comercial, pero debe respetarse la atribucion a ivrit.ai y los terminos de la licencia.
- El fichero es una conversion no oficial; conviene verificar el SHA-256 publicado antes de desplegarlo en produccion.
- Sin resultados de benchmarks publicados, no hay evidencia en esta ficha de la calidad de transcripcion en hebreo.

## Enlaces

- Hugging Face: https://huggingface.co/Danka1978/whisper-large-v3-turbo-he-ggml-q8
- Repositorio base (ivrit.ai): https://huggingface.co/ivrit-ai/whisper-large-v3-turbo-ggml
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
