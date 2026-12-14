# aangelakis/stoma-fastspeech2-F2

## Resumen

STOMA voice F2 es un modelo de sintesis de voz (text-to-speech) para griego moderno, desarrollado por el autor de Hugging Face `aangelakis` en el marco del corpus STOMA. Se trata de una voz femenina construida con una arquitectura acustica FastSpeech2 y un vocoder HiFi-GAN, entrenada sobre grabaciones de estudio del corpus STOMA. El modelo se distribuye a traves de la libreria ESPnet y esta especializado en la conversion de texto griego a audio mono a 22.050 Hz.

El modelo parte de la voz base F (entrenada desde cero con 4.674 clips y casi 8 horas de audio) y se ha ajustado finamente (fine-tuning) sobre un subconjunto de 1.301 clips y 1 hora, 27 minutos y 38 segundos de habla leida. Esta segunda iteracion (F2) presenta una frecuencia fundamental media de 187,29 Hz, ligeramente inferior a la de F (195,53 Hz) y a la de F1 (200,93 Hz), lo que le confiere un timbre algo mas grave dentro del registro femenino.

Su relevancia radica en que el griego moderno es un idioma con recursos limitados en el ambito de la sintesis de voz open source. STOMA F2 ofrece una alternativa ligera (repositorio de 0,2 GB), con licencia permisiva CC BY 4.0 y un pipeline de inferencia reproducible mediante ESPnet, lo que facilita su integracion en aplicaciones de accesibilidad, lectores de pantalla o asistentes de voz en griego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS no basado en contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ESPnet (checkpoint nativo de ESPnet; no se distribuye en safetensors ni GGUF) |
| Frecuencia de muestreo de salida | 22.050 Hz, mono |
| Entrada | Fonemas griegos de espeak-ng con marcas de acento |
| Datos de entrenamiento | 1.301 clips, 1:27:38 de habla leida |
| Frecuencia fundamental media (F0) | 187,29 Hz |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo combina un sintetizador acustico FastSpeech2 con un vocoder HiFi-GAN. FastSpeech2 es una arquitectura no autorregresiva que predice duraciones, tono y energia a nivel de fonema, lo que permite una sintesis paralela y rapida. En este caso, las duraciones se obtienen de un modelo profesor Tacotron2, y el modelo se ha inicializado a partir de la voz F y ajustado finamente sobre el subconjunto de datos de la voz F2. El vocoder HiFi-GAN se ha entrenado especificamente sobre la hablante principal femenina.

Los datos de entrenamiento provienen del corpus STOMA, un corpus de habla griega multi-hablante. La voz F2 se ha entrenado con 1.301 clips que suman 1 hora, 27 minutos y 38 segundos de habla leida en estudio. La entrada textual se convierte a fonemas mediante espeak-ng con el inventario `espeak_ng_greek`, incluyendo marcas de acento. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un modelo TTS de este tipo.

## Capacidades

- Sintesis de voz (text-to-speech) en griego moderno a partir de texto plano.
- Conversion texto a fonemas mediante espeak-ng con soporte de marcas de acento.
- Generacion de audio mono a 22.050 Hz.
- Voz femenina con timbre definido (F0 media de 187,29 Hz).
- Inferencia mediante la libreria ESPnet (`Text2Speech.from_pretrained`).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada: solo griego moderno; palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse incorrectamente.

## Casos de uso

- Lectores de pantalla y accesibilidad: el modelo puede convertir articulos, documentos o interfaces en audio griego para personas con discapacidad visual, gracias a su salida a 22.050 Hz y su integracion sencilla via ESPnet.
- Asistentes de voz en griego: permite generar respuestas habladas en aplicaciones de atención al cliente o asistentes domesticos, con una voz femenina natural entrenada sobre habla leida de estudio.
- Audiolibros y contenido editorial: adecuado para narrar textos literarios o informativos en griego, aunque su naturaleza de habla leida limita la expresividad emocional.
- Locuciones para videos y presentaciones: sintesis rapida de guiones en griego para produccion de contenido audiovisual sin necesidad de grabacion humana.
- Sistemas de anuncios publicos y transporte: generacion de avisos pregrabados o dinamicos en griego para estaciones, aeropuertos o edificios publicos.
- Prototipado de productos de voz: al ser un modelo ligero (0,2 GB) y con licencia CC BY 4.0, es util para validar rapidamente flujos de TTS en griego antes de invertir en modelos comerciales.
- Investigacion en sintesis de voz: sirve como linea base reproducible para experimentos de TTS en griego moderno y para comparaciones con otras voces del corpus STOMA (F, F1, M, M1, M2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,2 GB) y la naturaleza de FastSpeech2 + HiFi-GAN, se estima un consumo moderado, apto para GPU de gama media, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el perfil del modelo, es probable que funcione en GPUs consumer, pero no se documenta.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`), con dependencias de `parallel_wavegan`, `phonemizer`, `espeak-ng`, `pyworld`, `h5py` y `soundfile`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Datos de entrenamiento | F0 media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| STOMA F2 (este) | FastSpeech2 + HiFi-GAN | Griego moderno | 1.301 clips, 1:27:38 | 187,29 Hz | CC BY 4.0 | Hugging Face |
| STOMA F | FastSpeech2 + HiFi-GAN | Griego moderno | 4.674 clips, 7:46:21 | 195,53 Hz | CC BY 4.0 | Hugging Face |
| STOMA F1 | FastSpeech2 + HiFi-GAN | Griego moderno | 1.301 clips, 1:46:58 | 200,93 Hz | CC BY 4.0 | Hugging Face |
| STOMA M2 | FastSpeech2 + HiFi-GAN | Griego moderno | 1.301 clips, 1:26:43 | 109,33 Hz | CC BY 4.0 | Hugging Face |

Las voces F, F1, M, M1 y M2 pertenecen a la misma familia STOMA y comparten arquitectura y licencia, por lo que la comparacion se centra en el hablante, el volumen de datos y el timbre. No se dispone de datos de benchmarks objetivos (MOS, WER de sintesis) en la informacion proporcionada para comparar rendimiento subjetivo entre voces.

## Limitaciones y advertencias

- Solo soporta griego moderno; palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse mal.
- Entrenado sobre habla leida, por lo que no es adecuado para entregas conversacionales o altamente emocionales.
- La voz pertenece a una hablante real: no debe usarse para suplantar identidades ni para enganar, y debe indicarse que el audio es sintetico al compartirlo.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de prosodia incorrecta o pronunciacion defectuosa en textos fuera de dominio.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero impone la obligacion de citar el corpus STOMA (paper de Raptakis et al., 2026).
- No se documentan sesgos especificos mas alla de las limitaciones de idioma y dominio.
- El modelo depende de espeak-ng para la conversion texto-fonema, lo que anade una dependencia externa y puede introducir errores en la normalizacion de texto.
- En Windows es necesario configurar `PHONEMIZER_ESPEAK_LIBRARY` con la ruta de `libespeak-ng.dll`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz base F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Referencia del corpus: Raptakis, M., Moutzouri, S., Giannaros, C., Kechagia, A., Simantiraki, O., Angelakis, A., Stylianou, Y., Kafentzis, G. P. y Pantazis, Y. (2026). STOMA: A Multi-Speaker Greek Speech Corpus. Language Resources and Evaluation, Springer (aceptado para publicacion).
