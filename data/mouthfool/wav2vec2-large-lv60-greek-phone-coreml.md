# mouthfool/wav2vec2-large-lv60-greek-phone-coreml

## Resumen

`wav2vec2-large-lv60-greek-phone-coreml` es una conversión a Core ML del reconocedor de fonemas griego `mouthful/wav2vec2-large-lv60-greek-phone`, un modelo wav2vec2-large (arquitectura de reconocimiento de voz auto-supervisada de Meta) afinado para salida de fonemas en griego. El autor, `mouthfool`, lo publica en formato Core ML (ML Program, fp16) para su uso en el juego de pronunciación Mouthful en iPhone, lo que explica que el artefacto principal sea un paquete compilado `model.mlmodelc` en lugar de pesos estándar de PyTorch.

El modelo recibe audio a 16 kHz representado como tensor `xm` de forma (1, 2, n) —canal 0 con la forma de onda normalizada y canal 1 con máscara de relleno— y devuelve logits CTC por fotograma (uno cada 20 ms), con el `pad_token_id` de la configuración actuando como blank de CTC. Su relevancia práctica está en que permite reconocimiento de fonemas en tiempo real en dispositivos Apple sin dependencias de servidor, con latencias de decenas de milisegundos por clip.

No se dispone de datos sobre el tamaño exacto de parámetros del backbone ni sobre el corpus de entrenamiento o evaluación; la información disponible se limita a la conversión y a las métricas de fidelidad frente al modelo original en formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de audio de 2, 4, 6, 8 o 12 s; 16 kHz) |
| Tipos de cuantizacion | fp16 (Core ML, ML Program); el modelo base en HF no especifica cuantizaciones |
| Idiomas soportados | griego (fonemas); no se detallan otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML (`model.mlmodelc` compilado), más `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-large, un encoder transformer que opera sobre características extraídas por una pila convolucional del audio de entrada, preentrenado de forma auto-supervisada (variante lv60) y posteriormente afinado por el autor original para reconocimiento de fonemas en griego con cabeza CTC. La versión publicada aquí no es un reentrenamiento: es una conversión directa del checkpoint `mouthful/wav2vec2-large-lv60-greek-phone` a Core ML mediante `coremltools` en formato ML Program con precisión fp16, empaquetada como `model.mlmodelc` de 602 MB.

La innovación técnica de esta ficha está en la interfaz de inferencia: el tensor de entrada incluye un canal de máscara para el relleno, y la salida son logits por fotograma (uno cada 20 ms) que deben recortarse a los `(len - 400) // 320 + 1` fotogramas válidos. El autor advierte de que la inferencia debe ejecutarse en GPU (`MLComputeUnitsCPUAndGPU`) y no en el Neural Engine, porque la aritmética de media precisión del ANE introduce aproximadamente 9 veces más variación en los logits. La fidelidad respecto al modelo ONNX fp16 se validó con 534 clips de prueba sin ningún cambio en el veredicto de aprobado/suspenso del juego y con una diferencia mediana de puntuación de 0.

## Capacidades

- Reconocimiento de fonemas en griego a partir de audio de 16 kHz, con salida CTC por fotograma.
- Procesamiento de clips de duración fija de 2, 4, 6, 8 o 12 segundos (n = 32000, 64000, 96000, 128000, 192000 muestras), con relleno enmascarado.
- Inferencia local en dispositivos Apple mediante Core ML, sin necesidad de conexión a servidor.
- Ejecución acelerada en GPU (Metal) con latencias de decenas de milisegundos por clip.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Evaluación de pronunciación en aplicaciones móviles: el modelo convierte la grabación del usuario en una secuencia de fonemas que se compara con la transcripción esperada para emitir un veredicto de aprobado/suspenso, tal como hace el juego Mouthful en iPhone.
- Aprendizaje de griego como lengua extranjera: integrado en una app de idiomas, permite detectar fonemas mal pronunciados y dar retroalimentación a nivel fonético sin enviar audio a la nube.
- Herramientas de accesibilidad en iOS: transcripción fonética local para personas con dificultades de habla o para aplicaciones de logopedia que necesitan funcionar sin red.
- Investigación lingüística de campo: grabación y anotación fonética de corpus griegos en un portátil o iPad con Core ML, sin infraestructura de GPU dedicada.
- Sistemas de verificación de palabras clave: comparar la secuencia de fonemas reconocida con un conjunto de palabras objetivo para activar comandos por voz en apps offline.
- Prototipado de pipelines ASR: usar la salida de logits CTC como entrada a un decodificador o modelo de lenguaje para construir un reconocedor de voz griego completo en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento aportados por el autor son:

