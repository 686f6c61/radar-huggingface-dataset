# aangelakis/stoma-fastspeech2-F1

## Resumen

STOMA voice F1 es un modelo de sintesis de voz (text-to-speech) para griego moderno, desarrollado por el autor Alexandros Angelakis y publicado bajo el identificador `aangelakis/stoma-fastspeech2-F1`. Se trata de una voz femenina construida con una arquitectura acustica FastSpeech2 y un vocoder HiFi-GAN, entrenada sobre grabaciones de estudio del corpus STOMA. El modelo parte del checkpoint base F (entrenado desde cero) y se afina con un subconjunto de 1.301 clips (1 hora, 46 minutos y 58 segundos de habla leida) correspondientes a una hablante femenina adicional.

El modelo resuelve la generacion de audio sintetico en griego a partir de texto, con fonemizacion mediante espeak-ng y marcas de acento. Forma parte de una familia de seis voces (F, M, F1, F2, M1, M2) que comparten arquitectura y corpus, lo que permite disponer de un catalogo de voces masculinas y femeninas con caracteristicas acusticas controladas (por ejemplo, frecuencia fundamental media de 200,93 Hz en esta voz).

Es relevante para proyectos de accesibilidad, locucion automatizada y aplicaciones de voz en griego, un idioma con menos recursos TTS que el ingles o el castellano. La licencia CC BY 4.0 facilita su uso comercial con atribucion, aunque el modelo tiene un alcance limitado: solo griego moderno, habla leida y una unica voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; no disponible el limite de tokens de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | checkpoint ESPnet (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de dos etapas de ESPnet: un modelo acustico FastSpeech2 que predice mel-espectrogramas a partir de fonemas y un vocoder HiFi-GAN que convierte esos espectrogramas en forma de onda a 22.050 Hz mono. Las duraciones de los fonemas se obtienen de un profesor Tacotron2, y el checkpoint se afina desde la voz F (entrenada desde cero). La entrada son fonemas griegos generados con espeak-ng, incluyendo marcas de acento.

El entrenamiento se realizo sobre 1.301 clips (1:46:58) de habla leida de una hablante femenina del corpus STOMA, con una F0 media de 200,93 Hz. No se documenta el numero de tokens ni si hubo RLHF o DPO; al tratarse de un modelo TTS, el entrenamiento es supervisado sobre pares texto-audio. La innovacion principal es la reutilizacion del checkpoint base F mediante fine-tuning, lo que reduce los datos necesarios para obtener una nueva voz manteniendo la calidad del modelo original.

## Capacidades

- Sintesis de voz en griego moderno a partir de texto, con salida mono a 22.050 Hz.
- Fonemizacion mediante espeak-ng con marcas de acento griegas.
- Voz femenina unica (F1), con F0 media de 200,93 Hz.
- Generacion de audio por frase; no se documenta soporte de streaming.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada: solo griego moderno; palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse mal.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: lectura de textos en griego (noticias, documentos, interfaces) convirtiendo cadenas de texto en audio comprensible, aprovechando la fonemizacion con acentos del modelo.
- Locucion automatizada de contenidos: generacion de narraciones para audiolibros, podcasts o videos en griego a partir de guiones de texto, con una voz femenina consistente.
- Asistentes de voz y contestadores telefonicos en griego: sintesis de respuestas predefinidas en sistemas IVR, donde la voz F1 aporta un timbre femenino estable.
- Sistemas de anuncios publicos y transporte: generacion de mensajes hablados en griego para estaciones, aeropuertos o comercios, con frases cortas y claras.
- Prototipado de interfaces conversacionales: integracion en demos de asistentes o chatbots griegos para evaluar la experiencia de usuario antes de contratar voces comerciales.
- Investigacion en TTS y evaluacion de corpus: uso como linea base o comparador en estudios sobre sintesis griega, aprovechando que forma parte de una familia de seis voces con caracteristicas documentadas.
- Generacion de material educativo: locucion de ejercicios, vocabulario o cuentos en griego para plataformas de aprendizaje de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB, por lo que el modelo es ligero y probablemente cabe en GPUs consumer con pocos GB de VRAM.
- GPU recomendadas: no documentadas; por tamano, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no se confirma.
- Cabe en GPU consumer: muy probablemente si, dado el tamano del repositorio (0,2 GB), aunque no hay confirmacion oficial.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`), con dependencias de PyTorch, phonemizer, espeak-ng, parallel_wavegan, h5py y soundfile. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA F1 (este modelo) | FastSpeech2 + HiFi-GAN | Griego moderno | 1 (femenina) | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA F | FastSpeech2 + HiFi-GAN | Griego moderno | 1 (femenina, entrenada desde cero) | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA M | FastSpeech2 + HiFi-GAN | Griego moderno | 1 (masculina, entrenada desde cero) | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA F2 / M1 / M2 | FastSpeech2 + HiFi-GAN | Griego moderno | 1 cada una (fine-tuned) | CC BY 4.0 | Hugging Face (ESPnet) |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse incorrectamente.
- Entrenado con habla leida, por lo que no es adecuado para estilos conversacionales o altamente emocionales.
- La voz pertenece a una hablante real: no debe usarse para suplantar identidades ni para enganar; conviene indicar que el audio es sintetico al compartirlo.
- Riesgo de alucinacion acustica: al ser un modelo TTS, puede generar pronunciaciones erroneas o prosodia poco natural en textos fuera de dominio.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar el corpus STOMA segun el BibTeX de la model card.
- No se documentan sesgos especificos, pero al derivar de una unica hablante, la diversidad vocal es limitada.
- Sin datos de benchmarks, latencia ni throughput; la evaluacion de calidad en produccion requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Modelo base F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- espeak-ng: https://github.com/espeak-ng/espeak-ng
