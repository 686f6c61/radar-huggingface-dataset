# hf-intelligence-index/tts-low-resource-r3f48479e

## Resumen

El modelo `hf-intelligence-index/tts-low-resource-r3f48479e` es un sistema de texto a voz (TTS) basado en VITS, de un único hablante, especializado en galés (`cy`). Lo desarrolla el usuario `hf-intelligence-index` mediante ajuste fino del modelo `facebook/mms-tts-cym` sobre aproximadamente 30 minutos de grabaciones de una hablante concreta, con el objetivo de reproducir su timbre y su prosodia.

Con 36,28 millones de parámetros y un tamaño de repositorio de 0,4 GB, el modelo está pensado para síntesis de voz de baja latencia en un único idioma de bajos recursos, un caso cada vez más habitual en pipelines de accesibilidad, doblaje y asistentes de voz de nicho. Su relevancia radica en que demuestra cómo un modelo multilingüe preentrenado grande puede adaptarse con muy pocos datos a una voz concreta sin necesidad de infraestructura masiva.

La salida se genera a una frecuencia de muestreo de 16 kHz y se distribuye bajo licencia Creative Commons Attribution 4.0, lo que permite uso comercial con atribución. El modelo se publicó el 26 de diciembre de 2026 y, en la información disponible, registra cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (`VitsModel`) |
| Parametros totales | 36.284.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz, no autoregresivo de contexto extendido) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Galés (`cy`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de texto a voz de extremo a extremo basado en un VAE condicional con codificador de texto, codificador de posterior acústico, decodificador de flujo y vocoder neuronal integrado. Incluye un mecanismo de alineamiento monotónico (MAS) para derivar duraciones de fonema de forma no supervisada. La arquitectura es de un único hablante, con un vocabulario y un tokenizador `AutoTokenizer` heredados de `facebook/mms-tts-cym`. La salida se genera a 16 kHz.

El entrenamiento consistió en un ajuste fino sobre el modelo base `facebook/mms-tts-cym` usando aproximadamente 30 minutos de grabaciones en galés de una hablante objetivo (dataset `hf-intelligence-index/fx-tts-low-resource`). Las pérdidas combinadas incluyen STFT multi-resolución, energía, divergencia KL y log-duration, además de duraciones MAS. Se empleó el optimizador AdamW con una tasa de aprendizaje de 2e-5 y espectrogramas de magnitud lineal (no logarítmicos) para el codificador de posterior. No se documenta el número total de tokens de texto utilizados ni la composición exacta del corpus de grabación más allá de la duración indicada.

## Capacidades

- Síntesis de voz de un único hablante en galés con una voz femenina específica (la de la hablante de las grabaciones de referencia).
- Generación de muestras de audio a 16 kHz a partir de texto en galés.
- Tokenización de texto en galés mediante el vocabulario heredado de `facebook/mms-tts-cym`.
- Alineamiento monotónico (MAS) para derivar duraciones de fonema durante el entrenamiento e inferencia.
- Capacidad de reproducción de prosodia y timbre de la hablante objetivo, medida con una similitud de hablante de 0,875 frente a 30 clips de referencia (WavLM x-vector).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni otras modalidades.
- Soporte multilingüe: no; está limitado al galés.

## Casos de uso

- Audiolibros y narración en galés: el modelo sintetiza texto de forma directa con una voz coherente de narradora, adecuada para leer capítulos completos o artículos largos sin cambiar de timbre.
- Accesibilidad para contenidos web y aplicaciones en galés: permite añadir lecturas en voz alta de artículos y documentos para personas con discapacidad visual, usando una voz natural en un idioma con poca oferta de TTS comercial.
- Doblaje y locución de bajo presupuesto: para proyectos de vídeo, podcast o materiales educativos en galés, se puede generar la locución a partir del guion sin contratar una grabación en estudio, siempre que la calidad de 16 kHz sea suficiente.
- Asistentes de voz y avisos del hogar en galés: integración en dispositivos con reconocimiento de comandos o avisos hablados para usuarios galófonos, donde la latencia y el tamaño reducido del modelo (0,4 GB) permiten su ejecución en local.
- Preservación lingüística y aplicaciones educativas: generación de ejercicios de pronunciación y materiales de aprendizaje con una voz consistente y controlada, de utilidad para escuelas y colectivos de recuperación del idioma.
- Sistemas de mensajes de voz para administraciones públicas: lectura automática de avisos, circulares o notificaciones en galés con una única voz estable, reduciendo la necesidad de grabaciones humanas repetidas.
- Integración en pipelines de TTS de bajo consumo: por su tamaño y arquitectura VITS, puede ejecutarse en CPU o en GPUs de gama baja para entornos con recursos limitados y volumen bajo de síntesis.

## Benchmarks y rendimiento

Evaluación publicada en la model card:

| Metrica | Valor |
|---|---|
| Similitud de hablante (WavLM x-vector vs 30 clips de referencia) | 0.875 |
| WER (wav2vec2-xlsr-53-ft-cy-en) | 0.34 |

No se han publicado resultados de benchmarks adicionales (MOS, MCD, RTF) en la información disponible. El WER de 0,34 sobre el ASR `wav2vec2-xlsr-53-ft-cy-en` indica que la inteligibilidad es moderada y con margen de mejora.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 36,28 M de parámetros en safetensors, el peso en precisión completa ocupa aproximadamente 145 MB (36,28 M x 4 bytes). Con cuantización a 16 bits se reduce a unos 73 MB y a 8 bits a unos 36 MB; no obstante, no se documentan tipos de cuantización oficiales.
- GPU recomendadas: no se especifican. Cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) o incluso CPU es suficiente para la inferencia; el modelo cabe holgadamente en GPUs de gama baja y en memoria unificada de equipos Apple.
- Cabe en GPU consumer: sí, en prácticamente todas. También es viable en CPU para volúmenes moderados de síntesis.
- Opciones de despliegue: `transformers` con `VitsModel` y `AutoTokenizer` (según la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo autoregresivo de texto.
- Latencia y throughput estimados: no disponibles. La arquitectura VITS es no autoregresiva y suele ofrecer latencias bajas, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-intelligence-index/tts-low-resource-r3f48479e | 36,28 M | no disponible | Galés | CC BY 4.0 | Hugging Face |
| facebook/mms-tts-cym | no disponible (modelo base) | no disponible | Galés | CC BY 4.0 | Hugging Face |
| Otros TTS VITS de baja capacidad | no disponible | no disponible | variables | no disponible | no disponible |

El modelo se diferencia de `facebook/mms-tts-cym` por ser un ajuste fino de un único hablante, mientras que el base está orientado a una voz genérica en galés. No se dispone de datos comparativos de rendimiento entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado con unos 30 minutos de grabaciones de una única hablante, puede heredar sesgos de pronunciación, entonación y vocabulario de esa hablante y no representar variantes dialectales del galés.
- Riesgo de alucinación acústica: como en todo TTS, puede producir artefactos, silencios inesperados o pronunciaciones incorrectas en palabras fuera del vocabulario o en extranjerismos.
- Limitación de contexto e idioma: solo soporta galés (`cy`); no se ha validado en otros idiomas ni en código mixto.
- Calidad de audio limitada a 16 kHz, inferior a los 24 kHz o 48 kHz de modelos TTS de gama alta.
- WER de 0,34 en la evaluación con ASR: la inteligibilidad no es perfecta y conviene validarla en producción con pruebas propias.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar autoría y mantener la licencia. No se documentan restricciones adicionales de uso.
- El modelo no incluye control de emoción, velocidad ni estilo; el ajuste de prosodia se limita a la distribución aprendida en el corpus.
- Sin soporte documentado de cuantización ni de despliegue optimizado (ONNX, CTranslate2, etc.), lo que puede limitar la eficiencia en producción.
- No se han publicado benchmarks formales (MOS, RTF) ni pruebas de robustez frente a texto largo o caracteres especiales.

## Enlaces

- [Hugging Face - hf-intelligence-index/tts-low-resource-r3f48479e](https://huggingface.co/hf-intelligence-index/tts-low-resource-r3f48479e)
- [Modelo base - facebook/mms-tts-cym](https://huggingface.co/facebook/mms-tts-cym)
- [Dataset de grabaciones - hf-intelligence-index/fx-tts-low-resource](https://huggingface.co/datasets/hf-intelligence-index/fx-tts-low-resource)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
