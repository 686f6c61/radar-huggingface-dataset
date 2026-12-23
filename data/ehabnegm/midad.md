# ehabnegm/Midad

## Resumen

Midad (مِداد, "tinta" en arabe) es un modelo de reconocimiento automatico del habla (ASR) especializado en arabe egipciano, desarrollado por el usuario ehabnegm. Se construye sobre el encoder FastConformer Large de NVIDIA (`nvidia/stt_ar_fastconformer_hybrid_large_pc_v1.0`) al que se anade una nueva cabeza de decodificacion CTC entrenada con datos de arabe egipciano. Con 115,6 millones de parametros, el modelo resuelve la transcripcion offline de voz en dialecto egipciano, un nicho mal cubierto por los modelos multilingues genericos.

Su relevancia radica en la combinacion de precision y eficiencia: reduce un 31 % los errores de palabra frente a Whisper-large-v3 en voz egipciana limpia (WER 11,6 % frente a 16,9 %) con 13 veces menos parametros, y ofrece una exportacion ONNX cuantizada a 4 bits de solo 73 MB que procesa una hora de audio en 53 segundos en CPU. El modelo emplea un tokenizador SentencePiece con vocabulario de 1024 unidades entrenado sobre texto egipciano, funciona a 16 kHz mono y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (Large) encoder + decoder CTC |
| Parametros totales | 115,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el grafo ONNX admite hasta ~40 s por pasada, con segmentacion automatica para audio mas largo |
| Tipos de cuantizacion | 4 bits (pesos de matriz) + 8 bits (pesos de convolucion) en `midad.q4.onnx`; fp32 en `midad.onnx` |
| Idiomas soportados | Arabe egipciano (arz) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`midad.q4.onnx`, `midad.onnx`), NeMo (`midad.nemo`) |
| Frecuencia de muestreo | 16 kHz mono (audio de 8 kHz reescalado) |
| Tokenizador | SentencePiece, vocabulario 1024 |
| Decodificacion | CTC greedy, sin modelo de lenguaje externo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer Large de NVIDIA: un encoder de convoluciones y atencion con reduccion de secuencia, inicializado (warm-start) desde el checkpoint `nvidia/stt_ar_fastconformer_hybrid_large_pc_v1.0`, al que se anade una cabeza CTC nueva y un tokenizador SentencePiece de 1024 tokens entrenado especificamente sobre texto egipciano. La decodificacion es CTC greedy sin modelo de lenguaje externo, lo que simplifica el despliegue.

El entrenamiento se realizo sobre aproximadamente 500 horas de arabe egipciano filtradas por calidad: voz conversacional y telefonica, podcasts y discurso de larga duracion, lectura y corpus publicos egipcios. Las transcripciones de referencia se generaron automaticamente con sistemas ASR mas potentes y se filtraron descartando segmentos de baja confianza o desalineados; al no ser etiquetas humanas, persiste cierto ruido en las etiquetas. No se mencionan tecnicas de RLHF ni DPO, ya que se trata de un modelo ASR y no de un modelo generativo.

## Capacidades

- Transcripcion de voz a texto en arabe egipciano, con salida en texto arabe normalizado.
- Funcionamiento completamente offline, sin dependencias de red.
- Inferencia en CPU y GPU mediante ONNX Runtime, sin necesidad de NeMo.
- Procesamiento por lotes (batched) en GPU para alto rendimiento.
- Segmentacion automatica de audio largo en puntos de silencio para el grafo ONNX.
- Salida ya normalizada (WER bruto igual al WER normalizado), lo que simplifica el postprocesado.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo ASR).

## Casos de uso

- Dictado y notas de voz offline: el modelo transcribe grabaciones de voz egipciana en un dispositivo sin conexion gracias al export ONNX de 73 MB, ideal para aplicaciones moviles o de escritorio con privacidad de datos.
- Subtitulado de contenido en dialecto egipciano: su WER de 11,6 % en voz limpia y 18,6 % en conversaciones lo hace adecuado para generar subtitulos de videos, podcasts y series en arabe egipciano.
- Reconocimiento de primera pasada en pipelines ASR: al procesar una hora de audio en 3,5 s en GPU, sirve como reconocedor rapido inicial cuyos resultados se refinan despues con un modelo mayor.
- Interfaces de voz para atencion al cliente: permite transcribir llamadas telefonicas egipcianas en tiempo real o en diferido, aunque el rendimiento baja en audio telefonico de banda estrecha y ruidoso.
- Transcripcion de podcasts y discurso largo: la segmentacion automatica a partir de 30 s permite procesar grabaciones extensas sin intervencion manual.
- Aplicaciones de accesibilidad para hablantes de arabe egipciano: conversion de voz a texto en tiempo real en CPU (68x tiempo real con 8 hilos) para personas con discapacidad auditiva.
- Analisis de corpus conversacionales: investigacion en linguistica o sociologia que requiera transcribir entrevistas en dialecto egipciano con un modelo ligero y de licencia abierta.

