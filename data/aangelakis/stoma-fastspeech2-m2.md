# aangelakis/stoma-fastspeech2-M2

## Resumen

STOMA M2 es un modelo de sintesis de voz (text-to-speech) para griego moderno, desarrollado por el autor de Hugging Face aangelakis, que convierte texto en audio mediante una arquitectura en dos etapas: un modelo acustico FastSpeech2 y un vocoder HiFi-GAN. Se trata de una voz masculina obtenida por fine-tuning del modelo base STOMA M sobre el corpus STOMA, un conjunto de grabaciones de estudio de habla leida en griego.

El modelo resuelve la generacion de voz sintetica en griego moderno, un idioma con menos recursos que el ingles en el ambito TTS. Con 51,08 millones de parametros en total (37,16 M del modelo acustico y 13,93 M del generador HiFi-GAN) y un tamano de repositorio de 0,2 GB, es lo suficientemente ligero para ejecutarse en CPU y en GPUs de consumo, lo que lo hace adecuado para prototipado, accesibilidad y aplicaciones embebidas.

La relevancia actual radica en que forma parte de una familia de seis voces (F, M, F1, F2, M1 y M2) entrenadas sobre el mismo corpus, lo que permite disponer de multiples timbres en griego con una licencia permisiva CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico) + HiFi-GAN (vocoder) |
| Parametros totales | 51,08 M (37,16 M FastSpeech2 + 13,93 M HiFi-GAN) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (codigo `el`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | pesos ESPnet (checkpoints .pth); tamano total 204,70 MB |

Datos adicionales: frecuencia de salida de 22.050 Hz mono; entrada basada en fonemas griegos de espeak-ng con marcas de acento; datos de entrenamiento de 1.301 clips equivalentes a 1:26:43 de habla leida; F0 medio de 109,33 Hz.

## Arquitectura y entrenamiento

El modelo sigue un diseno clasico de TTS no autoregresivo en dos etapas. La primera etapa es un modelo acustico FastSpeech2 que predice duraciones y espectrogramas mel a partir de la secuencia de fonemas; las duraciones se obtienen de un modelo maestro Tacotron2. La segunda etapa es un vocoder HiFi-GAN que transforma el espectrograma mel en forma de onda a 22.050 Hz. El modelo es un fine-tuning de STOMA M (voz masculina principal, entrenada desde cero con 4.674 clips y 8:53:37 de audio) sobre 1.301 clips y 1:26:43 de habla leida de la voz masculina M2.

El preprocesado de texto usa `PhonemeTokenizer` con el backend `espeak_ng_greek`, de modo que el texto griego se convierte en fonemas con marcas de acento antes de entrar en el modelo acustico. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de tecnicas de alineamiento o regularizacion adicionales mas alla de las propias de FastSpeech2.

## Capacidades

- Sintesis de voz en griego moderno a partir de texto plano, con salida de audio mono a 22.050 Hz.
- Voz masculina con F0 medio de 109,33 Hz, obtenida por fine-tuning de la voz M.
- Conversion de texto a fonemas mediante espeak-ng con soporte de marcas de acento en griego.
- Generacion de habla leida con prosodia natural para frases declarativas e interrogativas sencillas.
- Integracion con el ecosistema ESPnet (`Text2Speech.from_pretrained`).
- No dispone de soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento, al no ser un modelo de lenguaje.
- No dispone de control explicito de emocion, estilo ni velocidad mas alla de los parametros propios de FastSpeech2.

## Casos de uso

- Audiolibros y lectura de articulos en griego: el modelo sintetiza texto largo con prosodia de habla leida, que es precisamente el dominio de entrenamiento (1:26:43 de lectura), por lo que encaja mejor que en dominios conversacionales.
- Accesibilidad web y movil: integracion en lectores de pantalla o interfaces para personas con discapacidad visual que necesiten leer contenido en griego, con un modelo de 51 M de parametros que cabe en dispositivos de gama baja.
- Sistemas de anuncios y megafonia: generacion de avisos pregrabados (estaciones, aeropuertos, comercios) en griego, donde la voz sintetica permite actualizar el contenido sin regrabar.
- Asistentes de voz y IVR en griego: sintesis de respuestas en arboles de decision telefonicos o chatbots de voz, usando la voz M2 como una de las seis voces disponibles de la familia STOMA.
- Prototipado de productos TTS multilingues: uso como referencia para evaluar la calidad de un pipeline ESPnet en griego antes de invertir en voces comerciales o en un modelo neuronal de mayor tamano.
- Investigacion en sintesis de voz de bajos recursos: el modelo y el corpus STOMA sirven como linea base reproducible para comparar arquitecturas FastSpeech2, vocoders o esquemas de fine-tuning en griego.
- Generacion de material didactico y ejercicios de pronunciacion: al estar entrenado con habla leida clara, puede emplearse para crear audios de apoyo en la ensenanza del griego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, MCD, WER) ni comparaciones con otros sistemas TTS en griego. Solo se ofrecen tres muestras de audio de ejemplo generadas por el propio modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo completo ocupa 204,70 MB en disco y puede ejecutarse en CPU sin problemas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Una GTX 1050 o incluso una GPU integrada puede servir.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna y en CPUs de escritorio.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`), con dependencias `torch`, `espnet`, `espnet_model_zoo`, `pyworld`, `phonemizer`, `h5py`, `soundfile` y `parallel_wavegan`. Requiere `espeak-ng` instalado en el sistema. No se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA M2 (este modelo) | 51,08 M | no aplica (TTS) | sin benchmarks publicados | CC BY 4.0 | Hugging Face, via ESPnet |
| STOMA M | no disponible en esta ficha | no aplica (TTS) | sin benchmarks publicados | CC BY 4.0 | Hugging Face, via ESPnet |
| STOMA M1 | no disponible en esta ficha | no aplica (TTS) | sin benchmarks publicados | CC BY 4.0 | Hugging Face, via ESPnet |
| STOMA F, F1, F2 | no disponible en esta ficha | no aplica (TTS) | sin benchmarks publicados | CC BY 4.0 | Hugging Face, via ESPnet |

Las alternativas mas directas son las otras cinco voces de la misma familia STOMA, que comparten arquitectura, corpus y licencia y solo difieren en el timbre (femenino o masculino) y en el F0 medio. No se dispone de datos de benchmarks que permitan comparar el rendimiento entre ellas ni frente a otros sistemas TTS en griego.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros poco habituales pueden pronunciarse de forma incorrecta.
- Entrenado con habla leida: no es adecuado para entregas conversacionales ni con alta carga emocional.
- La voz pertenece a un hablante real: no debe usarse para suplantar a nadie ni para enganar; al compartir el audio conviene indicar que es sintetico.
- Riesgo de alucinacion acustica: como todo TTS neuronal, puede producir artefactos o prosodia atipica en textos fuera de dominio (signos de puntuacion raros, siglas, extranjerismos).
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es necesario citar el corpus STOMA (Raptakis et al., 2026) y la licencia.
- Dependencia de espeak-ng: la calidad de la fonemizacion depende de la version instalada de espeak-ng; en Windows hay que configurar `PHONEMIZER_ESPEAK_LIBRARY` con la ruta de `libespeak-ng.dll`.
- Caveat de produccion: no se han publicado metricas objetivas de calidad (MOS, MCD) ni evaluaciones de robustez, por lo que cualquier despliegue en produccion deberia acompanarse de una evaluacion propia con el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- Modelo base STOMA M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz STOMA F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz STOMA F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz STOMA F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz STOMA M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Repositorio espeak-ng: https://github.com/espeak-ng/espeak-ng
- Cita del corpus: Raptakis, M., Moutzouri, S., Giannaros, C., Kechagia, A., Simantiraki, O., Angelakis, A., Stylianou, Y., Kafentzis, G. P. y Pantazis, Y. (2026). "STOMA: A Multi-Speaker Greek Speech Corpus". Language Resources and Evaluation, Springer (aceptado para publicacion).
