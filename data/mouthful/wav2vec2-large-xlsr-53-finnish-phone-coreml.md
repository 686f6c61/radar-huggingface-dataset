# mouthful/wav2vec2-large-xlsr-53-finnish-phone-coreml

## Resumen

`mouthful/wav2vec2-large-xlsr-53-finnish-phone-coreml` es un reconocedor de fonemas para finés derivado de `wav2vec2-large-xlsr-53`, afinado por el autor `mouthful` y convertido a Core ML (ML Program, fp16) para su uso en la aplicación de pronunciación Mouthful en iPhone. No es un modelo de propósito general: su salida es una secuencia de logits sobre un vocabulario de fonemas, pensada para emitir un veredicto de acierto o fallo en un juego de pronunciación.

El modelo parte de la arquitectura wav2vec2 de Facebook AI (representaciones auto-supervisadas de audio, fine-tuning con CTC) en su variante large, preentrenada con XLSR-53 sobre 53 idiomas. El repositorio proporciona únicamente los artefactos compilados para Core ML (`model.mlmodelc`, 602 MB) junto con `vocab.json` y `config.json`; el modelo base en formato original está en el repositorio `mouthful/wav2vec2-large-xlsr-53-finnish-phone`.

Su relevancia es acotada pero concreta: demuestra un flujo de conversión de un modelo de reconocimiento fonético a Core ML con cuantización fp16, con validación frente al modelo ONNX fp16 original y con métricas de latencia en dispositivo. Para desarrolladores que necesiten inferencia local de reconocimiento de fonemas en iOS sin depender de la nube, es una referencia útil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer auto-supervisado para audio, cabeza CTC); conversión a Core ML ML Program |
| Parametros totales | no disponible (el modelo base es wav2vec2-large; el dato exacto no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio en ventanas de 2, 4, 6, 8 o 12 s; 32.000, 64.000, 96.000, 128.000 o 192.000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (ML Program); el modelo base se convirtió desde ONNX fp16 |
| Idiomas soportados | finés (reconocimiento de fonemas); el preentrenamiento XLSR-53 cubre 53 idiomas, pero el fine-tuning es específico de finés |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML compilado (`model.mlmodelc`, 602 MB); modelo base en formato no especificado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-large de wav2vec 2.0: un extractor de características convolucional sobre la forma de onda a 16 kHz, seguido de un transformer que produce representaciones contextuales, y una cabeza de clasificación entrenada con Connectionist Temporal Classification (CTC) para alinear secuencias de audio y fonemas. El preentrenamiento procede de XLSR-53 (53 idiomas) y el ajuste fino se realizó sobre datos de fonemas en finés, según indica el nombre del modelo base `mouthful/wav2vec2-large-xlsr-53-finnish-phone`.

La conversión a Core ML se hizo con `coremltools` a ML Program en fp16. La entrada es un tensor `xm` de forma (1, 2, n) en float32: el canal 0 contiene la forma de onda normalizada a media cero y varianza unidad, con relleno de ceros hasta n; el canal 1 marca muestras reales (1) frente a relleno (0). La salida son logits de forma (1, n_frames, vocab) para la entrada rellenada, con un frame cada 20 ms; deben conservarse los primeros `(len - 400) // 320 + 1` frames. El `pad_token_id` de `config.json` corresponde al token en blanco de CTC.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de fonemas ni el uso de técnicas de optimización posteriores como RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento de fonemas en finés a partir de audio a 16 kHz, con salida de logits por frame (un frame cada 20 ms).
- Entrada con máscara de relleno explícita (canal 1), lo que permite procesar clips de duración variable hasta 12 s sin recalcular el grafo.
- Evaluación de pronunciación: el modelo permite obtener una puntuación y un veredicto de acierto o fallo, que es el uso previsto en la aplicación Mouthful.
- Inferencia local en dispositivo iOS mediante Core ML, con ejecución en GPU (`MLComputeUnitsCPUAndGPU`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo puramente acústico-fonético.
- Capacidades multilingües: no aplica al modelo ajustado, que está especializado en finés; el preentrenamiento XLSR-53 es multilingüe pero el fine-tuning no.

## Casos de uso

- Juegos y aplicaciones de práctica de pronunciación en iOS: el modelo recibe la grabación del usuario (2 a 12 s), calcula los logits por frame y la aplicación compara la secuencia de fonemas esperada con la reconocida para emitir un veredicto de acierto o fallo. Su tamaño (602 MB) y su latencia (22 a 101 ms en iPhone 17 según la duración) lo hacen viable en tiempo real en dispositivo.
- Evaluación de acento y articulación en herramientas de aprendizaje de finés: la salida por frame permite localizar qué fonemas concretos se desvían de la pronunciación de referencia, no solo una puntuación global.
- Transcripción fonética offline: conversión de grabaciones de finés a una secuencia de fonemas para anotación lingüística o corpus de investigación, sin enviar audio a servidores externos.
- Prototipado de pipelines de reconocimiento fonético en macOS/iOS: al estar en Core ML, se integra directamente en Xcode y en aplicaciones Swift, y sirve como referencia para convertir otros modelos wav2vec2 con `coremltools`.
- Filtrado y control de calidad en grabaciones: detección de clips mal pronunciados o con ruido antes de enviarlos a un sistema de reconocimiento de voz completo, usando el veredicto del modelo como primera criba.
- Investigación comparativa de cuantización: el modelo documenta el efecto de fp16 en Core ML frente a ONNX fp16 (0 flips en 940 clips de test, cambio mediano de puntuación 0), lo que lo convierte en un caso de estudio reproducible para evaluar cuantización en aceleradores Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER, PER) en la información disponible. Los únicos datos de rendimiento proporcionados son:

| Metrica | Valor |
|---|---|
| Concordancia con el modelo ONNX fp16 | 940 clips de test, 0 flips; diferencia de puntuación de 0,1 o menos en la mayoría; cambio mediano 0 |
| Latencia en iPhone 17 (GPU) | ~22 / 42 / 54 / 75 / 101 ms para 2 / 4 / 6 / 8 / 12 s de audio |
| Efecto del Neural Engine | el cálculo en media precisión del Neural Engine altera los logits unas 9 veces más que en GPU; se recomienda GPU |

## Requisitos de hardware

- Inferencia en dispositivo Apple (iPhone/iPad/Mac) mediante Core ML; el artefacto es un `model.mlmodelc` compilado de 602 MB.
- Ejecución recomendada en GPU con `MLComputeUnitsCPUAndGPU`; no se recomienda el Neural Engine por la degradación de precisión en los logits.
- VRAM o memoria unificada estimada: no disponible de forma explícita; el tamaño del artefacto (602 MB en fp16) da una cota inferior del espacio de pesos.
- No está pensado para GPU de escritorio (A100, H100, RTX 4090); no se proporcionan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo Core ML de reconocimiento fonético.
- Latencia medida en iPhone 17: 22 ms para 2 s de audio y 101 ms para 12 s, ejecutando en GPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano / formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mouthful/wav2vec2-large-xlsr-53-finnish-phone-coreml` | wav2vec2 + CTC, Core ML fp16 | 602 MB (`model.mlmodelc`) | Finés (fonemas) | Apache 2.0 | Hugging Face |
| `mouthful/wav2vec2-large-xlsr-53-finnish-phone` | wav2vec2 + CTC, formato original | no disponible | Finés (fonemas) | Apache 2.0 | Hugging Face |
| wav2vec2-large-xlsr-53 (modelo base de Facebook AI) | wav2vec2 preentrenado multilingüe | no disponible en la información proporcionada | 53 idiomas | no disponible en la información proporcionada | Hugging Face |

La comparación con alternativas de la misma categoría (reconocedores fonéticos para finés) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en fonemas de finés: no es un modelo de lenguaje ni un sistema de reconocimiento de voz general; no produce transcripciones ortográficas ni texto libre.
- La salida es de logits por frame con alineamiento CTC; el consumidor debe aplicar la decodificación y conservar solo los primeros `(len - 400) // 320 + 1` frames, descartando el relleno.
- El uso del Neural Engine degrada la precisión de los logits (unas 9 veces más de variación que en GPU); debe ejecutarse en GPU.
- La entrada debe estar a 16 kHz, normalizada a media cero y varianza unidad, y con la máscara de relleno correcta en el canal 1; un preprocesado incorrecto invalida los resultados.
- Duración máxima de audio: 12 s (192.000 muestras); no se documenta comportamiento para clips más largos.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento con acentos no nativos o ruido de fondo; estos datos no están disponibles.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base ni de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- No se proporciona el pipeline en Hugging Face (`pipeline: no disponible`), por lo que la carga automática con `transformers` no está garantizada para este repositorio Core ML.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-xlsr-53-finnish-phone-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-xlsr-53-finnish-phone
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
