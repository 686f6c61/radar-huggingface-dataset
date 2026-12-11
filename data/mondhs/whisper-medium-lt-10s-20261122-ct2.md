# mondhs/whisper-medium-lt-10s-20261122-ct2

## Resumen

`mondhs/whisper-medium-lt-10s-20261122-ct2` es una conversión al formato CTranslate2 del modelo `mondhs/whisper-medium-lt-10s-20261122`, un fine-tuning de Whisper Medium especializado en reconocimiento automático del habla (ASR) en lituano. Lo desarrolla el usuario de Hugging Face `mondhs` y está pensado para su uso con `faster-whisper`, la implementación de inferencia optimizada que emplea CTranslate2 como motor. El modelo hereda la arquitectura encoder-decoder transformer de Whisper Medium de OpenAI (unos 769 millones de parámetros) y la adapta al dominio del lituano mediante fine-tuning sobre el corpus LIEPA-3.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue, no de un modelo nuevo. Su interés está en que permite ejecutar ASR en lituano con latencias y requisitos de memoria inferiores a los de un Whisper Medium en PyTorch, gracias a la cuantización y a las optimizaciones de CTranslate2. El repositorio es de acceso restringido (gated), requiere aceptar condiciones en Hugging Face y acumula un número muy bajo de descargas, lo que sugiere un uso experimental o interno más que un despliegue a gran escala.

No se dispone de información publicada sobre el proceso de entrenamiento del modelo base, el volumen de datos empleados ni métricas de evaluación. Todo lo que sigue se limita a lo que puede inferirse de los metadatos del repositorio y de las características conocidas de la familia Whisper y del formato CTranslate2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium), convertido a CTranslate2 |
| Parametros totales | ~769 M (heredados de Whisper Medium; no confirmado en la model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (estándar de Whisper); el nombre del modelo sugiere entrenamiento con segmentos de 10 s, no confirmado |
| Tipos de cuantizacion | CTranslate2 admite float32, float16, int8_float16, int8; la variante concreta incluida en el repo no está especificada |
| Idiomas soportados | Lituano (lt) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin y ficheros auxiliares), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un Whisper Medium: un transformer encoder-decoder con atención estándar, entrenado originalmente por OpenAI para transcripción y traducción multilingüe sobre 680 000 horas de audio débilmente supervisado. El fine-tuning de `mondhs` parte de ese checkpoint y lo especializa en lituano usando el dataset `liepa-project/LIEPA-3_read-spon-dial_16kHz`, un corpus de habla leída, espontánea y dialógica a 16 kHz. El sufijo `10s` en el nombre apunta a un entrenamiento o evaluación con fragmentos de 10 segundos, aunque la model card no documenta la estrategia exacta de segmentación ni el número de épocas, la tasa de aprendizaje o el volumen de horas utilizadas.

La conversión a CTranslate2 implica una reescritura de los pesos y, típicamente, una cuantización (int8 o float16) que reduce el tamaño y acelera la inferencia en CPU y GPU. Esta conversión no altera la arquitectura lógica pero sí puede introducir una pérdida mínima de precisión respecto al checkpoint original en PyTorch. No se documenta si se aplicó destilación, decodificación especulativa ni ninguna otra optimización adicional más allá de las propias de CTranslate2.

## Capacidades

- Transcripción de audio a texto en lituano, incluyendo habla leída, espontánea y dialógica según la composición del corpus LIEPA-3.
- Procesamiento de segmentos de audio de hasta 30 segundos por invocación (límite estándar de Whisper), con la posibilidad de encadenar segmentos para audio más largo mediante `faster-whisper`.
- Detección de actividad de voz y marcas temporales a nivel de segmento y de palabra (esta última depende de la configuración de alineación en `faster-whisper`).
- Inferencia optimizada en CPU y GPU gracias a CTranslate2, con soporte de cuantización int8.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento explícito.
- El multilingüismo está limitado al lituano; no se garantiza un comportamiento correcto en otros idiomas aunque el checkpoint base sea multilingüe.

## Casos de uso

