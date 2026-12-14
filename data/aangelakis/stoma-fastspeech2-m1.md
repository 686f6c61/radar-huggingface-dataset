# aangelakis/stoma-fastspeech2-M1

## Resumen

STOMA voice M1 es un modelo de sintesis de voz (text-to-speech) para griego moderno desarrollado por Alexandros Angelakis dentro del proyecto STOMA. Se trata de un ajuste fino (fine-tuning) del modelo base `aangelakis/stoma-fastspeech2-M`, que a su vez se entreno desde cero sobre el corpus multi-hablante STOMA. La voz resultante es masculina, con una frecuencia fundamental media de 128,30 Hz, y se distribuye bajo licencia CC BY 4.0.

El modelo combina un modelo acustico FastSpeech2, con duraciones extraidas de un profesor Tacotron2, y un vocoder HiFi-GAN entrenado especificamente sobre el hablante masculino principal. La entrada son fonemas griegos de espeak-ng con marcas de acentuacion, y la salida es audio mono a 22.050 Hz. El repositorio ocupa 0,2 GB y se distribuye a traves de la libreria ESPnet.

Su relevancia radica en que el griego moderno es un idioma con relativamente pocos recursos de sintesis de voz de calidad y con licencia permisiva. Este modelo ofrece una voz concreta dentro de una familia de seis (F, M, F1, F2, M1, M2), lo que permite elegir timbre y caracteristicas de habla sin salir del ecosistema ESPnet ni depender de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos en el formato nativo de ESPnet) |
| Idiomas soportados | griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | pesos ESPnet (cargables con `Text2Speech.from_pretrained`), no safetensors ni GGUF |
| Frecuencia de muestreo de salida | 22.050 Hz mono |
| Entrada | fonemas griegos de espeak-ng con marcas de estres |
| Datos de entrenamiento | 1.301 clips, 1:47:06 de habla leida |
| F0 media | 128,30 Hz |

## Arquitectura y entrenamiento

El modelo es un sistema TTS en dos etapas. La primera es un modelo acustico FastSpeech2 no autoregresivo que predice mel-espectrogramas a partir de fonemas; las duraciones de los fonemas se obtienen de un profesor Tacotron2, lo que aporta alineamientos mas estables que un alineador por atencion puro. La segunda etapa es un vocoder HiFi-GAN que convierte el mel-espectrograma en forma de onda a 22.050 Hz. El modelo M1 se obtiene por ajuste fino del modelo M (entrenado desde cero con 4.674 clips y 8:53:37 de audio) sobre 1.301 clips (1:47:06) de un hablante masculino secundario, lo que reduce el coste de entrenamiento y reutiliza el conocimiento del hablante principal.

La entrada de texto se convierte a fonemas mediante `espeak_ng_greek` y se tokeniza con `PhonemeTokenizer` de ESPnet. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion por preferencias; es un modelo supervisado de regresion espectrograma-audio. La innovacion practica es la reutilizacion del modelo base para producir voces nuevas con pocas horas de audio (menos de dos horas), manteniendo la calidad del vocoder HiFi-GAN entrenado sobre el hablante principal.

## Capacidades

- Sintesis de voz en griego moderno a partir de texto escrito, con salida mono a 22.050 Hz.
- Control implicito de prosodia mediante marcas de estres en los fonemas de espeak-ng.
- Voz masculina con timbre concreto (F0 media de 128,30 Hz), diferenciada de las otras cinco voces de la familia.
- Conversion texto-a-fonema para griego mediante espeak-ng, con soporte de acentuacion.
- Integracion en pipelines Python mediante ESPnet (`Text2Speech.from_pretrained`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de sintesis.
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada: solo griego moderno; palabras inglesas, abreviaturas y numeros inusuales pueden pronunciarse mal.

## Casos de uso

- Audiolibros y contenido editorial en griego: el modelo puede narrar texto leido de forma natural gracias a su entrenamiento sobre habla leida (1:47:06 de audio), lo que encaja con el registro de narracion.
- Accesibilidad para lectores de pantalla: integracion en aplicaciones que conviertan texto griego en voz para personas con discapacidad visual, usando la salida a 22.050 Hz y la API de ESPnet.
- Locuciones para IVR y telefonia: generacion de mensajes de bienvenida y menus en griego para centralitas, con la ventaja de que la licencia CC BY 4.0 permite uso comercial citando la fuente.
- Doblaje y postproduccion de bajo coste: sintesis de lineas de guion para previsualizaciones o prototipos antes de contratar a un actor de voz, seleccionando entre las seis voces de la familia.
- Educacion de idiomas: generacion de ejemplos de pronunciacion griega con una voz masculina concreta, util para materiales didacticos de griego moderno.
- Prototipado de asistentes conversacionales en griego: generacion rapida de respuestas habladas en pruebas de usabilidad, aunque el modelo no este pensado para habla conversacional o emocional.
- Investigacion en TTS de bajos recursos: servir como punto de partida para ajustar nuevas voces griegas con menos de dos horas de audio, replicando el procedimiento de fine-tuning desde M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es suficiente para inferencia interactiva.
- Cabe en GPU de consumo: si, dado el tamano del repositorio (0,2 GB) y la naturaleza no autoregresiva de FastSpeech2.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`), con dependencias de `parallel_wavegan`, `phonemizer`, `espeak-ng`, `pyworld`, `h5py` y `soundfile`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA M1 (este) | no disponible | no aplica | griego moderno | CC BY 4.0 | Hugging Face, via ESPnet |
| STOMA M (base) | no disponible | no aplica | griego moderno | CC BY 4.0 | Hugging Face, via ESPnet |
| STOMA F1 | no disponible | no aplica | griego moderno | CC BY 4.0 | Hugging Face, via ESPnet |
| STOMA M2 | no disponible | no aplica | griego moderno | CC BY 4.0 | Hugging Face, via ESPnet |

Las alternativas mas directas son las otras cinco voces de la misma familia STOMA. Frente a M (entrenado desde cero con 4.674 clips), M1 se obtiene por fine-tuning con 1.301 clips y ofrece un timbre masculino distinto (F0 media 128,30 Hz frente a 118,73 Hz de M). M2 comparte procedimiento pero con menor F0 media (109,33 Hz). No se dispone de datos de benchmarks para comparar la calidad subjetiva entre ellas.

## Limitaciones y advertencias

- Solo griego moderno: palabras en ingles, abreviaturas y numeros inusuales pueden pronunciarse de forma incorrecta.
- Entrenado sobre habla leida, por lo que no es adecuado para entrega conversacional ni para expresividad emocional alta.
- La voz pertenece a un hablante real: no debe usarse para suplantar identidades ni para enganar, y conviene indicar que el audio es sintetico al compartirlo.
- Riesgo de alucinacion acustica: como todo TTS, puede producir artefactos o prosodia erronea en textos fuera de dominio.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar el corpus STOMA segun el BibTeX de la model card.
- Dependencias fragiles: requiere espeak-ng instalado, `parallel_wavegan` con `--no-build-isolation` y, en Windows, configurar `PHONEMIZER_ESPEAK_LIBRARY` con la ruta de `libespeak-ng.dll`.
- No hay informacion publicada sobre sesgos de genero, edad o variedad dialectal del griego.
- No se documentan cuantizaciones ni formatos alternativos de pesos; el despliegue esta atado al ecosistema ESPnet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Modelo base M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- espeak-ng: https://github.com/espeak-ng/espeak-ng
