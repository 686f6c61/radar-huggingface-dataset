# Aratako/Irodori-TTS-v5-Small-MF

## Resumen

Irodori-TTS-v5-Small-MF es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por Aratako, destilado mediante MeanFlow a partir de Irodori-TTS-v5-Small. Resuelve el problema del coste computacional de la generación por difusión: el modelo original basado en Rectified Flow (RF) necesita 40 pasos de muestreo para mantener calidad, mientras que esta versión destilada alcanza una precisión de lectura y similitud de hablante cercanas con solo 4 pasos. La relevancia práctica es directa: reduce en un orden de magnitud las evaluaciones del DiT por utterance, lo que abarata la inferencia en producción sin sacrificar de forma apreciable la calidad.

El modelo acepta texto con etiquetas de estilo, audio de referencia, una caption de estilo y audio precedente, lo que habilita clonación de voz zero-shot, control de estilo y continuación de una grabación existente. No soporta diseño de voz a partir de una caption de voz, a diferencia del modelo base. Con 1.194.246.705 parámetros y un repositorio de 4,8 GB en safetensors, se posiciona como un TTS de tamaño medio orientado a despliegue real en japonés.

La arquitectura subyacente es un transformer de difusión (DiT) con codificadores de condición y un Duration Predictor congelados respecto al profesor. La licencia MIT facilita su integración comercial, y el pipeline declarado es text-to-speech con idioma único japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con destilacion MeanFlow sobre Rectified Flow |
| Parametros totales | 1.194.246.705 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluaciones publicadas en FP32) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Irodori-TTS-v5-Small, un TTS generativo basado en Rectified Flow que produce latentes de audio prediciendo repetidamente la velocidad instantánea a lo largo de una trayectoria desde ruido hasta audio. La destilación MeanFlow entrena al estudiante para predecir la velocidad media sobre un intervalo de muestreo, lo que permite actualizaciones mayores con menos evaluaciones del modelo. Técnicamente se añadió un embedding de longitud de intervalo al DiT del estudiante y se entrenó el DiT completo para predecir la velocidad media del profesor, manteniendo congelados los codificadores de condición y el Duration Predictor, idénticos a los de v5-Small. Esto garantiza que la longitud predicha de cada utterance sea la misma en ambos modelos.

El classifier-free guidance (CFG) se incorporó en los objetivos del profesor durante la destilación con las escalas por defecto de v5-Small (texto 3.0, audio de referencia 5.0, caption de estilo 5.0, etiquetas 5.0). Como consecuencia, la inferencia MeanFlow realiza una única evaluación condicional del DiT por paso de muestreo, sin evaluaciones CFG separadas. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, más allá de que la mayoría de los datos están etiquetados con tags de estilo.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con precisión de lectura de kanji evaluada de forma específica.
- Clonación de voz zero-shot mediante audio de referencia.
- Control de estilo mediante caption descriptiva (por ejemplo, tono, tempo, forma de articulación).
- Control basado en etiquetas de estilo insertadas en el texto entre corchetes.
- Continuación de una grabación existente usando audio precedente.
- Generación con 4 pasos de muestreo por defecto, configurable mediante el parámetro de número de pasos.
- No soporta diseño de voz desde una caption de voz: la voz debe fijarse con audio de referencia o dejarse sin restringir.
- Las escalas de guidance son fijas y no tienen efecto en inferencia; el control se ejerce modificando las entradas.
- No se declaran capacidades de tool calling, agentes, visión ni audio de entrada más allá del audio de referencia y precedente.

## Casos de uso

- Audiolibros y narración en japonés: el modelo permite controlar el tono y el tempo con tags como `[calm, measured narration]` y mantener consistencia de voz entre capítulos reutilizando el mismo audio de referencia, con solo 4 pasos por fragmento.
- Doblaje y localización de contenido: la clonación zero-shot permite reproducir la voz de un actor a partir de una muestra corta, y la caption de estilo ajusta la interpretación sin reentrenar.
- Asistentes de voz embebidos: al requerir una sola evaluación del DiT por paso y 4 pasos por defecto, encaja en escenarios de baja latencia donde el coste por utterance es crítico.
- Continuación de grabaciones existentes: útil para regenerar o extender una toma de voz manteniendo prosodia y timbre, usando el audio precedente como condición.
- Generación de voces para prototipado de videojuegos: la licencia MIT y el control por tags permiten generar variantes de entrega (enfadado, susurrante, animado) de forma rápida para pruebas internas.
- Accesibilidad y lectura de textos: la alta precisión de lectura de kanji (94,72% en JKYB-Parakeet a 4 pasos) lo hace adecuado para convertir documentos japoneses en audio con pronunciación fiable.
- Producción de contenido educativo: narración de material didáctico con estilo controlado y longitud de utterance predecible gracias al Duration Predictor compartido con el modelo base.

## Benchmarks y rendimiento

