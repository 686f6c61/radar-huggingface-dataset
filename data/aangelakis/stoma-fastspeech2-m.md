# aangelakis/stoma-fastspeech2-M

## Resumen

STOMA voice M es un modelo de sintesis de voz (text-to-speech) para griego moderno, desarrollado por Alexandros Angelakis y publicado en Hugging Face bajo el identificador `aangelakis/stoma-fastspeech2-M`. Se trata de una voz masculina (hablante principal del corpus STOMA) construida con una arquitectura acustica FastSpeech2 y un vocoder HiFi-GAN, entrenada desde cero sobre grabaciones de estudio del corpus STOMA. El modelo resuelve la generacion de audio sintetico inteligible y natural en griego moderno a partir de texto con fonemas espeak-ng.

A diferencia de los modelos TTS basados en redes neuronales autorregresivas o en difusion, FastSpeech2 es un modelo no autorregresivo que predice duraciones, tono y energia a nivel de fonema, lo que se traduce en una sintesis rapida y estable. El vocoder HiFi-GAN convierte las mel-espectrogramas generadas en audio de 22.050 Hz mono.

El modelo es relevante para la comunidad de investigacion en sintesis de voz de lenguas con menos recursos, ya que el griego dispone de pocos sistemas TTS abiertos de calidad. Se distribuye con licencia CC BY 4.0 y forma parte de una familia de seis voces (F, M, F1, F2, M1, M2) derivadas del mismo corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (repositorio ESPnet, tamano 0,2 GB) |

## Arquitectura y entrenamiento

El modelo acustico es un FastSpeech2 entrenado desde cero, con duraciones extraidas de un profesor Tacotron2. FastSpeech2 es un transformer no autorregresivo que predice directamente la mel-espectrograma a partir de la secuencia de fonemas, incorporando predictores de duracion, tono y energia. La entrada son fonemas griegos de espeak-ng con marcas de acentuacion, y la salida es audio mono a 22.050 Hz. El vocoder es un HiFi-GAN entrenado sobre el hablante masculino principal del corpus.

Los datos de entrenamiento provienen del corpus STOMA: 4.674 clips y 8 horas, 53 minutos y 37 segundos de habla leida. La frecuencia fundamental media del hablante es de 118,73 Hz. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineamiento; se trata de un entrenamiento supervisado clasico de TTS. La innovacion principal es la disponibilidad de una voz griega masculina de calidad de estudio dentro de una familia de seis voces coherentes derivadas del mismo corpus.

## Capacidades

- Sintesis de voz a partir de texto en griego moderno, con salida de audio mono a 22.050 Hz.
- Conversion de texto a fonemas mediante espeak-ng con marcas de acentuacion griegas.
- Generacion de habla leida natural, adecuada para narracion y locucion.
- Integracion en pipelines de Python mediante la libreria ESPnet (`Text2Speech.from_pretrained`).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada: solo griego moderno; palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse mal.

## Casos de uso

- Audiolibros y narracion en griego: el modelo genera habla leida continua a partir de texto plano, adecuada para convertir articulos o libros en audio con una voz masculina estable.
- Accesibilidad para personas con discapacidad visual: lectura de contenido web o documentos en griego mediante integracion con lectores de pantalla y sintesis por lotes.
- Asistentes de voz y contestadores automaticos en griego: generacion de mensajes pregrabados y respuestas habladas en sistemas telefonicos o de atencion al cliente.
- Locucion para videos y material formativo: produccion de narraciones para cursos, tutoriales y presentaciones en griego sin necesidad de estudio de grabacion.
- Prototipado de interfaces conversacionales: generacion rapida de muestras de voz para evaluar UX de productos dirigidos al mercado griego.
- Investigacion en TTS de bajos recursos: punto de partida y baseline para experimentos de adaptacion, clonacion o mejora de voces griegas, dado que el corpus y el codigo son abiertos.
- Generacion de contenido sintetico para aumento de datos: creacion de pares texto-audio para entrenar otros sistemas de reconocimiento de voz en griego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 0,2 GB, por lo que el modelo es ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia; se puede ejecutar en CPU con latencia mayor.
- Cabe en GPU de consumo: si, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`), con dependencias de `parallel_wavegan`, `phonemizer` y `espeak-ng`. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA voice M (este modelo) | FastSpeech2 + HiFi-GAN | Griego | no aplica | CC BY 4.0 | Hugging Face |
| STOMA voice F | FastSpeech2 + HiFi-GAN | Griego | no aplica | CC BY 4.0 | Hugging Face |
| STOMA voice M1 | FastSpeech2 + HiFi-GAN (fine-tuned de M) | Griego | no aplica | CC BY 4.0 | Hugging Face |
| Otros TTS griegos abiertos | no disponible | Griego | no aplica | no disponible | no disponible |

La comparativa se limita a la propia familia STOMA, ya que en la informacion disponible no se identifican otros modelos TTS griegos abiertos con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse incorrectamente.
- Entrenado sobre habla leida, por lo que no es adecuado para estilos conversacionales o alta expresividad emocional.
- La voz pertenece a un hablante real; no debe usarse para suplantar identidades ni para enganar, y debe indicarse que el audio es sintetico al compartirlo.
- Riesgo de alucinacion acustica: puede generar pronunciaciones incorrectas o prosodia antinatural en textos fuera de dominio.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar el corpus STOMA segun el BibTeX de la model card.
- Dependencia de espeak-ng y de `parallel_wavegan` con parches especificos (por ejemplo, el remapeo de `scipy.signal.kaiser`), lo que anade complejidad al despliegue en produccion.
- En Windows es necesario configurar `PHONEMIZER_ESPEAK_LIBRARY` con la ruta de `libespeak-ng.dll`.
- No se documentan sesgos especificos mas alla de los derivados del corpus de habla leida y del unico hablante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Referencia del corpus: Raptakis et al., "STOMA: A Multi-Speaker Greek Speech Corpus", Language Resources and Evaluation, Springer, 2026 (aceptado para publicacion).