| Metrica | Valor |
|---|---|
| Fidelidad vs. ONNX fp16 | 0 cambios de veredicto en 534 clips; diferencia mediana de puntuación 0; diferencias de 0,1 o menos en la mayoría |
| Latencia en iPhone 17 (GPU, modelo de mismo tamaño) | ~22 / 42 / 54 / 75 / 101 ms para 2 / 4 / 6 / 8 / 12 s de audio |
| Variación de logits en Neural Engine | ~9 veces mayor que en GPU |

## Requisitos de hardware

- Tamaño del artefacto: 602 MB (`model.mlmodelc` compilado en fp16), lo que implica una huella de memoria en el rango de los cientos de MB durante la carga.
- Diseñado para ejecutarse en dispositivos Apple con Core ML: iPhone (el autor mide en iPhone 17), iPad y Mac con chip Apple Silicon.
- Inferencia en GPU mediante `MLComputeUnitsCPUAndGPU`; el Neural Engine está desaconsejado por pérdida de precisión en los logits.
- No se documenta soporte para GPU NVIDIA ni para despliegue en servidores con vLLM, TGI, llama.cpp u Ollama, al ser un artefacto Core ML.
- Latencia estimada: entre ~22 ms (clip de 2 s) y ~101 ms (clip de 12 s) en iPhone 17 con GPU, según las mediciones del autor sobre un modelo de igual tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-large-lv60-greek-phone-coreml (este) | no disponible | audio de 2-12 s a 16 kHz | fidelidad 0 flips vs. ONNX fp16 en 534 clips | apache-2.0 | Core ML (Apple) |
| mouthful/wav2vec2-large-lv60-greek-phone | no disponible | audio a 16 kHz | no disponible | no disponible | Hugging Face (formato original) |
| wav2vec2-large-lv60 (base de Meta) | ~317 M (arquitectura estándar) | audio a 16 kHz | benchmarks ASR en inglés, no aplicables a fonemas griegos | apache-2.0 | Hugging Face / torchaudio |

La comparación con otros reconocedores de fonemas griegos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en fonemas griegos; no se documenta su comportamiento en otros idiomas.
- La salida es una secuencia de logits CTC por fotograma, no texto: requiere un decodificador o una lógica de comparación fonética para obtener un resultado utilizable.
- La inferencia en el Neural Engine degrada la precisión de los logits (~9 veces más variación), por lo que debe ejecutarse en GPU.
- La duración de entrada está restringida a valores fijos (2, 4, 6, 8 o 12 s) con relleno enmascarado; clips más largos deben trocearse.
- El artefacto es exclusivo de Core ML y no puede cargarse directamente en frameworks de Python como PyTorch o ONNX Runtime.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación en condiciones de ruido.
- La licencia apache-2.0 permite uso comercial, pero el modelo base del que deriva no tiene licencia explícita en la información disponible, lo que conviene verificar antes de un despliegue en producción.
- El repositorio tiene un uso muy bajo (14 descargas, 0 likes) y no cuenta con pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-lv60-greek-phone-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-greek-phone
- Documentación de Core ML y coremltools: https://apple.github.io/coremltools/
