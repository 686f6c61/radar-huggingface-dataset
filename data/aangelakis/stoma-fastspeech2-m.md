# aangelakis/stoma-fastspeech2-M

## Resumen

STOMA voice M es un modelo de sintesis de voz (text-to-speech) para griego moderno, desarrollado por Alexandros Angelakis y colaboradores dentro del proyecto del corpus STOMA. Se trata de un sistema acustico FastSpeech2 acoplado a un vocoder HiFi-GAN, entrenado desde cero sobre 4.674 clips (8 horas, 53 minutos y 37 segundos) de voz masculina leida en estudio. El modelo genera audio mono a 22.050 Hz a partir de fonemas griegos de espeak-ng con marcas de acento.

Con 51,08 millones de parametros en total (37,16 M del modelo acustico y 13,93 M del generador HiFi-GAN) y un peso de 204,70 MB en disco, es un modelo muy ligero que puede ejecutarse en CPU o en GPUs de gama baja. Forma parte de una familia de seis voces (F, M, F1, F2, M1, M2) del mismo corpus, donde M es el hablante masculino principal y sirve como base para el ajuste fino de M1 y M2.

Su relevancia radica en cubrir una carencia de recursos TTS abiertos de calidad para griego moderno bajo licencia CC BY 4.0, con un pipeline reproducible basado en ESPnet y un corpus documentado en una publicacion cientifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico no autorregresivo) + HiFi-GAN (vocoder) |
| Parametros totales | 51,08 M (37,16 M FastSpeech2 + 13,93 M generador HiFi-GAN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; la entrada es una secuencia de fonemas sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible (pesos en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | Griego moderno (codigo `el`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pesos ESPnet (checkpoint `.pth` cargable con `Text2Speech.from_pretrained`); tamano del repo 0,2 GB |
| Frecuencia de salida | 22.050 Hz mono |
| Entrada | Fonemas griegos de espeak-ng con marcas de acento |
| Datos de entrenamiento | 4.674 clips, 8:53:37 de voz leida (hablante masculino principal) |
| F0 medio | 118,73 Hz |

## Arquitectura y entrenamiento

El modelo acustico es un FastSpeech2 entrenado desde cero, con duraciones obtenidas de un profesor Tacotron2 (destilacion de alineamientos). FastSpeech2 es una arquitectura transformer no autorregresiva que predice duraciones, tono (pitch) y energia a nivel de fonema, lo que permite sintesis paralela y rapida sin los problemas de alineamiento de los modelos autorregresivos. La entrada se tokeniza a fonemas mediante `PhonemeTokenizer("espeak_ng_greek")`, es decir, se requiere espeak-ng instalado en el sistema.

El vocoder es un generador HiFi-GAN de 13,93 M de parametros entrenado sobre el mismo hablante masculino, que convierte los espectrogramas mel predichos en forma de onda a 22.050 Hz. El entrenamiento se realizo sobre 4.674 clips (8:53:37) de voz leida en estudio procedentes del corpus STOMA. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; al tratarse de un sistema TTS, estos conceptos no aplican del mismo modo que en modelos de lenguaje.

## Capacidades

- Sintesis de voz en griego moderno a partir de texto, con conversion grafema-fonema mediante espeak-ng.
- Generacion de audio mono a 22.050 Hz con un vocoder HiFi-GAN integrado.
- Voz masculina con F0 medio de 118,73 Hz, entrenada sobre habla leida en estudio.
- Control implicito de prosodia mediante prediccion de duraciones, pitch y energia de FastSpeech2.
- Inferencia en CPU o GPU mediante la libreria ESPnet (`espnet2.bin.tts_inference.Text2Speech`).
- No soporta tool calling, agentes, vision, audio de entrada ni modos de razonamiento: es exclusivamente un modelo de sintesis de voz.
- No es multilingue: solo griego moderno.

## Casos de uso

- Audiolibros y lectura de articulos en griego: el modelo convierte texto griego en voz natural de forma rapida y ligera, adecuado para narrar contenido largo por su inferencia no autorregresiva y su bajo coste computacional.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o pipelines de conversion texto-a-voz para contenido griego, aprovechando que el modelo cabe en CPU y no requiere GPU dedicada.
- Atencion al cliente y avisos automatizados en griego: generacion de mensajes de voz para IVR o notificaciones, aunque limitado a estilo de habla leida y no conversacional.
- Doblaje y locucion sintetica de bajo coste: produccion de narraciones para videos, tutoriales o material formativo en griego con la voz masculina principal.
- Prototipado de sistemas TTS y evaluacion de pipelines ESPnet: el modelo sirve como referencia reproducible para investigacion en sintesis de voz griega, con codigo de inferencia documentado.
- Generacion de datos sinteticos de voz para aumento de datasets ASR en griego: al ser una voz de un hablante real con licencia CC BY 4.0, puede usarse para ampliar corpus de reconocimiento de habla, respetando las advertencias de uso responsable.
- Sistemas de informacion publica en griego: anuncios en transporte, aeropuertos o servicios publicos donde se requiere una voz clara y neutra en griego moderno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye muestras de audio de ejemplo y datos del corpus (numero de clips, duracion, F0 medio), pero no reporta metricas objetivas como MOS, MCD ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo completo pesa 204,70 MB (148,88 MB FastSpeech2 + 55,83 MB HiFi-GAN), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en CPU.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`) es la via documentada; requiere espeak-ng, phonemizer, parallel_wavegan, pyworld, h5py, soundfile y torch. No se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser FastSpeech2 no autorregresivo, la sintesis es paralela y rapida, pero no se reportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA voice M (este modelo) | FastSpeech2 + HiFi-GAN | 51,08 M | Griego moderno | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA voice F | FastSpeech2 + HiFi-GAN | No disponible en esta ficha (misma familia) | Griego moderno | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA voice M1 / M2 | FastSpeech2 + HiFi-GAN (fine-tuned desde M) | No disponible en esta ficha | Griego moderno | CC BY 4.0 | Hugging Face (ESPnet) |

No se dispone en la informacion proporcionada de datos sobre modelos TTS alternativos de griego moderno con los que comparar parametros, contexto o rendimiento; la comparativa se limita a las variantes de la propia familia STOMA.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse incorrectamente.
- Entrenado sobre habla leida: no es adecuado para estilo conversacional ni expresividad emocional alta.
- La voz pertenece a un hablante real: no debe usarse para suplantar identidad ni para enganar, y debe indicarse que el audio es sintetico al compartirlo.
- Riesgo de alucinacion acustica: como todo TTS, puede producir prosodia o pronunciacion incorrecta en entradas fuera de dominio; no se reportan metricas de fidelidad.
- Requiere espeak-ng instalado y, en Windows, configurar `PHONEMIZER_ESPEAK_LIBRARY` con la ruta de `libespeak-ng.dll`.
- Dependencia de un parche de compatibilidad (`scipy.signal.kaiser = scipy.signal.windows.kaiser`) necesario para parallel_wavegan.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar el corpus STOMA (Raptakis et al., 2026) y respetar las condiciones de la licencia.
- No se documentan variantes cuantizadas ni formatos alternativos de pesos, lo que limita su uso fuera del ecosistema ESPnet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Cita del corpus: Raptakis, M., Moutzouri, S., Giannaros, C., Kechagia, A., Simantiraki, O., Angelakis, A., Stylianou, Y., Kafentzis, G. P. y Pantazis, Y. (2026). "STOMA: A Multi-Speaker Greek Speech Corpus". Language Resources and Evaluation, Springer (aceptado para publicacion).