- Transcripción de reuniones y entrevistas en lituano: el modelo puede procesar audio grabado por bloques de hasta 30 segundos y encadenarlos con `faster-whisper`, lo que permite generar actas o resúmenes a partir de conversaciones en lituano con una latencia baja en CPU.
- Subtitulado automático de vídeo en lituano: la salida con marcas temporales por segmento facilita la generación de ficheros SRT, y la cuantización int8 permite ejecutar el pipeline en un servidor sin GPU dedicada.
- Atención al cliente en centros de contacto lituanos: la transcripción en tiempo casi real de llamadas permite alimentar sistemas de análisis de sentimiento o de control de calidad, siempre que se respeten las obligaciones de protección de datos.
- Archivado y búsqueda de contenido audiovisual: transcribir un archivo de vídeo o pódcast en lituano para indexarlo y hacerlo buscable por texto, aprovechando que el modelo está optimizado para inferencia por lotes.
- Investigación lingüística y corpus orales: transcripción de grabaciones de habla espontánea y dialógica, un dominio cubierto explícitamente por el corpus LIEPA-3 usado en el fine-tuning.
- Prototipado de asistentes de voz en lituano: integración como componente ASR en un pipeline que combine reconocimiento, un LLM y síntesis de voz, con la ventaja de que CTranslate2 reduce los requisitos de hardware frente a PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, CER ni comparaciones con otros modelos, y el número de descargas (2) y de likes (0) impide inferir una evaluación comunitaria. Cualquier cifra de rendimiento debería medirse sobre un conjunto de validación propio en lituano antes de usar el modelo en producción.

## Requisitos de hardware

- VRAM estimada: en float16, aproximadamente 1,5-1,8 GB para los pesos; en int8, en torno a 0,8-1 GB. El tamaño del repositorio (1,5 GB) es coherente con una conversión en float16 o con pesos sin cuantizar.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, GTX 1660, T4, L4). Para lotes grandes o baja latencia, una A10, L4 o A100 ofrecen mayor throughput.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090, siempre con margen suficiente para el audio de entrada y el decoder.
- Despliegue: `faster-whisper` (biblioteca principal), CTranslate2 directamente, y servidores compatibles como `whisper-server` o integraciones en contenedores. No es compatible con vLLM, llama.cpp ni Ollama, que no soportan el formato CTranslate2.
- Latencia y throughput: no disponibles. En términos orientativos de la familia Whisper Medium en CTranslate2, la transcripción suele ser varias veces más rápida que en tiempo real en CPU moderna y aún más en GPU, pero no se ha medido para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| mondhs/whisper-medium-lt-10s-20261122-ct2 | ~769 M | 30 s por segmento | Lituano | MIT | CTranslate2 |
| openai/whisper-medium | ~769 M | 30 s por segmento | Multilingüe (99 idiomas) | MIT | PyTorch, safetensors |
| openai/whisper-small | ~244 M | 30 s por segmento | Multilingüe | MIT | PyTorch, safetensors |
| faster-whisper (medium) | ~769 M | 30 s por segmento | Multilingüe | MIT | CTranslate2 |

La comparación directa con `openai/whisper-medium` es la más pertinente: misma arquitectura y tamaño, pero el checkpoint de `mondhs` está especializado en lituano y empaquetado para `faster-whisper`. Frente a `whisper-small`, el medium ofrece mayor precisión a costa de más memoria y latencia. No se dispone de datos de WER comparativos entre estas variantes en lituano.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo; esto puede romper pipelines automatizados que no gestionen tokens de acceso.
- Sin evaluación publicada: no hay métricas de WER ni validación independiente, por lo que la calidad real en lituano es desconocida.
- Especialización estrecha: el modelo solo está pensado para lituano; usarlo con otros idiomas producirá resultados degradados o incorrectos.
- Riesgo de alucinación: como todos los modelos Whisper, puede inventar texto en pasajes con silencio, ruido o música, especialmente en segmentos largos sin habla.
- Sesgos: el corpus LIEPA-3 condiciona el dominio (habla leída, espontánea y dialógica); el rendimiento puede caer con acentos regionales, jerga o audio telefónico de baja calidad.
- Limitación de contexto: la ventana de 30 segundos por segmento obliga a trocear audio largo; un troceado incorrecto puede cortar palabras y degradar la transcripción.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del corpus LIEPA-3 y del checkpoint base por si imponen restricciones adicionales sobre los datos de entrenamiento.
- Conversión a CTranslate2: la cuantización puede introducir una pérdida menor de precisión respecto al checkpoint original; si se necesita máxima fidelidad, conviene comparar con la versión en PyTorch.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mondhs/whisper-medium-lt-10s-20261122-ct2
- Modelo base: https://huggingface.co/mondhs/whisper-medium-lt-10s-20261122
- Dataset LIEPA-3: https://huggingface.co/datasets/liepa-project/LIEPA-3_read-spon-dial_16kHz
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
- Whisper original de OpenAI: https://github.com/openai/whisper
