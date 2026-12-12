# luel/emofi-tts

## Resumen

EmoFI-TTS es un sistema de síntesis de voz expresiva controlado por rostro, presentado en el artículo arXiv:2610.30477 (Jeon, Beyene, Maltais, Kim y Adelani, 2026). El modelo combina tres señales de entrada: una imagen facial que determina la emoción y su intensidad, una locución de referencia que fija la identidad del hablante y un texto que define el contenido lingüístico. El resultado es una voz sintética que reproduce la emoción expresada en la cara de entrada con un nivel de intensidad graduable.

La arquitectura parte de un backbone FastSpeech2 / Meta-StyleSpeech al que se añade un vector de estilo proyectado linealmente, un módulo de refinamiento condicionado por intensidad y un vocoder HiFi-GAN universal. El sistema completo se distribuye en el checkpoint `refinement_15000.pth.tar`, mientras que el backbone entrenado con emparejamiento entre hablantes (`backbone_30000.pth.tar`) sirve como punto de partida para reentrenar el módulo de refinamiento.

Es relevante porque aborda una carencia habitual en TTS emocional: el control fino y desacoplado de la emoción y su intensidad sin depender de etiquetas manuales en inferencia. El modelo está entrenado únicamente sobre el corpus MEAD (inglés, seis emociones, tres niveles de intensidad, grabaciones de estudio) y se publica con licencia MIT, lo que facilita su uso en investigación y prototipado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastSpeech2 / Meta-StyleSpeech con vector de estilo proyectado linealmente, módulo de refinamiento condicionado por intensidad y vocoder HiFi-GAN |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS no autorregresivo basado en texto fonetizado) |
| Tipos de cuantización | no disponible (checkpoints en punto flotante, sin versiones cuantizadas publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth.tar`, `.pt`) |
| Entrada | Imagen facial (encoder ResNet-50, 768-d) + locución de referencia + texto |
| Vocoder | HiFi-GAN universal (`generator_universal.pth.tar`) |
| Tamaño del repositorio | 2,0 GB |
| Dataset de entrenamiento | luel/emofi-mead (derivado de MEAD) |

## Arquitectura y entrenamiento

El modelo emplea un backbone de síntesis acústica no autorregresivo de la familia FastSpeech2, inspirado en Meta-StyleSpeech, en el que la identidad del hablante y el estilo emocional se inyectan mediante un único vector de estilo proyectado linealmente. Sobre esta base se añade un módulo de refinamiento condicionado por intensidad que ajusta la prosodia y la expresividad según el nivel emocional predicho a partir de la imagen facial. La señal acústica se convierte en audio con un vocoder HiFi-GAN universal preentrenado.

El entrenamiento se realizó sobre el corpus MEAD, que cubre seis emociones (neutral, enfado, alegría, tristeza, sorpresa y miedo) en tres niveles de intensidad, en inglés y con grabaciones de estudio. El backbone se entrenó con emparejamiento entre hablantes (cross-speaker pairing), y el checkpoint `backbone_30000.pth.tar` se ofrece como punto de partida para el reentrenamiento del módulo de refinamiento. La model card no detalla el número de tokens de audio ni la composición exacta del dataset, por lo que esos datos figuran como no disponibles.

## Capacidades

- Síntesis de voz a partir de texto con identidad de hablante transferida desde una locución de referencia.
- Control de emoción a partir de una imagen facial, con seis categorías: neutral, enfado, alegría, tristeza, sorpresa y miedo.
- Modulación de la intensidad emocional en tres niveles, predicha desde el rostro de entrada.
- Generación de audio mediante vocoder HiFi-GAN universal.
- Extracción de embeddings faciales con un encoder ResNet-50 de 768 dimensiones para procesar caras nuevas.
- Evaluación integrada de emoción e intensidad mediante un reconocedor de emoción en habla (Wav2Vec2 afinado sobre MEAD, `best_model.pt`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no, solo inglés.
- Modo de razonamiento (thinking mode), visión generativa o audio de entrada: no disponible.

## Casos de uso

- Investigación en TTS emocional: el modelo sirve como línea base reproducible para estudiar el control desacoplado de emoción e intensidad, con código, recetas de entrenamiento y scripts de evaluación publicados.
- Aviatares conversacionales con expresión facial coherente: dado un fotograma o retrato del usuario o del personaje, el sistema genera una locución cuya emoción e intensidad coinciden con la cara mostrada, útil en prototipos de asistentes virtuales.
- Doblaje expresivo de contenido: a partir de una locución de referencia del actor y una imagen con la emoción deseada, se puede generar una versión emocional alternativa de una misma frase para pruebas de montaje.
- Generación de datasets sintéticos de voz emocional: el modelo puede aumentar corpus de entrenamiento para reconocedores de emoción en habla, con control explícito de la etiqueta de emoción e intensidad.
- Pruebas de accesibilidad y audiolibros experimentales: permite explorar narraciones con carga emocional variable manteniendo la identidad de un narrador de referencia.
- Evaluación de modelos SER (speech emotion recognition): el reconocedor `best_model.pt` incluido permite medir de forma objetiva la emoción y la intensidad de audios generados, útil en pipelines de validación.
- Demostraciones académicas de transferencia de estilo: al separar identidad (referencia de audio), emoción (rostro) y contenido (texto), facilita experimentos controlados sobre cada factor por separado.

## Benchmarks y rendimiento

Resultados objetivos sobre el conjunto de test de MEAD disjunto por hablante, con nivel de intensidad predicho a partir del rostro (tablas 1 y 2 del artículo):

| Sistema | WER (%) | UTMOS | L1 | L2 | L3 | Precisión de intensidad |
|---|---|---|---|---|---|---|
| EmoFI-TTS | 6,9 | 3,14 | 76,4 | 42,8 | 74,1 | 64,4 |
| Grabaciones reales | 6,6 | 2,86 | 69,7 | 34,6 | 80,3 | 61,5 |

L1 a L3 son el recall por nivel de intensidad medido con el reconocedor de emoción en habla publicado. La model card remite al artículo para la evaluación humana y las líneas base comparativas, que no se incluyen en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 2,0 GB e incluye varios checkpoints, por lo que el conjunto completo requiere al menos esa cantidad de almacenamiento.
- GPU recomendadas: no especificadas por el autor. Al tratarse de un modelo no autorregresivo de tamaño moderado con vocoder HiFi-GAN, es previsible que quepa en GPU de consumo, pero no hay cifras oficiales.
- ¿Cabe en GPU de consumo? No confirmado por el autor; no disponible.
- Opciones de despliegue: el código de referencia está en github.com/luelhagos/Emofi y se ejecuta con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente a este TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El artículo referencia líneas base en su evaluación, pero sus cifras no se incluyen en la model card. Como referencia cualitativa de la categoría:

| Modelo | Enfoque | Idiomas | Licencia | Control emocional |
|---|---|---|---|---|
| EmoFI-TTS | FastSpeech2 + StyleSpeech con refinamiento por intensidad y HiFi-GAN | inglés | MIT | por rostro, 6 emociones × 3 intensidades |
| Meta-StyleSpeech | TTS multi-hablante con estilo | inglés | investigación | no |
| FastSpeech2 | TTS no autorregresivo | multiidioma | MIT (implementación) | no nativo |
| Modelos TTS comerciales | propietarios | múltiples | propietaria | variable |

Los datos de los modelos alternativos no provienen de la información proporcionada y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre MEAD: seis emociones, tres niveles de intensidad, inglés y grabaciones de estudio. El comportamiento fuera de esa distribución no está evaluado.
- La transferencia de voz a hablantes y condiciones de grabación ajenos a MEAD no se ha evaluado y no debe asumirse.
- Solo admite inglés; no hay soporte multilingüe documentado.
- Uso previsto de investigación; la model card no garantiza calidad en producción.
- Riesgo de uso indebido para suplantar voces: el autor advierte explícitamente de no imitar la voz de una persona sin consentimiento.
- No se documentan sesgos específicos, tasas de alucinación (no aplica del mismo modo a un TTS) ni métricas de robustez ante texto fuera de dominio.
- Licencia MIT para código y checkpoints TTS; el generador HiFi-GAN universal procede de los autores de HiFi-GAN, también bajo MIT.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación por parte de la comunidad es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luel/emofi-tts
- Artículo: https://arxiv.org/abs/2610.30477
- Repositorio de código: https://github.com/luelhagos/Emofi
- Dataset: https://huggingface.co/datasets/luel/emofi-mead
- HiFi-GAN: https://github.com/jik876/hifi-gan
