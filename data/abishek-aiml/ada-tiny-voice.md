# abishek-aiml/ada-tiny-voice

## Resumen

ADA Tiny Voice es un modelo de síntesis de voz (text-to-speech) en inglés con 4,5 millones de parámetros y un peso de apenas 21 MB, desarrollado por el usuario abishek-aiml. Se distribuye en formato ONNX y su objetivo es claro: ofrecer una voz femenina en inglés de calidad competitiva con una huella mínima, pensada para ejecutarse en la CPU de cualquier portátil con tan solo onnxruntime y numpy, sin necesidad de GPU, PyTorch ni eSpeak.

La relevancia del modelo reside en su relación entre calidad y tamaño: según los datos de la model card, ejecuta aproximadamente 150 veces más rápido que tiempo real en un procesador convencional y obtiene tasas de error por palabra comparables a voces de entre 78 MB y 398 MB como Kitten TTS mini 0.8, Pocket TTS, Kokoro 82M o Supertonic 3, y supera a Piper (lessac medium) en las cuatro comprobaciones realizadas.

Fue entrenado desde cero con la receta y arquitectura tiny-voca durante 60.000 pasos en una única GPU de portátil, empleando 21,4 horas de habla sintética generada con Qwen3-TTS a partir de una descripción escrita. La voz es por tanto completamente sintética: no se grabó ni se clonó a ninguna persona real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca (red neuronal entrenada desde cero; detalles internos del backbone no disponibles) |
| Parámetros totales | 4,5 millones |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo TTS); procesa textos largos frase a frase |
| Tipos de cuantización | no disponible (se distribuye en ONNX; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la receta y la red tiny-voca, una arquitectura de 4,5 millones de parámetros entrenada desde cero durante 60.000 pasos en una sola GPU de portátil. Incluye el fonemizador dizione (también de Muhammed Nazeem, licencia Apache 2.0), copia del cual se distribuye en el propio repositorio. No se ha publicado información detallada sobre el tipo de backbone (transformer, SSM, híbrido) ni sobre técnicas de decodificación o control prosódico.

Los datos de entrenamiento consisten en 21,4 horas de habla completamente sintética generada con Qwen3-TTS a partir de una descripción escrita de la voz; no se grabó ni se copió a ninguna persona. Como sustrato lingüístico y textual se emplean los sonidos de palabras del CMU Pronouncing Dictionary (BSD) y frases de SODA (Allen Institute for AI, CC BY 4.0), LJSpeech (Keith Ito, dominio público) y Taskmaster (Google, CC BY 4.0). El checkpoint final se seleccionó sobre frases de validación separadas. No se documenta uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en inglés con una única voz femenina ("warm").
- Lectura de números, importes monetarios y horas como palabras (por ejemplo, "Dr. Rao paid $250 at 10:30").
- Procesamiento de textos largos frase a frase.
- Estilos experimentales: `warm` (por defecto), `intimate`, `happy` y `sad`; según las mediciones de tono, solo `sad` se distingue claramente.
- Inferencia en CPU con solo onnxruntime y numpy, sin GPU, PyTorch ni eSpeak.
- Salida en audio float32 a 24.000 Hz.
- Velocidad de aproximadamente 150 veces más rápido que tiempo real en un procesador de portátil.
- Rechazo explícito de texto en alfabetos distintos del inglés.

## Casos de uso

- Sistemas de accesibilidad en escritorio: leer en voz alta notificaciones, correos o documentos en aplicaciones locales sin depender de servicios en la nube, gracias a su inferencia solo en CPU y a sus 21 MB de peso.
- Kioscos y dispositivos embebidos con recursos limitados: anuncios de turnos, avisos de estado y mensajes de voz en hardware sin GPU, aprovechando el consumo mínimo de memoria y la velocidad de 150x tiempo real.
- Prototipado rápido de agentes de voz: generar respuestas habladas en asistentes locales o pruebas de concepto con solo `pip install onnxruntime numpy`, sin instalar frameworks pesados.
- Lectura de contenido estructurado: conversión correcta de importes y horas a palabras, útil en aplicaciones de finanzas personales, reservas o recordatorios que dictan información numérica.
- Generación de avisos y locuciones automatizadas: producción de clips de audio para aplicaciones móviles o juegos pequeños, donde el tamaño de 21 MB permite empaquetarlo junto al binario.
- Pipelines de datos para prototipos de ASR: por su bajo coste, sirve para generar corpus sintéticos rápidos de habla inglesa en entornos de desarrollo sin GPU.
- Narración de pruebas automatizadas y demos: anuncios de resultados de tests o mensajes de estado en herramientas de desarrollo para quienes trabajan con teclado o con discapacidad visual.

## Benchmarks y rendimiento

La model card publica tasas de error por palabra (%) medidas con dos reconocedores de habla (uno propio y wav2vec2) sobre 498 frases de LJSpeech y 200 de FLORES. Los valores son menores cuanto mejor.

| Voz | Tamaño | LJSpeech (propio / wav2vec2) | FLORES (propio / wav2vec2) |
|---|---|---|---|
| ADA Tiny Voice | 21 MB | 4,6 / 3,0 | 6,9 / 11,4 |
| Kitten TTS mini 0.8 | 78 MB | 4,5 / 2,9 | 6,5 / 11,1 |
| Pocket TTS | 219 MB | 4,7 / 3,0 | 6,8 / 11,3 |
| Kokoro 82M | 327 MB | 4,4 / 2,6 | 6,5 / 11,6 |
| Supertonic 3 | 398 MB | 4,5 / 3,0 | 6,3 / 11,0 |
| Piper, lessac medium | 63 MB | 5,8 / 3,6 | 8,4 / 13,8 |

Según el autor, ADA Tiny Voice es más clara que Piper en 4 de 4 comprobaciones, no muestra diferencia clara frente a Kitten, Pocket TTS y Supertonic en ninguna de las 4, y Kokoro es más claro en 1 de 4 con no diferencia clara en el resto. No se han comparado voces de menos de 10 millones de parámetros de otros autores. La métrica mide claridad, no naturalidad. Todos los resultados están en el dataset ada-tiny-voice-bench.

## Requisitos de hardware

- Inferencia únicamente en CPU: no requiere GPU ni PyTorch; solo onnxruntime y numpy.
- Huella en memoria mínima, coherente con un modelo de 4,5 millones de parámetros y 21 MB de pesos.
- Velocidad estimada de aproximadamente 150 veces más rápido que tiempo real en el procesador de un portátil ordinario.
- Cabe en cualquier equipo, incluidos portátiles modestos y dispositivos embebidos; no aplica el concepto de VRAM de GPU dedicada.
- Despliegue local mediante el script `ada_voice.py` y el paquete `Voice` del propio repositorio; el formato ONNX abre la puerta a otros runtimes compatibles, aunque solo onnxruntime se documenta.
- No se documentan latencias absolutas por frase ni throughput medido en servidores; solo el factor de 150x tiempo real.

## Comparativa con modelos similares

| Modelo | Tamaño | Parámetros | Idiomas | Licencia | Claridad (LJSpeech / FLORES, wav2vec2) |
|---|---|---|---|---|---|
| ADA Tiny Voice | 21 MB | 4,5 M | inglés | Apache 2.0 | 3,0 / 11,4 |
| Kitten TTS mini 0.8 | 78 MB | no disponible | inglés | no disponible | 2,9 / 11,1 |
| Pocket TTS | 219 MB | no disponible | no disponible | no disponible | 3,0 / 11,3 |
| Kokoro 82M | 327 MB | 82 M (según nombre) | no disponible | no disponible | 2,6 / 11,6 |
| Supertonic 3 | 398 MB | no disponible | no disponible | no disponible | 3,0 / 11,0 |
| Piper, lessac medium | 63 MB | no disponible | inglés | no disponible | 3,6 / 13,8 |

Nota: los datos de licencia, idiomas y parámetros de los modelos comparados no figuran en la información disponible y se marcan como no disponibles. Las métricas de claridad proceden del dataset de evaluación del propio autor.

## Limitaciones y advertencias

- Solo inglés y una única voz; el modelo rechaza texto en otros alfabetos.
- Riesgo de lectura incorrecta de nombres poco comunes y palabras extranjeras.
- Las métricas publicadas miden claridad (tasa de error por palabra con ASR), no naturalidad percibida de la voz.
- Los estilos `intimate`, `happy` y `sad` son experimentales y apenas se distinguen entre sí; solo `sad` presenta una diferencia medible en tono.
- Uso indebido: la model card prohíbe explícitamente pasar el habla generada por la de una persona real.
- La calidad está validada sobre frases cortas y medias en inglés estándar; el comportamiento en textos largos o dominios muy específicos no está documentado.
- No se han comparado voces de menos de 10 millones de parámetros de otros autores, por lo que la posición frente a modelos de tamaño similar es una incógnita.
- El modelo no tiene descargas ni likes en el momento de la consulta, lo que indica ausencia de validación amplia por parte de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/abishek-aiml/ada-tiny-voice
- Dataset de entrenamiento: https://huggingface.co/datasets/abishek-aiml/ada-tiny-voice-train
- Dataset de benchmarks: https://huggingface.co/datasets/abishek-aiml/ada-tiny-voice-bench
- Perfil del autor: https://huggingface.co/abishek-aiml
- Muestra de audio: https://huggingface.co/abishek-aiml/ada-tiny-voice/resolve/main/samples/hello.wav
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
