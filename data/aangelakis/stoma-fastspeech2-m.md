# aangelakis/stoma-fastspeech2-M

## Resumen

STOMA voice M es un modelo de síntesis de voz (text-to-speech) para griego moderno, desarrollado por el usuario aangelakis y publicado en Hugging Face bajo la librería ESPnet. Se trata de un sistema acústico FastSpeech2 de 37,16 M de parámetros entrenado desde cero, acoplado a un vocoder HiFi-GAN de 13,93 M de parámetros, lo que da un total de 51,08 M de parámetros y un tamaño de repositorio de 0,2 GB. La voz corresponde a un hablante masculino principal del corpus STOMA, un conjunto de grabaciones de estudio en griego.

El modelo resuelve la generación de voz sintética en griego moderno a partir de texto, tomando como entrada fonemas griegos generados con espeak-ng (con marcas de acento) y produciendo audio mono a 22.050 Hz. Es relevante porque el griego es un idioma con relativamente pocos recursos TTS abiertos de calidad, y este modelo forma parte de una familia de seis voces (F, M, F1, F2, M1, M2) publicadas con licencia CC BY 4.0, lo que facilita su uso comercial y su integración en aplicaciones de accesibilidad, lectura de contenidos o asistentes de voz.

A diferencia de los grandes modelos de lenguaje, no es un transformer generativo de texto sino un pipeline TTS clásico de dos etapas (modelo acústico y vocoder), por lo que su huella de memoria y requisitos de cómputo son muy reducidos y puede ejecutarse en CPU o en GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acústico no autorregresivo) + vocoder HiFi-GAN |
| Parametros totales | 51,08 M (37,16 M FastSpeech2 + 13,93 M generador HiFi-GAN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS por fonemas; no dispone de ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones específicas; pesos en precisión de entrenamiento dentro del formato ESPnet) |
| Idiomas soportados | Griego moderno (código `el`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pesos ESPnet (checkpoint de ESPnet2, descargable vía `Text2Speech.from_pretrained`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema FastSpeech2: un modelo acústico no autorregresivo que predice características mel a partir de la secuencia de fonemas, con duraciones obtenidas de un profesor Tacotron2 (knowledge distillation de duraciones). La entrada son fonemas griegos generados con espeak-ng con marcas de acento, y la salida es audio mono de 22.050 Hz. El vocoder es un generador HiFi-GAN entrenado sobre el hablante masculino principal.

El entrenamiento se realizó desde cero sobre el corpus STOMA: 4.674 clips y 8 horas, 53 minutos y 37 segundos de habla leída (read speech) del hablante masculino principal, con una frecuencia fundamental media (F0) de 118,73 Hz. No se documentan en la información disponible detalles sobre número de tokens, composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un pipeline TTS de este tipo). Tampoco se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en griego moderno a partir de texto, con salida de audio mono a 22.050 Hz.
- Conversión texto a fonemas mediante espeak-ng (tokenizador `espeak_ng_greek`) con marcas de acento.
- Modelo acústico no autorregresivo con predicción de duraciones (procedentes de un profesor Tacotron2).
- Vocoder HiFi-GAN entrenado específicamente para la voz masculina principal.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No es un modelo de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada: solo griego moderno; palabras en inglés, abreviaturas y números inusuales pueden pronunciarse mal.
- No dispone de modo de razonamiento (thinking), visión ni audio de entrada; únicamente entrada de texto y salida de audio.
- Forma parte de una familia de seis voces (F, M, F1, F2, M1, M2) con el mismo pipeline, lo que permite seleccionar timbre y género.

## Casos de uso

- Lectura de contenidos en griego para accesibilidad: el modelo puede convertir artículos, noticias o documentación en audio para personas con discapacidad visual, aprovechando su salida a 22.050 Hz y su licencia CC BY 4.0 para uso comercial.
- Asistentes de voz y atención al cliente en griego: integrado en un pipeline de diálogo, el modelo sintetiza respuestas del bot con una voz masculina natural; su reducido tamaño (51 M de parámetros) permite desplegarlo en servidores modestos o incluso en local.
- Audiolibros y narración de textos largos: al ser un modelo no autorregresivo y ligero, puede procesar párrafos extensos de forma rápida y determinista, adecuado para narración de habla leída (que es el dominio de entrenamiento).
- Sistemas de megafonía y avisos automáticos: anuncios en estaciones, aeropuertos o comercios en griego, donde la voz masculina principal del corpus STOMA encaja con el registro formal de habla leída.
- Generación de audio para prototipos y demos de productos en griego: equipos que necesiten voces sintéticas para pruebas de UX o vídeos de producto pueden usar el modelo sin coste de licencia (CC BY 4.0 con atribución).
- Investigación en TTS y evaluación de corpus: al estar entrenado sobre el corpus STOMA y publicarse junto a la familia de seis voces, sirve como línea base reproducible para experimentos de síntesis en griego y para comparar técnicas de destilación de duraciones.
- Integración en aplicaciones educativas de aprendizaje de griego: pronunciación de frases y vocabulario con una voz clara de habla leída, útil para ejercicios de escucha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, WER, MCD ni comparativas con otros sistemas TTS) más allá de los datos de entrenamiento y los ejemplos de audio de muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el total de parámetros es de 51,08 M (aproximadamente 205 MB en pesos), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o una RTX de gama baja (por ejemplo, RTX 3050 o inferior) es más que suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y también en CPU.
- Opciones de despliegue: ESPnet2 (`Text2Speech.from_pretrained`), con dependencias `torch`, `espnet`, `espnet_model_zoo`, `pyworld`, `phonemizer`, `h5py`, `soundfile` y `parallel_wavegan`; requiere `espeak-ng` instalado en el sistema. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible en la información proporcionada; al ser un modelo no autorregresivo de 51 M de parámetros, se espera una inferencia rápida, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA voice M (este modelo) | 51,08 M (37,16 M + 13,93 M) | No aplica (TTS) | No disponible | CC BY 4.0 | Hugging Face, librería ESPnet |
| STOMA voice F | No disponible en la información | No aplica (TTS) | No disponible | CC BY 4.0 | Hugging Face, misma familia |
| STOMA voice F1 / F2 / M1 / M2 | No disponible en la información | No aplica (TTS) | No disponible | CC BY 4.0 | Hugging Face, misma familia (fine-tuned) |

