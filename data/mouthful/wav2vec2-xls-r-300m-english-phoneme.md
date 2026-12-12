# mouthful/wav2vec2-xls-r-300m-english-phoneme

## Resumen

wav2vec2-xls-r-300m-english-phoneme es un reconocedor de fonemas del inglés americano desarrollado por el usuario mouthful para el juego de pronunciación Mouthful. El modelo toma audio de voz y devuelve una secuencia de etiquetas IPA (42 símbolos) que representan los sonidos efectivamente pronunciados por el hablante, lo que permite al juego evaluar si el jugador ha articulado correctamente una palabra.

Se trata de un fine-tune del modelo facebook/wav2vec2-lv-60-espeak-cv-ft, que a su vez es un wav2vec2 XLS-R de 300 millones de parámetros preentrenado con auto-supervisión sobre Libri-Light y ajustado con datos de Common Voice. El ajuste específico para fonemas ingleses se realizó sobre 60 horas de LibriSpeech train-clean-100, usando como etiquetas las pronunciaciones del CMU Pronouncing Dictionary mapeadas a IPA. El resultado es un modelo de 315 millones de parámetros que reporta un phone error rate del 1,06 % sobre dev-clean de LibriSpeech.

Su relevancia es acotada pero clara: cubre una tarea concreta (reconocimiento fonético alineado con un inventario IPA reducido) con licencia Apache-2.0, lo que facilita su integración en aplicaciones de aprendizaje de idiomas, evaluación de pronunciación y herramientas de análisis fonético sin las restricciones de corpus como TIMIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R), transformer convolucional + atención, preentrenamiento auto-supervisado |
| Parametros totales | 315.481.770 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana típica wav2vec2 de ~10 s por fragmento, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | en (inglés americano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2 de tipo XLS-R: un extractor de características convolucional que procesa la onda de audio en bruto, seguido de un transformer que produce representaciones contextuales, y una cabeza de clasificación que en este caso emite 42 etiquetas IPA. El backbone procede de facebook/wav2vec2-lv-60-espeak-cv-ft, preentrenado sobre Libri-Light y ajustado previamente con Common Voice (CC0).

El fine-tune específico se realizó durante 2.000 pasos sobre 60 horas de LibriSpeech train-clean-100 (CC BY 4.0). Las etiquetas de fonemas provienen del CMU Pronouncing Dictionary, mapeadas a IPA. El autor indica explícitamente que no se usó TIMIT ni ningún otro corpus con licencia restrictiva. No se documentan en la model card detalles sobre RLHF, DPO ni técnicas de decodificación especulativa; el entrenamiento es supervisado estándar para etiquetado de frames.

## Capacidades

- Reconocimiento de fonemas del inglés americano sobre audio en bruto, con salida en un inventario de 42 tokens IPA.
- Evaluación de pronunciación: compara los fonemas detectados con una pronunciación de referencia (por ejemplo, la del CMU Pronouncing Dictionary).
- Procesamiento de habla continua, no limitado a palabras aisladas, gracias al preentrenamiento sobre corpus de voz de gran escala.
- Integración en pipelines de aplicaciones interactivas (el caso de uso original es un juego).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de audio, no generativo de texto.
- No dispone de capacidades multilingües más allá del inglés americano.
- No dispone de visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de pronunciación en apps de aprendizaje de inglés: el modelo transcribe el audio del alumno a fonemas IPA y se compara con la secuencia de referencia para calcular errores por fonema y dar retroalimentación específica.
- Juegos de fonética y gamificación del habla: es el uso original del modelo (Mouthful), donde detecta qué sonidos ha producido el jugador para validar la ronda.
- Herramientas de logopedia y terapia del habla: permite cuantificar la precisión articulatoria de un paciente comparando la salida fonética con el objetivo terapéutico.
- Análisis fonético de corpus de habla: extracción automática de transcripciones a nivel de fonema para estudios lingüísticos sobre 60 horas o más de audio inglés.
- Sistemas de subtitulado fonético o karaoke de pronunciación: alineación de fonemas con audio para resaltar visualmente los sonidos emitidos.
- Investigación en reconocimiento de habla: punto de partida para experimentos de adaptación a otros inventarios fonéticos o acentos, dado que el backbone es XLS-R y la licencia es permisiva.
- Filtrado de calidad en grabación de voces: detección de articulaciones incorrectas o ruidos que degradan una locución antes de publicarla.

## Benchmarks y rendimiento

| Benchmark | Resultado | Conjunto |
|---|---|---|
| Phone error rate (PER) | 1,06 % | LibriSpeech dev-clean |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) porque no aplican a esta tarea de reconocimiento fonético.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB de pesos más activaciones; en la práctica, entre 2 y 4 GB según el tamaño del lote y la longitud del audio.
- VRAM estimada en fp16: alrededor de 0,7 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660). Para procesamiento por lotes de audio largo, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en todas las GPU modernas con 4 GB o más; también es viable en CPU para audios cortos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, o exportación a formatos optimizados; no se documenta soporte nativo en vLLM ni llama.cpp (no son adecuados para este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; para un modelo de 315 M de parámetros en GPU consumer se espera procesamiento en tiempo real o superior, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| mouthful/wav2vec2-xls-r-300m-english-phoneme | 315 M | Reconocimiento de fonemas IPA (inglés) | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-lv-60-espeak-cv-ft | ~315 M | Reconocimiento de fonemas multilingüe (Espeak) | Apache-2.0 | Hugging Face |
| Modelos tipo wav2vec2-base-960h | ~95 M | Reconocimiento de habla (texto) | Apache-2.0 | Hugging Face |

La comparación directa con alternativas de reconocimiento fonético específico para inglés es limitada: el modelo base de Facebook cubre más idiomas pero no está optimizado para el inventario IPA inglés, y los modelos ASR convencionales producen texto, no fonemas. No se dispone de datos de rendimiento comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre inglés americano; el rendimiento en otros acentos o variedades del inglés no está documentado.
- El inventario de 42 tokens IPA es reducido, lo que puede colapsar contrastes fonéticos finos no representados.
- Riesgo de error en audio con ruido, solapamiento de hablantes o condiciones acústicas alejadas de LibriSpeech.
- El PER de 1,06 % se midió sobre dev-clean de LibriSpeech; en condiciones reales (micros de consumer, ruido ambiental) será previsiblemente mayor.
- El modelo no genera texto ni razona: cualquier uso que requiera comprensión semántica debe combinarse con otro modelo.
- Licencia Apache-2.0 permite uso comercial, pero el autor exige mantener el aviso de licencia y los créditos (LibriSpeech CC BY 4.0, CMUdict BSD, Common Voice CC0) al redistribuir.
- No se han evaluado sesgos por género, edad o etnia; el corpus de entrenamiento (LibriSpeech) tiene una distribución demográfica conocida y limitada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-xls-r-300m-english-phoneme
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset LibriSpeech (OpenSLR 12): https://www.openslr.org/12
- CMU Pronouncing Dictionary: https://www.speech.cs.cmu.edu/cgi-bin/cmudict
- Common Voice: https://commonvoice.mozilla.org
- Repositorio del juego Mouthful (script de entrenamiento `backend/scripts/train_en_phone.py`): no disponible como URL en la información proporcionada