## Benchmarks y rendimiento

Resultados publicados por el autor, con la misma normalizacion de texto para ambos sistemas (plegado de alef/ya/ta-marbuta, eliminacion de diacriticos y puntuacion):

| Conjunto de prueba | Midad WER | Whisper-large-v3 WER | Midad CER | Whisper-large-v3 CER |
|---|---|---|---|---|
| Voz egipciana limpia (3.548 utt, 7,8 h) | 11,6 % | 16,9 % | 3,9 % | 8,3 % |
| Arabe egipciano, dev (298 utt, 2,0 h) | 18,6 % | 21,9 % | 5,6 % | 7,7 % |
| Arabe egipciano, test (298 utt, 1,5 h) | 23,0 % | 24,8 % | 7,5 % | 9,1 % |

Rendimiento de las exportaciones ONNX:

| Exportacion | Tamano | WER dev / test | CER dev / test | Velocidad CPU (8 hilos) |
|---|---|---|---|---|
| `midad.q4.onnx` (4 bits) | 73 MB | 19,0 % / 23,3 % | 5,8 % / 7,7 % | 68x tiempo real |
| `midad.onnx` (fp32) | 483 MB | 18,6 % / 23,0 % | 5,6 % / 7,5 % | 63x tiempo real |

El conjunto de voz limpia se genero con TTS de Gemini a partir de texto conocido, con transcripciones exactas y sin solapamiento con el entrenamiento. Los conjuntos conversacionales son grabaciones reales disjuntas por hablante respecto al entrenamiento.

## Requisitos de hardware

- VRAM estimada: el modelo de 115,6 M de parametros en fp32 ocupa 483 MB; en ONNX q4 ocupa 73 MB. La inferencia cabe en cualquier GPU con al menos 1-2 GB de VRAM libre.
- GPU recomendadas: el autor reporta 5,4 h de audio de prueba en 19,2 s (aproximadamente 1 hora de habla en 3,5 s) con una RTX 4070 Ti SUPER en modo batched. Cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; A100 y H100 no aportan ventaja significativa por el tamano reducido del modelo.
- CPU: 1 hora de audio en 53 s con el ONNX de 73 MB, 8 hilos y un fichero cada vez (68x tiempo real).
- Cabe en GPU consumer sin problemas y funciona incluso en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`, `numpy`, `soundfile`, `librosa`, `sentencepiece`), NeMo (`nemo.collections.asr`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: los valores anteriores (3,5 s por hora en GPU, 53 s por hora en CPU) son las unicas cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER egipciano limpio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Midad | 115,6 M | ~40 s por pasada ONNX, segmentacion automatica | 11,6 % | CC-BY-4.0 | Hugging Face, ONNX + NeMo |
| Whisper-large-v3 | ~1.550 M | 30 s por ventana | 16,9 % | MIT (segun el proyecto Whisper) | Abierto, ampliamente desplegado |
| `nvidia/stt_ar_fastconformer_hybrid_large_pc_v1.0` | no disponible | no disponible | no disponible | no disponible | Hugging Face, NeMo |

Midad supera a Whisper-large-v3 en los tres conjuntos de prueba publicados con 13 veces menos parametros y un tamano de descarga de 73 MB frente a los varios GB del modelo de OpenAI. Frente a su modelo base de NVIDIA, Midad anade especializacion en dialecto egipciano y exportaciones ONNX ligeras; no se han publicado cifras comparativas directas entre ambos en la informacion disponible.

## Limitaciones y advertencias

- Disenado exclusivamente para arabe egipciano; la precision cae en arabe estandar moderno (MSA) u otros dialectos.
- El cambio de codigo a ingles o MSA solo se maneja parcialmente.
- Los numeros y las entidades nombradas son los errores mas frecuentes, heredados de las etiquetas generadas automaticamente.
- No produce puntuacion ni mayusculas; la salida es texto arabe normalizado.
- Rendimiento inferior en audio telefonico de banda estrecha y ruidoso, y en enunciados muy cortos.
- Las etiquetas de entrenamiento no son oro humano, por lo que persiste ruido en las transcripciones.
- No apto para audio con mucha musica, campo lejano ni decisiones de alto riesgo sin revision humana.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero exige citar al autor.
- Verificacion de memorizacion: en una muestra aleatoria de clips de entrenamiento el modelo obtuvo 18,3 % WER, lejos del ~0 % de un modelo memorizador y en el mismo rango que los datos de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/ehabnegm/Midad
- Modelo base: https://huggingface.co/nvidia/stt_ar_fastconformer_hybrid_large_pc_v1.0
- Repositorio NeMo: https://github.com/NVIDIA/NeMo
- ONNX Runtime: https://onnxruntime.ai/
