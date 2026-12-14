# aangelakis/stoma-fastspeech2-F

## Resumen

STOMA voice F es un modelo de sintesis de voz (text-to-speech) para griego moderno desarrollado por Alexandros Angelakis y entrenado sobre el corpus STOMA, un corpus de voz griega multi-hablante. Se trata de la voz femenina principal del conjunto, construida con una arquitectura FastSpeech2 como modelo acustico y un vocoder HiFi-GAN, ambos entrenados desde cero sobre grabaciones de estudio.

El modelo resuelve el problema de la sintesis de voz natural en griego moderno, un idioma con relativamente pocos recursos TTS de calidad comparado con ingles o castellano. A diferencia de los modelos neuronales de gran tamano, es un sistema ligero (repo de 0,2 GB) que se ejecuta en CPU o GPU modesta mediante la libreria ESPnet, lo que lo hace adecuado para despliegues embebidos, accesibilidad y prototipado rapido.

Es relevante ahora porque forma parte de una familia de seis voces (F, M, F1, F2, M1, M2) publicadas bajo licencia CC BY 4.0, lo que permite uso comercial con atribucion. El modelo trabaja a 22.050 Hz mono, toma fonemas griegos de espeak-ng con marcas de acentuacion y fue entrenado con 4.674 clips que suman 7 horas, 46 minutos y 21 segundos de habla leida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos ESPnet en formato nativo) |
| Idiomas soportados | griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ESPnet (checkpoint nativo, cargable con `Text2Speech.from_pretrained`) |

## Arquitectura y entrenamiento

El modelo acustico es un FastSpeech2 entrenado desde cero, con duraciones obtenidas de un profesor Tacotron2. La entrada son fonemas griegos generados por espeak-ng con marcas de acento, y la salida se sintetiza a 22.050 Hz mono. El vocoder es un HiFi-GAN entrenado especificamente sobre la hablante femenina principal del corpus.

Los datos de entrenamiento proceden del corpus STOMA: 4.674 clips de habla leida que totalizan 7 horas, 46 minutos y 21 segundos, con una F0 media de 195,53 Hz para esta voz. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineamiento; el entrenamiento es puramente supervisado sobre pares texto-audio. La innovacion principal es la combinacion de FastSpeech2 no autorregresivo (rapido y estable) con un vocoder HiFi-GAN especifico de hablante, lo que reduce artefactos y permite sintesis en tiempo real en hardware modesto.

## Capacidades

- Sintesis de voz a partir de texto en griego moderno, con salida mono a 22.050 Hz.
- Conversión texto a fonemas mediante espeak-ng en variante griega (`espeak_ng_greek`), incluyendo marcas de acentuacion.
- Voz femenina principal del corpus, con F0 media de 195,53 Hz.
- Generacion de audio por frase; no soporta streaming nativo documentado.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada; es exclusivamente TTS.
- Capacidad multilingue limitada al griego moderno; palabras en otros idiomas pueden pronunciarse mal.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido web o documentos en griego, ejecutable en CPU con ESPnet y sin GPU dedicada.
- Asistentes de voz y contestadores automaticos en griego: sintesis de respuestas breves y frases de atencion al cliente con latencia baja gracias a la naturaleza no autorregresiva de FastSpeech2.
- Audiolibros y locucion de contenido editorial: generacion por lotes de narraciones en griego a partir de texto plano, con voz consistente al ser un unico hablante.
- Sistemas de navegacion y transporte: anuncios de paradas, rutas e indicaciones en griego para apps moviles, con un modelo ligero (0,2 GB) que cabe en dispositivos con recursos limitados.
- Prototipado de productos de voz en griego: validacion rapida de experiencias conversacionales antes de invertir en modelos comerciales o voces personalizadas.
- Investigacion en TTS y fonetica griega: base reproducible para comparar FastSpeech2 frente a otros sistemas y para estudiar prosodia y F0 en griego moderno.
- Educacion y aprendizaje de idiomas: generacion de ejemplos de pronunciacion griega con acentuacion correcta a partir de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como MOS, MCD, WER de sintesis ni comparaciones numericas con otros sistemas TTS en griego.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,2 GB) y la arquitectura FastSpeech2 + HiFi-GAN, la huella es muy reducida y cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) acelera la sintesis; el modelo puede ejecutarse en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`) con `parallel_wavegan` para el vocoder; requiere espeak-ng instalado y, en Windows, la variable `PHONEMIZER_ESPEAK_LIBRARY` apuntando a `libespeak-ng.dll`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la arquitectura no autorregresiva sugiere sintesis rapida y en tiempo real en hardware modesto, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA voice F (este) | TTS | Griego moderno | FastSpeech2 + HiFi-GAN | CC BY 4.0 | Hugging Face |
| STOMA voice M | TTS | Griego moderno | FastSpeech2 + HiFi-GAN | CC BY 4.0 | Hugging Face |
| STOMA voice F1 / F2 | TTS | Griego moderno | FastSpeech2 + HiFi-GAN (fine-tune de F) | CC BY 4.0 | Hugging Face |
| STOMA voice M1 / M2 | TTS | Griego moderno | FastSpeech2 + HiFi-GAN (fine-tune de M) | CC BY 4.0 | Hugging Face |

Las alternativas mas directas son las otras cinco voces de la misma familia STOMA, que comparten arquitectura, corpus y licencia, y difieren en genero, F0 media y volumen de entrenamiento (las voces F1, F2, M1 y M2 se afinan desde F o M con 1.301 clips). No se dispone en la informacion proporcionada de comparaciones con sistemas TTS griegos de terceros (por ejemplo, soluciones comerciales o modelos multilingues) ni de metricas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros poco habituales pueden pronunciarse incorrectamente.
- Entrenado sobre habla leida, por lo que no es adecuado para estilos conversacionales o con alta carga emocional.
- La voz pertenece a una hablante real: no debe usarse para suplantar identidades ni para enganar, y debe indicarse que el audio es sintetico al compartirlo.
- Riesgo de alucinacion acustica: al ser un modelo generativo de audio, puede producir artefactos o prosodia incorrecta en textos fuera de dominio.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar el corpus STOMA y respetar los terminos de la licencia.
- Sin datos publicados de MOS ni de robustez ante ruido, dominios especializados o textos muy largos; conviene validar en produccion antes de desplegar.
- Requiere espeak-ng y dependencias de ESPnet/parallel_wavegan, lo que anade complejidad de instalacion frente a soluciones empaquetadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- ESPnet: https://github.com/espnet/espnet
- Paper del corpus STOMA: Raptakis et al., "STOMA: A Multi-Speaker Greek Speech Corpus", Language Resources and Evaluation, Springer, 2026 (aceptado para publicacion)
