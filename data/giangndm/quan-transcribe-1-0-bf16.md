# giangndm/QUAN-Transcribe-1.0-bf16

## Resumen

QUAN-Transcribe-1.0-bf16 es un modelo de reconocimiento automatico del habla (ASR) publicado por el usuario giangndm en Hugging Face, derivado del modelo base google/embeddinggemma-2 y afinado a partir de qnguyen3/QUAN-Transcribe-1.0. Su proposito es transcribir audio a texto mediante una cabeza de clasificacion CTC acoplada a un encoder de embeddings de texto, lo que lo situa en la categoria de modelos de speech recognition con decodificacion CTC en lugar de un decoder autoregresivo generativo.

El modelo cuenta con aproximadamente 356 millones de parametros en pesos completos y se distribuye en formato safetensors con pesos en bf16, en un repositorio de unos 0,7 GB. La ficha del Hub no detalla la longitud de contexto, los idiomas soportados ni el pipeline de inferencia, y el acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia actual es limitada pero especifica: ofrece una alternativa ligera basada en un encoder de embeddings de Google (familia Gemma) para tareas de transcripcion, con una huella de memoria reducida que permite desplegarlo en hardware modesto. Al estar publicada con muy pocas descargas y sin documentacion tecnica extensa, debe tratarse como un modelo experimental o de investigacion mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder basado en google/embeddinggemma-2 con cabeza CTC para reconocimiento de voz |
| Parametros totales | 356.202.100 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados en bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,7 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Modelo base | google/embeddinggemma-2 |
| Modelo de partida del fine-tuning | qnguyen3/QUAN-Transcribe-1.0 |

## Arquitectura y entrenamiento

La arquitectura parte de google/embeddinggemma-2, un modelo de la familia Gemma disenado originalmente para generar embeddings de texto. Sobre ese encoder se ha anadido una cabeza de tipo CTC (Connectionist Temporal Classification), segun indican las etiquetas del repositorio (ctc, speech-recognition, audio), lo que permite mapear secuencias de audio a secuencias de tokens de texto sin necesidad de un decoder autoregresivo. El resultado es un modelo de unos 356 millones de parametros que emite transcripciones mediante alineamiento CTC.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus de audio, el uso de tecnicas de aumento de datos, ni si se aplico RLHF, DPO o algun ajuste posterior. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento. El modelo se publica como un fine-tuning de qnguyen3/QUAN-Transcribe-1.0 sobre el encoder de embeddings de Google, y la unica informacion verificable sobre el entrenamiento es esa cadena de derivacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) mediante decodificacion CTC: convierte audio en texto.
- Modelo de tipo encoder con cabeza CTC, orientado a transcripcion y no a generacion libre de texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (los idiomas no estan especificados en la ficha).
- No se documentan capacidades de vision, audio generativo, thinking mode ni otras modalidades distintas de la transcripcion.
- El modelo esta restringido en Hugging Face, por lo que su uso requiere aceptar las condiciones de acceso.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede procesar audio y devolver texto mediante CTC, con una huella de memoria de alrededor de 0,7 GB en bf16, adecuada para servidores modestos o entornos de desarrollo.
- Subtitulado de contenido audiovisual: al ser un modelo ligero de 356 millones de parametros, puede integrarse en pipelines de generacion de subtitulos donde el throughput importa mas que la maxima precision.
- Prototipado de asistentes de voz: sirve como componente de ASR en pruebas de concepto de interfaces conversacionales, aprovechando su bajo coste de despliegue.
- Investigacion en reconocimiento de voz: al derivar de un encoder de embeddings de Gemma, es util para estudiar el rendimiento de encoders de texto adaptados a tareas de audio con cabezas CTC.
- Clasificacion y etiquetado de audio hablado en lotes: puede emplearse en procesos offline de transcripcion masiva donde no se requiere baja latencia en tiempo real.
- Evaluacion comparativa de enfoques CTC frente a decoders generativos: permite medir calidad y velocidad de una alternativa no autoregresiva en tareas de transcripcion.
- Integracion en entornos con restricciones de licencia Gemma: al publicarse bajo licencia gemma, encaja en proyectos que ya cumplen con los terminos de la familia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB en bf16 para los pesos (356 millones de parametros), mas el overhead de activaciones y del procesador de audio, que no esta documentado.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos 2-4 GB de VRAM deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamano reducido del modelo; no se confirma en la documentacion.
- Opciones de despliegue: no disponible; al ser un modelo con cabeza CTC y pesos safetensors, requeriria un runtime compatible con la arquitectura de embeddinggemma-2 y decodificacion CTC, no documentado en la ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUAN-Transcribe-1.0-bf16 | 356 M | no disponible | ASR con CTC | gemma | Gated en Hugging Face |
| Whisper (familia OpenAI) | 39 M - 1,55 B | 30 s de audio por ventana | ASR generativo | MIT (segun variante) | Publico |
| Wav2Vec 2.0 (familia Meta) | 95 M - 1 B | no aplica (audio) | ASR con CTC | MIT/Apache (segun variante) | Publico |

La comparativa se ofrece a nivel de categoria, ya que no hay datos de rendimiento publicados para QUAN-Transcribe-1.0-bf16. Frente a Whisper, la diferencia clave es el enfoque: Whisper es un modelo encoder-decoder generativo, mientras que QUAN-Transcribe usa una cabeza CTC sobre un encoder de embeddings. Frente a Wav2Vec 2.0, ambos comparten el enfoque CTC, pero QUAN-Transcribe parte de un encoder de texto de la familia Gemma en lugar de un encoder de audio especifico. No se dispone de datos de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre sesgos de idioma, acento o dominio.
- Riesgo de alucinacion: no documentado; en modelos CTC el riesgo tipico es de omisiones o errores de alineamiento mas que de texto inventado, pero no hay evaluacion publicada.
- Limitaciones de contexto o idioma: los idiomas soportados no estan especificados, y la longitud de contexto (en terminos de duracion de audio) no se documenta.
- Restricciones de licencia: licencia gemma, con las obligaciones y restricciones de uso que establece la familia Gemma; debe revisarse antes de uso comercial.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que anade una dependencia operativa para pipelines automatizados.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y no incluye model card tecnica detallada, por lo que no se recomienda su uso en produccion sin una evaluacion propia.
- Dependencia del modelo base: al derivar de google/embeddinggemma-2 y de qnguyen3/QUAN-Transcribe-1.0, hereda las limitaciones y condiciones de ambos.

## Enlaces

- Hugging Face: https://huggingface.co/giangndm/QUAN-Transcribe-1.0-bf16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Modelo de partida del fine-tuning: https://huggingface.co/qnguyen3/QUAN-Transcribe-1.0
