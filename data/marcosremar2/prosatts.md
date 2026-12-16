# marcosremar2/prosatts

## Resumen

ProsaTTS es un modelo de síntesis de voz (text-to-speech) en portugués de Brasil derivado mediante fine-tuning de Kokoro-82M, desarrollado por el usuario marcosremar2. Se trata de un modelo pequeño, de 16,7 millones de parámetros efectivos, que conserva la arquitectura y el inventario de fonemas del Kokoro original, junto con su codificador BERT, su generador iSTFT y su pipeline de conversión grafema-fonema. El repositorio pesa 0,3 GB y se distribuye bajo licencia Apache 2.0.

La aportación principal del modelo es el control de emoción y la síntesis multi-locutor con dos voces sintéticas: una masculina (Rasalgethi) y, a partir de la versión `f4_istft`, también una femenina (Erinome) dentro del mismo modelo. Las emociones disponibles son neutro, triste, animado, suave, raiva y surpresa, y se implementan como vectores de estilo aprendidos de 256 dimensiones que se suman al estilo de cada frase, modulados por un parámetro de ganancia (`EMO_GAIN`).

Es relevante porque demuestra que un modelo TTS de menos de 20 millones de parámetros puede añadir control expresivo y multi-locutor mediante fine-tuning sobre un backbone ya existente, con un coste de entrenamiento muy bajo (unas tres horas de GPU H100 NVL en total) y sin necesidad de reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Kokoro-82M: codificador BERT, generador iSTFT y modelo de 16,7M parametros |
| Parametros totales | 16,7 millones (segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth` para state_dict y `.kmodel.pt` en formato KModel) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Kokoro-82M: un codificador BERT para procesar los fonemas de entrada, un generador iSTFT para producir la forma de onda y un núcleo de 16,7 millones de parámetros. Sobre esta base, el autor añadió un mecanismo de estilo por frase que combina un vector de estilo base (extraído de un banco de estilos indexado por longitud de fonemas) con un vector de emoción aprendido de 256 dimensiones. La voz se incorpora como un rótulo de estilo adicional, también de 256 dimensiones, con su propio estilo base.

El entrenamiento de la versión `f4_istft` se realizó en dos rondas sobre una H100 NVL. La primera ronda partió de `f3_istft` con 15.000 pasos, batch 16 y learning rate 1e-4 con decaimiento, usando un learning rate de 5e-4 para el rótulo `erinome`; duró 1 hora y 53 minutos incluyendo preparación y alineamiento. La segunda ronda añadió 10.000 pasos con las frases de Erinome repetidas tres veces (19.926 frases por época) y duró 1 hora y 11 minutos, alcanzando 38 frases por segundo. Los datos provienen del dataset `gemini-dataset-erinome` (9.995 wav), filtrado con transcripciones de Whisper large-v3-turbo hasta 4.784 frases válidas, y se alinearon con un alineador CTC nuevo entrenado durante 12.000 pasos. El índice final contiene 4.320 frases de Erinome, 4.190 de Rasalgethi y 2.876 con emoción.

## Capacidades

- Generación de voz sintética en portugués de Brasil a partir de texto, con conversión grafema-fonema mediante el pipeline de Kokoro.
- Control de emoción con seis etiquetas: neutro, triste, animado, suave, raiva y surpresa, con intensidad ajustable mediante `EMO_GAIN`.
- Síntesis multi-locutor con dos voces sintéticas: Rasalgethi (masculina) y Erinome (femenina), seleccionables mediante el archivo `f4_istft.voices.pt`.
- Estilos de frase diferenciados por tipo (neutro, pregunta, animado, suave) mediante bancos de estilos (`f3_istft.bank.pt`, `f4_istft.bank.pt`).
- Control de velocidad de síntesis mediante el parámetro `speed` del pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas habladas en portugués de Brasil con dos voces distintas (masculina y femenina) para simular agentes diferentes, y modular el tono con las emociones disponibles (por ejemplo, `suave` para disculpas o `animado` para bienvenidas) en sistemas de IVR o asistentes telefónicos.
- Locución de contenidos educativos: con el control de emoción y de velocidad, el modelo puede narrar materiales didácticos adaptando el tono (neutro para explicaciones, animado para refuerzos) y alternando voces para distinguir personajes o secciones.
- Audiolibros y narración: la ventana de estilo por longitud de fonemas y el banco de estilos permiten mantener coherencia prosódica en frases largas, y la voz femenina Erinome amplía las opciones de narrador.
- Generación de avisos y anuncios dinámicos: el modelo es lo bastante pequeño (16,7M de parámetros) para ejecutarse en CPU, como demuestra la evaluación del autor en un Mac M5, lo que permite integrarlo en servicios de notificaciones por voz sin GPU dedicada.
- Prototipado de interfaces conversacionales: los desarrolladores pueden generar rápidamente muestras de voz con distintas emociones y voces para evaluar experiencias de usuario antes de contratar voces reales.
- Accesibilidad y lectura de texto: el modelo puede convertir texto en voz para aplicaciones de lectura asistida en portugués de Brasil, con la ventaja de que el repositorio incluye todo el código de pipeline, alineamiento y evaluación para adaptarlo a dominios concretos.
- Investigación en TTS expresivo: el repositorio incluye el código completo de generación de audio profesor, filtrado, alineamiento, entrenamiento y evaluación, lo que lo convierte en una base reproducible para experimentar con control de emoción y multi-locutor sobre Kokoro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de síntesis de voz y no de lenguaje. El autor sí documenta una evaluación cualitativa y cuantitativa parcial sobre 12 frases de atención al cliente sintetizadas en CPU de un Mac M5: palabras transcritas con Whisper large-v3-turbo (MLX), tono medido como mediana del F0 con Praat y similitud de locutor con `speechbrain/spkrec-ecapa-voxceleb`. Los resultados numéricos de esa evaluación no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, al tratarse de un modelo de 16,7 millones de parámetros; el autor sintetizó audio en la CPU de un Mac M5, por lo que la inferencia en CPU es viable.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en una H100 NVL, pero la inferencia no requiere GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con varios GB de VRAM, e incluso en CPU.
- Opciones de despliegue: el modelo usa el paquete `kokoro` incluido en el propio repositorio (`pipeline/train/kokoro`, añadiendo `pipeline/train` al `PYTHONPATH`); el paquete `kokoro` de PyPI no carga el generador de 16,7M. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: durante el entrenamiento se alcanzaron 38 frases por segundo en una H100 NVL; no se documentan cifras de latencia de inferencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProsaTTS (marcosremar2/prosatts) | 16,7M | No aplica (TTS) | pt-BR | Apache 2.0 | Hugging Face |
| Kokoro-82M (hexgrad) | 82M | No aplica (TTS) | Multiidioma | Apache 2.0 | Hugging Face |
| Modelos TTS multi-locutor en portugues de Brasil | No disponible | No aplica (TTS) | pt-BR | No disponible | No disponible |

El modelo base Kokoro-82M es el comparable más directo: ProsaTTS conserva su arquitectura y fonemas, pero reduce el tamaño efectivo a 16,7M de parámetros y añade control de emoción y una segunda voz sintética. No se dispone de datos de benchmarks comparativos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Las voces son sintéticas y el modelo está orientado a portugués de Brasil; no se documenta soporte para otras variantes del portugués ni para otros idiomas.
- El control de emoción en la versión `f4_istft` solo se midió en la voz masculina (Rasalgethi); el comportamiento de las emociones con la voz femenina Erinome no está documentado.
- El modelo depende del paquete `kokoro` incluido en el propio repositorio; el paquete de PyPI no carga el generador de 16,7M, lo que complica el despliegue estándar.
- No se han publicado benchmarks estandar ni métricas objetivas completas de calidad (MOS, WER, similitud de locutor) en la información disponible.
- Al ser un modelo pequeño derivado de un backbone de 82M, la calidad prosódica y la naturalidad pueden ser inferiores a la de modelos TTS de mayor tamaño; no hay datos que lo confirmen o refuten.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Kokoro-82M también es Apache 2.0, por lo que no se identifican restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marcosremar2/prosatts
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset de entrenamiento: https://huggingface.co/datasets/marcosremar2/gemini-dataset-erinome
- Modelo de similitud de locutor: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
