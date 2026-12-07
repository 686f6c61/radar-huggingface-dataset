# fdemelo/x-vits-thorsten-emotional

## Resumen

x-vits · Thorsten emotional es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por fdemelo, construido sobre la arquitectura Piper/VITS y entrenado con la voz del actor de doblaje Thorsten Müller. Su particularidad es que no genera una única entonación neutra: el modelo permite seleccionar entre ocho emociones por frase (neutral, amused, angry, disgusted, surprised, sleepy, drunk y whisper) y marcar palabras concretas para enfatizarlas, algo que las voces Piper convencionales no ofrecen.

El modelo parte del checkpoint `thorsten/high` de Piper, afinado sobre las 11 horas de habla neutra de Thorsten, y se entrena adicionalmente con el dataset emocional del propio locutor (OpenSLR 110). La versión 0.3 incorpora embeddings de emoción aprendidos dentro de la voz y un modelo de prosodia basado en flow-matching que muestrea tono, sonoridad, energía y esfuerzo vocal por fonema. Todo el conjunto ronda los 41 millones de parámetros y se exporta a ONNX para inferencia en CPU.

Es relevante porque demuestra que es posible añadir control emocional expresivo a un modelo TTS ligero (0,3 GB de repositorio, ejecutable sin GPU) manteniendo la licencia CC0, lo que facilita su uso comercial y su integración en asistentes de voz, audiolibros o sistemas de accesibilidad en alemán.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Piper) con modelo de prosodia flow-matching y embeddings de emoción |
| Parámetros totales | ~41 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, procesa por frase) |
| Tipos de cuantización | no disponible (exportado a ONNX; cuantización no especificada) |
| Idiomas soportados | alemán (de) |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una variante de VITS integrada en el ecosistema Piper, con un modelo adicional de prosodia basado en flow-matching que muestrea pitch, voicing, energía y esfuerzo vocal por fonema condicionado a la emoción elegida. Sobre la voz base se añaden embeddings de emoción aprendidos, de modo que cada emoción tiene su propio timbre (por ejemplo, el whisper es realmente susurrado y sin sonoridad, y el sleepy suena suave). El entrenamiento parte del checkpoint `thorsten/high` de Piper, afinado por el proyecto Piper a partir de la voz inglesa lessac high sobre 11 horas de habla neutra de Thorsten Müller, y se complementa con el dataset emocional del locutor (OpenSLR 110).

La versión 0.3 introduce varias mejoras: base de mayor calidad frente al checkpoint experimental Piper-Scratch, embeddings de emoción dentro de la voz (el whispering pasó de ~45 % de tramos sonoros a totalmente no sonoro), limpieza de las grabaciones mediante spectral gating (hasta 25 dB en whisper, sleepy y drunk, y 15 dB en el resto) para eliminar ruido de sala entre palabras, y niveles de salida por estilo. El modelo también predice qué palabras enfatizar cuando no se marcan explícitamente con asteriscos.

## Capacidades

- Síntesis de voz en alemán con ocho emociones seleccionables por frase: neutral, amused, angry, disgusted, surprised, sleepy, drunk y whisper.
- Control de énfasis: marcar palabras con `*palabra*` para estresarlas, o dejar que un modelo pequeño prediga las palabras a destacar.
- Timbre emocional diferenciado por emoción gracias a embeddings aprendidos en la voz.
- Prosodia variable por frase mediante flow-matching, evitando melodías repetitivas.
- Niveles de volumen naturales por emoción: whisper 16 dB y sleepy/drunk 4 dB más bajos que el resto.
- Inferencia en CPU gracias a la exportación ONNX.
- No soporta tool calling, agentes ni otras capacidades de modelos de lenguaje; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz en alemán: el modelo puede narrar respuestas con emoción adecuada al contexto (por ejemplo, amused para respuestas informales o neutral para información factual), ejecutándose en CPU en dispositivos sin GPU.
- Audiolibros y narración expresiva: permite asignar emociones distintas a diálogos y pasajes, y enfatizar palabras clave mediante asteriscos para mejorar la entonación dramática.
- Sistemas de accesibilidad: lectura de textos con control de énfasis y emoción para usuarios con discapacidad visual, ajustando el volumen por estilo (whisper o sleepy) según preferencias.
- Contenido para redes y publicidad: generación de locuciones con emociones como surprised o angry para vídeos cortos, sin necesidad de infraestructura GPU.
- Prototipado de interfaces conversacionales: integración en pipelines Piper existentes para experimentar con prosodia emocional antes de invertir en modelos mayores.
- Investigación en habla expresiva: comparación de prosodia controlada frente a voces Piper neutras, con licencia CC0 que facilita la reproducibilidad y la publicación de resultados.
- Doctores y aplicaciones de lectura: uso de whisper para entornos donde se requiere bajo volumen y sleepy para contenido relajante, con niveles de salida ya calibrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; ~41 M de parámetros y 0,3 GB de repositorio, ejecutable en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. No se documentan requisitos de GPU.
- Cabe en GPU de consumo: sí, aunque no es necesario; el modelo está pensado para CPU.
- Opciones de despliegue: runtime x-vits 0.3 (instalación vía pip desde el repositorio de GitHub), exportación ONNX; compatible con el ecosistema Piper.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Emociones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| x-vits Thorsten emotional | ~41 M | no aplica | 8 | CC0-1.0 | Hugging Face (ONNX) |
| Piper thorsten/high | no disponible | no aplica | 1 (neutra) | no disponible | Hugging Face / Piper |
| Piper-Scratch (base anterior) | no disponible | no aplica | 1 (experimental) | no disponible | Hugging Face |

La comparación se limita a las variantes Piper del mismo locutor mencionadas en la model card; no se dispone de datos de benchmarks ni de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta alemán; no hay capacidades multilingües.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- Requiere el runtime x-vits 0.3 específico; no es directamente compatible con otras herramientas Piper sin adaptación.
- Los embeddings de emoción y la prosodia se entrenaron con un único locutor (Thorsten Müller), por lo que no hay variedad de voces.
- Riesgo de artefactos o prosodia poco natural en frases fuera de dominio o con énfasis mal marcado; no se documentan métricas objetivas de calidad (MOS u otras).
- La licencia CC0-1.0 permite uso comercial sin restricciones, pero el dataset de origen (OpenSLR 110) y la voz del locutor deben verificarse para usos distintos a los previstos por el autor.
- No se especifican limitaciones de longitud de frase ni de contexto; el procesamiento es por frase.
- No hay datos publicados de sesgos, alucinación (no aplica a TTS) ni latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdemelo/x-vits-thorsten-emotional
- Repositorio x-vits: https://github.com/femelo/x-vits
- Piper (GitHub): https://github.com/rhasspy/piper
- Checkpoint base thorsten/high: https://huggingface.co/datasets/rhasspy/piper-checkpoints/tree/main/de/de_DE/thorsten/high
- Dataset emocional de Thorsten (OpenSLR 110): https://www.openslr.org/110/
