# aangelakis/stoma-fastspeech2-F

## Resumen

STOMA FastSpeech2-F es un modelo de síntesis de voz (text-to-speech) para griego moderno desarrollado por el usuario aangelakis, que implementa una voz femenina principal entrenada desde cero sobre grabaciones de estudio del corpus STOMA. El sistema combina un modelo acústico FastSpeech2 no autorregresivo con un vocoder neuronal HiFi-GAN, y se distribuye a través de la librería ESPnet con un tamaño total de 51,08 millones de parámetros (204,71 MB en disco).

El modelo resuelve la generación de habla sintética en griego moderno a partir de texto, produciendo audio mono a 22.050 Hz. Su relevancia radica en que el griego es un idioma con recursos TTS abiertos limitados, y este modelo forma parte de una familia de seis voces (F, M, F1, F2, M1, M2) que cubren voces masculinas y femeninas con distintos timbres. La entrada se procesa mediante fonemas de espeak-ng para griego con marcas de acentuación, lo que permite un control preciso de la pronunciación.

Al estar liberado bajo licencia CC BY 4.0 y con un tamaño reducido, el modelo es adecuado para despliegues en producción con requisitos de latencia bajos y para investigación en síntesis de voz para idiomas de recursos medios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acústico) + HiFi-GAN (vocoder) |
| Parametros totales | 51,08 M (37,16 M FastSpeech2 + 13,93 M generador HiFi-GAN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a TTS; procesa una frase por inferencia) |
| Tipos de cuantizacion | No disponible (pesos en precisión original de ESPnet) |
| Idiomas soportados | Griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Checkpoints de ESPnet (repo de 0,2 GB) |
| Frecuencia de muestreo de salida | 22.050 Hz, mono |
| Entrada | Fonemas de espeak-ng para griego con marcas de acento |
| Datos de entrenamiento | 4.674 clips, 7:46:21 de habla leída |
| F0 medio de la voz | 195,53 Hz |

## Arquitectura y entrenamiento

El modelo acústico es un FastSpeech2 entrenado desde cero, con duraciones obtenidas de un profesor Tacotron2. FastSpeech2 es una arquitectura no autorregresiva que predice directamente los parámetros acústicos (mel-espectrograma) a partir de la secuencia de fonemas, lo que permite una síntesis paralela y por tanto de baja latencia en comparación con modelos autorregresivos como Tacotron2. El vocoder es un HiFi-GAN entrenado específicamente sobre la voz femenina principal, que convierte el mel-espectrograma en la forma de onda final a 22.050 Hz.

El entrenamiento se realizó sobre 4.674 clips que suman 7 horas, 46 minutos y 21 segundos de habla leída procedente del corpus STOMA. La entrada se tokeniza con el tokenizador de fonemas `espeak_ng_greek`, lo que introduce las marcas de acento del griego. No se dispone de información sobre el uso de RLHF, DPO u otras técnicas de alineamiento, ni sobre la composición detallada del dataset más allá del corpus citado. El modelo forma parte de una familia de seis voces: las voces F y M se entrenaron desde cero, mientras que F1, F2, M1 y M2 se obtuvieron por fine-tuning a partir de F y M respectivamente, con 1.301 clips adicionales cada una.

## Capacidades

