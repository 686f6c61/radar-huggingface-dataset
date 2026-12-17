# aangelakis/stoma-fastspeech2-F1

## Resumen

STOMA voice F1 es un modelo de síntesis de voz (text-to-speech) para griego moderno desarrollado por aangelakis, construido con una arquitectura FastSpeech2 como modelo acústico y un vocoder HiFi-GAN. Se trata de una voz femenina obtenida mediante ajuste fino (fine-tuning) del modelo base `aangelakis/stoma-fastspeech2-F` sobre 1.301 clips (1 hora, 46 minutos y 58 segundos) de habla leída del corpus STOMA. El modelo completo ocupa 204,71 MB en disco, con 51,08 millones de parámetros en total.

La relevancia de este modelo radica en que cubre un nicho poco servido: la síntesis de voz en griego moderno con calidad de estudio y una licencia permisiva (CC BY 4.0) que permite uso comercial. El pipeline es completamente local, sin dependencias de APIs propietarias, y la inferencia se realiza mediante la librería ESPnet. La entrada es texto convertido a fonemas griegos mediante espeak-ng con marcas de acentuación, y la salida es audio mono a 22.050 Hz.

Al estar entrenado sobre habla leída y con un solo hablante, el modelo está orientado a aplicaciones de locución, accesibilidad y generación de contenido en griego, no a conversación espontánea ni a expresión emocional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acústico) + HiFi-GAN (vocoder) |
| Parametros totales | 51,08 M (FastSpeech2: 37,16 M; HiFi-GAN: 13,93 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no autoregresivo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pesos ESPnet (repo de 0,2 GB; FastSpeech2 148,88 MB + HiFi-GAN 55,83 MB) |

## Arquitectura y entrenamiento

El modelo combina un modelo acústico FastSpeech2 no autoregresivo con un vocoder neuronal HiFi-GAN. Las duraciones de los fonemas se obtienen de un profesor Tacotron2, y el modelo acústico se ha ajustado finamente desde el modelo base `aangelakis/stoma-fastspeech2-F`, que a su vez se entrenó desde cero con 4.674 clips (7 horas, 46 minutos y 21 segundos) del hablante principal femenino. El vocoder HiFi-GAN se entrenó sobre el hablante principal femenino y genera la forma de onda final a 22.050 Hz en mono.

Los datos de entrenamiento de esta variante F1 son 1.301 clips de habla leída del corpus STOMA, con una duración total de 1:46:58 y una frecuencia fundamental media (F0) de 200,93 Hz. La entrada al modelo son fonemas griegos generados por espeak-ng con marcas de acentuación. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de técnicas de RLHF o DPO, ya que no aplican a este tipo de modelo TTS.

## Capacidades

- Síntesis de voz en griego moderno a partir de texto, con salida de audio mono a 22.050 Hz.
- Voz femenina con F0 media de 200,93 Hz, entrenada sobre habla leída de estudio.
- Conversión de texto a fonemas griegos con marcas de acentuación mediante espeak-ng.
- Inferencia local mediante ESPnet, sin dependencias de servicios en la nube.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (etiquetas think) ni capacidades de visión o audio de entrada.
- Capacidad multilingüe limitada al griego moderno; palabras en inglés, abreviaturas y números inusuales pueden pronunciarse incorrectamente.

## Casos de uso

- Locución de contenidos en griego: generación de narraciones para audiolibros, podcasts o vídeos educativos en griego moderno, aprovechando la calidad de estudio del corpus de entrenamiento y la salida a 22.050 Hz.
- Accesibilidad web y móvil: conversión de artículos, noticias o documentación en griego a audio para personas con discapacidad visual, con inferencia local que evita enviar texto a servicios externos.
- Sistemas de atención telefónica automatizada: síntesis de mensajes informativos y respuestas pregrabadas dinámicamente en griego, con la ventaja de que el modelo cabe en 204,71 MB y puede desplegarse en servidores modestos.
- Generación de avisos y anuncios públicos: producción de mensajes de megafonía o avisos institucionales en griego con una voz consistente y controlada.
- Prototipado de interfaces de voz: integración en asistentes o aplicaciones de voz en griego durante fases de desarrollo, gracias a la licencia CC BY 4.0 y a la ausencia de costes por llamada.
- Investigación en síntesis de voz: uso como línea base para experimentos de TTS en griego, comparación de vocoders o ajuste fino con nuevos hablantes del corpus STOMA.
- Doctaje de vídeos y materiales formativos: sustitución de locuciones en griego en contenidos e-learning, con la advertencia de declarar que el audio es sintético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,08 millones de parámetros y 204,71 MB de pesos, la inferencia en FP32 requiere aproximadamente 0,2 GB de memoria, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requieren aceleradores de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4090 o incluso GPUs integradas con suficiente memoria; también puede ejecutarse en CPU.
- Opciones de despliegue: ESPnet (`espnet2.bin.tts_inference.Text2Speech`), con dependencias `torch`, `espnet`, `espnet_model_zoo`, `pyworld`, `phonemizer`, `h5py`, `soundfile` y `parallel_wavegan`; requiere espeak-ng instalado (en Windows, configurar `PHONEMIZER_ESPEAK_LIBRARY` con la ruta de `libespeak-ng.dll`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA F1 (este modelo) | 51,08 M | No aplica (TTS) | No disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA F (base) | No disponible | No aplica (TTS) | No disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA M1 | No disponible | No aplica (TTS) | No disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| Otros modelos TTS en griego | No disponible | No aplica (TTS) | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes de la misma familia STOMA publicadas por el mismo autor (F, M, F1, F2, M1, M2), todas con licencia CC BY 4.0 y arquitectura FastSpeech2 + HiFi-GAN. No se dispone de datos sobre modelos TTS alternativos en griego moderno con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo griego moderno: palabras en inglés, abreviaturas y números inusuales pueden pronunciarse incorrectamente.
- Entrenado sobre habla leída: no es adecuado para entrega conversacional ni para expresión emocional intensa.
- La voz pertenece a un hablante real: no debe usarse para suplantar identidad ni para engañar, y debe indicarse que el audio es sintético al compartirlo.
- Riesgo de alucinación: no aplica en el sentido de un modelo de lenguaje, pero sí existe riesgo de pronunciación errónea en texto fuera de dominio.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar el corpus STOMA según el BibTeX proporcionado.
- Caveat para producción: el modelo requiere espeak-ng y un conjunto específico de dependencias (incluida una corrección de compatibilidad `scipy.signal.kaiser` para `parallel_wavegan`), lo que añade complejidad al despliegue.
- No se han publicado métricas objetivas (MOS, WER, RTF) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Modelo base: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Otras voces de la familia: https://huggingface.co/aangelakis/stoma-fastspeech2-M, https://huggingface.co/aangelakis/stoma-fastspeech2-F2, https://huggingface.co/aangelakis/stoma-fastspeech2-M1, https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Artículo del corpus STOMA: Raptakis et al., "STOMA: A Multi-Speaker Greek Speech Corpus", Language Resources and Evaluation, Springer, 2026 (aceptado para publicación)