No se dispone en la información proporcionada de datos sobre otros sistemas TTS en griego (por ejemplo, modelos comerciales o de otras librerías) con los que comparar parámetros, contexto o rendimiento; por tanto, la comparativa se limita a las variantes de la propia familia STOMA.

## Limitaciones y advertencias

- Solo griego moderno: palabras en inglés, abreviaturas y números inusuales pueden pronunciarse incorrectamente.
- Entrenado sobre habla leída (read speech), por lo que no es adecuado para entrega conversacional ni con alta carga emocional.
- La voz pertenece a un hablante real: no debe usarse para suplantar a nadie ni para engañar; el autor recomienda indicar que el audio es sintético al compartirlo.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de errores de pronunciación y prosodia en textos fuera del dominio de entrenamiento.
- Limitación de licencia: CC BY 4.0 exige atribución; es compatible con uso comercial siempre que se cumpla con la atribución y se cite el corpus (artículo de Raptakis et al., 2026).
- Dependencias externas: requiere `espeak-ng` instalado y, en Windows, configurar `PHONEMIZER_ESPEAK_LIBRARY` con la ruta de `libespeak-ng.dll`; además, en Python 3.12 hay que instalar `setuptools<81` y `parallel_wavegan` con `--no-build-isolation`, y aplicar un parche de compatibilidad de `scipy.signal.kaiser`.
- No se documentan métricas objetivas de calidad (MOS, WER, MCD), por lo que la evaluación en producción debe realizarse mediante pruebas propias.
- Al ser un modelo de 51 M de parámetros entrenado con unas 8,9 horas de audio, su expresividad y cobertura prosódica son limitadas en comparación con sistemas TTS neuronales más grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Corpus STOMA (dataset): https://huggingface.co/datasets/aangelakis/STOMA
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- espeak-ng (repositorio): https://github.com/espeak-ng/espeak-ng
- Artículo del corpus STOMA: https://doi.org/10.1007/s10579-026-09973-1
- Muestras de audio: https://huggingface.co/aangelakis/stoma-fastspeech2-M/resolve/main/samples/1.wav , https://huggingface.co/aangelakis/stoma-fastspeech2-M/resolve/main/samples/2.wav , https://huggingface.co/aangelakis/stoma-fastspeech2-M/resolve/main/samples/3.wav