- Síntesis de voz en griego moderno a partir de texto, con salida de audio mono a 22.050 Hz.
- Control de pronunciación mediante fonemas de espeak-ng con marcas de acentuación.
- Voz femenina principal con F0 medio de 195,53 Hz.
- Generación paralela (no autorregresiva) gracias a FastSpeech2, adecuada para aplicaciones de baja latencia.
- Integración con el ecosistema ESPnet (`Text2Speech.from_pretrained`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo de razonamiento.
- Capacidad multilingüe limitada al griego moderno; palabras en inglés, abreviaturas y números inusuales pueden pronunciarse incorrectamente.

## Casos de uso

- Audiolibros y lectura de textos en griego: el modelo sintetiza frases largas con pronunciación controlada mediante fonemas acentuados, adecuado para narrar contenido escrito en griego moderno con la voz femenina F.
- Sistemas de atención al cliente por voz en griego: al ser no autorregresivo y de solo 51 M de parámetros, permite respuestas de voz con baja latencia en IVR y asistentes telefónicos que operen en griego.
- Accesibilidad para personas con discapacidad visual: convierte texto en griego (webs, documentos, notificaciones) en audio inteligible, aprovechando la salida a 22.050 Hz y la integración con ESPnet.
- Generación de avisos y locuciones para transporte público o megafonía: la voz femenina estable y el bajo coste computacional permiten generar anuncios pregrabados en griego para estaciones, aeropuertos o comercios.
- Prototipado de interfaces conversacionales en griego: investigadores y desarrolladores pueden integrar el modelo en pipelines de diálogo para evaluar la calidad percibida de voces sintéticas en griego antes de invertir en modelos comerciales.
- Creación de contenido educativo y material didáctico en griego: síntesis de lecciones, ejercicios de pronunciación o material de aprendizaje de griego moderno con una voz clara de habla leída.
- Investigación en síntesis de voz para idiomas de recursos medios: el modelo y el corpus STOMA sirven como base para experimentos de fine-tuning, comparación de vocoders o adaptación a otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS (Mean Opinion Score), MCD (Mel Cepstral Distortion) ni comparaciones cuantitativas con otros sistemas TTS. Únicamente se ofrecen muestras de audio de ejemplo generadas por el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión original (el modelo completo ocupa 204,71 MB en disco; FastSpeech2 148,88 MB y HiFi-GAN 55,83 MB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090, RTX 3060 o incluso una GPU integrada pueden ejecutar la inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también es viable en CPU para aplicaciones no críticas en latencia.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`) es la vía oficial. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos TTS de este tipo). Requiere espeak-ng instalado y el paquete `parallel_wavegan` para el vocoder.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser FastSpeech2 no autorregresivo, la síntesis es paralela y la latencia debería ser baja, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA FastSpeech2-F (este modelo) | 51,08 M | No aplica (TTS por frase) | Sin benchmarks publicados | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA FastSpeech2-M | 51,08 M (estimado, misma arquitectura) | No aplica | Sin benchmarks publicados | CC BY 4.0 | Hugging Face |
| STOMA FastSpeech2-F1 / F2 / M1 / M2 | 51,08 M (estimado) | No aplica | Sin benchmarks publicados | CC BY 4.0 | Hugging Face |

La comparativa más directa es con las otras cinco voces de la misma familia STOMA, que comparten arquitectura, licencia y corpus, diferenciándose en el hablante, el F0 medio y el proceso de entrenamiento (desde cero o fine-tuning). No se dispone de información sobre modelos TTS comparables de otros autores para griego moderno en la información proporcionada, por lo que no se incluyen alternativas externas.

## Limitaciones y advertencias

- Solo griego moderno: palabras en inglés, abreviaturas y números inusuales pueden pronunciarse incorrectamente.
- Entrenado con habla leída: no es adecuado para entrega conversacional ni para expresividad emocional alta.
- La voz pertenece a un hablante real: no debe usarse para suplantar identidad ni para engañar, y debe indicarse que el audio es sintético al compartirlo.
- Riesgo de alucinación en el sentido de pronunciación incorrecta de texto fuera de dominio (nombres propios, siglas, extranjerismos).
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar el corpus STOMA (artículo de Raptakis et al., 2026) y respetar los términos de atribución.
- Dependencia de espeak-ng: la calidad de la síntesis depende de la correcta instalación y configuración de espeak-ng (en Windows hay que definir `PHONEMIZER_ESPEAK_LIBRARY`).
- Requiere el paquete `parallel_wavegan` y un parche de compatibilidad con SciPy (`scipy.signal.kaiser = scipy.signal.windows.kaiser`), lo que añade fricción en el despliegue.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Artículo del corpus STOMA: https://doi.org/10.1007/s10579-026-09973-1
