# Aratako/Irodori-TTS-v5-Small-MF

## Resumen

Irodori-TTS-v5-Small-MF es un modelo de sintesis de voz (text-to-speech) en japones desarrollado por Aratako, destilado mediante MeanFlow a partir de Irodori-TTS-v5-Small. Su proposito es reducir el numero de pasos de muestreo necesarios para generar audio (de 40 pasos en el modelo Rectified Flow original a 4 pasos) manteniendo la precision de lectura del japones y la similitud de hablante. Acepta texto con etiquetas, audio de referencia, una caption de estilo y audio precedente, lo que habilita clonacion de voz zero-shot, control de estilo y continuacion de grabaciones existentes.

El modelo emplea una arquitectura DiT (Diffusion Transformer) con destilacion MeanFlow, que aprende la velocidad media sobre un intervalo de muestreo en lugar de la velocidad instantanea. Con aproximadamente 1.194 millones de parametros, el modelo ofrece un equilibrio entre calidad y eficiencia computacional, siendo relevante ahora porque permite inferencia en 4 pasos con una sola evaluacion condicional del DiT por paso, eliminando las evaluaciones separadas de classifier-free guidance. La licencia MIT facilita su adopcion en proyectos comerciales y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con destilacion MeanFlow |
| Parametros totales | 1.194.246.705 (~1.19B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura DiT (Diffusion Transformer) destilada del modelo profesor Irodori-TTS-v5-Small, que utiliza Rectified Flow (RF). La destilacion MeanFlow anade una embedding de longitud de intervalo al DiT estudiante y entrena todo el DiT para predecir la velocidad media del profesor sobre un intervalo de muestreo. Los codificadores de condicion y el Duration Predictor se mantienen congelados e identicos a los de v5-Small, por lo que la longitud predicha de una locucion es la misma en ambos modelos.

Durante la destilacion, el classifier-free guidance (CFG) se incorpora en los objetivos del profesor con las escalas por defecto de v5-Small (texto 3.0, audio de referencia 5.0, caption de estilo 5.0, etiquetas 5.0). Como resultado, la inferencia MeanFlow utiliza una unica evaluacion condicional del DiT por paso de muestreo, sin evaluaciones CFG separadas. El modelo no fue destilado con Voice captions, por lo que no soporta Voice Design. Los datasets Joyo Kanji Yomi Benchmark, JSUT y JVS no se incluyeron en los datos de entrenamiento.

## Capacidades

- Sintesis de voz en japones a partir de texto con etiquetas de estilo (tags).
- Clonacion de voz zero-shot mediante audio de referencia.
- Control de estilo mediante caption de estilo en texto.
- Control basado en etiquetas (tags) para matices de locucion.
- Continuacion de grabaciones existentes mediante audio precedente.
- Generacion en 4 pasos de muestreo por defecto (configurable con `--num-steps`).
- Inferencia con una sola evaluacion condicional del DiT por paso (sin CFG separado).
- No soporta Voice Design (no acepta Voice captions).
- No soporta otros idiomas distintos del japones.

## Casos de uso

- Audiolibros y narracion en japones: el modelo puede generar narracion con control de estilo mediante captions como "narracion calmada y medida", manteniendo precision de lectura de kanji cercana al modelo profesor de 40 pasos con solo 4 pasos de inferencia.
- Clonacion de voz para doblaje: usando audio de referencia, se puede replicar la voz de un hablante para generar nuevas locuciones en japones, util en localizacion de contenido audiovisual.
- Asistentes de voz en japones: integracion en aplicaciones de atencion al cliente o asistentes conversacionales que requieran respuestas habladas naturales con control de tono y velocidad.
- Continuacion de grabaciones: el modelo acepta audio precedente para continuar una grabacion existente, util en edicion de podcasts o produccion de audio donde se necesita empalmar segmentos.
- Generacion de contenido para videojuegos: produccion de dialogos de personajes con estilos variados mediante etiquetas y captions, reduciendo costes de grabacion.
- Prototipado rapido de TTS: gracias a los 4 pasos de inferencia, es adecuado para iteracion rapida en desarrollo de aplicaciones de voz donde se necesita baja latencia.
- Accesibilidad: generacion de audio para lectores de pantalla en japones con control de estilo para adaptar la locucion al contexto.

## Benchmarks y rendimiento

Evaluaciones con inferencia FP32 y cinco semillas (0 a 4). Los valores son media y desviacion estandar poblacional.

### Joyo Kanji Yomi Benchmark: Parakeet Edition (13.536 frases, 4.512 pares kanji-lectura)

| Modelo | Pasos | Precision de lectura ↑ | Target Kana-CER ↓ | Sentence Kana-CER ↓ | Text CER ↓ |
|---|---:|---:|---:|---:|---:|
| Irodori-TTS-v5-Small | RF 40 | 95.09 ± 0.09% | 4.49 ± 0.08% | 0.75 ± 0.01% | 3.96 ± 0.01% |
| Irodori-TTS-v5-Small | RF 4 | 92.16 ± 0.10% | 6.76 ± 0.11% | 1.63 ± 0.03% | 4.89 ± 0.06% |
| Irodori-TTS-v5-Small-MF | MF 4 | 94.72 ± 0.07% | 4.77 ± 0.09% | 0.86 ± 0.02% | 4.04 ± 0.05% |

### JSUT BASIC5000

| Modelo | Pasos | Sentence Kana-CER ↓ | Standard CER ↓ |
|---|---:|---:|---:|
| Irodori-TTS-v5-Small | RF 40 | 3.18 ± 0.02% | 6.82 ± 0.04% |
| Irodori-TTS-v5-Small | RF 4 | 4.97 ± 0.15% | 8.85 ± 0.21% |
| Irodori-TTS-v5-Small-MF | MF 4 | 3.37 ± 0.01% | 7.05 ± 0.10% |

MeanFlow mejora todas las metricas de lectura reportadas frente a RF en 4 pasos. Por ejemplo, en JKYB-Parakeet el Target Kana-CER baja de 6.76% a 4.77%, acercandose al modelo profesor de 40 pasos (4.49%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con ~1.19B parametros en FP32, el peso del modelo ocupa aproximadamente 4.8 GB (tamano del repo).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: inferencia via script Python (`infer.py`) del repositorio GitHub del autor, con soporte de interfaz web Gradio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El modelo reduce pasos de muestreo de 40 a 4, lo que implica una reduccion significativa de evaluaciones del DiT por generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-MF | ~1.19B | 4 (MeanFlow) | MIT | ja | Hugging Face |
| Irodori-TTS-v5-Small | ~1.19B (no confirmado) | 40 (RF) | MIT | ja | Hugging Face |
| Otros modelos TTS japoneses | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con su modelo base Irodori-TTS-v5-Small: misma arquitectura DiT, mismos codificadores de condicion y Duration Predictor congelados, pero MF requiere 4 pasos frente a 40 del RF para calidad similar, a costa de perder Voice Design y la capacidad de ajustar escalas de guidance.

## Limitaciones y advertencias

- Solo soporta japones; no hay soporte multilingue.
- No soporta Voice Design: no acepta Voice captions. Para usar una voz descrita, hay que generarla primero con v5-Small y usarla como audio de referencia.
- Las escalas de guidance y las opciones del sampler RF no tienen efecto; el guidance esta fijado durante la destilacion. Para modular la intensidad de una entrada hay que modificar el texto de las etiquetas, la caption de estilo o el audio de referencia.
- Escribir sin etiquetas tiende a producir una lectura plana, ya que la mayor parte de los datos de entrenamiento esta etiquetada; se recomienda incluir al menos una etiqueta de estilo al inicio.
- Riesgo de alucinacion en la lectura de kanji: la precision de lectura es del 94.72% en el benchmark JKYB-Parakeet, lo que implica errores en aproximadamente 1 de cada 20 casos.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero se recomienda revisar los terminos del repositorio GitHub para detalles adicionales.
- El modelo tiene 0 descargas en el Hub en el momento de la consulta, lo que puede indicar un modelo reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- arXiv: https://arxiv.org/abs/2612.20156
- GitHub: https://github.com/Aratako/Irodori-TTS
- Guia de inferencia y control: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- Seccion MeanFlow: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md#meanflow-model
- Etiquetas frecuentes: https://github.com/Aratako/Irodori-TTS/blob/main/docs/tags.csv
- Ejemplos de etiquetas: https://github.com/Aratako/Irodori-TTS/blob/main/docs/tag_examples.md
- Guia de entrenamiento: https://github.com/Aratako/Irodori-TTS/blob/main/docs/training.md#4-distill-a-meanflow-model-optional
- Joyo Kanji Yomi Benchmark: https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
