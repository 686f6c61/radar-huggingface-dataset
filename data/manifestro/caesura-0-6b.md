# manifestro/caesura-0.6B

## Resumen

Caesura es un modelo de lenguaje del habla (speech language model) de 620 millones de parámetros diseñado para síntesis de voz (text-to-speech) en inglés. Lo desarrolla Manifestro y se distribuye bajo licencia Apache 2.0. Su propuesta diferencial es generar habla conversacional espontánea: las muletillas, pausas y vacilaciones surgen del propio modelo, no de reglas externas ni de un LLM que reescriba el texto de entrada. Esto lo aleja del TTS convencional, que suena a lectura, y lo acerca a una persona hablando.

La versión 0.3 (pesos de diciembre de 2026) mantiene arquitectura y tamaño respecto a 0.2 pero introduce guiado de texto (text_strength), muestreo diferenciado entre contenido y detalle acústico sobre los codebooks de Mimi, un mecanismo de rechazo del final de habla para no cortar la última palabra, normalización de lectura de fechas y horas, y streaming de audio durante la generación. El modelo expone un único control de "vivacidad" con tres niveles (0 calmado, 1 animado, 2 muy animado).

Es relevante para quien necesite voces sintéticas con naturalidad conversacional en asistentes, doblaje o prototipado de interfaces habladas, con un modelo pequeño (620 M) que cabe en hardware modesto y con licencia permisiva para uso comercial. Está limitado al inglés y a cuatro voces predefinidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Speech language model sobre codebooks de Mimi (detalle en paper y GitHub; no disponible en la model card) |
| Parámetros totales | 620.573.184 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos en float32; no se documentan cuantizaciones oficiales |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, float32); voces en voices/*.npy |

## Arquitectura y entrenamiento

Caesura es un modelo de lenguaje del habla que opera sobre los codebooks de Mimi (el códec neuronal de audio). La model card indica que el detalle acústico se genera a partir de los codebooks 1–7 de Mimi, con un muestreo más "frío" (temperatura 0.5, top-k 50) que el del contenido, lo que reduce artefactos metálicos en sílabas agudas. El título del paper, "Learning to Speak Before Learning to Read: Conversational Speech Pretraining for Text-to-Speech", sugiere un preentrenamiento sobre habla conversacional real y no guionizada antes del ajuste a la tarea texto-a-voz. Los detalles completos de arquitectura, número de tokens de entrenamiento y composición del dataset no están disponibles en la información proporcionada y se remiten al paper y al repositorio de GitHub.

La versión 0.3 introduce varias innovaciones de inferencia: guiado de texto (el modelo se fine-tuneó ocultando el texto en ocasiones, de modo que en inferencia puede empujarse hacia el texto con text_strength, 1.5 por defecto, reduciendo palabras omitidas o mal leídas); rechazo del final de habla tres veces antes de detenerse, para no truncar la última palabra; normalización de lectura de horas, años y fechas; interpretación de `;` y `:` como pausas; y streaming mediante `tts.stream(...)`. Todos los flujos de guiado se ejecutan en un solo batch, por lo que la velocidad se mantiene respecto a 0.2.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a 24 kHz mono.
- Generación de habla conversacional espontánea con muletillas, pausas y vacilaciones producidas por el modelo.
- Control de vivacidad en tres niveles (0 calmado, 1 animado, 2 muy animado) mediante un único parámetro.
- Cuatro voces integradas: `leo` (masculina, por defecto), `arthur` (masculina), `ivy` (femenina) y `nora` (femenina).
- Guiado de texto ajustable (text_strength) para mejorar la fidelidad de lectura.
- Normalización de lectura de horas, años y fechas; tratamiento de `;` y `:` como pausas; conservación de apóstrofos intra-palabra.
- Streaming de audio durante la generación (`tts.stream(...)`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión; es exclusivamente un modelo de voz.

## Casos de uso

- Asistentes de voz conversacionales: el modelo genera habla con vacilaciones y pausas naturales, lo que reduce la sensación de locución robótica en diálogos de atención al cliente o asistentes domésticos.
- Doblaje y locución para vídeo corto: el control de nivel permite ajustar entre una lectura calmada (nivel 0) para tutoriales y una entrega animada (nivel 2) para contenido de entretenimiento, con la misma voz.
- Prototipado de interfaces habladas: al ser un modelo de 620 M con pesos en float32 y licencia Apache 2.0, puede desplegarse localmente en fases de diseño sin coste de API ni restricciones de uso comercial.
- Audiolibros y contenido narrado: el guiado de texto (text_strength 1.5) y la normalización de fechas y horas reducen errores de lectura en textos largos; el streaming permite empezar a reproducir antes de terminar la síntesis.
- Generación de voces para videojuegos y experiencias interactivas: las cuatro voces integradas y los tres niveles de vivacidad cubren personajes con registros distintos sin necesidad de entrenamiento adicional.
- Accesibilidad y lectura de pantalla: la salida a 24 kHz mono y la lectura natural de cifras y fechas facilitan la conversión de contenido textual en audio comprensible para usuarios con discapacidad visual.

## Benchmarks y rendimiento

La model card publica una evaluación sobre 30 textos reservados, voz `leo`, una toma por texto y valores por defecto del paquete (level guidance 3, text guidance 1.5). Las muletillas insertadas se miden por cada 100 palabras sobre una transcripción literal con Whisper large-v3; WER con Whisper large-v3; UTMOS22 como métrica de calidad percibida.

| Nivel | Muletillas insertadas / 100 palabras | WER | UTMOS | 0.2: muletillas / WER / UTMOS |
|---|---|---|---|---|
| 0 calmado | 0.0 | 0.007 | 4.28 | 0.0 / 0.022 / 4.09 |
| 1 animado | 3.8 | 0.015 | 4.24 | 3.4 / 0.079 / 3.95 |
| 2 muy animado | 7.7 | 0.013 | 4.17 | 9.0 / 0.078 / 3.99 |

No se han publicado en la información disponible resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K) ni comparativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 2,5 GB (620 M × 4 bytes); el repositorio completo son 7,5 GB, que incluyen muestras y voces. Con overhead del runtime, se estima un uso de VRAM en torno a 3–5 GB, aunque no se documenta oficialmente.
- GPU recomendadas: cualquier GPU con al menos 6–8 GB de VRAM; una RTX 3060, RTX 4060 o superior debería bastar. Para despliegues de mayor concurrencia, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, dado el tamaño del modelo.
- Opciones de despliegue: paquete oficial `caesura-tts` (PyPI) con API Python (`Caesura.from_pretrained()`, `tts.say(...)`, `tts.stream(...)`) y CLI (`caesura-say`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la versión 0.3 mantiene la velocidad de 0.2 al ejecutar todos los flujos de guiado en un solo batch.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos TTS comparables (por ejemplo, sistemas basados en codecs neuronales de tamaño similar). Por tanto, la comparativa cuantitativa se indica como no disponible.

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Caesura 0.6B | 620 M | no disponible | Apache 2.0 | inglés | TTS conversacional con muletillas generadas por el modelo |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- Cuatro voces fijas (`leo`, `arthur`, `ivy`, `nora`); no se documenta clonación de voz ni voces personalizadas.
- Riesgo de alucinación en la lectura: el guiado de texto reduce pero no elimina palabras omitidas o mal leídas, como muestran los WER de 0.007 a 0.015 en la evaluación del propio autor.
- Las muletillas insertadas crecen con el nivel de vivacidad (hasta 7,7 por 100 palabras en nivel 2), lo que puede no ser deseable en contextos formales o de lectura literal.
- La evaluación se limita a 30 textos y una sola voz (`leo`); no hay datos publicados para las demás voces ni para dominios específicos.
- No se documentan sesgos demográficos ni acústicos de las voces integradas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento en el paper y el repositorio.
- La versión 0.2 sigue disponible con la etiqueta `v0.2`; mezclar pesos y paquete entre versiones puede provocar incompatibilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manifestro/caesura-0.6B
- Paper: https://arxiv.org/abs/2612.05410
- Demo: https://manifestro.io/models/caesura
- GitHub: https://github.com/Manifestro/caesura
- PyPI: https://pypi.org/project/caesura-tts/