Evaluaciones publicadas por el autor con inferencia FP32 y cinco semillas (0 a 4), media y desviación estándar poblacional. Los conjuntos Joyo Kanji Yomi Benchmark, JSUT y JVS no formaron parte del entrenamiento.

Joyo Kanji Yomi Benchmark: Parakeet Edition (13.536 frases, 4.512 pares kanji-lectura):

| Modelo | Pasos | Precision de lectura ↑ | Kana-CER objetivo ↓ | Kana-CER por frase ↓ | CER de texto ↓ |
|---|---:|---:|---:|---:|---:|
| Irodori-TTS-v5-Small | RF 40 | 95,09 ± 0,09% | 4,49 ± 0,08% | 0,75 ± 0,01% | 3,96 ± 0,01% |
| Irodori-TTS-v5-Small | RF 4 | 92,16 ± 0,10% | 6,76 ± 0,11% | 1,63 ± 0,03% | 4,89 ± 0,06% |
| Irodori-TTS-v5-Small-MF | MF 4 | 94,72 ± 0,07% | 4,77 ± 0,09% | 0,86 ± 0,02% | 4,04 ± 0,05% |

JSUT BASIC5000:

| Modelo | Pasos | Kana-CER por frase ↓ | CER estandar ↓ |
|---|---:|---:|---:|
| Irodori-TTS-v5-Small | RF 40 | 3,18 ± 0,02% | 6,82 ± 0,04% |
| Irodori-TTS-v5-Small | RF 4 | 4,97 ± 0,15% | 8,85 ± 0,21% |
| Irodori-TTS-v5-Small-MF | MF 4 | 3,37 ± 0,01% | 7,05 ± 0,10% |

MeanFlow mejora todas las métricas de lectura reportadas frente a RF a 4 pasos; por ejemplo, el Kana-CER objetivo en JKYB-Parakeet baja de 6,76% a 4,77% y el Kana-CER por frase en JSUT de 4,97% a 3,37%. El modelo RF a 40 pasos sigue siendo ligeramente superior en todas las métricas. No se han publicado resultados de benchmarks de similitud de hablante en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.194 millones de parámetros en FP32 los pesos ocupan aproximadamente 4,8 GB, por lo que se requiere margen adicional para activaciones y codificadores.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 8-16 GB de VRAM debería ser suficiente en FP32, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: probable por el tamaño del repositorio (4,8 GB), pero no confirmado en la documentación disponible.
- Opciones de despliegue: el autor proporciona inferencia vía script (`infer.py`) y una interfaz web Gradio en el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ventaja declarada es que MeanFlow usa una sola evaluación condicional del DiT por paso con 4 pasos por defecto, frente a los 40 pasos del modelo RF.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | Precision lectura JKYB-Parakeet | Licencia | Idioma |
|---|---:|---:|---:|---|---|
| Irodori-TTS-v5-Small-MF | 1.194 M | 4 (MeanFlow) | 94,72% | MIT | ja |
| Irodori-TTS-v5-Small | no disponible | 40 (RF) | 95,09% | MIT | ja |
| Irodori-TTS-v5-Small (RF a 4 pasos) | no disponible | 4 (RF) | 92,16% | MIT | ja |

La comparación natural es contra el propio modelo base y su variante RF a 4 pasos, incluidos en los benchmarks del autor. No se dispone de datos de otros TTS japoneses comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no se declaran otros idiomas.
- No acepta caption de voz: el diseño de voz descrito no está disponible y debe sustituirse por audio de referencia o por generación previa con v5-Small.
- Las escalas de guidance y las opciones del sampler RF no tienen efecto; el control de intensidad solo se logra modificando las entradas.
- Escribir texto sin tags tiende a producir una lectura plana, ya que la mayor parte de los datos de entrenamiento está etiquetada.
- Riesgo de alucinación y errores de pronunciación en kanji poco frecuentes, aunque la precisión reportada es alta en los conjuntos evaluados.
- El modelo RF a 40 pasos mantiene una calidad ligeramente superior en todas las métricas publicadas; la destilación implica una pequeña pérdida.
- No se detallan sesgos conocidos ni restricciones de uso comercial más allá de la licencia MIT.
- La información sobre cuantización, contexto y latencia no está disponible, lo que limita la planificación de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Repositorio de código: https://github.com/Aratako/Irodori-TTS
- Guía de inferencia y control: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- Sección MeanFlow de la guía: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md#meanflow-model
- Etiquetas frecuentes: https://github.com/Aratako/Irodori-TTS/blob/main/docs/tags.csv
- Ejemplos de etiquetas: https://github.com/Aratako/Irodori-TTS/blob/main/docs/tag_examples.md
- Guía de entrenamiento y destilación: https://github.com/Aratako/Irodori-TTS/blob/main/docs/training.md#4-distill-a-meanflow-model-optional
- Joyo Kanji Yomi Benchmark: Parakeet Edition: https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
