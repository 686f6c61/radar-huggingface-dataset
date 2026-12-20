# aangelakis/stoma-fastspeech2-M1

## Resumen

STOMA M1 es un modelo de síntesis de voz (text-to-speech) para griego moderno, desarrollado por el usuario de Hugging Face aangelakis. Combina un modelo acústico FastSpeech2 con un vocoder HiFi-GAN y se ha entrenado con grabaciones de estudio del corpus STOMA. Se trata de una voz masculina obtenida mediante fine-tuning del modelo base aangelakis/stoma-fastspeech2-M (voz masculina principal entrenada desde cero con 4.674 clips y 8:53:37 de audio).

El modelo resuelve la generación de habla sintética en griego moderno a partir de texto, tomando como entrada fonemas griegos generados con espeak-ng (con marcas de acento) y produciendo audio mono a 22.050 Hz. Su relevancia radica en que el griego es un idioma con relativamente pocos recursos TTS open source de calidad, y este modelo ofrece una alternativa ligera (51,08 M de parámetros en total, 204,70 MB) con licencia permisiva CC BY 4.0.

La arquitectura es un pipeline clásico de dos etapas: FastSpeech2 para la predicción acústica (con duraciones derivadas de un profesor Tacotron2) y HiFi-GAN como vocoder. El modelo está pensado para aplicaciones de lectura de texto, accesibilidad y generación de audio en griego, no para conversación espontánea ni entrega emocional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acustico) + HiFi-GAN (vocoder) |
| Parametros totales | 51,08 M (FastSpeech2: 37,16 M; generador HiFi-GAN: 13,93 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en precision completa; no se documentan cuantizaciones) |
| Idiomas soportados | Griego moderno (codigo: el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pesos ESPnet (repo de 0,2 GB; FastSpeech2 148,88 MB + HiFi-GAN 55,83 MB) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline TTS en dos etapas. La primera es un modelo acústico FastSpeech2 cuyas duraciones se obtienen de un profesor Tacotron2; esta etapa se ha fine-tuneado a partir del modelo base aangelakis/stoma-fastspeech2-M. La segunda es un vocoder HiFi-GAN entrenado con el hablante masculino principal. La entrada son fonemas griegos de espeak-ng con marcas de acento, y la salida es audio mono a 22.050 Hz.

El entrenamiento de fine-tuning utilizó 1.301 clips con un total de 1:47:06 de habla leída del corpus STOMA (grabaciones de estudio). La frecuencia fundamental media (F0) de esta voz es de 128,30 Hz. No se documentan en la información disponible detalles sobre el número de tokens, composición del dataset más allá del corpus STOMA, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a TTS).

## Capacidades

- Síntesis de voz (text-to-speech) en griego moderno a partir de texto.
- Conversión de texto a fonemas griegos mediante espeak-ng con marcas de acento.
- Generación de audio mono a 22.050 Hz.
- Voz masculina con F0 media de 128,30 Hz.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al griego moderno; palabras en inglés, abreviaturas y números inusuales pueden pronunciarse incorrectamente.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio de entrada.

## Casos de uso

- Lectura de texto en griego para accesibilidad: el modelo convierte texto griego en audio inteligible a 22.050 Hz, adecuado para lectores de pantalla y aplicaciones de accesibilidad en griego moderno.
- Generación de audiolibros y contenido narrado: al estar entrenado con habla leída de estudio (1:47:06 de audio), encaja en la narración de textos largos en griego con una voz masculina consistente.
- Sistemas de atención telefónica con mensajes pregrabados dinámicos: puede sintetizar avisos y respuestas en griego para IVR, aunque no es apto para conversación espontánea ni entrega emocional.
- Aplicaciones educativas de aprendizaje de griego: permite generar ejemplos de pronunciación de frases y vocabulario con fonemas espeak-ng acentuados.
- Prototipado de asistentes de voz en griego: al ser un modelo ligero (51,08 M de parámetros, 204,70 MB) y con licencia CC BY 4.0, es adecuado para experimentación e integración en pipelines de TTS con ESPnet.
- Generación de avisos y notificaciones en griego para aplicaciones móviles o web: el modelo puede sintetizar frases cortas bajo demanda con un coste computacional reducido.
- Investigación en TTS para griego: sirve como punto de partida (fine-tuning) para nuevas voces o dominios, dado que el autor publica seis voces derivadas del mismo corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,08 M de parámetros (204,70 MB de pesos), la inferencia cabe holgadamente en GPUs consumer de gama media y baja, e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: sí, dado el tamaño reducido del modelo (204,70 MB de pesos).
- Opciones de despliegue: ESPnet (Text2Speech de espnet2) con espeak-ng y phonemizer; el autor proporciona un script de inferencia en Python 3.12 con dependencias torch, espnet, espnet_model_zoo, pyworld, phonemizer, h5py, soundfile y parallel_wavegan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aangelakis/stoma-fastspeech2-M1 | 51,08 M | No aplica (TTS) | No disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| aangelakis/stoma-fastspeech2-M | No disponible | No aplica (TTS) | No disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| aangelakis/stoma-fastspeech2-F1 | No disponible | No aplica (TTS) | No disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| aangelakis/stoma-fastspeech2-M2 | No disponible | No aplica (TTS) | No disponible | CC BY 4.0 | Hugging Face (ESPnet) |

Los modelos comparables pertenecen a la misma familia STOMA (voces F, M, F1, F2, M1, M2) y comparten arquitectura FastSpeech2 + HiFi-GAN y licencia CC BY 4.0. No se dispone de datos de benchmarks ni de parámetros de las otras voces en la información proporcionada.

## Limitaciones y advertencias

- Solo griego moderno: palabras en inglés, abreviaturas y números inusuales pueden pronunciarse incorrectamente.
- Entrenado con habla leída, por lo que no es adecuado para entrega conversacional ni altamente emocional.
- La voz pertenece a un hablante real: no debe usarse para suplantar a nadie ni para engañar, y debe indicarse que el audio es sintético al compartirlo.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de pronunciación errónea en texto fuera de dominio.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar el corpus STOMA (artículo de Raptakis et al., 2026) y respetar la atribución.
- Caveat para producción: requiere espeak-ng instalado y, en Windows, configurar la variable de entorno PHONEMIZER_ESPEAK_LIBRARY con la ruta de libespeak-ng.dll; además, el script de inferencia necesita un parche de compatibilidad (scipy.signal.kaiser = scipy.signal.windows.kaiser) por parallel_wavegan.
- No se documentan sesgos conocidos más allá de las limitaciones de idioma y estilo de habla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Modelo base: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Artículo del corpus STOMA: https://doi.org/10.1007/s10579-026-09973-1
